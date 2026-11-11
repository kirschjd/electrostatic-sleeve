// Wheel-on-wheel test rigs, N = 8, one file.
//   part = "plate"  -> all four wheels on one bed: v3 gear-trench pair (top row), involute pair (bottom row)
//   part = "axles"  -> two keyed axles (one per rig), lying flat
//   part = "v3A" / "v3B" / "invA" / "invB" / "axle" -> single parts
// Every wheel has one central OCTAGONAL bore. The axle's octagonal tenons centre the wheels,
// its shoulders set L, and the octagon gives 8 orientations = exactly one per spoke (45 deg),
// so twist between wheels is set by which way you slide wheel B on.
// Print wheels feature side UP. Units: mm.

part = "plate";

/* [Shared] */
N        = 8;
T        = 8;          // wheel thickness
L        = 150;        // inboard face to inboard face (axle body length)
bore_af  = 8.0;        // axle tenon across-flats
bore_clr = 0.35;       // added to bore across-flats for a slip fit (tune to your printer)
axle_af  = 12.0;       // axle body across-flats (shoulders stop the wheels)
theta    = 360 / N;

// octagon with flats facing 0, 45, 90... deg (circle($fn=8) has vertices there, so rotate 22.5)
module octagon(af) { rotate(22.5) circle(d = af / cos(22.5), $fn = 8); }

module notches(R_out, n) {
    for (i = [0 : n - 1]) translate([R_out - 1.2, -1 + i * 3.2, T - 1.2]) cube([3, 2, 2]);
}

// =============================================================================
// v3: radial plates, gear-shaped bus trenches
// =============================================================================
/* [v3 gear-trench wheels] */
r1       = 24;         // plate hub edge
R_rib    = 54;         // plate rim edge (plates 30 mm wide)
slot_end = 0.5;
slot_w   = 1.0;
chamfer  = 0.5;
pocket_w = 3.6;
pocket_d = 1.8;
tip      = 1.5;
ring_w   = 2.2;
rG       = 16;         // ground ring
rH       = 62.5;       // HV ring
v3_R_out = 66;
lead_w   = 1.8;
// Offset-slot pair: HV on the same spoke as ground, different spacing at each end.
// (A one-spoke HV offset would be 45 deg at N = 8 - too much twist for flat radial plates.)
s_A      = 6.6;        // ground->HV centre spacing at wheel A
s_B      = 9.7;        // ... at wheel B  (gap change 3.1 mm over L ~ 1.2 deg)

rbb  = R_rib + slot_end;
rw   = pocket_w / 2;
rHin = r1 - tip;
r_c  = rHin - rw;
pitch_c = r_c * theta * PI / 180;
echo(str("v3: pitch at tightest radius ", pitch_c, " mm; A isolation ", s_A - pocket_w, " / ",
         pitch_c - s_A - pocket_w, " mm; B isolation ", s_B - pocket_w, " / ", pitch_c - s_B - pocket_w, " mm"));

module v3_2d_slots(w, yH) {
    for (k = [0 : N - 1]) rotate(k * theta) {
        translate([r1, -w/2]) square([rbb - r1, w]);
        translate([r1, yH - w/2]) square([rbb - r1, w]);
    }
}
module stadium(ra, rb_, y0) { hull() { translate([ra, y0]) circle(d = pocket_w, $fn = 32); translate([rb_, y0]) circle(d = pocket_w, $fn = 32); } }
module ring2d(r) { difference() { circle(r = r + ring_w/2, $fn = 192); circle(r = r - ring_w/2, $fn = 192); } }

module v3_2d_pockets(yH) {
    for (k = [0 : N - 1]) rotate(k * theta) { stadium(rG, rbb + tip, 0); stadium(rHin, rH, yH); }
    ring2d(rG); ring2d(rH);
    rotate(theta / 2 + theta / 4) {
        translate([0, -lead_w/2]) square([rG, lead_w]);                         // ground lead into bore
        translate([rH, -lead_w/2]) square([v3_R_out - rH + 1, lead_w]);         // HV lead out of rim
    }
}

module v3_wheel(s, hv_side, n_notch) {
    yH = -hv_side * s;
    difference() {
        union() {
            linear_extrude(chamfer) difference() {
                circle(r = v3_R_out, $fn = 256); octagon(bore_af + bore_clr); v3_2d_slots(slot_w + 2*chamfer, yH);
            }
            translate([0, 0, chamfer]) linear_extrude(T - pocket_d - chamfer) difference() {
                circle(r = v3_R_out, $fn = 256); octagon(bore_af + bore_clr); v3_2d_slots(slot_w, yH);
            }
            translate([0, 0, T - pocket_d]) linear_extrude(pocket_d) difference() {
                circle(r = v3_R_out, $fn = 256); octagon(bore_af + bore_clr); v3_2d_slots(slot_w, yH); v3_2d_pockets(yH);
            }
        }
        notches(v3_R_out, n_notch);
    }
}

// =============================================================================
// Involute wheels (developable helical plates; template PDF still applies: a, r1, R unchanged)
// =============================================================================
/* [Involute wheels] */
a         = 22;        // base circle
i_r1      = 26;
i_R       = 56;
i_R_out   = 62;
i_slot_w  = 1.0;
gap_GH    = 4.0;       // normal gap ground->HV; the other gap is 2*PI*a/N - gap_GH (13.3 mm at N = 8)
seg       = 60;
dpsi      = gap_GH / a * 180 / PI;
echo(str("involute: HV phase ", dpsi, " deg; gaps ", gap_GH, " / ", 2*PI*a/N - gap_GH, " mm"));

function inv_pt(v, ph) = let(rho = a * sqrt(1 + v*v), psi = ph + (atan(v) - v * 180 / PI)) [rho * cos(psi), rho * sin(psi)];

module involute_slot(ph) {
    v1 = sqrt(pow(i_r1 / a, 2) - 1);
    v2 = sqrt(pow(i_R  / a, 2) - 1);
    for (i = [0 : seg - 1]) hull() {
        translate(inv_pt(v1 + (v2 - v1) * i / seg, ph)) circle(d = i_slot_w, $fn = 12);
        translate(inv_pt(v1 + (v2 - v1) * (i + 1) / seg, ph)) circle(d = i_slot_w, $fn = 12);
    }
}

module inv_wheel_B(n_notch) {
    difference() {
        linear_extrude(T) difference() {
            circle(r = i_R_out, $fn = 256);
            octagon(bore_af + bore_clr);
            for (k = [0 : N - 1]) { involute_slot(k * theta); involute_slot(k * theta + dpsi); }
        }
        notches(i_R_out, n_notch);
    }
}

// =============================================================================
// Axle: octagonal body (sets L, shoulders stop the wheels) + octagonal tenons through each wheel
// =============================================================================
module axle() {
    // lying along X with a flat on the bed
    translate([0, 0, axle_af / 2]) rotate([0, 90, 0]) {
        linear_extrude(L) octagon(axle_af);
        translate([0, 0, -T]) linear_extrude(T + 0.01) octagon(bore_af);
        translate([0, 0, L - 0.01]) linear_extrude(T + 0.01) octagon(bore_af);
    }
}

// =============================================================================
// Layout
// =============================================================================
gap = 5;
cx3 = v3_R_out + gap / 2;
cxi = cx3;
cy3 = v3_R_out + gap / 2;
cyi = -(i_R_out + gap / 2);

module v3A()  v3_wheel(s_A,  1, 1);
module v3B()  v3_wheel(s_B, -1, 2);
module invA() mirror([0, 1, 0]) inv_wheel_B(1);
module invB() inv_wheel_B(2);

if (part == "plate") {
    translate([-cx3, cy3]) v3A();
    translate([ cx3, cy3]) v3B();
    translate([-cxi, cyi]) invA();
    translate([ cxi, cyi]) invB();
    echo(str("plate footprint ~ ", 4 * cx3, " x ", cy3 + v3_R_out - cyi + i_R_out, " mm"));
} else if (part == "axles") {
    translate([-(L / 2), -axle_af]) axle();
    translate([-(L / 2),  axle_af]) axle();
    echo(str("axles footprint ~ ", L + 2 * T, " x ", 3 * axle_af, " mm"));
} else if (part == "v3A") v3A();
else if (part == "v3B") v3B();
else if (part == "invA") invA();
else if (part == "invB") invB();
else if (part == "axle") axle();
