"""Assembles walls into one model and runs load tests on it.

The base band is held fixed; the top band moves as one rigid cap.
  bend   : the cap is turned by set angles about the x axis; its position is free (pure bending).
  squash : the cap is pushed down by set distances; it may slide sideways.
With free_twist the cap may also turn about the tube axis, so handed designs can twist.
At each step the energy is minimised (Newton). Each step also reports what the outer arc
tips do, as stand-ins for what a film wrapped over them would suffer (see film_checks).
"""
import numpy as np
from scipy.optimize import minimize

from shell import Mesh, Material, stretch, bend, ties, peak_strain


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
        self.walls = []                                  # (first node, nu, nv, label) per wall
        for P, t, label in walls:
            self.walls.append((off, P.shape[0], P.shape[1], label))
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

    def bend_test(self, angles_deg, **kw):
        return self.load_test('bend', angles_deg, **kw)

    def load_test(self, kind, values, clamp_h=1e-6, imperfection=0.02, seed=0, log=print, tol=1e-6,
                  free_twist=False):
        """kind 'bend': angles in degrees. 'squash': shortenings in mm. 'push': sideways moves of the top in mm
        (the top may tilt and shift up or down, like a hand push at the top)."""
        from newton import Problem, solve
        X = self.X
        z = X[:, 2]
        zb, zt = z.min(), z.max()
        bot = np.where(z <= zb + clamp_h)[0]
        top = np.where(z >= zt - clamp_h)[0]
        free = np.setdiff1d(np.arange(len(X)), np.concatenate([bot, top]))
        c0 = X[top].mean(axis=0)
        r0 = X[top] - c0
        rng = np.random.default_rng(seed)
        x = X.copy()
        x[free] += imperfection * rng.standard_normal((len(free), 3))   # breaks symmetry so buckling can start
        ez = np.array([0.0, 0.0, 1.0])
        ntw = 1 if free_twist else 0
        nfix = {'bend': 3, 'squash': 2, 'push': 3}[kind]   # push: x, z shift and tilt about x are free

        def make_cap(val):
            def cap(p):
                psi = p[nfix] if free_twist else 0.0
                Rz = np.array([[np.cos(psi), -np.sin(psi), 0], [np.sin(psi), np.cos(psi), 0], [0, 0, 1]])
                rz = r0 @ Rz.T
                J = np.zeros((len(top), 3, nfix + ntw))
                if kind == 'bend':
                    th = np.radians(val)
                    Rx = np.array([[1, 0, 0], [0, np.cos(th), -np.sin(th)], [0, np.sin(th), np.cos(th)]])
                    pos = c0 + p[:3] + rz @ Rx.T
                    J[:, :, :3] = np.eye(3)
                    if free_twist:
                        J[:, :, 3] = np.cross(ez, rz) @ Rx.T
                elif kind == 'squash':
                    pos = c0 + np.array([p[0], p[1], -val]) + rz
                    J[:, 0, 0] = 1; J[:, 1, 1] = 1
                    if free_twist:
                        J[:, :, 2] = np.cross(ez, rz)
                else:                                   # push: top moved sideways by val in y, free to tilt
                    th = p[2]
                    Rx = np.array([[1, 0, 0], [0, np.cos(th), -np.sin(th)], [0, np.sin(th), np.cos(th)]])
                    dRx = np.array([[0, 0, 0], [0, -np.sin(th), -np.cos(th)], [0, np.cos(th), -np.sin(th)]])
                    pos = c0 + np.array([p[0], val, p[1]]) + rz @ Rx.T
                    J[:, 0, 0] = 1; J[:, 2, 1] = 1
                    J[:, :, 2] = rz @ dRx.T
                    if free_twist:
                        J[:, :, 3] = np.cross(ez, rz) @ Rx.T
                return pos, J
            return cap

        params = np.zeros(nfix + ntw)
        out = []
        prob = None
        prev = 0.0
        for val in values:
            todo = [val]                        # halve the increment if the solver struggles
            while todo:
                target = todo[0]
                cap = make_cap(target)
                if prob is None:
                    prob = Problem(self, free, top, cap, nfix + ntw)
                prob.cap = cap
                v0 = np.concatenate([x[free].ravel(), params])
                vx, nit, gres, conv = solve(prob, x, v0, tol=tol)
                if not conv and abs(target - prev) > (0.6 if kind == 'bend' else 0.2):
                    todo.insert(0, prev + (target - prev) / 2)
                    continue
                todo.pop(0)
                prev = target
                params = vx[prob.nf:]
                x = prob.full(x, vx)
            W, g = self.energy(x)
            pos = x[top]
            if kind == 'bend':
                c = c0 + params[:3]
                load = float(np.sum(np.cross(pos - c, g[top])[:, 0]))      # moment about x, N*mm
            elif kind == 'squash':
                load = float(-g[top][:, 2].sum())                            # push needed to hold it down, N
            else:
                load = float(g[top][:, 1].sum())                             # sideways push needed, N
            twist = float(np.degrees(params[nfix])) if free_twist else 0.0
            loc = self.localisation(x, zb + clamp_h, zt - clamp_h)
            emax, emin = peak_strain(self.mesh, x)
            film = self.film_checks(x, zb + clamp_h, zt - clamp_h)
            rec = dict(kind=kind, value=val, load=load, energy=W, localisation=loc, twist_deg=twist,
                       strain_max=emax, strain_min=emin, iters=int(nit), residual=float(gres),
                       converged=bool(conv), x=x.copy(), **film)
            if kind == 'bend':
                rec.update(angle=val, moment=load)
            out.append(rec)
            log(f"  {kind} {val:5.1f}  load {load:9.3f}  even {loc:4.2f}  twist {twist:5.1f} deg  "
                f"strain {emax*100:+.1f}/{emin*100:+.1f} %  gap x{film['gap_max']:.2f} squeeze x{film['gap_min']:.2f}  "
                f"round {film['out_of_round']*100:.1f} %  dip {film['tip_dip_mm']:.2f} mm  "
                f"({nit} it{'' if conv else ', NOT CONVERGED'})")
        return out

    def outer_family(self):
        """Label of the wall family that reaches furthest out: the arc tips the film rests on."""
        best, lab = -1, None
        for (o, nu, nv, label) in self.walls:
            r = np.hypot(*self.X[o:o + nu * nv, :2].T).max()
            if r > best + 1e-6:
                best, lab = r, label
        return lab

    def film_checks(self, x, zlo, zhi):
        """What the outer arc tips do, as stand-ins for a film wrapped over them.
          gap_max / gap_min : largest / smallest ratio of bent to straight distance between neighbouring tips
                              at the same height (spreading on the outside, bunching on the inside of the bend)
          line_max/line_min : same along each tip line (along the length)
          out_of_round      : (largest - smallest tip radius) / mean, worst cross-section
          tip_dip_mm        : how far a tip sits inside the average of its two neighbours, worst case
        """
        lab = self.outer_family()
        ws = [w for w in self.walls if w[3] == lab]
        if len(ws) < 2:
            return dict(radius_ratio=np.nan, gap_max=np.nan, gap_min=np.nan, line_max=np.nan, line_min=np.nan,
                        out_of_round=np.nan, tip_dip_mm=np.nan)
        nu = min(w[1] for w in ws)
        tips = np.array([[o + i * nv + (nv - 1) for i in range(nu)] for (o, _, nv, _) in ws])   # (arcs, rows)
        rows = [i for i in range(nu) if zlo < self.X[tips[0, i], 2] < zhi]
        T0, T1 = self.X[tips][:, rows], x[tips][:, rows]
        nb0 = np.linalg.norm(T0 - np.roll(T0, -1, axis=0), axis=2)
        nb1 = np.linalg.norm(T1 - np.roll(T1, -1, axis=0), axis=2)
        gap = nb1 / nb0
        ln0 = np.linalg.norm(np.diff(T0, axis=1), axis=2)
        ln1 = np.linalg.norm(np.diff(T1, axis=1), axis=2)
        line = ln1 / ln0
        c = T1.mean(axis=0)
        r = np.linalg.norm(T1 - c, axis=2)
        oor = ((r.max(axis=0) - r.min(axis=0)) / r.mean(axis=0)).max()
        dip = (0.5 * (np.roll(r, 1, axis=0) + np.roll(r, -1, axis=0)) - r).max()
        r_rest = np.linalg.norm(T0 - T0.mean(axis=0), axis=2).mean()
        return dict(radius_ratio=float(r.mean() / r_rest), gap_max=float(gap.max()), gap_min=float(gap.min()), line_max=float(line.max()),
                    line_min=float(line.min()), out_of_round=float(oor), tip_dip_mm=float(max(dip, 0.0)))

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
