// ============================================================
//  Universal mandrel rod holder  —  1 mm to 8 mm, 120 mm long
//  v4: captive nuts + integrated rod rack
// ------------------------------------------------------------
//  Seat V in the centre post, flanked by two inverted-V prongs
//  offset ALONG the rod. Because seat and prongs never share an
//  X station, both V's can be full depth — the constraint that
//  killed a conventional cap (sqrt(2)*d >= depth_a + depth_b)
//  simply does not apply.
//
//  v4 changes
//   - M4 nuts drop into side-entry hex pockets in each post, so
//     bolts pull against steel rather than tapped plastic.
//   - Separate rack holds all seven spare rods horizontally,
//     bores labelled, well clear of the working span.
//
//  NOTE  Rod axis height rises with diameter (z_v + 0.707*d):
//        66.7 mm at 1 mm, 71.7 mm at 8 mm. Inherent to a fixed
//        V — set the strip path from the rod, not the baseplate.
//
//  NOTE  Snug the bolts, do not crank. Seat up in the middle
//        with prongs down either side is a 3-point bend and a
//        1 mm brass rod will take a set if overtightened.
// ============================================================

SHOW       = "assembly";   // "assembly" | "rack" | "print"

rod_d      = 4;      // 1..8 — drives clamp height in the view
rod_len    = 120;

// ---------------- frame ----------------
z_v        = 66;     // seat V vertex height
seat_vee   = 6;      // seat V depth  (12 mm opening)
seat_x     = 16;     // seat post thickness along the rod
post_y     = 40;
station    = 40;     // station centres at +/- this
base_x     = 140;
base_y     = 56;
base_t     = 8;

// ---------------- clamp ----------------
prong_vee  = 6;
prong_x    = 10;
prong_gap  = 2;
clamp_y    = 34;
bridge_t   = 10;
bridge_g   = 8;      // bridge underside above the prong V vertex
bolt_d     = 4.4;
bolt_y     = 11;

// ---------------- captive nut ----------------
nut_af     = 7.2;    // M4 nut across flats + clearance
nut_t      = 3.4;
nut_depth  = 9.4;    // below post top to pocket floor

// ---------------- rack ----------------
rack_sizes = [1, 2, 3, 4, 5, 6, 8];
rack_y     = [-21.5, -17.5, -12.5, -6.5, 0.5, 8.5, 18.0];
rack_x     = 100;    // wall centres 100 apart -> 10 mm of rod proud each end
rack_wt    = 8;      // wall thickness
rack_w     = 50;     // rack width in Y
rack_h     = 26;
rack_spine = 6;
rack_z     = 16;     // bore axis height

mount_d    = 4.4;
$fn = 64;

// ---------------- derived ----------------
post_top   = z_v + seat_vee;
prong_off  = seat_x/2 + prong_gap + prong_x/2;
clamp_vtx  = z_v + sqrt(2) * rod_d;
prong_bot  = clamp_vtx - prong_vee;
bridge_z   = clamp_vtx + bridge_g;
rod_z      = z_v + rod_d / sqrt(2);
clamp_x    = 2*prong_off + prong_x;
nut_z      = post_top - nut_depth;

// ============================================================
//  Primitives
// ============================================================
module vee(depth, len) {                 // vertex at origin, opens up
    s = depth * 3;
    translate([0, 0, s/sqrt(2)]) rotate([45, 0, 0])
        cube([len, s, s], center = true);
}
module vee_down(depth, len) { mirror([0,0,1]) vee(depth, len); }

// hex pocket with a side-entry slot to the nearest post face
module nut_pocket(y) {
    s = (y < 0) ? -1 : 1;
    hull() {
        translate([0, y, nut_z]) rotate([0,0,30])
            cylinder(d = nut_af/cos(30), h = nut_t, $fn = 6);
        translate([0, s*(post_y/2 + 2), nut_z]) rotate([0,0,30])
            cylinder(d = nut_af/cos(30), h = nut_t, $fn = 6);
    }
}

// ============================================================
//  Frame
// ============================================================
module seat_post() {
    difference() {
        translate([-seat_x/2, -post_y/2, base_t])
            cube([seat_x, post_y, post_top - base_t]);
        translate([0, 0, z_v]) vee(seat_vee, seat_x + 2);
        for (y = [-bolt_y, bolt_y]) {
            translate([0, y, nut_z - 10]) cylinder(d = bolt_d, h = 40);
            nut_pocket(y);
        }
    }
}

module frame() {
    color("SteelBlue") {
        difference() {
            translate([-base_x/2, -base_y/2, 0]) cube([base_x, base_y, base_t]);
            for (x = [-62, 62], y = [-20, 20])
                translate([x, y, -1]) cylinder(d = mount_d, h = base_t + 2);
        }
        for (x = [-station, station]) translate([x, 0, 0]) seat_post();
    }
}

module clamp() {
    difference() {
        union() {
            for (x = [-prong_off, prong_off])
                translate([x - prong_x/2, -clamp_y/2, prong_bot])
                    cube([prong_x, clamp_y, bridge_z + bridge_t - prong_bot]);
            translate([-clamp_x/2, -clamp_y/2, bridge_z])
                cube([clamp_x, clamp_y, bridge_t]);
        }
        for (x = [-prong_off, prong_off])
            translate([x, 0, clamp_vtx]) vee_down(prong_vee, prong_x + 2);
        for (y = [-bolt_y, bolt_y]) {
            translate([0, y, bridge_z - 1]) cylinder(d = bolt_d, h = bridge_t + 2);
            translate([0, y, bridge_z + bridge_t - 4]) cylinder(d = 8, h = 5);
        }
    }
}

// ============================================================
//  Rack — stores all seven spare rods horizontally
// ============================================================
module rack() {
    color("MediumSeaGreen") difference() {
        union() {
            translate([-(rack_x + rack_wt)/2, -rack_w/2, 0])
                cube([rack_x + rack_wt, rack_w, rack_spine]);
            for (x = [-rack_x/2, rack_x/2])
                translate([x - rack_wt/2, -rack_w/2, 0])
                    cube([rack_wt, rack_w, rack_h]);
        }
        // bores, one per rod size
        for (i = [0 : len(rack_sizes) - 1])
            translate([-rack_x, rack_y[i], rack_z]) rotate([0, 90, 0])
                cylinder(d = rack_sizes[i] + 0.4, h = 2*rack_x);
        // engraved size labels on the spine
        for (i = [0 : len(rack_sizes) - 1])
            translate([0, rack_y[i], rack_spine - 0.6])
                linear_extrude(1) text(str(rack_sizes[i]), size = 3.4,
                    halign = "center", valign = "center");
        // baseboard screws
        for (x = [-rack_x/2 + 22, rack_x/2 - 22], y = [-18, 18])
            translate([x, y, -1]) cylinder(d = mount_d, h = rack_spine + 2);
    }
}

// ============================================================
//  Views
// ============================================================
module assembly() {
    frame();
    for (x = [-station, station])
        color("Coral") translate([x, 0, 0]) clamp();
    color("Goldenrod") translate([-rod_len/2, 0, rod_z])
        rotate([0, 90, 0]) cylinder(d = rod_d, h = rod_len);
    translate([0, base_y/2 + rack_w/2 + 14, 0]) rack();
}

module print_layout() {
    frame();
    translate([-45, base_y/2 + 45, -prong_bot]) clamp();
    translate([ 15, base_y/2 + 45, -prong_bot]) clamp();
    translate([0, base_y/2 + rack_w/2 + 90, 0]) rack();
}

if      (SHOW == "rack")  rack();
else if (SHOW == "print") print_layout();
else                      assembly();
