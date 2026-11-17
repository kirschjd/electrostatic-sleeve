# Simulator

Predicts how a printed skeleton bends before it is printed (decision 26).

- `shell.py`: every printed wall is a triangle mesh with stretching and bending energy (discrete elastic shells). Fused walls are joined by stiff tie springs.
- `model.py`: assembles walls, holds the base, turns a rigid top cap by set angles, and finds the resting shape at each angle. Reports the bending moment and a **localisation** number: 1 means the bend is spread evenly along the length, large means it has gathered into a hinge (a crumple).
- `newton.py`: the solver. Needs SuiteSparse for speed (`brew install suite-sparse`, then `pip3 install --user scikit-sparse` with SUITESPARSE_INCLUDE_DIR and SUITESPARSE_LIBRARY_DIR pointing at /opt/homebrew/opt/suite-sparse); without it, fused designs take hours.
- `run_designs.py`, `plot.py`: run the candidate designs and draw them.
- `tests/test_core.py`: checks against known answers. Run it after any change: `python3 sim/tests/test_core.py`.

Material: Bambu TPU 95A (HF) data sheet, Young's modulus 9.2 to 9.8 MPa in the layer plane, 7.4 to 7.8 MPa across layers. Poisson's ratio 0.45 is assumed (typical for TPU, not on the sheet).

Not modelled yet: walls touching each other (self-contact), the film, and the difference between in-plane and across-layer stiffness.

Status (Nov 17 2026): core checks pass (gradients, stretching, cantilever bending). Not yet calibrated against any print, so its results are not trusted for design decisions.

## Calibration measurements (John, at home)

Same test on every existing print, so the simulator can be run the same way:

1. Stand the print upright on a table. Hold the base down firmly with one hand or a strip of tape.
2. Stand a ruler upright beside it.
3. Hook or press the force meter on the top edge, pulling or pushing level (sideways).
4. Read the force when the top has moved **10 mm** sideways, then **20 mm**, then **40 mm** (or until it folds).
5. Take one photo from the side at the largest displacement.

Prints to test, if they still exist: the old involute sheath (any of the ladder prints), the solid 80 mm sponge, the composite skeleton. About 5 minutes each.

Send the numbers as a short list, for example: `composite: 10 mm 2.1 N, 20 mm 3.0 N, folded at 25 mm`.
