// Conductive-TPU test plate: flat control + two free-standing vertical walls.
// Wall thickness = N extrusion lines; slicer must use Arachne so each wall gets N lines.
line_w   = 0.42;        // = process line_width
wall_len = 20;          // X
wall_h   = 80;          // Z (vertical walls)
gap      = 10;          // clear distance between the two vertical walls (Y)
ctrl_t   = 1.2;         // flat control thickness (= 3 lines / 6 layers)
ctrl_len = 80;          // X
ctrl_w   = 20;          // Y
ctrl_gap = 20;          // clear distance control -> nearest wall (Y)

t3 = 3 * line_w;        // 1.26
t2 = 2 * line_w;        // 0.84

cx = 128; cy = 128;     // bed centre (P2S 256x256); STL coords = bed coords with ARRANGE=0

y3 = cy;                          // 3-line wall: y .. y+t3
y2 = y3 + t3 + gap;               // 2-line wall
yc = y3 - ctrl_gap - ctrl_w;      // control (below the 3-line wall)

translate([cx - wall_len/2, y3, 0]) cube([wall_len, t3, wall_h]);
translate([cx - wall_len/2, y2, 0]) cube([wall_len, t2, wall_h]);
translate([cx - ctrl_len/2, yc, 0]) cube([ctrl_len, ctrl_w, ctrl_t]);
