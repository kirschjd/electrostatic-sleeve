// Film slitter: pull film through the slot past fixed blades to cut even ribbons.
// The film's edge runs along the closed end of the slot (the fence). Ribbon width is set by
// the blade spacing, so ribbons cut between two blades are the same width even if the film wanders.
// Blades: standard utility-knife blades (about 61 x 19 x 0.65 mm), dropped into the angled pockets
// from the top. ASSUMED blade type; change the blade_* values for another blade.
// Print lying on the fence side (the big flat face), so the film slot and blade pockets need no supports.
// Rigid filament (PLA or PETG). Units: mm.

/* [Ribbon] */
ribbon_w  = 10;    // ribbon width = blade spacing
n_blades  = 3;     // blades; gives (n_blades) ribbons if the edge is guided, (n_blades - 1) exact ones

/* [Blade] */
blade_len = 62;    // pocket length for the blade
blade_h   = 20;    // pocket height for the blade
blade_t   = 1.0;   // pocket width (blade is about 0.65)
rake      = 30;    // blade angle to the film, degrees

/* [Body] */
slot_gap  = 0.8;   // height of the film slot
len_y     = 76;    // length along the pull direction
base_t    = 15;    // thickness under the film
lid_t     = 20;    // thickness over the film
fence_t   = 8;     // wall joining base and lid
ear       = 18;    // clamping ears at each end of the base
ear_t     = 6;

throat = n_blades * ribbon_w + 8;       // how far the slot reaches in from the open side

module blade_pocket() {
    // long axis slopes down in +Y; the lower long edge (the cutting edge) crosses the film plane at u = 40
    translate([-blade_t / 2, 5, 40 * sin(rake)])
        rotate([-rake, 0, 0])
            translate([0, -45, 0]) cube([blade_t, blade_len + 45, blade_h]);
}

difference() {
    union() {
        translate([-fence_t, 0, -base_t]) cube([fence_t + throat, len_y, base_t + slot_gap + lid_t]);
        for (y = [-ear, len_y]) translate([-fence_t, y, -base_t]) cube([fence_t + throat, ear, ear_t]);
    }
    // film slot, open on the side away from the fence and at both ends
    translate([0, -1, 0]) cube([throat + 1, len_y + 2, slot_gap]);
    // lead-in chamfer so the film feeds easily
    translate([0, -1, 0]) rotate([30, 0, 0]) cube([throat + 1, 6, 3]);
    for (i = [1 : n_blades]) translate([i * ribbon_w, 0, 0]) blade_pocket();
}

// blades, shown for reference only (not printed)
%for (i = [1 : n_blades]) translate([i * ribbon_w - 0.33, 5, 40 * sin(rake)]) rotate([-rake, 0, 0]) cube([0.65, 61, 19]);
