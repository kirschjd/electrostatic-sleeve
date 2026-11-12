// Skeleton: single-wall TPU bellows. The film wraps around the crests.
// Print upright in vase (spiral) mode: the slicer traces the outside of this SOLID
// shape as one continuous wall, so there are no retractions and no stringing.
// All walls are at 45 degrees, so no supports. Units: mm.

/* [Tube] */
crest_d   = 80;    // outside diameter at the crests (what the film sits on)
depth     = 6;     // radial depth of each fold
flat      = 1.5;   // small flat at each crest and valley
folds     = 8;     // number of folds
cuff      = 15;    // plain cylinder at each end, for clamping
cutaway   = false; // true = slice the model in half to look inside (preview only, never print)

pitch  = 2 * depth + 2 * flat;          // 45 degree walls
r_out  = crest_d / 2;
r_in   = r_out - depth;
length = 2 * cuff + folds * pitch;
echo(str("length ", length, " mm, pitch ", pitch, " mm, valley diameter ", 2 * r_in, " mm"));

function fold_pts(z0) = [
    [r_out, z0],
    [r_out, z0 + flat / 2],
    [r_in,  z0 + flat / 2 + depth],
    [r_in,  z0 + flat / 2 + depth + flat],
    [r_out, z0 + flat / 2 + 2 * depth + flat],
    [r_out, z0 + pitch]
];

profile = concat(
    [[0, 0], [r_out, 0], [r_out, cuff]],
    [for (i = [0 : folds - 1]) each fold_pts(cuff + i * pitch)],
    [[r_out, length], [0, length]]
);

module body() { rotate_extrude($fn = 180) polygon(profile); }

if (cutaway) difference() { body(); translate([0, -100, -1]) cube([100, 100, length + 2]); }
else body();
