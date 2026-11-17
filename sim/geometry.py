"""Wall geometry for the simulator: involute arcs that twist along the tube.

An arc's cross-section is the involute of a circle of radius a, from radius r_in to r_out.
Along the length it turns `turns` full turns (sign = hand). Every slice is the same
involute set, rotated, as in the printed sheaths.
"""
import numpy as np


def involute_points(a, r_in, r_out, nv):
    t1 = np.sqrt(max((r_in / a) ** 2 - 1, 0.0))
    t2 = np.sqrt((r_out / a) ** 2 - 1)
    # space points evenly along the curve: arc length of an involute is a t^2 / 2
    s = np.linspace(t1 ** 2, t2 ** 2, nv)
    t = np.sqrt(s)
    return np.stack([a * (np.cos(t) + t * np.sin(t)), a * (np.sin(t) - t * np.cos(t))], axis=1)


def involute_family(n, a, r_in, r_out, length, turns=1.0, hand=1, thickness=0.84,
                    dz=2.0, dv=2.0, phase=0.0, mirror=False, label='arcs'):
    """Returns a list of walls (P grid, thickness, label) for n arcs evenly spaced round the tube."""
    curve = involute_points(a, r_in, r_out, 2)
    span = a * ((r_out / a) ** 2 - (r_in / a) ** 2) / 2         # arc length of one arc
    nv = max(3, int(round(span / dv)) + 1)
    nz = max(3, int(round(length / dz)) + 1)
    c = involute_points(a, r_in, r_out, nv)
    if mirror:
        c = c * np.array([1, -1])                                # curls the other way
    z = np.linspace(0, length, nz)
    walls = []
    for k in range(n):
        phi0 = phase + 2 * np.pi * k / n
        ang = phi0 + hand * 2 * np.pi * turns * z / length
        ca, sa = np.cos(ang)[:, None], np.sin(ang)[:, None]
        P = np.empty((nz, nv, 3))
        P[:, :, 0] = ca * c[None, :, 0] - sa * c[None, :, 1]
        P[:, :, 1] = sa * c[None, :, 0] + ca * c[None, :, 1]
        P[:, :, 2] = z[:, None]
        walls.append((P, thickness, label))
    return walls


def overhang_deg(a, length, turns):
    return np.degrees(np.arctan(2 * np.pi * a * abs(turns) / length))
