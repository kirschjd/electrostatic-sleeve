"""Newton solver for the shell model, with the stiffness matrix found by finite differences.

The model is stiff in stretching and soft in bending, which makes plain gradient methods
crawl. Newton's method handles that, but needs the second derivatives. Instead of deriving
them, they are measured: nudge a set of nodes that share no neighbours, see how the forces
change, and read off one column of the matrix per nudge (graph colouring).
Buckling makes the matrix indefinite; a diagonal shift keeps every step downhill.
"""
import numpy as np
import scipy.sparse as sp
from scipy.sparse.linalg import spsolve


def node_graph(n, mesh, pairs):
    """Nodes that appear together in any energy term."""
    rows, cols = [], []
    for el in (mesh.T, mesh.H, pairs):
        el = np.asarray(el)
        if len(el) == 0:
            continue
        k = el.shape[1]
        for i in range(k):
            for j in range(k):
                rows.append(el[:, i]); cols.append(el[:, j])
    r, c = np.concatenate(rows), np.concatenate(cols)
    A = sp.coo_matrix((np.ones(len(r), bool), (r, c)), shape=(n, n)).tocsr()
    A.data[:] = True
    return A


def colour(A, nodes):
    """Greedy distance-2 colouring of the given nodes in graph A."""
    sub = A[nodes][:, nodes].astype(np.int32)        # int8 can wrap to zero and hide a neighbour
    A2 = (sub @ sub).tocsr()
    col = -np.ones(len(nodes), int)
    for i in np.argsort(-np.diff(A2.indptr)):
        nb = A2.indices[A2.indptr[i]:A2.indptr[i + 1]]
        used = set(col[nb][col[nb] >= 0])
        c = 0
        while c in used:
            c += 1
        col[i] = c
    return col


class Problem:
    """Free node coordinates plus the free parameters of the rigid top cap.

    cap(p) -> (positions of the top nodes (ntop,3), Jacobian d positions / d p (ntop,3,ncap)).
    """

    def __init__(self, model, free, top, cap, ncap):
        self.m, self.free, self.top, self.cap, self.ncap = model, free, top, cap, ncap
        n = len(model.X)
        self.A = node_graph(n, model.mesh, model.pairs)
        self.col = colour(self.A, free)
        self.ncol = self.col.max() + 1
        self.pos = -np.ones(n, int)
        self.pos[free] = np.arange(len(free))
        self.nf = 3 * len(free)
        self.nv = self.nf + ncap

    def full(self, x_base, v):
        x = x_base.copy()
        x[self.free] = v[:self.nf].reshape(-1, 3)
        x[self.top] = self.cap(v[self.nf:])[0]
        return x

    def eg(self, x_base, v):
        x = self.full(x_base, v)
        W, g = self.m.energy(x)
        J = self.cap(v[self.nf:])[1]
        return W, np.concatenate([g[self.free].ravel(), np.einsum('ij,ijk->k', g[self.top], J)]), g

    def hessian(self, x_base, v, h=1e-5):
        free, A, nf = self.free, self.A, self.nf
        I, J, V = [], [], []
        for c in range(self.ncol):
            nodes = free[self.col == c]
            for k in range(3):
                dv = np.zeros(self.nv)
                dv[3 * self.pos[nodes] + k] = h
                gp = self.eg(x_base, v + dv)[2]
                gm = self.eg(x_base, v - dv)[2]
                dg = (gp - gm) / (2 * h)
                for j in nodes:
                    nb = A.indices[A.indptr[j]:A.indptr[j + 1]]
                    nb = nb[self.pos[nb] >= 0]
                    rows = (3 * self.pos[nb][:, None] + np.arange(3)).ravel()
                    I.append(rows); J.append(np.full(len(rows), 3 * self.pos[j] + k)); V.append(dg[nb].ravel())
        # cap columns (dense, so done one at a time)
        for k in range(self.ncap):
            dv = np.zeros(self.nv); dv[nf + k] = h
            _, gp, _ = self.eg(x_base, v + dv)
            _, gm, _ = self.eg(x_base, v - dv)
            colk = (gp - gm) / (2 * h)
            nz = np.nonzero(colk)[0]
            I.append(nz); J.append(np.full(len(nz), nf + k)); V.append(colk[nz])
            nn = nz[nz < nf]                            # mirror into the cap rows (cap block only once)
            I.append(np.full(len(nn), nf + k)); J.append(nn); V.append(colk[nn])
        H = sp.coo_matrix((np.concatenate(V), (np.concatenate(I), np.concatenate(J))),
                          shape=(self.nv, self.nv)).tocsr()
        Hn = H[:nf, :nf]
        Hn = 0.5 * (Hn + Hn.T)
        Hc = H[:, nf:].tocsc() * 0.5 + H[nf:, :].T.tocsc() * 0.5
        return sp.bmat([[Hn, Hc[:nf]], [Hc[:nf].T, Hc[nf:]]]).tocsr()


try:
    from sksparse.cholmod import analyze, CholmodNotPositiveDefiniteError
    HAVE_CHOLMOD = True
except Exception:                                   # fall back to SuperLU (slow on fused models)
    HAVE_CHOLMOD = False


def _step(prob, H, g, shift0):
    """Solve (H + shift I) dv = -g with the smallest shift that makes it positive definite."""
    scale = np.abs(H.diagonal()).mean()
    shift = shift0
    while True:
        K = (H + (shift * scale) * sp.identity(prob.nv, format='csr')).tocsc()
        if HAVE_CHOLMOD:
            try:
                if getattr(prob, '_sym', None) is None:
                    prob._sym = analyze(K)
                F = prob._sym.cholesky(K)
                return F(-g), shift
            except CholmodNotPositiveDefiniteError:
                pass
            except Exception:
                prob._sym = None
        else:
            try:
                dv = spsolve(K, -g)
                if np.all(np.isfinite(dv)) and dv @ g < 0:
                    return dv, shift
            except Exception:
                pass
        shift = 1e-8 if shift == 0 else shift * 10
        if shift > 1e3:
            return -g / scale, shift


def solve(prob, x_base, v, tol=1e-6, maxit=150, log=None):
    """Returns (v, iterations, residual, converged)."""
    W, g, _ = prob.eg(x_base, v)
    shift = 0.0
    for it in range(maxit):
        gn = np.abs(g).max()
        if gn < tol:
            return v, it, gn, True
        H = prob.hessian(x_base, v)
        dv, shift = _step(prob, H, g, shift * 0.1 if shift > 1e-8 else 0.0)
        a = 1.0
        while a > 1e-8:
            Wn, gn_vec, _ = prob.eg(x_base, v + a * dv)
            if Wn <= W + 1e-4 * a * (dv @ g):
                break
            a *= 0.5
        v = v + a * dv
        W, g = Wn, gn_vec
        if log:
            log(f"    newton {it}: |g| {np.abs(g).max():.2e} step {a:.2g} shift {shift:.1e}")
    gn = np.abs(g).max()
    return v, maxit, gn, gn < tol
