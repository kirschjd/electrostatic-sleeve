// sheath_confinement.scad
//
// Skeleton parts for confining the pleated-star sheath. Wrap in cling film;
// the film only has to span between members, the members carry the hoop load.
//
// Two places these get used:
//   OUTER SOCK      ring_id = 2 * outer crease radius + clearance  (60.6 default)
//   INNER MEMBRANE  ring_id sized so the ring OD sits at the inner crease radius
//
// Set band_id below to whichever you are making.

/* [Which member] */
part        = "ring_plate";     // "ring", "ring_plate", "helix", "helix_test"

/* [Common] */
band_id     = 60;       // inside diameter of the confining surface, mm
wall        = 1.2;        // radial thickness, mm

/* [Ring] */
ring_w      = 5.0;        // axial width, mm
film_groove = false;       // shallow groove on the OD to seat film or a zip tie
groove_w    = 2.0;
groove_d    = 0.6;
bore_cham   = 0.6;        // chamfer on both bore edges so nothing snags
n_rings     = 6;          // for the ring_plate layout
ring_gap    = 4.0;        // spacing on the plate, mm

/* [Index tabs] */
index_tabs  = false;      // inward bumps to hold the pleat phase
n_tabs      = 12;         // match the pleat count
tab_h       = 1.2;        // how far a tab reaches inward, mm
tab_w       = 1.6;        // circumferential width, mm

/* [Helix] */
hx_pitch    = 6.0;        // rise per turn, mm
hx_turns    = 8;
hx_w        = 2.4;        // radial thickness of the wire, mm
hx_h        = 2.0;        // axial height of the wire, mm
hx_steps    = 48;         // facets per turn
hx_endcap   = true;       // flat closing turn top and bottom for stability

$fn = 120;

/* ---------- derived ---------- */
r_in  = band_id / 2;
r_out = r_in + wall;
gap   = hx_pitch - hx_h;

assert(gap > 0.8, "helix turns would fuse: raise hx_pitch or lower hx_h");
assert(wall > 1.1, "wall too thin to print usefully");

echo(str("band ID ", band_id, " mm, OD ", 2*r_out, " mm"));
echo(str("helix: ", hx_turns, " turns at ", hx_pitch, " mm pitch = ",
         hx_turns*hx_pitch, " mm long, ", gap, " mm clear between turns"));
echo(str("ring: ", ring_w, " mm wide; ", n_rings, " on the plate covers ",
         n_rings*ring_w + (n_rings-1)*ring_gap, " mm of sheath if evenly spread"));

/* ---------- ring ---------- */
module ring() {
    difference() {
        union() {
            linear_extrude(ring_w)
                difference() {
                    circle(r = r_out);
                    circle(r = r_in);
                }
            // index tabs reach inward to sit in the pleat valleys
            if (index_tabs)
                for (k = [0 : n_tabs - 1])
                    rotate([0, 0, k * 360 / n_tabs])
                        translate([r_in - tab_h, -tab_w/2, 0])
                            cube([tab_h + 0.6, tab_w, ring_w]);
        }

        if (film_groove)
            translate([0, 0, (ring_w - groove_w) / 2])
                linear_extrude(groove_w)
                    difference() {
                        circle(r = r_out + 1);
                        circle(r = r_out - groove_d);
                    }

        // chamfer both bore edges
        translate([0, 0, -0.01])
            cylinder(r1 = r_in + bore_cham, r2 = r_in, h = bore_cham + 0.01);
        translate([0, 0, ring_w - bore_cham])
            cylinder(r1 = r_in, r2 = r_in + bore_cham, h = bore_cham + 0.01);
    }
}

/* ---------- helix ----------
   Built from hulled segments rather than a twisted extrude, so the wire has a
   real rectangular section instead of a full-height ribbon.                  */
module helix(turns = hx_turns, steps = hx_steps) {
    n = turns * steps;
    for (i = [0 : n - 1]) {
        a0 = i * 360 / steps;        z0 = i * hx_pitch / steps;
        a1 = (i + 1) * 360 / steps;  z1 = (i + 1) * hx_pitch / steps;
        hull() {
            rotate([0, 0, a0]) translate([r_in + hx_w/2, 0, z0 + hx_h/2])
                cube([hx_w, 0.2, hx_h], center = true);
            rotate([0, 0, a1]) translate([r_in + hx_w/2, 0, z1 + hx_h/2])
                cube([hx_w, 0.2, hx_h], center = true);
        }
    }
    // flat closing turns give the ends something to sit on and to glue to
    if (hx_endcap) {
        linear_extrude(hx_h)
            difference() { circle(r = r_in + hx_w); circle(r = r_in); }
        translate([0, 0, turns * hx_pitch])
            linear_extrude(hx_h)
                difference() { circle(r = r_in + hx_w); circle(r = r_in); }
    }
}

/* ---------- output ---------- */
if (part == "ring")
    ring();

else if (part == "ring_plate") {
    cols = ceil(sqrt(n_rings));
    for (i = [0 : n_rings - 1])
        translate([(i % cols) * (2*r_out + ring_gap),
                   floor(i / cols) * (2*r_out + ring_gap), 0])
            ring();
}

else if (part == "helix")
    helix();

else if (part == "helix_test")
    helix(turns = 2);
