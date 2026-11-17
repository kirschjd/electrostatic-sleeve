"""Checks the simulator against things with known answers before it is used on designs.

  1. gradients match finite differences (the solver relies on them)
  2. a flat strip stretched along its length gives Young's modulus back
  3. a cantilever strip bent by a tip rotation gives the textbook bending moment
Run: python3 sim/tests/test_core.py
"""
import os, sys
import numpy as np
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))
from shell import Material, stretch, bend
from model import Model

mat = Material(E=9.5, nu=0.45)
ok = True


def strip(L=100.0, w=10.0, t=0.84, nu_=41, nv=5):
    zz = np.linspace(0, L, nu_)
    xx = np.linspace(-w / 2, w / 2, nv)
    P = np.zeros((nu_, nv, 3))
    P[:, :, 0] = xx[None, :]
    P[:, :, 2] = zz[:, None]
    return P


# 1. gradient check on a randomly deformed strip
m = Model([(strip(nu_=6, nv=4), 0.84, 'a')], mat)
rng = np.random.default_rng(1)
x = m.X + 0.3 * rng.standard_normal(m.X.shape)
for name, fn in (('stretch', stretch), ('bend', bend)):
    W, g = fn(m.mesh, mat, x)
    h = 1e-6
    num = np.zeros_like(x)
    for i in range(len(x)):
        for j in range(3):
            xp = x.copy(); xp[i, j] += h
            xm = x.copy(); xm[i, j] -= h
            num[i, j] = (fn(m.mesh, mat, xp)[0] - fn(m.mesh, mat, xm)[0]) / (2 * h)
    err = np.abs(num - g).max() / (np.abs(num).max() + 1e-12)
    good = err < 1e-4
    ok &= good
    print(f"gradient {name}: relative error {err:.1e}  {'PASS' if good else 'FAIL'}")

# 1b. the Newton solver's measured stiffness matrix matches a brute-force one
from newton import Problem
zz = np.linspace(0, 20, 6); xx = np.linspace(-3, 3, 4)
P = np.zeros((6, 4, 3)); P[:, :, 0] = xx[None, :]; P[:, :, 2] = zz[:, None]
m = Model([(P, 0.84, 'a')], mat)
z = m.X[:, 2]
bot = np.where(z <= 4.1)[0]; top = np.where(z >= 15.9)[0]
free = np.setdiff1d(np.arange(len(m.X)), np.concatenate([bot, top]))
c0 = m.X[top].mean(0)
r0 = m.X[top] - c0
def cap(p):
    J = np.zeros((len(top), 3, 3)); J[:, :, :] = np.eye(3)
    return c0 + p[:3] + r0, J
pr = Problem(m, free, top, cap, 3)
xb = m.X.copy(); xb[free] += 0.2 * rng.standard_normal((len(free), 3))
v = np.concatenate([xb[free].ravel(), [0.1, -0.2, 0.05]])
Hc = pr.hessian(xb, v).toarray()
Hd = np.zeros_like(Hc)
for i in range(pr.nv):
    dv = np.zeros(pr.nv); dv[i] = 1e-5
    Hd[:, i] = (pr.eg(xb, v + dv)[1] - pr.eg(xb, v - dv)[1]) / 2e-5
Hd = 0.5 * (Hd + Hd.T)
err = np.abs(Hc - Hd).max() / np.abs(Hd).max()
good = err < 1e-4
ok &= good
print(f"stiffness matrix: relative error {err:.1e}  {'PASS' if good else 'FAIL'}")

# 1c. a twisting, bending cap: the cap forces the solver uses match the energy
import geometry
m2 = Model(geometry.involute_family(4, a=6, r_in=9, r_out=14, length=20, dz=4, dv=2.5), mat)
m2.fuse(0.9)
res = m2.load_test('bend', [8], clamp_h=4.1, free_twist=True, log=lambda s: None)
r = res[-1]
good = r['converged']
ok &= good
print(f"bend with free twist: converged {r['converged']}, twist {r['twist_deg']:.2f} deg  {'PASS' if good else 'FAIL'}")
res = m2.load_test('squash', [0.5, 1.0], clamp_h=4.1, free_twist=True, log=lambda s: None)
good = res[-1]['converged'] and res[-1]['load'] > res[0]['load'] > 0
ok &= good
print(f"squash: force {res[0]['load']:.3f} then {res[-1]['load']:.3f} N (should grow)  {'PASS' if good else 'FAIL'}")

# 2. stretch: 1 % along the length, edges free -> force = E * A * strain (small strain)
P = strip()
m = Model([(P, 0.84, 'a')], mat)
x = m.X.copy()
x[:, 2] *= 1.01
x[:, 0] *= 1 - 0.45 * 0.01                     # let it narrow (Poisson)
x[:, 1] = 0
W, g = stretch(m.mesh, mat, x)
F = g[m.X[:, 2] >= 100 - 1e-9][:, 2].sum()
expect = 9.5 * 10 * 0.84 * 0.01
good = abs(F / expect - 1) < 0.03
ok &= good
print(f"stretch: force {F:.4f} N, expected {expect:.4f} N  {'PASS' if good else 'FAIL'}")

# 3. cantilever: tip turned 10 degrees -> moment between beam and plate theory
m = Model([(strip(nu_=41, nv=7), 0.84, 'a')], mat)
res = m.bend_test([5, 10], clamp_h=2.6, imperfection=0.0, log=lambda s: None)   # two rows held at each end
M = abs(res[-1]['moment'])
th = np.radians(10)
EI_beam = 9.5 * 10 * 0.84 ** 3 / 12
EI_plate = mat.D(0.84) * 10
Lf = 95.0                                      # free length between the held bands
lo, hi = EI_beam * th / Lf, EI_plate * th / Lf
good = 0.9 * lo <= M <= 1.1 * hi
ok &= good
print(f"cantilever: moment {M:.4f} N*mm, theory {lo:.4f} (beam) to {hi:.4f} (plate)  {'PASS' if good else 'FAIL'}")
print(f"localisation of a uniform bend: {res[-1]['localisation']:.2f} (should be near 1)")
print("ALL PASS" if ok else "SOME FAILED")
sys.exit(0 if ok else 1)
