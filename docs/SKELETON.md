# Skeleton design (phase 3, Nov 12 2026)

Calculation: `tools/skeleton_model.py`. Model: `models/skeleton_bellows.scad`. Nothing printed yet.

![Bellows skeleton](img/skeleton_bellows.png)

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
