#!/usr/bin/env python3
"""Predict a sponge skeleton's bending from its settings, so fewer samples need printing.

Calibrated on John's test of the solid 80 mm, 5 % gyroid sample (Nov 14 2026):
  - standing on end it carried about 7 to 8 lb before collapsing
  - in bending it did not curve first: it went straight to an accordion crumple

Reading of that (Claude's): the sponge is stiff until its thin walls buckle, then a
whole row of cells gives way at a roughly constant "collapse stress". Bending starts
to crumple when the inside of the bend reaches that stress, and because a collapsed
row is weaker than its neighbours, the crumple gathers in one row at a time.

Predicted for any sponge ring:
  - crumple moment : the bending moment at which it starts to crumple
  - push to crumple: that moment as a sideways push at the free end
  - hinge per row  : how many degrees one fully collapsed row of cells gives. Small = looks smooth.

Scaling assumed, to be checked against each new print:
  collapse stress goes with density squared; cell size goes with 1 / density.
Not modelled: the involute arcs, the film, or a thin ring flattening like a kinked hose.
Run: python3 tools/tube_model.py
"""
import math

LB = 4.448
CAL = {"collapse_lb": (7.0, 8.0), "ro": 40.0, "ri": 0.0, "density": 5.0,
       "cell_mm": 20.0,          # cell size seen in the 5 % slice
       "row_squash": 0.6}        # how far a collapsed row shortens before it packs solid (guess)
FILM_NM = {1: 0.016, 2: 0.063, 3: 0.143}   # what one clamped film interface adds at 80 mm (PLAN.md)

CASES = [  # name, sponge outer radius, inner radius, density %, length
    ("Solid 80 mm sample (printed)", 40, 0, 5, 100),
    ("Composite as sliced: ring 31-37, 4 %", 37, 31, 4, 100),
    ("Thin dense ring 34-37, 8 %", 37, 34, 8, 100),
    ("Thin dense ring 34-37, 12 %", 37, 34, 12, 100),
    ("Smaller tube: ring 21-27, 4 %", 27, 21, 4, 100),
]

area = math.pi * (CAL["ro"] ** 2 - CAL["ri"] ** 2)
sig = [lb * LB / area for lb in CAL["collapse_lb"]]            # N/mm^2
print(f"Collapse stress of the 5 % sponge: {sig[0]*1000:.1f} to {sig[1]*1000:.1f} kPa\n")
print("| Case | Crumple moment (N*m) | Push at the free end to crumple | Hinge per collapsed row | Film interfaces at 1 kV to match |")
print("|---|---|---|---|---|")
for name, ro, ri, dens, length in CASES:
    k = (dens / CAL["density"]) ** 2
    Z = math.pi * (ro ** 4 - ri ** 4) / (4 * ro)               # mm^3
    M = [s * k * Z / 1000 for s in sig]                        # N*m
    cell = CAL["cell_mm"] * CAL["density"] / dens
    hinge = math.degrees(CAL["row_squash"] * cell / (2 * ro))
    print(f"| {name} | {M[0]:.2f} to {M[1]:.2f} | {M[0]/(length/1000):.1f} to {M[1]/(length/1000):.1f} N | "
          f"{hinge:.0f} deg | {M[0]/FILM_NM[1]:.0f} to {M[1]/FILM_NM[1]:.0f} |")
print("\nGoal bend at 100 mm long is 30 degrees.")
