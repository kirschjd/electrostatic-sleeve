#!/usr/bin/env python3
"""Skeleton sizing: how stiff should the TPU skeleton be, and which shape gets there?

The skeleton has to (a) carry itself with modest droop, and (b) be soft enough
in bending that its spring-back at 45 degrees is in the same range as what the
film clutch can add. A skeleton far stiffer than the clutch makes the clutch
pointless; one far softer just hangs.

Bending stiffness is given as EI (N*m^2). Formulas are textbook estimates,
good to a factor of 2 to 3. TPU modulus is a guess until a print is measured.
Run: python3 tools/skeleton_model.py
"""
import math

D, L = 0.080, 0.150            # tube across, length (m)
BEND = math.radians(45)
E_TPU = 26e6                   # Pa, typical 95A TPU (guess; John's filament unmeasured)
RHO_TPU = 1200.0               # kg/m^3
G = 9.81
R = D / 2
kappa = BEND / L               # curvature at 45 degrees

# What the film adds per clamped interface (PLAN.md): tip grams at 80 mm
FILM_TIP_G = {1: 11, 2: 43, 3: 97}

def row(name, EI, mass, note):
    w = mass * G / L
    droop = w * L ** 4 / (8 * EI) * 1e3                 # mm at the tip, own weight
    springback = EI * kappa                             # N*m pushing back at 45 degrees
    tip_force = 2 * EI * BEND / L ** 2                  # N at the tip to reach 45 degrees
    print(f"| {name} | {EI:.2g} | {mass*1e3:.0f} g | {droop:.3g} mm | {tip_force:.2g} N | {springback:.2g} N*m | {note} |")

print(f"Tube {D*1e3:.0f} mm across, {L*1e3:.0f} mm long, TPU modulus {E_TPU/1e6:.0f} MPa (guess)\n")
print("Film, for scale: moment added per clamped interface at 80 mm")
for kv, g in FILM_TIP_G.items():
    print(f"  {kv} kV: {g*1e-3*G*L:.3f} N*m ({g} g at the tip)")
lo, hi = 0.005, 0.03
print(f"\nTarget window for the skeleton: EI {lo} to {hi} N*m^2")
print(f"  spring-back at 45 degrees {lo*kappa:.2f} to {hi*kappa:.2f} N*m, droop a few mm to ~25 mm\n")

print("| Shape | EI (N*m^2) | Mass | Droop, own weight | Tip force to bend 45 deg | Spring-back at 45 deg | Note |")
print("|---|---|---|---|---|---|---|")

# 1. Plain tube, wall t
t = 0.0008
EI = E_TPU * math.pi * R ** 3 * t
kink_curv = 0.5 * t / R ** 2                            # Brazier-type fold, rough
row("Plain tube, 0.8 mm wall", EI, 2 * math.pi * R * t * L * RHO_TPU,
    f"folds at about {math.degrees(kink_curv * L):.0f} deg")

# 2. Coil of round TPU rod (a spring), no spine
d, turns = 0.004, 10
I_w = math.pi * d ** 4 / 64
Gm = E_TPU / 3
EI = 2 * E_TPU * Gm * I_w * L / (math.pi * turns * R * (2 * Gm + E_TPU))
wire_len = turns * math.hypot(2 * math.pi * R, L / turns)
row("Coil of 4 mm rod, 10 turns", EI, wire_len * math.pi * d ** 2 / 4 * RHO_TPU, "far too floppy alone")

# 3. Bellows, single wall, depth h, 45 degree walls
for t, h in ((0.45, 6.0), (0.6, 6.0), (0.45, 4.0)):
    t_m, h_m = t / 1e3, h / 1e3
    pitch = 2 * h_m + 0.003                             # 45 degree walls plus small flats
    n_conv = 0.120 / pitch                              # 120 mm of bellows between end cuffs
    k_conv = 1.7 * (D - h_m) * E_TPU * t_m ** 3 / (h_m ** 3 * 1.5)
    k_axial = k_conv / n_conv
    EI = k_axial * L * (D - h_m) ** 2 / 8
    area = math.pi * (D - h_m) * 0.120 * math.sqrt(2) + math.pi * D * 0.030
    stretch = R * kappa * pitch * 1e3                   # mm each fold opens or closes at 45 degrees
    row(f"Bellows, {t} mm wall, {h:.0f} mm deep", EI, area * t_m * RHO_TPU,
        f"each fold opens or closes {stretch:.1f} mm of its {pitch*1e3:.0f} mm")
