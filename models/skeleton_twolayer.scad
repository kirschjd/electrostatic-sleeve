// Two-layer involute skeleton (Nov 17 2026). No sponge.
//   layer A : outer arcs, one full turn over `length`
//   layer B : inner arcs, overlapping A radially so the two layers fuse where they meet
//     style = "double" : B curls and turns the same way as A, `turns_B` turns (John's 360 + 720)
//     style = "braid"  : B is mirrored, curling and turning the opposite way, one turn
//   base    : flat solid ring at the bottom
//   cap     : flat solid ring at the top (holds the arc tips together for handling and testing)
// Export parts separately and let the slicer join them:  -D 'part="A"' | "B" | "base" | "cap"
// Units: mm. Print upright, no supports.

part   = "preview";   // "A" | "B" | "base" | "cap" | "preview" | "section"   ("base" includes the flange when flange = true)
style  = "double";    // "double" | "braid"

/* [Size] */
length = 100;         // height of the arcs
hand   = 1;           // +1 / -1: twist direction of layer A

/* [Layer A: outer] */
n_A    = 16;
a_A    = 12;          // base circle
rA_in  = 27;
rA_out = 40;          // = tube outer radius, what the film rests on

/* [Layer B: inner] */
n_B     = 16;
a_B     = 8;          // base circle (smaller keeps a faster-turning layer printable)
turns_B = 2;          // "double" only; the braid always uses 1
rB_in   = 24;
rB_out  = 33;

/* [Test flange: fixes the tube to a board and anchors the film]  */
flange    = false;    // true = the base becomes a wide flange with screw tabs and two film knobs
flange_r  = 58;       // flange outer radius
flange_t  = 2.0;      // flange thickness (10 layers)
tab_r     = 70;       // reach of the three screw tabs
tab_w     = 18;
screw_d   = 6.7;      // M6 clearance (6.4 + 0.3 shrink)
knob_r    = 51;       // radius the two film anchors stand at (just outside the tube)
// Each anchor is an upright loop, like a belt loop: a closed window runs through it along the
// tube's circumference, so the ribbon tail leaving the tube goes straight through it. Fold the
// tail back over a bare contact wire and tape it to itself.
eye_w     = 12;       // window height = ribbon width + 2
eye_gap   = 2.0;      // window thickness (radial) the ribbon passes through
loop_wall = 2.0;      // wall each side of the window
loop_len  = 10;       // length of the loop along the circumference
tab_h     = 3;        // solid band below and above the window

/* [Walls] */
wall   = 0.84;        // two 0.42 lines
base_t = 0.6;
cap_t  = 0.8;

tB = (style == "braid") ? -1 : turns_B;          // signed turns of layer B relative to A's hand
ovA = atan(2 * PI * a_A / length);
ovB = atan(2 * PI * a_B * abs(tB) / length);
echo(str(style, ": overhang A ", ovA, " deg, B ", ovB, " deg"));
assert(max(ovA, ovB) <= 45.5, "an arc layer overhangs more than 45 degrees: lengthen or shrink its base circle");

function inv(a, t) = a * [cos(t * 180 / PI) + t * sin(t * 180 / PI), sin(t * 180 / PI) - t * cos(t * 180 / PI)];
function nrm(t) = [-sin(t * 180 / PI), cos(t * 180 / PI)];
function t_at(a, r) = sqrt(max(pow(r / a, 2) - 1, 0));

module arc2d(a, r1, r2, w) {
    t1 = t_at(a, r1); t2 = t_at(a, r2); n = 32;
    ts = [for (i = [0 : n]) t1 + (t2 - t1) * i / n];
    polygon(concat([for (t = ts) inv(a, t) + nrm(t) * w / 2], [for (i = [n : -1 : 0]) inv(a, ts[i]) - nrm(ts[i]) * w / 2]));
}
module layer2d(n, a, r1, r2, mirrored, phase) {
    for (i = [0 : n - 1]) rotate(phase + i * 360 / n)
        if (mirrored) mirror([0, 1, 0]) arc2d(a, r1, r2, wall); else arc2d(a, r1, r2, wall);
}
module twisted(turns) {
    translate([0, 0, flange ? flange_t : base_t]) linear_extrude(length, twist = -hand * 360 * turns, slices = ceil(length * 2), convexity = 10) children();
}
module ring2d(ri, ro) { difference() { circle(r = ro, $fn = 160); circle(r = ri, $fn = 160); } }

module A() { twisted(1) layer2d(n_A, a_A, rA_in, rA_out, false, 0); }
module B() { twisted(tB) layer2d(n_B, a_B, rB_in, rB_out, style == "braid", 180 / n_B); }
module base() {
    if (!flange) linear_extrude(base_t) ring2d(rB_in - 0.5, rA_out);
    else {
        difference() {
            union() {
                linear_extrude(flange_t) ring2d(rB_in - 0.5, flange_r);
                for (k = [0 : 2]) rotate(k * 120) linear_extrude(flange_t) hull() {
                    translate([flange_r - 6, -tab_w / 2]) square([1, tab_w]);
                    translate([tab_r, 0]) circle(d = tab_w, $fn = 48);
                }
                for (k = [0 : 1]) rotate(60 + k * 180) translate([knob_r, 0, 0]) eye_tab();
            }
            for (k = [0 : 2]) rotate(k * 120) translate([tab_r, 0, -1]) cylinder(d = screw_d, h = flange_t + 2, $fn = 40);
            for (k = [0 : 1]) rotate(60 + k * 180) translate([knob_r, 0, 0]) eye_window();
        }
    }
}
loop_t = eye_gap + 2 * loop_wall;
module eye_tab() {          // the loop's outer block; local x = radial, y = along the circumference
    translate([-loop_t / 2, -loop_len / 2, 0]) cube([loop_t, loop_len, flange_t + tab_h + eye_w + tab_h]);
}
module eye_window() {       // the window, open at both ends along the circumference
    translate([-eye_gap / 2, -loop_len / 2 - 1, flange_t + tab_h]) cube([eye_gap, loop_len + 2, eye_w]);
}
module cap()  { translate([0, 0, (flange ? flange_t : base_t) + length]) linear_extrude(cap_t) ring2d(rB_in - 0.5, rA_out); }

if (part == "A") A();
else if (part == "B") B();
else if (part == "base") base();
else if (part == "cap") cap();
else if (part == "section") { color("seagreen") layer2d(n_A, a_A, rA_in, rA_out, false, 0); color("darkorange") layer2d(n_B, a_B, rB_in, rB_out, style == "braid", 180 / n_B); }
else { color("seagreen") A(); color("darkorange") B(); color("gray") { base(); cap(); } }
