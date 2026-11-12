# Skeleton design (phase 3, Nov 12 2026)

## Status: bellows rejected, shape open

John rejected the bellows the same day: the skeleton's first job is to give the film a surface to wrap around (decision 20). The bellows material below is kept as the record.

**The trade that any skeleton faces.** A solid TPU wall is about 300 times too stiff to bend and folds at about 2 degrees. To bend 45 degrees the wall has to be mostly holes or mostly folds, and both take surface away from the film:

| Shape | Surface for the film | Tip force to bend 45° | Printing |
|---|---|---|---|
| Solid tube, 0.8 mm wall | 100 % | 290 N, folds at 2° | Easy |
| Diamond holes, 50 % solid | 50 % | 9 N | About 33 to 50 separate small dots per layer |
| Diamond holes, 30 % solid | 30 % | 2 N | Same, struts 1.1 to 1.6 mm wide |
| Diamond holes, 20 % solid | 20 % | 0.6 N | Same, struts 0.7 to 1.1 mm wide |
| Spiral land and groove (like a vacuum hose), 10 mm land, 10 mm groove | 50 %, as one continuous spiral band | 2 N | One continuous wall, no stops |

Diamond-hole figures use honeycomb theory for a 0.8 mm wall; spiral figures use the bellows formula. Both are good to a factor of 2 to 3.

On the spiral land and groove, a 10 mm ribbon following the land passes the bend check (0.4 % edge strain at 18 to 20 mm per turn). The first course of film would lie fully on the land; the second course would bridge the grooves, resting on the first.

John rejected both diamond holes and spiral bands (decision 21) and suggested using the inside of the tube.

## Options that use the inside (Nov 12)

| Option | What it is | Bending | Printing | Unknowns |
|---|---|---|---|---|
| **Infill-only core** (John's idea) | A TPU cylinder printed as sparse gyroid infill with no outer wall, like an open foam | Cannot fold, being solid all through. Estimated 3 to 9 N at the tip for 45° at 5 % density: stiff | Test-sliced, it works: 2 to 3 jumps per layer. Full size at 5 %: 4.9 h, 50 g. At 8 %: 7.4 h, 77 g | Real stiffness (the estimate is rough); how the film sits on a foam-like surface |
| **Spine and ribs** | A TPU rod down the centre with thin discs along it; the film stretches over the disc rims | The rod alone sets the stiffness: about 10 mm across gives about 0.8 N at the tip. The discs only tilt | Discs are flat overhangs when printed upright, and separate islands when printed on its side. No clean way found yet | Printability |
| Lengthwise bars (a prism) | Three or more bars along the length | Bars on the outside of the bend must stretch 21 % and those on the inside shorten 21 %, so they buckle. Fails the 45° rule unless the bars sit near the centre | Easy | |

Where the plain tube's 290 N comes from: stiffness = modulus x pi x radius cubed x wall thickness, with a guessed modulus of 26 MPa, 40 mm radius, 0.8 mm wall, then the tip force that would turn the tip 45° if it bent as a smooth beam. It scales directly with wall thickness and modulus. A 0.45 mm wall in softer TPU (10 MPa) would be about 60 N. Either way the tube folds first, at a few degrees, under roughly 5 N.

What the 5 % gyroid looks like, drawn from the test slice (page: https://claude.ai/artifact/5j4AaTr6RupGbqomgHtcw8): each layer is a few wavy lines 0.45 mm wide and about 10 mm apart; stacked, they form thin curved walls with cells about 20 mm across. At the outside, material reaches the surface only along curving ribs 10 to 20 mm apart, so the film would span open gaps of that size. A denser fill closes the gaps but is stiffer and slower (8 %: about 6.5 mm between lines, 7.4 h).

## Sample print card: infill-only core (John agreed to test it, Nov 12)

Model `models/core_sample.scad`, process `profiles/infill_only_5.json` (no walls, no top or bottom, 5 % gyroid). Sliced: `build/sliced/core_sample.3mf`.

| | |
|---|---|
| Question | Does an infill-only TPU core print cleanly, and is its surface workable for wrapping film under tension? |
| Prediction (Claude) | Prints as clean thin walls with some stringing inside. Squashes easily between fingers and springs back. Film spans the gaps but dents inward between ribs when pulled tight. |
| Cost | 2.0 hours of printing, 20 g of TPU, one filament. John: hand-feed TPU, start, remove. |
| What to look at | Walls complete or broken; how it feels to squeeze and bend; wrap a few turns of film by hand and see how it sits. A photo and two lines is enough. |
| Kills this option if | Walls are broken or fused into a mess, it collapses under light wrap tension, or the film will not sit on it. |
| Before printing | John's go-ahead, which TPU, plate clear. |

---

Calculation: `tools/skeleton_model.py`. Nothing printed.

Render: `archive/docs/img/skeleton_bellows.png`. Model: `archive/models/skeleton/skeleton_bellows.scad`.

## How stiff should it be?

The skeleton and the film clutch work side by side, so they have to be in the same league. A skeleton far stiffer than the clutch makes the clutch pointless; one far softer just hangs.

At 80 mm across, each clamped film interface adds a bending moment of about 0.016 N·m at 1 kV, 0.06 at 2 kV and 0.14 at 3 kV (taking 0.5 kPa at 1 kV). That puts the useful window for the skeleton at a bending stiffness of roughly 0.005 to 0.03 N·m².

## Shapes compared

80 mm across, 150 mm long. TPU stiffness is a guess (26 MPa) until a print is measured; formulas are good to a factor of 2 to 3.

| Shape | Stiffness (N·m²) | Droop under own weight | Tip force to bend 45° | In the window? |
|---|---|---|---|---|
| Plain tube, 0.8 mm wall | 4.2 | 0.04 mm | 290 N | No: 300 times too stiff, and it folds at about 2° |
| Coil of 4 mm rod (a spring) | 0.00002 | collapses | ~0 | No: hundreds of times too floppy |
| **Bellows, 0.45 mm wall, 6 mm folds** | 0.012 | 9 mm | 0.8 N | **Yes** |
| Bellows, 0.6 mm wall, 6 mm folds | 0.028 | 5 mm | 2.0 N | Yes, upper end |
| Bellows, 0.45 mm wall, 4 mm folds | 0.032 | 3 mm | 2.2 N | Just outside |
| Tube with a diamond pattern of holes (John's idea) | not calculated | | | Unknown: no trustworthy formula |

## Choice: single-wall bellows

- **It lands in the window** and is tunable: stiffness goes with wall thickness cubed and falls quickly with fold depth.
- **It passes the 45° rule on paper.** Bending 45° stretches the outside of an 80 mm tube by 21 % and shortens the inside by 21 %. Each 15 mm fold only has to open or close by about 3 mm to take that up, which is what bellows are for.
- **It is the safest TPU print there is.** In vase mode the nozzle lays one continuous wall with no stops, so there is nothing to string and no thin separate features. Those were the two failures of the TPU sheath print. A tube with holes needs a stop at every hole, which invites the stringing again; that is why it is the fallback and not the first choice.
- All walls are at 45°, so no supports.

Model as drawn: crests 80 mm across, valleys 68 mm, 8 folds of 15 mm, a 15 mm plain cuff at each end, 150 mm long.

## Not decided here

- **How the film sits on it.** Film would bridge from crest to crest (15 mm apart). A fold that spirals, like a vacuum hose, would give a spiral ribbon a track to follow. Left until the bare skeleton has been tested.
- **The root clamp and test backdrop** for `TESTS.md`. To be designed next; a rigid print (PLA or PETG).

## Print card (needs John's go-ahead)

| | |
|---|---|
| Question | Does a single-wall TPU bellows carry itself, bend 45° smoothly and survive handling? |
| Prediction | Droop about 9 mm (5 to 20). About 0.8 N at the tip to reach 45° (0.4 to 2.5). No fold before 60°. Weight about 25 g. |
| Cost | About 2 to 2.5 hours of printing, about 25 g of TPU, one filament, no swaps. John: load TPU, start, remove; then about 30 minutes for tests 1 to 7. |
| Kills this shape if | It folds before 45°, flattens under a light squeeze and stays flat, or will not print as a clean single wall. |
| Still to settle before printing | Which TPU (insulating assumed); vase-mode slicing has not been tried in the print pipeline yet. |
