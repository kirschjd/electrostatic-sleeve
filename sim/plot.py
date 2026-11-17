#!/usr/bin/env python3
"""Draw each simulated design at its final bend, seen from the side, next to its curves.

Usage: python3 sim/plot.py name [name ...]   -> sim/results/compare.png
"""
import json, os, sys
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

here = os.path.dirname(os.path.abspath(__file__))
names = sys.argv[1:]
fig, axes = plt.subplots(1, len(names) + 1, figsize=(4 * (len(names) + 1), 4.6))
for ax, n in zip(axes, names):
    x = np.load(os.path.join(here, 'results', n + '_final.npy'))
    ax.scatter(x[:, 1], x[:, 2], s=0.2, c=x[:, 0], cmap='viridis', alpha=0.5, linewidths=0)
    ax.set_aspect('equal'); ax.set_title(n.replace('_', ' ')); ax.set_xlabel('mm'); ax.grid(alpha=0.3)
ax = axes[-1]
for n in names:
    r = json.load(open(os.path.join(here, 'results', n + '.json')))
    ax.plot([s['angle'] for s in r], [abs(s['moment']) / 1000 for s in r], 'o-', label=n.replace('_', ' '))
ax.set_xlabel('bend angle over 100 mm (deg)'); ax.set_ylabel('moment to hold it (N*m)')
ax.set_yscale('log'); ax.grid(alpha=0.3, which='both'); ax.legend(fontsize=8)
fig.tight_layout()
out = os.path.join(here, 'results', 'compare.png')
fig.savefig(out, dpi=110)
print(out)
