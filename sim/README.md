# Simulator

Predicts how a printed skeleton bends before it is printed (decision 26).

- `shell.py`: every printed wall is a triangle mesh with stretching and bending energy (discrete elastic shells). Fused walls are joined by stiff tie springs.
- `model.py`: assembles walls, holds the base, turns a rigid top cap by set angles, and finds the resting shape at each angle. Reports the bending moment and a **localisation** number: 1 means the bend is spread evenly along the length, large means it has gathered into a hinge (a crumple).
- `tests/test_core.py`: checks against known answers. Run it after any change: `python3 sim/tests/test_core.py`.

Material: Bambu TPU 95A (HF) data sheet, Young's modulus 9.2 to 9.8 MPa in the layer plane, 7.4 to 7.8 MPa across layers. Poisson's ratio 0.45 is assumed (typical for TPU, not on the sheet).

Not modelled yet: walls touching each other (self-contact), the film, and the difference between in-plane and across-layer stiffness.

Status (Nov 17 2026): core checks pass (gradients, stretching, cantilever bending). Not yet calibrated against any print, so its results are not trusted for design decisions.
