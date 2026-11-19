#!/usr/bin/env python3
"""Find what makes the simulator match the first push tests.

Measured (John, Nov 18, sideways push at the top, base held by hand):
  lean 3-line double : 5 / 7 / 9 N at 10 / 20 / 30 mm
  lean 3-line braid  : about 15 N at 10 mm

Each case pushes both prints sideways at the top, exactly like the hand test, under one
assumption changed at a time:
  base    : TPU 9.5 MPa (Bambu 95A sheet), layers joined only where nodes lie within 0.9 mm
  stiffTPU: TPU 26 MPa (a typical 95A, e.g. Ultimaker's sheet)
  joints  : layers joined over a wider zone (nodes within 1.6 mm), closer to a solid fused crossing
  both    : the two together
Usage: python3 sim/calibrate.py   -> sim/results/calibrate.md
"""
import json, os, sys, time
from concurrent.futures import ProcessPoolExecutor, as_completed
import numpy as np
sys.path.insert(0, os.path.dirname(__file__))
import sweep
from model import Model
from shell import Material

HERE = os.path.dirname(os.path.abspath(__file__))
RES = os.path.join(HERE, 'results', 'calibrate')
MEASURED = {'double': {10: 5.0, 20: 7.0, 30: 9.0}, 'braid': {10: 15.0}}
CASES = {'base': (9.5, 0.9), 'stiffTPU': (26.0, 0.9), 'joints': (9.5, 1.6), 'both': (26.0, 1.6)}
PUSH = [10.0, 20.0, 30.0]


def run(design, case):
    E, tol = CASES[case]
    p = dict(sweep.BRAID if design == 'braid' else sweep.DOUBLE, t=1.26)
    m = Model(sweep.walls(p), Material(E=E, nu=0.45))
    nt = m.fuse(tol=tol)
    log = open(os.path.join(RES, f'{design}_{case}.log'), 'w')
    res = m.load_test('push', PUSH, clamp_h=2.1, free_twist=True,
                      log=lambda s: (log.write(s + '\n'), log.flush()))
    return dict(design=design, case=case, ties=nt, forces={r['value']: r['load'] for r in res},
                localisation=[r['localisation'] for r in res], converged=all(r['converged'] for r in res))


def main():
    os.makedirs(RES, exist_ok=True)
    out = []
    with ProcessPoolExecutor(max_workers=8) as ex:
        futs = {ex.submit(run, d, c): (d, c) for d in ('double', 'braid') for c in CASES}
        for f in as_completed(futs):
            try:
                r = f.result()
            except Exception as e:
                r = dict(design=futs[f][0], case=futs[f][1], error=str(e))
            out.append(r)
            print('done', r['design'], r['case'], r.get('forces', r.get('error')), flush=True)
            json.dump(out, open(os.path.join(RES, 'calibrate.json'), 'w'), indent=1)
    with open(os.path.join(RES, 'calibrate.md'), 'w') as f:
        f.write('| Design | Case | 10 mm (N) | 20 mm (N) | 30 mm (N) | Measured |\n|---|---|---|---|---|---|\n')
        for r in sorted(out, key=lambda r: (r['design'], list(CASES).index(r['case']))):
            if 'error' in r:
                f.write(f"| {r['design']} | {r['case']} | error | | | |\n"); continue
            fs = r['forces']
            meas = ' / '.join(f"{v:g}" for v in MEASURED[r['design']].values())
            f.write(f"| {r['design']} | {r['case']} | {fs[10.0]:.2f} | {fs[20.0]:.2f} | {fs[30.0]:.2f} | {meas} |\n")
    print('wrote', os.path.join(RES, 'calibrate.md'))


if __name__ == '__main__':
    main()
