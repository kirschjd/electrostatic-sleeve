# Simulator

Predicts how a printed skeleton bends before it is printed (decision 26).

- `shell.py`: every printed wall is a triangle mesh with stretching and bending energy (discrete elastic shells). Fused walls are joined by stiff tie springs.
- `model.py`: assembles walls, holds the base, turns a rigid top cap by set angles, and finds the resting shape at each angle. Reports the bending moment and a **localisation** number: 1 means the bend is spread evenly along the length, large means it has gathered into a hinge (a crumple).
- `newton.py`: the solver. Needs SuiteSparse for speed (`brew install suite-sparse`, then `pip3 install --user scikit-sparse` with SUITESPARSE_INCLUDE_DIR and SUITESPARSE_LIBRARY_DIR pointing at /opt/homebrew/opt/suite-sparse); without it, fused designs take hours.
- `run_designs.py`, `plot.py`: run the candidate designs and draw them.
- `tests/test_core.py`: checks against known answers. Run it after any change: `python3 sim/tests/test_core.py`.

Material: Bambu TPU 95A (HF) data sheet, Young's modulus 9.2 to 9.8 MPa in the layer plane, 7.4 to 7.8 MPa across layers. Poisson's ratio 0.45 is assumed (typical for TPU, not on the sheet).

Not modelled yet: walls touching each other (self-contact), the film, and the difference between in-plane and across-layer stiffness.

Status (Nov 18 2026): core checks pass. First calibration against two prints (docs/calibration_2026-11-18.md): with TPU at about 26 MPa and fused joints the simulator is within about 1.5 times of the measured slopes; the hand-push readings carry an offset the simulator does not, so a hanging-weight test is next. Rankings between designs are more trustworthy than absolute forces.

## Calibration measurements (John, at home)

Same test on every existing print, so the simulator can be run the same way:

1. Stand the print upright on a table. Hold the base down firmly with one hand or a strip of tape.
2. Stand a ruler upright beside it.
3. Hook or press the force meter on the top edge, pulling or pushing level (sideways).
4. Read the force when the top has moved **10 mm** sideways, then **20 mm**, then **40 mm** (or until it folds).
5. Take one photo from the side at the largest displacement.

Prints to test, if they still exist: the old involute sheath (any of the ladder prints), the solid 80 mm sponge, the composite skeleton. About 5 minutes each.

Converting: with the base held and a push at the top, the tube's top tilts about 0.86 degrees per mm of sideways movement (100 mm tube, smooth bend): 10 mm is about 9 degrees, 35 mm about 30 degrees. A side photo against a ruler is enough; Claude reads the angle from it.

Predicted forces for this test (from the simulated bending stiffness, assuming it stays linear, which the runs showed). A single push at the top bends the tube unevenly, so these are not the same as the pure-bending "push at top" numbers in the sweep table:

| Top moved sideways | Lean 3-line braid | Lean 3-line double |
|---|---|---|
| 10 mm | 1.5 N | 0.4 N |
| 20 mm | 3.0 N | 0.8 N |
| 40 mm | 6.0 N | 1.6 N |

Send the numbers as a short list, for example: `composite: 10 mm 2.1 N, 20 mm 3.0 N, folded at 25 mm`.

## Plan (agreed with John, Nov 17)

The skeleton is a step toward the sleeve, not the goal. Until the simulator has a real film layer, the skeleton's outer surface is checked for things that would make a film fail.

| Check | What it stands for | Status |
|---|---|---|
| Bending moment at the goal bend | Stiffness | Done |
| Evenness along the length | Crumpling, a failed film surface | Done |
| Moment falls while the bend grows | Buckling | To add |
| Peak strain in the TPU | Durability | To add |
| Top cap free to twist | Real twist coupling of handed designs | To add |
| Squash along the length, and a sideways pinch | Compressibility (braid and double should differ a lot) | To add |
| Largest gap between neighbouring arc tips, bent | Film sagging or losing support on the outside of the bend | To add |
| Surface shortening on the inside of the bend | Film forced to wrinkle | To add |
| Out-of-round of the cross-section | Film losing contact | To add |
| Tips dipping below their neighbours | Unsupported film | To add |
| Twist of the top when bent | Spiral film wound tighter or looser | To add |
| Film as a membrane resting on the tips, with contact | The real sleeve | Later, once the skeleton settles |

