#!/usr/bin/env python3
"""Bent-pose check: what must a film strip do when the sleeve bends?

John's rule (Nov 11 2026): check every layout bent through 45 degrees, not only
straight. Film bends easily across its face but cannot bend edgewise or
stretch. So a strip lying on the bent tube is happy only if its path needs no
edgewise bending.

For a strip whose centreline on the straight tube is a helix (pitch = advance
along the tube per turn; a lengthwise strip is pitch = infinity), this reports:

  edge strain  how much the strip's edges would have to stretch and compress
               to stay on its original path on the bent tube. Film tolerates
               roughly 0.5 % before it wrinkles or kinks (Claude's guess).
  wander       if the strip instead runs straight (as film wants to), how far
               it ends up from where the layout needs it, over the tube length.

Bent tube = torus. theta = angle around the tube (0 = outside of the bend),
phi = angle along the bend. Run: python3 tools/bend_check.py
"""
import math

R_TUBE, LENGTH, BEND_DEG = 25.0, 150.0, 45.0      # mm, mm, degrees
RHO = LENGTH / math.radians(BEND_DEG)             # bend radius of the centreline
STRAIN_OK = 0.005

def G(th):                       # distance from the bend axis
    return RHO + R_TUBE * math.cos(th)

def nominal(x, th0, k):          # where the layout wants the strip, x = distance along the tube
    return th0 + k * x, x / RHO

def edgewise_curvature(th, k):   # geodesic curvature of the nominal path, 1/mm
    dth, dph = k, 1.0 / RHO
    a_th = G(th) * math.sin(th) * dph * dph / R_TUBE
    a_ph = -2 * R_TUBE * math.sin(th) * dth * dph / G(th)
    v2 = (R_TUBE * dth) ** 2 + (G(th) * dph) ** 2
    cross = R_TUBE * G(th) * (dth * a_ph - dph * a_th)   # area form: picks out the sideways part
    return abs(cross) / v2 ** 1.5

def wander(th0, k, n=3000):      # straight-running strip from the same start and heading
    th, ph = th0, 0.0
    v = math.hypot(R_TUBE * k, G(th0) / RHO)
    dth, dph = k / v, (1 / RHO) / v                      # unit speed
    def acc(th, dth, dph):
        return (-G(th) * math.sin(th) * dph * dph / R_TUBE,
                2 * R_TUBE * math.sin(th) * dth * dph / G(th))
    total = sum(math.hypot(R_TUBE * k, G(nominal(LENGTH * (i + .5) / n, th0, k)[0]) / RHO) for i in range(n)) * LENGTH / n
    h, worst, s_nom, x = total / n, 0.0, 0.0, 0.0
    for i in range(n):
        a1 = acc(th, dth, dph)                           # midpoint step
        thm, phm = th + dth * h / 2, ph + dph * h / 2
        dthm, dphm = dth + a1[0] * h / 2, dph + a1[1] * h / 2
        a2 = acc(thm, dthm, dphm)
        th, ph = th + dthm * h, ph + dphm * h
        dth, dph = dth + a2[0] * h, dph + a2[1] * h
        while s_nom < (i + 1) * h and x < LENGTH:        # same distance travelled along the nominal path
            x += LENGTH / (4 * n)
            s_nom += math.hypot(R_TUBE * k, G(nominal(x, th0, k)[0]) / RHO) * LENGTH / (4 * n)
        tn, pn = nominal(x, th0, k)
        worst = max(worst, math.hypot(R_TUBE * (th - tn), G(tn) * (ph - pn)))
    return worst

def report(name, pitch, th0_deg, width):
    k = 0.0 if pitch is None else 2 * math.pi / pitch
    th0 = math.radians(th0_deg)
    kg = max(edgewise_curvature(nominal(LENGTH * i / 400, th0, k)[0], k) for i in range(401))
    strain = kg * width / 2
    verdict = "ok" if strain <= STRAIN_OK else "KINKS"
    print(f"| {name} | {width:.0f} | {strain*100:.1f} % | {wander(th0, k):.0f} mm | {verdict} |")

print(f"Tube {2*R_TUBE:.0f} mm across, {LENGTH:.0f} mm long, bent through {BEND_DEG:.0f} degrees (bend radius {RHO:.0f} mm)\n")
print("| Strip | Width (mm) | Edge strain to stay on its path | Wander if it runs straight | Verdict |")
print("|---|---|---|---|---|")
report("Lengthwise, on the outside of the bend", None, 0, 20)
report("Lengthwise, on the side (John's case)", None, 90, 20)
report("Lengthwise, on the side, narrow", None, 90, 5)
for pitch, width in ((157, 20), (40, 60), (40, 20), (20, 20), (10, 20), (10, 10), (5, 10)):
    report(f"Helix, {pitch} mm per turn", pitch, 90, width)
