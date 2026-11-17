"""Thin-wall simulator core: discrete elastic shells.

Every printed wall is a triangle mesh with two energies:
  stretch : St. Venant-Kirchhoff membrane per triangle (plane stress)
  bend    : dihedral-angle hinge per interior edge (Grinspun et al., "Discrete Shells")
Walls that are fused (arc crossings, roots) are joined by stiff tie springs between nearby
nodes, so they need no shared mesh. No self-contact yet.

Units: mm, N, MPa (= N/mm^2). Energy in N*mm.
"""
import numpy as np


class Material:
    def __init__(self, E=9.5, nu=0.45):
        self.E, self.nu = E, nu
        self.mu = E / (2 * (1 + nu))
        self.lam = E * nu / (1 - nu ** 2)          # plane-stress Lame lambda

    def D(self, t):
        return self.E * t ** 3 / (12 * (1 - self.nu ** 2))


class Mesh:
    """Nodes X (n,3), triangles T (m,3), per-triangle thickness t (m,)."""

    def __init__(self, X, T, t):
        self.X = np.asarray(X, float)
        self.T = np.asarray(T, int)
        self.t = np.broadcast_to(np.asarray(t, float), (len(self.T),)).copy()
        self._rest()

    def _rest(self):
        X, T = self.X, self.T
        e1 = X[T[:, 1]] - X[T[:, 0]]
        e2 = X[T[:, 2]] - X[T[:, 0]]
        n = np.cross(e1, e2)
        A = 0.5 * np.linalg.norm(n, axis=1)
        u = e1 / np.linalg.norm(e1, axis=1)[:, None]
        w = np.cross(n, u)
        w /= np.linalg.norm(w, axis=1)[:, None]
        Dm = np.empty((len(T), 2, 2))
        Dm[:, 0, 0] = np.einsum('ij,ij->i', e1, u)
        Dm[:, 0, 1] = np.einsum('ij,ij->i', e2, u)
        Dm[:, 1, 0] = np.einsum('ij,ij->i', e1, w)
        Dm[:, 1, 1] = np.einsum('ij,ij->i', e2, w)
        self.Dm_inv = np.linalg.inv(Dm)
        self.A0 = A
        # hinges: interior edges shared by exactly two triangles
        edges = {}
        for k, (a, b, c) in enumerate(T):
            for (i, j, o) in ((a, b, c), (b, c, a), (c, a, b)):
                key = (min(i, j), max(i, j))
                edges.setdefault(key, []).append((k, i, j, o))
        H = []
        for (i, j), lst in edges.items():
            if len(lst) != 2:
                continue
            (k1, a1, b1, o1), (k2, a2, b2, o2) = lst
            # orient so triangle 1 is (x0, x1, x2) counter-clockwise
            x0, x1 = a1, b1
            H.append((x0, x1, o1, o2, k1, k2))
        H = np.array(H, int).reshape(-1, 6)
        self.H = H[:, :4]
        e = X[self.H[:, 1]] - X[self.H[:, 0]]
        # hinge stiffness per unit D, so that a uniform curvature k on a regular mesh stores
        # 1/2 D k^2 per unit area (checked in tests/test_core.py)
        self.H_k = np.linalg.norm(e, axis=1) ** 2 / (A[H[:, 4]] + A[H[:, 5]])
        self.H_t = 0.5 * (self.t[H[:, 4]] + self.t[H[:, 5]])
        self.theta0 = hinge_angles(X, self.H)


def hinge_angles(x, H):
    x0, x1, x2, x3 = (x[H[:, i]] for i in range(4))
    e = x1 - x0
    nA = np.cross(e, x2 - x0)
    nB = np.cross(x3 - x0, e)
    en = e / np.linalg.norm(e, axis=1)[:, None]
    return np.arctan2(np.einsum('ij,ij->i', np.cross(nA, nB), en), np.einsum('ij,ij->i', nA, nB))


def stretch(mesh, mat, x):
    T = mesh.T
    Ds = np.stack([x[T[:, 1]] - x[T[:, 0]], x[T[:, 2]] - x[T[:, 0]]], axis=2)   # (m,3,2)
    F = Ds @ mesh.Dm_inv
    C = np.transpose(F, (0, 2, 1)) @ F
    Eg = 0.5 * (C - np.eye(2))
    tr = Eg[:, 0, 0] + Eg[:, 1, 1]
    vol = mesh.t * mesh.A0
    W = vol * (mat.mu * np.einsum('ijk,ijk->i', Eg, Eg) + 0.5 * mat.lam * tr ** 2)
    S = 2 * mat.mu * Eg + mat.lam * tr[:, None, None] * np.eye(2)
    Hm = vol[:, None, None] * (F @ S @ np.transpose(mesh.Dm_inv, (0, 2, 1)))     # (m,3,2)
    g = np.zeros_like(x)
    np.add.at(g, T[:, 1], Hm[:, :, 0])
    np.add.at(g, T[:, 2], Hm[:, :, 1])
    np.add.at(g, T[:, 0], -Hm[:, :, 0] - Hm[:, :, 1])
    return W.sum(), g


def bend(mesh, mat, x):
    H = mesh.H
    x0, x1, x2, x3 = (x[H[:, i]] for i in range(4))
    e = x1 - x0
    le = np.linalg.norm(e, axis=1)
    nA = np.cross(e, x2 - x0)
    nB = np.cross(x3 - x0, e)
    nA2 = np.einsum('ij,ij->i', nA, nA)
    nB2 = np.einsum('ij,ij->i', nB, nB)
    en = e / le[:, None]
    th = np.arctan2(np.einsum('ij,ij->i', np.cross(nA, nB), en), np.einsum('ij,ij->i', nA, nB))
    d = th - mesh.theta0
    d = (d + np.pi) % (2 * np.pi) - np.pi
    k = mat.D(mesh.H_t) * mesh.H_k
    W = (0.5 * k * d ** 2).sum()
    g2 = -(le / nA2)[:, None] * nA
    g3 = -(le / nB2)[:, None] * nB
    s2 = np.einsum('ij,ij->i', x2 - x0, e) / le ** 2
    s3 = np.einsum('ij,ij->i', x3 - x0, e) / le ** 2
    g0 = -(1 - s2)[:, None] * g2 - (1 - s3)[:, None] * g3
    g1 = -s2[:, None] * g2 - s3[:, None] * g3
    c = (k * d)[:, None]
    g = np.zeros_like(x)
    for idx, gi in ((0, g0), (1, g1), (2, g2), (3, g3)):
        np.add.at(g, H[:, idx], c * gi)
    return W, g


def ties(pairs, rest, k, x):
    """Springs between node pairs (p,2) with rest lengths, stiffness k (N/mm)."""
    if len(pairs) == 0:
        return 0.0, np.zeros_like(x)
    d = x[pairs[:, 1]] - x[pairs[:, 0]]
    L = np.linalg.norm(d, axis=1)
    L = np.maximum(L, 1e-12)
    s = L - rest
    W = 0.5 * k * (s ** 2).sum()
    f = (k * s / L)[:, None] * d
    g = np.zeros_like(x)
    np.add.at(g, pairs[:, 1], f)
    np.add.at(g, pairs[:, 0], -f)
    return W, g


def peak_strain(mesh, x):
    """Largest principal Green strain over all triangles (stretch > 0, squash < 0)."""
    T = mesh.T
    Ds = np.stack([x[T[:, 1]] - x[T[:, 0]], x[T[:, 2]] - x[T[:, 0]]], axis=2)
    F = Ds @ mesh.Dm_inv
    Eg = 0.5 * (np.transpose(F, (0, 2, 1)) @ F - np.eye(2))
    ev = np.linalg.eigvalsh(Eg)
    return float(ev.max()), float(ev.min())

