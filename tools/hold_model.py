#!/usr/bin/env python3
"""Phase 1 hold calculation: can a clamped film sleeve hold the goal pose?

Layout-independent bounding model. The sleeve is a thin-walled tube held
horizontally at one end (the worst pose) with a tip load. Whatever the film
layout, the bending moment at the root has to travel along the skin, and
wherever one piece of film hands load to the next it does so by clamped
shear over an overlap. So:

  root moment        M   = g * L * (m_tip + m_sleeve / 2)
  peak skin load     n   = M / (pi * R^2)            [N per m of circumference]
  shear needed       tau = n / (overlap * interfaces)
  margin             = clamping shear available / tau

Run:  python3 tools/hold_model.py
All inputs are in the PARAMETERS block. Units: SI unless the name says otherwise.
"""
import math

# ---------------- PARAMETERS ----------------
L_mm, D_mm = 150.0, 50.0        # goal tube (docs/PLAN.md)
m_tip_g = 50.0                  # draft tip load
n_layers = 20                   # film layers through the wall (old film-era target)
film_um, film_density = 25.0, 1390.0   # PET
structure_g = 30.0              # allowance for printed structure and wiring (guess)

# Clamping shear strength cases, Pa
LBF, INCH = 4.448, 0.0254
area_john = (6 * INCH) * (18 * INCH)          # John's recalled test: ~6 x 18 in
tau_john_low = 30 * LBF / area_john           # held 30-50 lbf WITHOUT slipping,
tau_john_high = 50 * LBF / area_john          # so both are lower bounds
V, eps_r, mu = 1000.0, 3.2, 0.3               # John's supply is 1 kV; film assumed 25 um PET (unmeasured), friction guess
EPS0 = 8.854e-12
field = V / (film_um * 1e-6)
pressure_ideal = 0.5 * EPS0 * eps_r * field ** 2
tau_ideal = mu * pressure_ideal               # perfect contact, no air gap

overlaps_mm = (5, 10, 20, 40)   # length of each clamped overlap along the load path
interfaces = (1, 2, 4)          # clamped faces sharing the load at that overlap
G = 9.81
# --------------------------------------------

L, R = L_mm / 1e3, D_mm / 2e3
wall_area = math.pi * D_mm / 1e3 * L
m_film = n_layers * wall_area * film_um * 1e-6 * film_density
m_sleeve = m_film + structure_g / 1e3
M = G * L * (m_tip_g / 1e3 + m_sleeve / 2)
n_peak = M / (math.pi * R ** 2)
skin_force = 2 * n_peak * R     # total tension in the top half of the skin

print("INPUTS")
print(f"  tube {L_mm:.0f} x {D_mm:.0f} mm, tip load {m_tip_g:.0f} g, sleeve mass {m_sleeve*1e3:.0f} g "
      f"({m_film*1e3:.0f} g film + {structure_g:.0f} g allowance)")
print("LOAD")
print(f"  root moment            {M:.3f} N*m")
print(f"  peak skin load         {n_peak:.0f} N/m of circumference")
print(f"  total skin tension     {skin_force:.1f} N   (John's flat test held >= {30*LBF:.0f} to {50*LBF:.0f} N)")
print("CLAMPING SHEAR AVAILABLE")
cases = (("John's test, low (lower bound)", tau_john_low),
         ("John's test, high (lower bound)", tau_john_high),
         (f"ideal theory, {V/1e3:.0f} kV / {film_um:.0f} um PET, mu {mu}", tau_ideal))
for name, tau in cases:
    print(f"  {name:<42} {tau/1e3:6.1f} kPa")
print(f"  (field {field/1e6:.0f} V/um, ideal clamping pressure {pressure_ideal/1e3:.0f} kPa)")
print("MARGIN = available / needed   (>= 2 wanted)")
print(f"  {'overlap':>8} {'faces':>6} {'needed kPa':>11} " + " ".join(f"{c[0][:14]:>15}" for c in cases))
for ov in overlaps_mm:
    for k in interfaces:
        need = n_peak / (ov / 1e3 * k)
        print(f"  {ov:>6} mm {k:>6} {need/1e3:>11.2f} " + " ".join(f"{tau/need:>15.1f}" for _, tau in cases))
print("OVERLAP x FACES NEEDED FOR MARGIN 2")
for name, tau in cases:
    print(f"  {name:<42} {2*n_peak/tau*1e3:6.1f} mm")
print("MAX TIP LOAD at 20 mm overlap, 2 faces, margin 2")
for name, tau in cases:
    M_ok = tau * 0.020 * 2 * math.pi * R ** 2 / 2
    m_ok = M_ok / (G * L) - m_sleeve / 2
    print(f"  {name:<42} {m_ok*1e3:7.0f} g")
