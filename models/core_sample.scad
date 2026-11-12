// Infill-only core sample. A plain solid cylinder: the open gyroid structure comes from
// the slicer settings (no walls, no top or bottom, sparse gyroid infill), not from this shape.
// Slice with profiles/infill_only_5.json. Units: mm.
core_d = 80;    // diameter the film wraps on; samples are made at several (override with -D core_d=50)
core_h = 100;   // sample height (the full skeleton is 150)
cylinder(d = core_d, h = core_h, $fn = 120);
