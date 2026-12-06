# Box evaluators (rigorous upper bounds of |f| on a batch of boxes) and domain filters.
import numpy as np, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from arith import RI, PI
from closed import IKit, G_pair
from eps import EKit, Dual
ik = IKit(); ek = EKit()
PIHI = float(PI.hi)          # > pi


def _ub(f):
    u = np.maximum(np.abs(f.lo), np.abs(f.hi))
    return np.where(np.isfinite(u), u, np.inf)


def r2F_real(K):
    """|k|^2 and |k|^2 F(k) = 8 k1^2 (3k0^2 - k1^2 + k2^2 + k3^2)/|k|^6."""
    s = [K[v].sqr() for v in range(4)]
    r2 = s[0] + s[1] + s[2] + s[3]
    num = s[1] * (s[0] * 3 - s[1] + s[2] + s[3]) * 8
    return r2, num * (r2.sqr() * r2).recip()


def eval_E1out(lo, hi):
    """columns k0..k3 ; ub of |k|^2 |Phi(k) - F(k)|, Phi = 2 c_2 of [beta_0 - beta_1](k, h)."""
    K = [RI(lo[:, v].copy(), hi[:, v].copy()) for v in range(4)]
    G = G_pair(ik, None, K, 0, 2)
    Phi = (G[0].c[2] - G[1].c[2]) * 2
    r2, rF = r2F_real(K)
    return _ub(r2 * Phi - rF)


def dom_E1out(lo, hi):
    """keep boxes meeting {k2 >= k3, |k| >= 1}."""
    K = [RI(lo[:, v], hi[:, v]) for v in range(4)]
    r2 = K[0].sqr() + K[1].sqr() + K[2].sqr() + K[3].sqr()
    return (hi[:, 2] >= lo[:, 3]) & (r2.hi >= 1.0)


def eval_E2p(lo, hi):
    """columns k0..k3, q ; ub of |d_q^4 phi(k, q)| = 24 |c_4|."""
    K = [RI(lo[:, v].copy(), hi[:, v].copy()) for v in range(4)]
    Q = RI(lo[:, 4].copy(), hi[:, 4].copy())
    G = G_pair(ik, None, K, Q, 4)
    return _ub((G[0].c[4] - G[1].c[4]) * 24)


def dom_E2p(lo, hi):
    """keep boxes meeting {k2 >= k3, |k| >= 1}."""
    return dom_E1out(lo, hi)


def face_x(lo, hi, face):
    """face = (j, sgn): y_j = sgn, columns 0..2 = the other three y's (increasing index); x = y/|y|."""
    j, sg = face
    others = [v for v in range(4) if v != j]
    Y = [None] * 4
    Y[j] = RI(np.full(lo.shape[0], float(sg)))
    for c, v in enumerate(others):
        Y[v] = RI(lo[:, c].copy(), hi[:, c].copy())
    n = (Y[0].sqr() + Y[1].sqr() + Y[2].sqr() + Y[3].sqr()).sqrt().recip()
    X = [Y[v] * n for v in range(4)]
    for v in range(4):            # |x_v| <= 1 on S^3
        X[v] = RI(np.maximum(X[v].lo, -1.0), np.minimum(X[v].hi, 1.0))
    return X, Y


def dom_face(face):
    """keep boxes meeting {y2 >= y3}."""
    j, sg = face
    others = [v for v in range(4) if v != j]
    c2 = others.index(2) if 2 in others else None
    c3 = others.index(3)
    def f(lo, hi):
        hi2 = np.full(lo.shape[0], 1.0) if c2 is None else hi[:, c2]
        return hi2 >= lo[:, c3]
    return f


def eval_E1eps_face(face):
    """columns: 3 face coords, eps ; ub of |d/deps Psi~(eps, x)|, Psi~ = d_t^2[G_0 - G_1](sqrt eps; x, 0)."""
    def ev(lo, hi):
        X, _ = face_x(lo, hi, face)
        n = lo.shape[0]
        E = Dual(RI(lo[:, 3].copy(), hi[:, 3].copy()), RI(np.ones(n)))
        G = G_pair(ek, E, X, 0, 2)
        P = (G[0].c[2] - G[1].c[2]) * 2
        return _ub(P.d)
    return ev


def eval_E2_face(face):
    """columns: 3 face coords, lam, t ; ub of |d_t^4 [G_0 - G_1](lam; x, t)|."""
    def ev(lo, hi):
        X, _ = face_x(lo, hi, face)
        lam = RI(lo[:, 3].copy(), hi[:, 3].copy())
        T = RI(lo[:, 4].copy(), hi[:, 4].copy())
        G = G_pair(ik, lam, X, T, 4)
        return _ub((G[0].c[4] - G[1].c[4]) * 24)
    return ev
