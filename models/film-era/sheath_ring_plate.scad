// sheath_ring_plate.scad
//
// One plate of confinement rings for the pleated-star sheath, derived from the
// ring() in sheath_confinement.scad but with the bore diameter passed in so two
// sizes can share a plate.
//
//   n_outer  rings at outer_id  (outer sock)
//   n_inner  rings at inner_id  (inner membrane)
//   1 washer bridging inner_id -> outer ring OD
//
// The inner rings nest inside the outer rings (inner OD 42.4 < outer ID 60, so
// 8.8 mm radial clearance), which keeps the plate small. The washer sits on
// its own below the grid.

/* [Sizes] */
outer_id    = 60;       // bore of the outer-sock rings, mm
inner_id    = 40;       // bore of the inner-membrane rings, mm
wall        = 1.2;      // radial thickness of every ring, mm
ring_w      = 5.0;      // axial width of every ring, mm

/* [Washer] */
washer_id   = inner_id;             // 40
washer_od   = outer_id + 2*wall;    // 62.4, same as the outer ring OD
washer_t    = ring_w;               // axial thickness, mm

/* [Counts] */
n_outer     = 6;
n_inner     = 6;

/* [Layout] */
ring_gap    = 4.0;      // clearance between neighbouring outer rings, mm
cols        = 3;

/* [Detail] */
bore_cham   = 0.6;      // chamfer on both bore edges so nothing snags

$fn = 120;

assert(wall > 1.1, "wall too thin to print usefully");
assert(inner_id + 2*wall < outer_id - 2, "inner rings will not nest inside outer rings");
assert(n_inner <= n_outer, "more inner rings than outer rings to nest them in");

/* ---------- derived ---------- */
r_out_outer = outer_id/2 + wall;
pitch       = 2*r_out_outer + ring_gap;
rows        = ceil(n_outer / cols);

echo(str("outer ring ID ", outer_id, " OD ", 2*r_out_outer, "; inner ring ID ", inner_id,
         " OD ", inner_id + 2*wall, "; washer ID ", washer_id, " OD ", washer_od,
         " t ", washer_t));
echo(str("plate footprint ", cols*pitch - ring_gap, " x ",
         rows*pitch + washer_od, " mm"));

/* ---------- ring with a given bore ---------- */
module ring(id) {
    r_in  = id/2;
    r_out = r_in + wall;
    difference() {
        linear_extrude(ring_w)
            difference() {
                circle(r = r_out);
                circle(r = r_in);
            }
        // chamfer both bore edges
        translate([0, 0, -0.01])
            cylinder(r1 = r_in + bore_cham, r2 = r_in, h = bore_cham + 0.01);
        translate([0, 0, ring_w - bore_cham])
            cylinder(r1 = r_in, r2 = r_in + bore_cham, h = bore_cham + 0.01);
    }
}

module washer() {
    difference() {
        linear_extrude(washer_t)
            difference() {
                circle(d = washer_od);
                circle(d = washer_id);
            }
        translate([0, 0, -0.01])
            cylinder(r1 = washer_id/2 + bore_cham, r2 = washer_id/2, h = bore_cham + 0.01);
        translate([0, 0, washer_t - bore_cham])
            cylinder(r1 = washer_id/2, r2 = washer_id/2 + bore_cham, h = bore_cham + 0.01);
    }
}

/* ---------- plate ---------- */
for (i = [0 : n_outer - 1])
    translate([(i % cols) * pitch, floor(i / cols) * pitch, 0]) {
        ring(outer_id);
        if (i < n_inner) ring(inner_id);   // nested, concentric
    }

// washer below the grid, centred under the first column
translate([0, -(washer_od/2 + r_out_outer + ring_gap), 0])
    washer();
