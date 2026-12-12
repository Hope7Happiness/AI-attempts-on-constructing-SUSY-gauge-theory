"""W28 (Issue #305, adjoint_overlap, C15 'coarse-level gaps', route Along uniformity).
Free b=3 symbols at coarse momentum k (81 aliases p_l=(k+2 pi l)/3, l in {0,1,2}^4), W27 conventions (w27_free.py):
  a=-1+sum(1-cos p), s=sin p, rho=sqrt(a^2+s.s), w=s/(rho+a)  [D(p)^{-1}=1-i w.gamma],
  q_l=e^{i p_l.1} prod (1+2cos p_l)/3,  v=(1/2) sum_l |q_l|^2 w_l  [eps_3=chir(1+i v.g)/(1-i v.g)],
  kappa=1/(1+2 v.v),  H_b = -(+)_l w_l.g + kappa Z (v.g) Z^dag,  Z=(+)_l conj(q_l) (1-i w_l.g) = D^{-1}Q^dag  (324x4),
  b = X_K^{-1} = 1 + i H_b  (note eq. (2.6) of along_uniform_inverse.md).
"""
import os
for _v in ("OPENBLAS_NUM_THREADS", "OMP_NUM_THREADS", "VECLIB_MAXIMUM_THREADS"):
    os.environ[_v] = "1"
import itertools
import numpy as np

i_ = 1j
GAMMA = np.array([np.array(g, complex) for g in (
    [[0, 0, 0, -i_], [0, 0, -i_, 0], [0, i_, 0, 0], [i_, 0, 0, 0]],
    [[0, 0, 0, -1], [0, 0, 1, 0], [0, 1, 0, 0], [-1, 0, 0, 0]],
    [[0, 0, -i_, 0], [0, 0, 0, i_], [i_, 0, 0, 0], [0, -i_, 0, 0]],
    [[0, 0, 1, 0], [0, 0, 0, 1], [1, 0, 0, 0], [0, 1, 0, 0]])])
CHIR = np.diag([1, 1, -1, -1]).astype(complex)
I4 = np.eye(4, dtype=complex)
LS = np.array(list(itertools.product(range(3), repeat=4)))      # 81 aliases, W27 order


def slash(x):
    """x[...,4] -> sum_mu x_mu gamma_mu, shape (...,4,4)."""
    return np.einsum('...m,mab->...ab', np.asarray(x, complex), GAMMA)


def alias_data(k):
    """k: (...,4) coarse momenta (real or complex). Returns dict of per-alias arrays with shape (...,81[,4])."""
    k = np.asarray(k)
    P = (k[..., None, :] + 2 * np.pi * LS) / 3.0                  # (...,81,4)
    a = -1 + np.sum(1 - np.cos(P), axis=-1)
    s = np.sin(P)
    rho2 = a * a + np.sum(s * s, axis=-1)
    rho = np.sqrt(rho2)
    w = s / (rho + a)[..., None]
    beta = (1 + 2 * np.cos(P)) / 3
    q = np.exp(1j * P.sum(-1)) * np.prod(beta, axis=-1)
    qs = np.exp(-1j * P.sum(-1)) * np.prod(beta, axis=-1)        # analytic continuation of conj(q)
    return dict(P=P, a=a, s=s, rho=rho, w=w, q=q, qs=qs)


def v_of(A):
    return 0.5 * np.sum((A['q'] * A['qs'])[..., None] * A['w'], axis=-2)


def Hb(k):
    """Hermitian H_b(k) (324x324) for one real k via the closed form."""
    A = alias_data(k)
    v = v_of(A)
    kap = 1.0 / (1 + 2 * np.dot(v, v))
    n = 324
    H = np.zeros((n, n), complex)
    Ws = slash(A['w'])                                             # (81,4,4)
    for l in range(81):
        H[4 * l:4 * l + 4, 4 * l:4 * l + 4] = -Ws[l]
    Z = np.zeros((n, 4), complex)
    for l in range(81):
        Z[4 * l:4 * l + 4] = A['qs'][l] * (I4 - 1j * Ws[l])
    H += kap * Z @ slash(v) @ Z.conj().T
    return H, dict(A=A, v=v, kap=kap, Z=Z)


def b_rows(k, x):
    """r_{l'}(k) = sum_l e^{i p_l.x} b_{l l'}(k), b = 1 + i H_b, for a batch of real k (K,4) and a fine site x (4,).
    Returns (K,81,4,4). Uses b_{ll'} = delta (1 - i w_l.g) + kappa qs_l q_{l'} (1 - i w_l.g) i v.g (1 + i w_{l'}.g)."""
    A = alias_data(k)
    v = v_of(A)                                                    # (K,4)
    kap = 1.0 / (1 + 2 * np.sum(v * v, -1))                        # (K,)
    Ws = slash(A['w'])                                             # (K,81,4,4)
    Dm = I4 - 1j * Ws                                              # D^{-1}
    Dp = I4 + 1j * Ws
    ph = np.exp(1j * A['P'] @ np.asarray(x, float))                # (K,81)
    diag = ph[..., None, None] * Dm
    L = np.einsum('kl,klab->kab', ph * A['qs'], Dm)                # sum_l e^{ip_l x} conj(q_l) D_l^{-1}
    M = np.einsum('kab,kbc->kac', L, 1j * slash(v)) * kap[:, None, None]
    off = np.einsum('kac,kl,klcd->klad', M, A['q'], Dp)
    return diag + off
