# Log

What was tried and what happened. Newest at the bottom. Entries before Nov 11 2026 are summarized from the handoff in `archive/docs/`; details there.

- **Aug 2026.** Rod holder printed to test clamping. Metallized PET (emergency blanket) picked as cheap film stock.
- **Sep 15.** Involute guide pair printed to nest film plates. Assembly was too hard.
- **Sep 18.** Clamping shear test on film. Held strongly, with heavy arcing at the edges. Numbers not kept.
- **~Sep 28.** Pleated-star sheath creased locally.
- **Sep 28 to Oct 12.** Two film rigs printed on a shared axle (radial plates and involute plates).
- **Mid Oct.** Switched to a printed TPU sheath because hand-laying film was the bottleneck. Gap ladder prints followed.
- **Late Oct to early Nov.** Two-material TPU sheath print. Failed: about a quarter of the arcs did not print and split in handling; stringing between plates despite wider gaps. Flex and hand-feel were good. ~10 printer hours, 3 to 4 John hours, ~$10.
- **Clamping comparison (date not recorded).** Strong on mylar film, weak on conductive TPU.
- **Nov 11.** Project moved into this repo and restructured. Printed TPU sheath abandoned; back to film.
- **Nov 11.** John recalled the film clamping test: about 6 x 18 in of overlap, could not be pulled apart by hand, roughly 30 to 50 lbf without slipping.
- **Nov 11.** Phase 1 hold calculation run (`tools/hold_model.py`). Clamping strength is not the limit for the goal tube; the compression side and assembly are. See `HOLD_CALCULATION.md`.
- **Nov 11.** Phase 2 opened. Three film layouts written as assembly scripts and scored (`LAYOUTS.md`). John's materials recorded (`MATERIALS.md`): 1 m roll of one-side metallized film, 1 kV supply.
- **Nov 11.** John reviewed the three layouts. He had already tried the jelly roll (kinks completely, almost no flex) and lengthwise strips (side strips kink when the tube bends). Bent-pose check added (`tools/bend_check.py`); it agrees. Only a tight spiral of narrow ribbon passes, and it is short on strength on the observed clamping.
- **Nov 11.** John has never tried a spiral wrap. He points out it needs internal support or the film collapses, and suggests a flexible TPU tube, possibly with holes.
- **Nov 11.** John: in the earlier clamping tests he saw arcs when both sheets were metal side down. He proposes A metal inward and B metal outward, more courses for strength, and stripping the metal from ribbon edges. He will run a proper clamping strength test.
- **Nov 11.** John: the 30 to 50 lb clamping test was one-film. He does not recall whether the arcing died down. Arrangement names fixed: one-film and two-film (CLAUDE.md).
- **Nov 12.** John's clamping test on a 4 x 4 in pad: one-film about 5 N, two-film about 1 N or less, both approximate and peel-limited (about 0.5 and 0.1 kPa). Arcing in one-film died down after some time.
- **Nov 12.** John expects the weak clamping figure to hold; the earlier sheet was nearer 9 x 30 in. He prefers changing the voltage source to changing the film, wants a functional, buildable, robust arrangement over exact specs, and points out the TPU skeleton carries load in its own right.
- **Nov 12.** John opened skeleton design, accepted 80 mm for testing, and replaced "limp when off" with: holds together when off, flexibility engineered. Test specs written (`TESTS.md`). Skeleton sized on paper; single-wall TPU bellows chosen and modelled (`SKELETON.md`). Not printed.
- **Nov 12.** John rejected the bellows: the skeleton must give the film a surface to wrap around.
- **Nov 12.** John rejected diamond holes (printer jumps) and spiral bands (surface texture), noted that tensioned film behaves like fabric over a few supports, and suggested using infill inside the tube. An infill-only TPU cylinder test-sliced successfully (not printed).
- **Nov 12.** John judged the gyroid core promising enough to test, and asked for a film cutting jig and a wrapping method. Core sample sliced (2.0 h, 20 g). Slitter jig modelled and wrap notes written (`WRAP.md`). Nothing printed.
- **Nov 12.** John chose 100 mm tall samples and asked to compare diameters. Cores sliced at 50, 65 and 80 mm (1.5 h, 2.2 h, 3.3 h). Not printed.
- **Nov 13.** John approved printing the 80 mm core sample in insulating TPU from the external spool. The file uploaded but the printer did not start the job: it stayed idle showing error 07FF_8007, an external-spool notice dating from Nov 10. Waiting for John to check the printer screen.
- **Nov 13.** After John cleared the filament prompt, the 80 mm core sample started printing (21:53). Result pending.
- **Nov 14.** 80 mm gyroid core sample: printed cleanly with minor stringing and is sponge-like, but it is far too stiff and bends by crumpling at one point. Rejected. John points back to the involute arc geometry, whose arcs turn a full 360 degrees, as the skeleton.
- **Nov 14.** John proposed a composite skeleton: involute arcs outside, gyroid sponge ring, hollow centre, flat base. Modelled and sliced with per-part settings (4.5 h, 36 g). Not printed.
- **Nov 14.** John raised that the involute bent smoothly partly because its arcs could shift, and asked how to predict tube behaviour without many manual tests. Calibrated model written (`tools/tube_model.py`); it needs two measurements on the solid sponge sample.
- **Nov 14.** John's test of the solid sponge sample: carries about 7 to 8 lb on end before collapsing; in bending it accordions immediately with no smooth range. Model recalibrated: it predicts the composite as sliced will still crumple in coarse hinges. Sponge-ring-only probe sliced (1.4 h, 12 g).
- **Nov 14.** John chose to print the full composite sample despite the model's crumple prediction. Started 16:09. Result pending.
- **Nov 17.** Composite skeleton result (John): minor arc defects and stringing; far too stiff, cannot bend without collapsing. Sponge support rejected. John proposes a double involute (360 + 720) and asks for a simulator.
- **Nov 17.** Simulator started (`sim/`): thin-wall shell model, core checks pass. Bambu TPU 95A data sheets give a Young's modulus of about 9.5 MPa, a third of the 26 MPa assumed in earlier hand calculations.
- **Nov 17.** Two-layer test prints modelled and sliced: full versions take 11.7 to 21 h, so lean versions with 12 shorter arcs per layer were made (double 7.0 h, braid 5.7 h). John suggested 3-line arcs for print quality; sliced, they add about 60 % time and are about 3.4 times stiffer.
- **Nov 17.** Simulator runs finished for the double and braid designs: all bend evenly, none crumples; the plain-tube check case folds as expected. Lean 3-line braid sliced (9.4 h, 79 g). 22-variant sweep started.
- **Nov 17.** First two-layer print started: lean braid with 3-line walls (9.4 h). It is the first calibration point for the simulator.
- **Nov 17.** John: add compressibility, and keep the film in view; until the simulator has a film, use proxies for a failed film surface. Plan recorded in `sim/README.md`.
