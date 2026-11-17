# Skeleton design (phase 3, Nov 12 2026)

## Status (Nov 14): gyroid core rejected, involute arcs next

**Result of the 80 mm gyroid core sample** (photos: `img/core_d80_printed.jpg`, `img/core_d80_bent.jpg`):

| | Claude predicted | John found |
|---|---|---|
| Print | Clean thin walls, some stringing inside | Printed successfully, minor stringing |
| Squeeze | Squashes easily, springs back | Sponge-like: collapses and bounces back |
| Bend | 30° with a light push, cannot fold | **Far too stiff, and it crumples at one point instead of curving** |

Two of three predictions held; the one that mattered was wrong. The inside of the bend gives way one row of cells at a time, so the collapse gathers in a single band *(Claude's reading of the photos)*. The estimate that a foam "cannot fold" was wrong.

**Next direction (decision 23): the involute arc geometry** from the archived printed sheath (`archive/models/printed-sheath/`), used as an insulating single-material skeleton with the film wrapped outside it. What carries over and what changes:

| | Earlier printed sheath | As a skeleton |
|---|---|---|
| Job of the arcs | Electrodes: had to clamp to each other | Shape and support only; the film does the clamping |
| Material | Conductive plus insulating TPU, swapped by hand | One insulating TPU, no swaps |
| Gaps between arcs | Critical; any string was a short | Not electrical any more; strings are cosmetic |
| Rings, lugs, wiring ramps | Needed | Not needed |
| Known problems | A quarter of the arcs failed to print; tall arcs need support ties every 10 mm | Still open: thin separate arcs mean many printer jumps per layer |
| Size as last printed | 61 mm across, 42 mm bore, 100 mm long, 20 to 24 arcs | To be chosen |

Not designed yet. First question: can an existing involute print stand in as the skeleton for a hand wrap test, before anything new is printed?

## Status (Nov 17): sponge rejected; double involute and a simulator next

**Composite sample result (John):** printed with minor errors (some arcs flawed, some stringing). Far too stiff: it cannot bend or turn without collapsing. The model's crumple prediction held; its stiffness figure is unchecked. Sponge support rejected (decision 25).

**John's next idea: two involute layers that partly intersect, no sponge.** One layer turns 360 degrees over the length, the other 720, so the arcs of one support the arcs of the other where they cross.

Claude's first look, treating each layer's arcs as fibres on the tube surface *(rough; the arcs are really plates)*:

| Layout | Can it bend with no arc stretching? | What the tube must do instead (80 mm, goal bend) | Arc crossings along each arc |
|---|---|---|---|
| One layer (the old involute sheath) | Yes | Shear only | None |
| Two layers, 360 + 720, same hand (John's idea) | Yes | Circumference changes about 1.7 %, shear about 12 % | Every ~6 mm (16 arcs per layer) |
| Two layers, 360 each, opposite hands (a braid, like a finger-trap sleeve) | Yes | Circumference changes about 3.3 %, no shear, no twist | Every ~3 mm |
| Three or more layers | No: locks | | |

So two fused layers are not locked on paper, as long as the cross-section can flex in and out a little. A third layer would lock it. Print limit: a 720 layer on the same 12 mm base circle overhangs 56 degrees, past the 45 degree limit; it needs a base circle of 8 mm or less, or a longer turn.

### Simulator results, Nov 17 (not yet calibrated against any measurement)

Each design bent to the goal curvature (30° over 100 mm, 45° over 150 mm) with the base held and a rigid top cap. Evenness is the peak-to-mean bend along the length: about 1.1 to 1.5 is even for these shapes; the plain tube, which folds, reached 2.7 and rising.

| Design | Moment at goal bend (N·mm) | Sideways push at top (N) | Evenness |
|---|---|---|---|
| Old single-layer sheath (24 arcs) | 5 | 0.05 | 1.46 |
| Lean double, 2-line | 34 | 0.34 | 1.14 |
| 100 mm double (16 + 16) | 93 | 0.93 | 1.09 |
| Lean braid, 2-line | 121 | 1.2 | 1.31 |
| 150 mm double (16 + 16) | 157 | 1.0 | 1.21 |
| Lean braid, 3-line | 263 | 2.6 | 1.29 |
| Full braid (16 + 16) | 308 | 3.1 | 1.39 |
| Plain tube, 0.84 mm wall (check case) | folds: 284 at 5°, falling to 201 at 20° | | 2.1 rising to 2.7 |

None of the two-layer designs crumples in the simulator. The double is 3 to 4 times softer than the braid of the same size. The simulator does not model walls touching, which matters once arcs press together on the inside of a bend.

### Two-layer test prints (sliced Nov 17, not printed)

Model `models/skeleton_twolayer.scad` (`style` = `double` or `braid`), parts joined by the slicer with `tools/build_parts_3mf.py`. All 80 mm across, 100 mm tall, with a flat base ring and a flat top ring.

| Version | Arcs | Wall | Print time | TPU |
|---|---|---|---|---|
| Double, as simulated | 16 + 16, long | 2 lines (0.84 mm) | 11.7 h | 108 g |
| Braid, as simulated | 16 + 16, long | 2 lines | 12.5 h | 106 g |
| Double, 3-line | 16 + 16, long | 3 lines (1.26 mm) | 18.2 h | 158 g |
| Braid, 3-line | 16 + 16, long | 3 lines | 21.3 h | 164 g |
| **Double, lean** | 12 + 12, shorter (A r 32-40, B r 28-35, B base circle 8 mm) | 2 lines | **7.0 h** | 64 g |
| **Braid, lean** | 12 + 12, shorter (B base circle 12 mm) | 2 lines | **5.7 h** | 53 g |

Arc length, not tube size, sets print time: an involute arc from radius r1 to r2 is (r2^2 - r1^2) / 2a long, so arcs reaching far out on a small base circle are long. A 3-line wall is about 3.4 times stiffer in bending (stiffness goes with thickness cubed) and adds about 60 % to print time. Section drawings: `img/twolayer_double_lean_section.png`, `img/twolayer_braid_lean_section.png`.

## Composite skeleton (John's design, decision 24)

Model `models/skeleton_composite.scad`. Per-part slicer settings are written by `tools/build_composite_3mf.py` (base solid; sponge ring as wall-less gyroid; arcs as two walls). Page with drawings: https://claude.ai/artifact/DV8JaPx7J5g2ucnGS56eeS. Images: `img/composite_section.png`, `img/composite_iso.png`.

First sample, 80 mm across and 100 mm tall:

| Knob | This sample | Turn it to |
|---|---|---|
| Number of arcs | 16, tips 15.7 mm apart at the rim | Give the film more support |
| Sponge ring width | 6 mm (radius 31 to 37) | Add stiffness |
| Sponge density | 4 % gyroid | Add stiffness |
| Hollow centre | 62 mm across | Reduce stiffness |
| Arc wall | 0.84 mm (two lines) | Stiffen the arcs |
| Arc geometry | Involute, base circle 12 mm, one full turn per 100 mm, 37° overhang; rooted 2 mm into the sponge, 3 mm proud of it | |

Why these starting values: the 80 mm solid sponge was far too stiff, so the ring is thin and sparse. On paper it is roughly 4 times softer in bending than that sample *(rough estimate)*. The arcs are kept short because only their tips touch the film, short arcs are less floppy, and arc material is most of the print time: a first version with 24 long arcs came to 10.5 hours and 102 g.

### Print card (needs John's go-ahead)

| | |
|---|---|
| Question | Does the arcs-on-sponge skeleton print cleanly, bend as a smooth curve, and hold film on its arc tips? |
| Prediction (Claude) | Prints, with strings between arcs (16 arcs means about 26 stops per layer). Much softer than the solid sponge. Bending is the open question: the sponge ring may still crumple at one point, though less sharply. Some arcs may be only loosely attached, because a sparse sponge touches each arc root only every so often. |
| Cost | 4.5 hours, 36 g of TPU, one filament, no swaps. |
| What to look at | Arcs complete and attached; how it bends (curve or crumple); stiffness against the last sample; a few turns of film over the tips. |
| Kills this layout if | It still crumples at one point, or the arcs tear off the sponge in handling. |
| Sliced file | `build/sliced/skeleton_composite.3mf` |

### Open concern: the arcs' freedom to shift (John, Nov 14)

The earlier involute sheath bent smoothly partly because its arcs could shift as it turned. For stretch and compression to cancel, each arc has to slide along its own spiral: about 3 mm each way at the goal bend *(Claude's estimate for 80 mm across)*. Rooting the arcs in the sponge takes some of that freedom away. A sparse sponge touches each root only every so often, which leaves some give, but how much is unknown. If the arcs cannot shift, they have to stretch on the outside of the bend and buckle on the inside, and the bending is then governed by the sponge ring alone.

### Predicting instead of printing

`tools/tube_model.py`, calibrated on John's test of the solid 80 mm sample (Nov 14): standing on end it carried about 7 to 8 lb before collapsing, and in bending it went straight to an accordion crumple with no smooth range first.

Claude's reading: the sponge is stiff until its thin walls buckle, then a whole row of cells gives way at a roughly constant collapse stress (6 to 7 kPa at 5 %). A collapsed row is weaker than its neighbours, so bending gathers in one row at a time. That is a property of this kind of sponge, not mainly of the sample's proportions *(inferred)*.

| Case | Push at the free end to crumple | Hinge per collapsed row | Film interfaces at 1 kV to match it |
|---|---|---|---|
| Solid 80 mm sample (printed) | 3.1 to 3.6 N | 9° | 19 to 22 |
| Composite as sliced: ring 31 to 37, 4 % | 0.8 to 0.9 N | 12° | 5 to 6 |
| Thin dense ring 34 to 37, 8 % | 1.8 to 2.1 N | 6° | 11 to 13 |
| Thin dense ring 34 to 37, 12 % | 4.1 to 4.7 N | 4° | 25 to 29 |

**Prediction for the composite as sliced: it still crumples, in two or three coarse hinges of about 12° each, with almost no smooth bending first.** Finer cells give smaller hinges but need a denser, stiffer sponge. The model assumes collapse stress goes with density squared and cell size with 1/density, and ignores the arcs, the film, and a thin ring flattening like a kinked hose. It has one calibration point and no confirmation yet.

Check that needs no tools: the model says the solid sample should crumple under a sideways push of about 3/4 lb at its top with the base held. If it takes much more or less, the model is off.

Cheap probe (sliced, not printed): the sponge ring alone with its base, no arcs, `build/sliced/sponge_ring_probe.3mf`, 1.4 hours and 12 g. It answers the crumple question for a third of the composite's print time.

A full computer simulation of the arcs, sponge and buckling is possible but would take days to set up and could not be trusted until checked against prints, so it is not planned yet.

## Earlier status: bellows rejected, shape open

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

## Sample print card: infill-only cores (John agreed to test, Nov 12)

Model `models/core_sample.scad`, process `profiles/infill_only_5.json` (no walls, no top or bottom, 5 % gyroid). All 100 mm tall, at John's request, in three diameters so he can compare the feel.

| Diameter | Print time | TPU | Sliced file | Goal-equivalent bend over 100 mm |
|---|---|---|---|---|
| 50 mm | 1.5 h | 14 g | `build/sliced/core_sample_d50.3mf` | 30° |
| 65 mm | 2.2 h | 22 g | `build/sliced/core_sample_d65.3mf` | 30° |
| 80 mm | 3.3 h | 33 g | `build/sliced/core_sample_d80.3mf` | 30° |

The gyroid spacing is the same in all three (lines about 10 mm apart), so the 50 mm core has only about five lines across and should feel much floppier than the 80 mm one.

| | |
|---|---|
| Question | Does an infill-only TPU core print cleanly, is its surface workable for wrapping film under tension, and how do bending and firmness change with diameter? |
| Prediction (Claude) | All print as clean thin walls with some stringing inside. All squash easily and spring back. The 80 mm bends 30° with a light push and does not fold; the 50 mm is noticeably floppier and may sag under its own weight. Film spans the gaps but dents inward between ribs when pulled tight. |
| Cost | 7.0 hours and 69 g of TPU for all three, as three separate jobs so nothing strings between parts. John: hand-feed TPU once, clear the plate between jobs. |
| What to look at | Walls complete or broken; feel when squeezed and bent; tightest bend before the inside bunches up; a few turns of film wrapped by hand. A photo and two lines each is enough. |
| Kills this option if | Walls are broken or fused into a mess, it collapses under light wrap tension, or the film will not sit on it. |
| Before printing | John's go-ahead, which TPU, plate clear. |
