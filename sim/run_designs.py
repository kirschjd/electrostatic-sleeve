#!/usr/bin/env python3
"""Bend each candidate skeleton through the same angles and compare.

Usage: python3 sim/run_designs.py [name ...]     (no names = all)
Writes sim/results/<name>.json with moment and localisation at each angle.
"""
import json, os, sys, time
import numpy as np
sys.path.insert(0, os.path.dirname(__file__))
from geometry import involute_family, overhang_deg
from model import Model
from shell import Material

MAT = Material(E=9.5, nu=0.45)
L = 100.0
ANGLES = [5, 10, 15, 20, 25, 30]          # 30 degrees over 100 mm = the goal curvature
CLAMP = 2.1                               # one row of nodes held at each end (stands in for the base and cap)


def old_sheath():
    """The printed involute sheath (ladder v5 envelope): 24 arcs, r 21 to 30.5, one turn per 100 mm."""
    return involute_family(24, a=12, r_in=21, r_out=30.5, length=L, turns=1)


def double_same_hand():
    """John's idea: a 360 layer and a 720 layer, same hand, partly overlapping radially.
    The 720 layer uses an 8 mm base circle to stay printable (45 deg overhang)."""
    A = involute_family(16, a=12, r_in=27, r_out=40, length=L, turns=1, label='A')
    B = involute_family(16, a=8, r_in=24, r_out=33, length=L, turns=2, label='B', phase=np.pi / 16)
    return A + B


def braid():
    """Two 360 layers of opposite hand (mirrored arcs), partly overlapping radially."""
    A = involute_family(16, a=12, r_in=27, r_out=40, length=L, turns=1, hand=1, label='A')
    B = involute_family(16, a=12, r_in=24, r_out=33, length=L, turns=1, hand=-1, mirror=True,
                        label='B', phase=np.pi / 16)
    return A + B


def plain_tube():
    """A plain 80 mm tube, 0.84 mm wall. Known to fold like a straw at a few degrees:
    the check that the simulator can show a crumple at all."""
    nth, nz = 126, 51
    th = np.linspace(0, 2 * np.pi, nth + 1)
    z = np.linspace(0, L, nz)
    P = np.empty((nz, nth + 1, 3))
    P[:, :, 0] = 40 * np.cos(th)[None, :]
    P[:, :, 1] = 40 * np.sin(th)[None, :]
    P[:, :, 2] = z[:, None]
    return [(P, 0.84, 'tube')]


def double_150():
    """John's idea at the goal length: 150 mm, both layers on a 12 mm base circle.
    The 720 layer then overhangs 45 deg (the limit), the 360 layer 27 deg."""
    A = involute_family(16, a=12, r_in=27, r_out=40, length=150, turns=1, label='A')
    B = involute_family(16, a=12, r_in=24, r_out=33, length=150, turns=2, label='B', phase=np.pi / 16)
    return A + B


def double_lean(t=0.84):
    """Test-print version of the double involute: 12 arcs per layer, shorter arcs."""
    A = involute_family(12, a=12, r_in=32, r_out=40, length=L, turns=1, thickness=t, label='A')
    B = involute_family(12, a=8, r_in=28, r_out=35, length=L, turns=2, thickness=t, label='B', phase=np.pi / 12)
    return A + B


def braid_lean(t=0.84):
    """Test-print version of the braid: 12 arcs per layer, shorter arcs."""
    A = involute_family(12, a=12, r_in=32, r_out=40, length=L, turns=1, thickness=t, label='A')
    B = involute_family(12, a=12, r_in=28, r_out=35, length=L, turns=1, hand=-1, mirror=True, thickness=t,
                        label='B', phase=np.pi / 12)
    return A + B


DESIGNS = {'double_lean': double_lean, 'braid_lean': braid_lean,
           'double_lean_3line': lambda: double_lean(1.26), 'braid_lean_3line': lambda: braid_lean(1.26), 'double_150': double_150, 'plain_tube': plain_tube, 'old_sheath': old_sheath, 'double_same_hand': double_same_hand, 'braid': braid}


def run(name):
    walls = DESIGNS[name]()
    m = Model(walls, MAT)
    nt = m.fuse(tol=0.9)          # also closes the plain tube's seam, where the first and last columns meet
    print(f"{name}: {len(walls)} walls, {len(m.X)} nodes, {len(m.mesh.T)} triangles, {nt} fused node pairs")
    t0 = time.time()
    span = np.ptp(m.X[:, 2])
    res = m.bend_test([a * span / L for a in ANGLES], clamp_h=CLAMP)   # same curvature at any length
    print(f"  {time.time() - t0:.0f} s")
    os.makedirs(os.path.join(os.path.dirname(__file__), 'results'), exist_ok=True)
    out = [{k: v for k, v in r.items() if k != 'x'} for r in res]
    with open(os.path.join(os.path.dirname(__file__), 'results', name + '.json'), 'w') as f:
        json.dump(out, f, indent=1)
    np.save(os.path.join(os.path.dirname(__file__), 'results', name + '_final.npy'), res[-1]['x'])
    return out


if __name__ == '__main__':
    for n in (sys.argv[1:] or list(DESIGNS)):
        run(n)
