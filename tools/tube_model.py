#!/usr/bin/env python3
"""Predict a sponge-ring skeleton's bending from its settings, so fewer samples need printing.

The gyroid sponge is treated as a uniform soft material with two properties, both
MEASURED on a printed sample rather than guessed:

  1. stiffness      : from a squash test (press the sample flat-end down on a kitchen scale)
  2. collapse strain: how far it can shorten before a row of cells gives way
                      (from the bend angle at which a sample starts to crumple)

From those it predicts, for any ring size and density:
  - the force at the tip needed to bend it, and
  - the bend angle at which the inside of the bend starts to crumple.

Scaling used (standard for open foams, to be checked against each new print):
  stiffness goes with density squared; collapse strain is taken as constant.
Not modelled: the involute arcs (assumed to add little stiffness) and the film.

Fill in MEASURED below, then run: python3 tools/tube_model.py
"""
import math

MEASURED = {
    # Squash test on the solid 80 mm, 5 % sample (80 across, 100 tall), flat end on a scale:
    "squash_mm": None,        # how far it was pressed down, mm (suggest 5)
    "squash_grams": None,     # scale reading at that squash, grams
    # Bend test on the same sample: angle between its two ends when the crumple first appears
    "crumple_deg": None,
    "sample": {"ro": 40.0, "ri": 0.0, "length": 100.0, "density": 5.0},
}

CASES = [  # name, outer radius of sponge, inner radius, density %, length
    ("Solid 80 mm sample (printed)", 40, 0, 5, 100),
    ("Composite as sliced: ring 31-37, 4 %", 37, 31, 4, 100),
    ("Wider ring 27-37, 4 %", 37, 27, 4, 100),
    ("Same ring, denser: 31-37, 6 %", 37, 31, 6, 100),
    ("Smaller tube: ring 21-27, 4 %", 27, 21, 4, 100),
    ("Full length: ring 31-37, 4 %, 150 mm", 37, 31, 4, 150),
]

def main():
    m, s = MEASURED, MEASURED["sample"]
    if None in (m["squash_mm"], m["squash_grams"], m["crumple_deg"]):
        print("Not calibrated yet. Two measurements on the solid 80 mm sponge sample are needed:")
        print("  1. Stand it on a kitchen scale, press the top down 5 mm with a flat board, read the grams.")
        print("  2. Bend it slowly; note the angle between the two ends when the crumple first shows.")
        print("Put them in MEASURED at the top of this file.")
        return
    area = math.pi * (s["ro"] ** 2 - s["ri"] ** 2)                      # mm^2
    E0 = (m["squash_grams"] / 1000 * 9.81 / area) / (m["squash_mm"] / s["length"])   # N/mm^2 at sample density
    eps_c = s["ro"] * math.radians(m["crumple_deg"]) / s["length"]      # strain at the inside of the bend
    print(f"Sponge at {s['density']:.0f} %: stiffness {E0*1000:.1f} kPa, collapse strain {eps_c*100:.0f} %\n")
    print("| Case | Tip force to bend 30 deg | Starts to crumple at | Reaches the goal bend? |")
    print("|---|---|---|---|")
    for name, ro, ri, dens, length in CASES:
        E = E0 * (dens / s["density"]) ** 2
        EI = E * math.pi * (ro ** 4 - ri ** 4) / 4                      # N*mm^2
        force = 2 * EI * math.radians(30) / length ** 2                 # N
        crumple = math.degrees(eps_c * length / ro)
        goal = 45 * length / 150                                        # the goal curvature at this length
        print(f"| {name} | {force:.2f} N | {crumple:.0f} deg | {'yes' if crumple >= goal else 'NO'} (needs {goal:.0f} deg) |")

main()
