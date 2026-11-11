// involute_guide_pair.scad
//
// Two printable guides for an involute-plate electrostatic sleeve.
//
//   ORANGE guide -- solid base circle, involute slots running outward and
//                   breaking through the disc edge. Fingers cantilever off the hub.
//   GREEN  guide -- solid outer ring, involute slots running inward and breaking
//                   through the bore. Fingers cantilever off the rim.
//
// Every slot is an involute of the same base circle, so any two plates sit a
// constant normal distance apart: gap = r_base * (angle in radians). The green
// set is rotated off the orange set by exactly enough to give work_gap.
//
// Because the slots reach their free edges, both sets span the same annulus and
// take the SAME blank. The guides stack axially -- each set cantilevers from its
// own end and the two overlap through the middle. gap_len sets that overlap.

/* [Involute] */
r_base       = 15.0;   // base circle radius; the involutes unwind from here
n_plates     = 12;     // plates per set (24 total)
work_gap     = 0.10;   // gap between an orange plate and its green partner, mm
rho_min      = 3.0;    // minimum forming radius of the plate stock, mm

/* [Radii] */
r_plate_out  = 27.4;   // outer radius of every plate = orange disc OD = green ring ID
r_ring_od    = 38.0;   // outside diameter of the green ring

/* [Material] */
plate_t      = 0.25;
slot_fit     = 0.30;
slot_min     = 1.0;    // never cut a slot thinner than this

/* [Guides] */
guide_h      = 7.0;    // thickness of each guide, mm
pocket_d     = 0;    // depth of the copper-tape bus pocket, mm
lead_w       = 3.5;    // lead-out channel width, mm
gap_len      = 80.0;   // face-to-face gap between the two guides, mm
tip_clear    = 2.0;    // axial clearance between a plate tip and the far guide, mm
edge_relief  = 0.8;    // how far the slot cut overshoots the free edge, mm

/* [Options] */
solid_hub    = true;   // false opens the orange guide's centre to clear the bore
hub_bore_d   = 26.0;   // bore diameter when solid_hub = false
post_d       = 5.2;    // centre post hole through the orange hub; 0 to omit
tie_n        = 4;
tie_d        = 3.4;

/* [Output] */
part         = "both";   // "orange", "green", "both", "assembly"

$fn = 32;

/* ---------- involute maths ---------- */
function deg(t)   = t * 180 / PI;
function t_at(r)  = sqrt(pow(r / r_base, 2) - 1);
function ipt(t)   = r_base * [cos(deg(t)) + t * sin(deg(t)),
                              sin(deg(t)) - t * cos(deg(t))];
function rot2(p, a) = [p[0]*cos(a) - p[1]*sin(a), p[0]*sin(a) + p[1]*cos(a)];
function arc_len(r0, r1) = r_base * (pow(t_at(r1), 2) - pow(t_at(r0), 2)) / 2;

/* ---------- derived ---------- */
slot_w      = max(plate_t + slot_fit, slot_min);
pair_off    = deg(work_gap / r_base);          // green lead over orange, degrees
t_start     = rho_min / r_base;                // truncate the involute cusp
r_slot_in   = r_base * sqrt(1 + pow(t_start, 2));
r_green_id  = r_slot_in + edge_relief;         // green bore; slots open into it
r_cut_out   = r_plate_out + edge_relief;       // orange slots overshoot the disc edge
step        = 360 / n_plates;
slot_z      = guide_h - pocket_d;              // slot depth, blind onto the pocket floor
plate_arc   = arc_len(r_slot_in, r_plate_out); // same for both sets
plate_len   = slot_z + gap_len - tip_clear;
r_tie       = (r_plate_out + r_ring_od) / 2;

assert(r_plate_out > r_slot_in + 3, "annulus too narrow to be worth slotting");
assert(r_ring_od > r_plate_out + tie_d + 4, "green ring too thin for the tie rods");
assert(solid_hub || hub_bore_d/2 < r_slot_in, "hub bore would swallow the slot roots");
assert(slot_z > 2, "guide_h too small for pocket_d plus a usable slot");

echo(str("slot width ", slot_w, " mm; green offset from orange ", pair_off, " deg"));
echo(str("PLATE BLANK (both sets, ", 2*n_plates, " off): ", plate_arc, " mm x ",
         plate_len, " mm, formed to ", rho_min, " mm radius at the inner end"));
echo(str("green bore ", 2*r_green_id, " mm dia; orange disc ", 2*r_plate_out, " mm dia"));
echo(str("engaged arc per pair ", plate_arc, " mm; active area ",
         n_plates * plate_arc * (gap_len - 2*tip_clear) / 100, " cm^2"));

/* ---------- one involute slot, as 2D ---------- */
module inv_slot(r0, r1, w, phi, steps = 20) {
    t0 = t_at(r0);
    t1 = t_at(r1);
    for (i = [0 : steps - 1]) {
        p = rot2(ipt(t0 + (t1 - t0) * i / steps), phi);
        q = rot2(ipt(t0 + (t1 - t0) * (i + 1) / steps), phi);
        hull() {
            translate(p) circle(d = w);
            translate(q) circle(d = w);
        }
    }
}

// orange: starts at the base circle, breaks out through the disc edge
module orange_slots(w, r_out = r_cut_out) {
    for (k = [0 : n_plates - 1]) inv_slot(r_slot_in, r_out, w, k * step);
}

// green: starts inside the bore void, stops inside the ring
module green_slots(w, r_in = r_slot_in) {
    for (k = [0 : n_plates - 1])
        inv_slot(r_in, r_plate_out, w, k * step + pair_off);
}

/* ---------- orange guide: hub connects, fingers cantilever outward ---------- */
module orange_guide() {
    difference() {
        linear_extrude(guide_h)
            difference() {
                circle(r = r_plate_out, $fn = 200);
                if (!solid_hub) circle(d = hub_bore_d, $fn = 200);
            }

        // slots, blind onto the bus pocket floor, open on the plate side
        translate([0, 0, pocket_d])
            linear_extrude(slot_z + 0.1) orange_slots(slot_w);

        // bus pocket on the back face; plate ends sit flush with its floor
        translate([0, 0, -0.1])
            linear_extrude(pocket_d + 0.1)
                difference() {
                    circle(r = r_plate_out - 1, $fn = 200);
                    circle(r = solid_hub ? r_slot_in - 1.5 : hub_bore_d/2, $fn = 200);
                }

        // lead-out channel, clocked between two slot roots
        rotate([0, 0, step/2])
            translate([r_plate_out - 2, -lead_w/2, -0.1])
                cube([2.2, lead_w, pocket_d + 0.1]);

        // centre post
        if (solid_hub && post_d > 0)
            translate([0, 0, -0.1]) cylinder(d = post_d, h = guide_h + 0.2);
    }
}

/* ---------- green guide: rim connects, fingers cantilever inward ---------- */
module green_guide() {
    difference() {
        linear_extrude(guide_h)
            difference() {
                circle(r = r_ring_od, $fn = 200);
                circle(r = r_green_id, $fn = 200);
            }

        translate([0, 0, pocket_d])
            linear_extrude(slot_z + 0.1) green_slots(slot_w);

        translate([0, 0, -0.1])
            linear_extrude(pocket_d + 0.1)
                difference() {
                    circle(r = r_plate_out + 1, $fn = 200);
                    circle(r = r_green_id, $fn = 200);
                }

        rotate([0, 0, 180/tie_n])
            translate([r_plate_out, -lead_w/2, -0.1])
                cube([r_ring_od - r_plate_out + 0.2, lead_w, pocket_d + 0.1]);

        for (k = [0 : tie_n - 1])
            rotate([0, 0, k * 360/tie_n])
                translate([r_tie, 0, -0.1])
                    cylinder(d = tie_d, h = guide_h + 0.2);

        // index mark on the OD
        rotate([0, 0, 90]) translate([r_ring_od, 0, -0.1])
            cylinder(d = 2.6, h = guide_h + 0.2);
    }
}

/* ---------- output ---------- */
if (part == "orange")
    orange_guide();

else if (part == "green")
    green_guide();

else if (part == "both") {
    orange_guide();
    translate([r_plate_out + r_ring_od + 8, 0, 0]) green_guide();
}

else if (part == "assembly") {
    translate([0, 0, guide_h]) mirror([0, 0, 1]) orange_guide();
    translate([0, 0, guide_h + gap_len]) green_guide();

    %translate([0, 0, pocket_d])
        linear_extrude(plate_len) orange_slots(plate_t, r_plate_out);
    %translate([0, 0, guide_h + gap_len + slot_z - plate_len])
        linear_extrude(plate_len) green_slots(plate_t);
}
