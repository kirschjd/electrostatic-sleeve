#!/usr/bin/env python3
"""One-variable-at-a-time sweep around the two lean test designs.

Each variant changes one setting from its baseline (lean braid or lean double). It is bent to the
goal curvature with its top free to twist, then squashed 10 % along its length. Summarised in
sim/results/sweep/sweep.md and sweep.csv: stiffness, evenness, softening, twist, the film-surface
checks (tip gaps, tip-line stretch, out-of-round, tip dip), peak TPU strain, squash force and width
change, overhang, and a rough print-time estimate (scaled from the sliced lean braid by wall volume).

Usage: python3 sim/sweep.py [--jobs 4]
"""
import csv, json, math, os, sys, time
from concurrent.futures import ProcessPoolExecutor, as_completed
import numpy as np
sys.path.insert(0, os.path.dirname(__file__))
from geometry import involute_family
from model import Model
from shell import Material

HERE = os.path.dirname(os.path.abspath(__file__))
RES = os.path.join(HERE, 'results', 'sweep')
MAT = Material(E=9.5, nu=0.45)
GOAL_DEG_PER_100 = 30.0
LEAN_BRAID_HOURS, LEAN_BRAID_KEY = 5.7, 'braid base'

BRAID = dict(style='braid', n=12, aA=12, rA=(32, 40), aB=12, rB=(28, 35), turnsB=-1, t=0.84, L=100, scale=1.0)
DOUBLE = dict(BRAID, style='double', aB=8, turnsB=2)


def variants():
    v = [('braid base', {}, BRAID), ('double base', {}, DOUBLE)]
    for base_name, base in (('braid', BRAID), ('double', DOUBLE)):
        v += [(f'{base_name}: 8 arcs per layer', dict(n=8), base),
              (f'{base_name}: 16 arcs per layer', dict(n=16), base),
              (f'{base_name}: 3-line walls', dict(t=1.26), base),
              (f'{base_name}: less overlap (B to r33)', dict(rB=(28, 33)), base),
              (f'{base_name}: more overlap (B to r37)', dict(rB=(28, 37)), base),
              (f'{base_name}: 60 mm across', dict(scale=0.75), base),
              (f'{base_name}: 100 mm across', dict(scale=1.25), base),
              (f'{base_name}: 150 mm long', dict(L=150), base)]
    v += [('braid: outer base circle 9', dict(aA=9), BRAID),
          ('braid: outer base circle 15', dict(aA=15), BRAID),
          ('double: inner layer 1.5 turns', dict(turnsB=1.5), DOUBLE),
          ('double: inner layer 3 turns (base circle 5.3)', dict(turnsB=3, aB=5.3), DOUBLE)]
    return [(name, {**base, **chg}) for name, chg, base in v]


def walls(p):
    s = p['scale']
    rA, rB = (p['rA'][0] * s, p['rA'][1] * s), (p['rB'][0] * s, p['rB'][1] * s)
    aA, aB = p['aA'] * s, p['aB'] * s
    A = involute_family(p['n'], a=aA, r_in=rA[0], r_out=rA[1], length=p['L'], turns=1, thickness=p['t'], label='A')
    if p['style'] == 'braid':
        B = involute_family(p['n'], a=aB, r_in=rB[0], r_out=rB[1], length=p['L'], turns=1, hand=-1, mirror=True,
                            thickness=p['t'], label='B', phase=np.pi / p['n'])
    else:
        B = involute_family(p['n'], a=aB, r_in=rB[0], r_out=rB[1], length=p['L'], turns=p['turnsB'],
                            thickness=p['t'], label='B', phase=np.pi / p['n'])
    return A + B


def overhang(p):
    return max(math.degrees(math.atan(2 * math.pi * p['aA'] * p['scale'] / p['L'])),
               math.degrees(math.atan(2 * math.pi * p['aB'] * p['scale'] * abs(p['turnsB']) / p['L'])))


def wall_volume(p):
    s = p['scale']
    arc = lambda a, r: (r[1] ** 2 - r[0] ** 2) / (2 * a)
    return p['n'] * (arc(p['aA'] * s, (p['rA'][0] * s, p['rA'][1] * s)) +
                     arc(p['aB'] * s, (p['rB'][0] * s, p['rB'][1] * s))) * p['t'] * p['L']


SQUASH_MM = [2.5, 5.0, 7.5, 10.0]           # shortening for the squash test (10 % of 100 mm)


def run_one(name, p):
    t0 = time.time()
    m = Model(walls(p), MAT)
    m.fuse(tol=0.9)
    goal = GOAL_DEG_PER_100 * p['L'] / 100
    stem = name.replace(' ', '_').replace(':', '').replace('(', '').replace(')', '')
    log = open(os.path.join(RES, stem + '.log'), 'w')
    say = lambda s: (log.write(s + '\n'), log.flush())
    bend = m.load_test('bend', [goal * k / 6 for k in range(1, 7)], clamp_h=2.1, free_twist=True, log=say)
    sq = m.load_test('squash', [d * p['L'] / 100 for d in SQUASH_MM], clamp_h=2.1, free_twist=True, log=say)
    np.save(os.path.join(RES, stem + '_bent.npy'), bend[-1]['x'])
    g = bend[-1]
    mom = [abs(r['load']) for r in bend]
    sqf = [r['load'] for r in sq]
    return dict(name=name,
                moment_Nmm=mom[-1], tip_push_N=mom[-1] / p['L'],
                softens=any(b < a * 0.98 for a, b in zip(mom, mom[1:])),
                localisation=max(r['localisation'] for r in bend),
                twist_deg=g['twist_deg'],
                strain_max=max(r['strain_max'] for r in bend + sq), strain_min=min(r['strain_min'] for r in bend + sq),
                gap_max=g['gap_max'], gap_min=g['gap_min'], line_max=g['line_max'], line_min=g['line_min'],
                out_of_round=g['out_of_round'], tip_dip_mm=g['tip_dip_mm'],
                squash_N=sqf[-1], squash_buckles=any(b < a * 0.98 for a, b in zip(sqf, sqf[1:])),
                squash_radius_ratio=sq[-1]['radius_ratio'], squash_twist_deg=sq[-1]['twist_deg'],
                converged=all(r['converged'] for r in bend + sq),
                overhang_deg=overhang(p), volume=wall_volume(p), nodes=len(m.X), minutes=(time.time() - t0) / 60,
                bend_curve=[(r['value'], abs(r['load'])) for r in bend], squash_curve=[(r['value'], r['load']) for r in sq])


def main():
    jobs = int(sys.argv[sys.argv.index('--jobs') + 1]) if '--jobs' in sys.argv else 4
    os.makedirs(RES, exist_ok=True)
    todo = variants()
    out = []
    with ProcessPoolExecutor(max_workers=jobs) as ex:
        futs = {ex.submit(run_one, n, p): n for n, p in todo}
        for f in as_completed(futs):
            try:
                r = f.result()
            except Exception as e:
                r = dict(name=futs[f], error=str(e))
            out.append(r)
            print(f"done: {r['name']}" + (f"  {r.get('moment_Nmm', 0):.0f} N*mm" if 'error' not in r else f"  ERROR {r['error']}"), flush=True)
            json.dump(out, open(os.path.join(RES, 'sweep.json'), 'w'), indent=1)
    base_vol = next(r['volume'] for r in out if r['name'] == LEAN_BRAID_KEY)
    order = {n: i for i, (n, _) in enumerate(todo)}
    out.sort(key=lambda r: order[r['name']])
    cols = [('Variant', lambda r: r['name'] + ('' if r['converged'] else ' (not fully converged)')),
            ('Push at tip, goal bend (N)', lambda r: f"{r['tip_push_N']:.2f}"),
            ('Evenness (1 = even)', lambda r: f"{r['localisation']:.2f}"),
            ('Softens?', lambda r: 'YES' if r['softens'] else 'no'),
            ('Twist when bent', lambda r: f"{r['twist_deg']:.1f}°"),
            ('Tip gap, outside of bend', lambda r: f"x{r['gap_max']:.2f}"),
            ('Tip gap, inside of bend', lambda r: f"x{r['gap_min']:.2f}"),
            ('Tip line stretch', lambda r: f"{(r['line_min']-1)*100:+.0f} to {(r['line_max']-1)*100:+.0f} %"),
            ('Out of round', lambda r: f"{r['out_of_round']*100:.1f} %"),
            ('Tip dip', lambda r: f"{r['tip_dip_mm']:.2f} mm"),
            ('Peak TPU strain', lambda r: f"{r['strain_max']*100:.1f} %"),
            ('Squash 10 % (N)', lambda r: f"{r['squash_N']:.2f}" + (' buckles' if r['squash_buckles'] else '')),
            ('Width change when squashed', lambda r: f"{(r['squash_radius_ratio']-1)*100:+.1f} %"),
            ('Overhang', lambda r: f"{r['overhang_deg']:.0f}°"),
            ('Print hours (est.)', lambda r: f"{LEAN_BRAID_HOURS * r['volume'] / base_vol:.1f}")]
    with open(os.path.join(RES, 'sweep.csv'), 'w', newline='') as f:
        w = csv.writer(f)
        w.writerow([c for c, _ in cols])
        for r in out:
            w.writerow([r['name'], 'ERROR', r['error']] if 'error' in r else [fn(r) for _, fn in cols])
    with open(os.path.join(RES, 'sweep.md'), 'w') as f:
        f.write('| ' + ' | '.join(c for c, _ in cols) + ' |\n|' + '---|' * len(cols) + '\n')
        for r in out:
            f.write(f"| {r['name']} | error: {r['error']} |\n" if 'error' in r else '| ' + ' | '.join(fn(r) for _, fn in cols) + ' |\n')
    print('wrote', os.path.join(RES, 'sweep.md'))


if __name__ == '__main__':
    main()
