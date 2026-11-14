// Composite skeleton (John's design, Nov 14 2026):
//   outside : a ring of involute arcs, every arc turning a full 360 degrees over the length
//   middle  : a ring of gyroid sponge that supports the arcs and adds some stiffness
//   centre  : hollow
//   bottom  : a flat solid base ring
// The sponge is NOT modelled here. The "core" part is a plain solid; the slicer prints it as
// sparse gyroid with no walls (per-part settings, see tools/build_composite_3mf.py).
// Export each part separately:  -D 'part="arcs"' | "core" | "base".  Units: mm. Print upright.

part = "preview";   // "arcs" | "core" | "base" | "preview" | "section" (flat cross-section drawing)

/* [Size] */
R        = 40;     // outside radius (arc tips)
length   = 100;    // height of arcs and sponge above the base = length of one full turn
hand     = 1;      // +1 / -1 flips the twist direction

/* [Involute arcs]  more arcs = more support for the film */
n_arcs   = 16;
a        = 12;     // involute base circle. Overhang angle = atan(2*PI*a/length); keep it under 45 degrees
arc_w    = 0.84;   // arc wall thickness (two 0.42 lines)
root_in  = 2;      // how far each arc's root reaches into the sponge ring

/* [Sponge ring]  thicker or denser = stiffer */
core_ro  = 37;     // outer radius of the sponge ring = where the arcs start
core_ri  = 31;     // inner radius = radius of the hollow centre. Bigger hollow = less stiff
bond     = 0.15;   // overlap between sponge and arcs so they fuse

/* [Base] */
base_t   = 0.6;    // flat bottom, three layers

overhang = atan(2 * PI * a / length);
echo(str("overhang ", overhang, " deg; arc pitch at rim ", 2 * PI * R / n_arcs, " mm; gap between arcs ", 2 * PI * a / n_arcs - arc_w, " mm"));
assert(overhang <= 45, "arcs overhang more than 45 degrees: reduce a or increase length");

function inv(t) = a * [cos(t * 180 / PI) + t * sin(t * 180 / PI), sin(t * 180 / PI) - t * cos(t * 180 / PI)];
function nrm(t) = [-sin(t * 180 / PI), cos(t * 180 / PI)];
function t_at(r) = sqrt(pow(r / a, 2) - 1);

module arc2d(w) {
    t1 = t_at(core_ro - root_in); t2 = t_at(R); n = 28;
    ts = [for (i = [0 : n]) t1 + (t2 - t1) * i / n];
    polygon(concat([for (t = ts) inv(t) + nrm(t) * w / 2], [for (i = [n : -1 : 0]) inv(ts[i]) - nrm(ts[i]) * w / 2]));
}
module arcs2d(w) { for (i = [0 : n_arcs - 1]) rotate(i * 360 / n_arcs) arc2d(w); }
module ring2d(ri, ro) { difference() { circle(r = ro, $fn = 144); circle(r = ri, $fn = 144); } }
module twisted() { translate([0, 0, base_t]) linear_extrude(length, twist = -hand * 360, slices = length * 2, convexity = 10) children(); }

module arcs() { twisted() arcs2d(arc_w); }
module core() { twisted() difference() { ring2d(core_ri, core_ro); arcs2d(arc_w - 2 * bond); } }
module base() { linear_extrude(base_t) ring2d(core_ri, R); }

if (part == "arcs") arcs();
else if (part == "core") core();
else if (part == "base") base();
else if (part == "section") { color("seagreen") linear_extrude(0.2) arcs2d(arc_w); color("gold") translate([0, 0, -0.2]) linear_extrude(0.2) ring2d(core_ri, core_ro); }
else { color("seagreen") arcs(); color("gold", 0.6) core(); color("gray") base(); }
