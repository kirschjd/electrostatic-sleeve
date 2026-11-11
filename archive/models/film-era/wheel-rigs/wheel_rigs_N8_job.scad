// One print job: a v3 wheel and an involute wheel on a diagonal, one axle on the anti-diagonal between them.
// Render with -D 'part="none"' so the included file emits nothing of its own.
//   job = "A" -> v3A + invA,  job = "B" -> v3B + invB
include <wheel_rigs_N8.scad>

job = "A";
d   = 110;   // wheel centre offset along each axis (centres are d*sqrt(2) apart)

// bed_c: bed centre (P2S 256 x 256); the layout's bbox centre sits at (d - 66 + 62)/2 + ... so shift it onto the bed centre
bed_c = 128;
ctr   = (d + 62 - 66) / 2;   // bbox centre of the layout along each axis

translate([bed_c - ctr, bed_c - ctr]) {
    if (job == "A") { v3A(); translate([d, d]) invA(); }
    else            { v3B(); translate([d, d]) invB(); }
    // axle centred on the midpoint, lying along the anti-diagonal
    translate([d/2, d/2]) rotate(-45) translate([-L/2, 0]) axle();
}
