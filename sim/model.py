"""Assembles walls into one model and runs a pure-bending test.

Boundary conditions for the bending test:
  base : nodes at the bottom are fixed (the printed base or bottom wheel)
  top  : nodes at the top move as one rigid cap. The cap is turned by a set angle about
         the x axis; its position is free, so the tube is loaded by a pure bending moment.
At each angle the total energy is minimised (L-BFGS). Output per step: angle, bending
moment, and how evenly the bend is spread along the length.
"""
import numpy as np
from scipy.optimize import minimize

from shell import Mesh, Material, stretch, bend, ties


def grid_mesh(P, t):
    """P: (nu, nv, 3) grid of points on a wall surface -> Mesh."""
    nu, nv, _ = P.shape
    idx = np.arange(nu * nv).reshape(nu, nv)
    T = []
    for i in range(nu - 1):
        for j in range(nv - 1):
            a, b, c, d = idx[i, j], idx[i + 1, j], idx[i + 1, j + 1], idx[i, j + 1]
            if (i + j) % 2:
                T += [(a, b, c), (a, c, d)]
            else:
                T += [(a, b, d), (b, c, d)]
    return P.reshape(-1, 3), np.array(T)


class Model:
    def __init__(self, walls, mat=None, tie_k=None):
        """walls: list of (P grid (nu,nv,3), thickness, family label)."""
        self.mat = mat or Material()
        Xs, Ts, ts, fam, off = [], [], [], [], 0
        for P, t, label in walls:
            X, T = grid_mesh(P, t)
            Xs.append(X); Ts.append(T + off); ts.append(np.full(len(T), t)); fam += [label] * len(X)
            off += len(X)
        X = np.vstack(Xs)
        self.mesh = Mesh(X, np.vstack(Ts), np.concatenate(ts))
        self.family = np.array(fam)
        self.X = X
        self.pairs = np.zeros((0, 2), int)
        self.rest = np.zeros(0)
        tmean = np.mean(np.concatenate(ts))
        self.tie_k = tie_k if tie_k is not None else 50 * self.mat.E * tmean   # stiff vs a wall

    def fuse(self, tol):
        """Tie nodes of different walls that lie within tol of each other (crossings, roots)."""
        from scipy.spatial import cKDTree
        tree = cKDTree(self.X)
        P = np.array(sorted(tree.query_pairs(tol)), int).reshape(-1, 2)
        wall = self._wall_of_node()
        dist = np.linalg.norm(self.X[P[:, 1]] - self.X[P[:, 0]], axis=1)
        P = P[(wall[P[:, 0]] != wall[P[:, 1]]) | (dist < 1e-6)]     # other walls, or a closing seam
        self.pairs = P
        self.rest = np.linalg.norm(self.X[P[:, 1]] - self.X[P[:, 0]], axis=1)
        return len(P)

    def _wall_of_node(self):
        T = self.mesh.T
        lab = np.zeros(len(self.X), int)
        # walls were stacked in order; recover by connected triangle blocks
        from scipy.sparse import coo_matrix
        from scipy.sparse.csgraph import connected_components
        r = np.concatenate([T[:, 0], T[:, 1], T[:, 2]])
        c = np.concatenate([T[:, 1], T[:, 2], T[:, 0]])
        G = coo_matrix((np.ones(len(r)), (r, c)), shape=(len(self.X),) * 2)
        _, lab = connected_components(G, directed=False)
        return lab

    def energy(self, x):
        W1, g1 = stretch(self.mesh, self.mat, x)
        W2, g2 = bend(self.mesh, self.mat, x)
        W3, g3 = ties(self.pairs, self.rest, self.tie_k, x)
        return W1 + W2 + W3, g1 + g2 + g3

    def bend_test(self, angles_deg, clamp_h=1e-6, imperfection=0.02, seed=0, log=print, solver='newton', tol=1e-6):
        """clamp_h: height of the band at each end that is held (base fixed, top rigid cap)."""
        X = self.X
        z = X[:, 2]
        zb, zt = z.min(), z.max()
        bot = np.where(z <= zb + clamp_h)[0]
        top = np.where(z >= zt - clamp_h)[0]
        free = np.setdiff1d(np.arange(len(X)), np.concatenate([bot, top]))
        c0 = X[top].mean(axis=0)
        r_top = X[top] - c0
        rng = np.random.default_rng(seed)
        x = X.copy()
        x[free] += imperfection * rng.standard_normal((len(free), 3))   # breaks symmetry so buckling can start
        d = np.zeros(3)
        out = []
        prob = None
        for ang in angles_deg:
            th = np.radians(ang)
            R = np.array([[1, 0, 0], [0, np.cos(th), -np.sin(th)], [0, np.sin(th), np.cos(th)]])
            rt = r_top @ R.T

            v0 = np.concatenate([x[free].ravel(), d])
            if solver == 'newton':
                from newton import Problem, solve
                if prob is None:
                    prob = Problem(self, free, top, c0, rt)
                prob.rt = rt
                vx, nit, gres = solve(prob, x, v0, tol=tol)
            else:
                def f(v):
                    xx = x.copy()
                    xx[free] = v[:-3].reshape(-1, 3)
                    xx[top] = c0 + v[-3:] + rt
                    W, g = self.energy(xx)
                    return W, np.concatenate([g[free].ravel(), g[top].sum(axis=0)])
                res = minimize(f, v0, jac=True, method='L-BFGS-B',
                               options={'maxiter': 20000, 'maxcor': 30, 'gtol': tol, 'ftol': 1e-14})
                vx, nit, gres = res.x, res.nit, np.abs(res.jac).max()
            x[free] = vx[:-3].reshape(-1, 3)
            d = vx[-3:]
            x[top] = c0 + d + rt
            W, g = self.energy(x)
            M = float(np.sum(np.cross(rt, g[top])[:, 0]))      # moment about x needed to hold the cap
            loc = self.localisation(x, zb + clamp_h, zt - clamp_h)
            out.append(dict(angle=ang, moment=M, energy=W, localisation=loc, iters=int(nit), residual=float(gres), x=x.copy()))
            log(f"  {ang:5.1f} deg  moment {M:8.3f} N*mm  localisation {loc:5.2f}  ({nit} iterations, residual {gres:.1e})")
        return out

    def localisation(self, x, zb, zt, nbins=10):
        """Peak-to-mean ratio of bending along the length: 1 = even curve, large = a hinge."""
        z0 = self.X[:, 2]
        edges = np.linspace(zb, zt, nbins + 1)
        cents = []
        for i in range(nbins):
            m = (z0 >= edges[i]) & (z0 < edges[i + 1] + (1e-9 if i == nbins - 1 else 0))
            cents.append(x[m].mean(axis=0))
        cents = np.array(cents)
        tang = np.diff(cents, axis=0)
        tang /= np.linalg.norm(tang, axis=1)[:, None]
        turn = np.arccos(np.clip(np.einsum('ij,ij->i', tang[:-1], tang[1:]), -1, 1))
        if turn.mean() < 1e-9:
            return 1.0
        return float(turn.max() / turn.mean())
