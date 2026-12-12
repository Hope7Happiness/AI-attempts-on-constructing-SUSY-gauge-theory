"""float exploration only (not part of any bound): free symbols at complex coarse momentum."""
import os
for _v in ("OPENBLAS_NUM_THREADS", "OMP_NUM_THREADS", "VECLIB_MAXIMUM_THREADS", "MKL_NUM_THREADS"):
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
LS = np.array(list(itertools.product(range(3), repeat=4)))
TP = 2 * np.pi


def slash(x):
    return np.einsum('...m,mab->...ab', np.asarray(x, complex), GAMMA)


def g_of(t):
    s = np.sin(t)
    k = np.sum(1 - np.cos(t), -1) - 1
    ss = np.sum(s * s, -1)
    om = np.sqrt(k * k + ss)
    return s / (om + k)[..., None]


def v_b(p, b, K=6):
    p = np.asarray(p, complex)
    if b == 1:
        return g_of(p)
    if b == 0:
        out = np.zeros(p.shape, complex)
        rng = range(-K, K + 1)
        sp = np.sin(p / 2)
        for n in itertools.product(rng, repeat=4):
            q = p + TP * np.array(n)
            w = np.prod((2 * sp / q) ** 2, -1)
            out += w[..., None] * q / np.sum(q * q, -1)[..., None]
        return 4 * out
    h = (b - 1) // 2
    out = np.zeros(p.shape, complex)
    for n in itertools.product(range(-h, h + 1), repeat=4):
        t = (p + TP * np.array(n)) / b
        w = np.prod((np.sin(b * t / 2) / (b * np.sin(t / 2))) ** 2, -1)
        out += w[..., None] * g_of(t)
    return out * 2.0 / (b + 1)


def tstep(b):
    return 1 / 3 if b == 0 else (b + 1) / (3 * b + 1)


def XK_dense(k, b, K=6):
    k = np.asarray(k, complex)
    P = (k[None, :] + TP * LS) / 3
    v = v_b(P, b, K)
    amp = np.prod((1 + 2 * np.cos(P)) / 3, -1)
    ph = np.exp(1j * P.sum(-1))
    q = ph * amp; qs = amp / ph
    t = tstep(b)
    vc = t * np.sum((q * qs)[:, None] * v, 0)
    Dl = np.linalg.inv(I4[None] - 1j * slash(v))
    cl = np.einsum('ab,lbc->lac', CHIR, 2 * Dl - I4[None])
    Dc = np.linalg.inv(I4 - 1j * slash(vc))
    n = 324
    X = np.zeros((n, n), complex)
    for l in range(81):
        X[4 * l:4 * l + 4, 4 * l:4 * l + 4] = Dl[l]
    Qrow = np.zeros((4, n), complex); Qcol = np.zeros((n, 4), complex)
    for l in range(81):
        Qrow[:, 4 * l:4 * l + 4] = q[l] * I4
        Qcol[4 * l:4 * l + 4, :] = qs[l] * I4
    C = np.zeros((n, n), complex)
    for l in range(81):
        C[4 * l:4 * l + 4, 4 * l:4 * l + 4] = cl[l]
    X += Qcol @ CHIR @ (Dc - I4) @ Qrow @ C
    return X, dict(v=v, vc=vc, q=q, qs=qs, Dl=Dl, Dc=Dc, cl=cl)
