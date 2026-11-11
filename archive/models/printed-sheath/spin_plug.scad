// Spin-drain mandrel plug. Print TWO. They go on a threaded rod, one in each end wheel of the sheath;
// the drill chucks the rod. Print in PLA/PETG, flange down, no supports.
//
//  - Nose: fits the wheel bore, no deeper than the wheel, so it never touches the plates' hub edges.
//    Crush ribs give a snug press fit that is easy to remove.
//  - Flange: sits against the wheel's end face.
//  - Hex nut trap in the flange (bed side) locks the plug to the rod so it can't spin on it.
//  - Drain holes let latex in the bore escape axially instead of pooling on the plug.
// Units: mm.

/* [Plate] */
copies      = 2;      // identical plugs laid out in a row on the plate
spacing     = 64;     // centre-to-centre (flange dia is 59)

/* [Sheath - match the gap-ladder SCAD] */
r1          = 21;     // sheath hub radius (bore = 2*r1)
R           = 30.5;   // rim radius (sets the flange size)
wheel_T     = 4.62;   // thinnest end wheel (echo of the gap-ladder SCAD: "top wheel" / "bottom wheel")

/* [Fit] */
nose_clear  = 0.25;   // nose radius clearance in the bore (the ribs take up the fit)
rib_n       = 6;      // crush ribs
rib_proud   = 0.35;   // how far ribs stand out past the bore radius (interference)
rib_w       = 1.2;
nose_margin = 0.6;    // nose stops this far short of the wheel's inner face

/* [Flange] */
flange_t    = 4;
flange_r    = R - 1;  // stays on the wheel face

/* [Rod and nut] */
rod         = 6;      // 6 = M6, 8 = M8
rod_clear   = 0.4;
nut_af      = rod == 8 ? 13 : 10;   // nut across-flats (M6 = 10, M8 = 13)
nut_h       = rod == 8 ? 6.5 : 5.0;
nut_clear   = 0.3;

/* [Drain holes] */
drain_n     = 4;
drain_d     = 6;

nose_r  = r1 - nose_clear;
nose_h  = wheel_T - nose_margin;
hub_r   = (nut_af / 2 + nut_clear) / cos(30) + 2.5;   // solid boss round the nut
drain_rc = (hub_r + nose_r) / 2;

assert(nose_h > 1.5, "wheel too thin for a nose");
assert(drain_rc - drain_d / 2 > hub_r && drain_rc + drain_d / 2 < nose_r - 1.2, "drain holes don't fit: reduce drain_d");
echo(str("plug: nose dia ", 2 * nose_r, " (+ribs to ", 2 * (r1 + rib_proud), "), nose depth ", nose_h,
         ", flange dia ", 2 * flange_r, ", rod M", rod, ", total height ", flange_t + nose_h));

module plug() difference() {
    union() {
        cylinder(r = flange_r, h = flange_t, $fn = 120);                      // flange (on the bed)
        translate([0, 0, flange_t - 0.01]) {
            cylinder(r = nose_r, h = nose_h, $fn = 120);                      // nose
            for (i = [0 : rib_n - 1]) rotate(i * 360 / rib_n)                  // crush ribs, chamfered lead-in
                hull() {
                    translate([nose_r - 1, -rib_w / 2, 0]) cube([1 + rib_proud + nose_clear, rib_w, nose_h - 1.2]);
                    translate([nose_r - 1, -rib_w / 2, 0]) cube([1, rib_w, nose_h]);
                }
        }
    }
    translate([0, 0, -1]) cylinder(d = rod + rod_clear, h = flange_t + nose_h + 2, $fn = 40);   // rod
    translate([0, 0, -0.01]) cylinder(d = (nut_af + 2 * nut_clear) / cos(30), h = nut_h + 0.3, $fn = 6); // nut trap
    for (i = [0 : drain_n - 1]) rotate(45 + i * 360 / drain_n)                                 // drain holes
        translate([drain_rc, 0, -1]) cylinder(d = drain_d, h = flange_t + nose_h + 2, $fn = 30);
}

for (c = [0 : copies - 1]) translate([(c - (copies - 1) / 2) * spacing, 0, 0]) plug();
