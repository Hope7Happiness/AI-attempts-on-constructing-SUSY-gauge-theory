#!/usr/bin/env python3
"""W33 (Issue #305, route adjoint_overlap, C15 rows 'Grassmann/Fock', 'blocked-level projector').
Float64 sanity check of majorana_all_levels.md (not part of the proof).

  tau(X) = spinJ X^T spinJ^{-1}                                   [maj 11]
  art_L(V) = sum_z E_L(z) (x) Theta_z(V)                          [BAS Def. 2.3], [aal 13]
  c_L = chir (1 + i v_L.g)^2/(1 + v_L^2),  E_L(z) = int c_L(p) e^{-ipz} d^4p/(2pi)^4   [aal (2.1)]
  Q = Q''(V) [ca D2], V' = Phi'_3(V) [ca D1], eps_W = Q^+ eps_c Q + chi (1 - Q^+ Q)    [aal 16]

usage: python3 -B w33_check.py ROUTE_DIR [out.json]
  ROUTE_DIR = claude_donor_transfer/ (read only; imports along_all_levels/w30_sym.py and
  blocked_involution_vs_art/w24_common.py for cross-checks; no bytecode written).
"""
import os
import sys
for _v in ("OPENBLAS_NUM_THREADS", "OMP_NUM_THREADS", "VECLIB_MAXIMUM_THREADS", "MKL_NUM_THREADS"):
    os.environ[_v] = "1"
sys.dont_write_bytecode = True
import itertools
import json
import time
import numpy as np

ROUTE = os.path.abspath(sys.argv[1])
OUT = sys.argv[2] if len(sys.argv) > 2 else "check_out.json"
T0 = time.time()
TWO_PI = 2 * np.pi
i_ = 1j

# ---------------- donor spin matrices, YM/CF/Lattice/Cliff.lean lines 14-34 ----------------
GAMMA = np.array([
    [[0, 0, 0, -i_], [0, 0, -i_, 0], [0, i_, 0, 0], [i_, 0, 0, 0]],
    [[0, 0, 0, -1], [0, 0, 1, 0], [0, 1, 0, 0], [-1, 0, 0, 0]],
    [[0, 0, -i_, 0], [0, 0, 0, i_], [i_, 0, 0, 0], [0, -i_, 0, 0]],
    [[0, 0, 1, 0], [0, 0, 0, 1], [1, 0, 0, 0], [0, 1, 0, 0]]], dtype=complex)
CHIR = np.diag([1, 1, -1, -1]).astype(complex)
SJ = np.array([[0, 1, 0, 0], [-1, 0, 0, 0], [0, 0, 0, 1], [0, 0, -1, 0]], dtype=complex)
SJI = np.linalg.inv(SJ)
I4 = np.eye(4, dtype=complex)
PAULI = np.array([[[0, 1], [1, 0]], [[0, -i_], [i_, 0]], [[1, 0], [0, -1]]], dtype=complex)

R = {}


def nrm(X):
    """operator norm for dim <= 64, Frobenius norm (>= operator norm) above."""
    if X.ndim != 2 or min(X.shape) == 0:
        return 0.0
    return float(np.linalg.norm(X, 2)) if max(X.shape) <= 64 else float(np.linalg.norm(X))


def mx(vals):
    return float(max(vals)) if len(vals) else 0.0


def tau_s(A):
    """spin part of tau on (...,4,4)."""
    return SJ @ np.swapaxes(A, -1, -2) @ SJI


# ---------------- Part A: spin identities, symbols ----------------
sys.path.insert(0, os.path.join(ROUTE, "blocked_involution_vs_art"))
sys.path.insert(0, os.path.join(ROUTE, "along_all_levels"))
import w24_common as W24  # noqa: E402
import w30_sym as W30     # noqa: E402

A = {}
A["route_gamma_eq_donor"] = float(max(np.abs(np.array(W24.GAMMA) - GAMMA).max(), np.abs(W24.CHIR - CHIR).max()))
A["tau_s_gamma_minus_gamma"] = mx([np.abs(tau_s(G) - G).max() for G in GAMMA])          # Cf:64, gamma Hermitian
A["tau_s_chir_minus_chir"] = float(np.abs(tau_s(CHIR) - CHIR).max())                      # Cf:66
A["spinJ_sq_plus_1"] = float(np.abs(SJ @ SJ + I4).max())                                 # Cf:60
A["grading_rule"] = float(np.abs(GAMMA[0] @ GAMMA[1] @ GAMMA[2] @ GAMMA[3] - CHIR).max())  # Cf:47
C4 = SJI @ CHIR
A["C_eq_minus_spinJ_chir"] = float(np.abs(C4 + SJ @ CHIR).max())                          # mc 49
A["N_eq_spinJinv"] = float(np.abs(C4 @ CHIR - SJI).max())                                # maj T2.4(c)


def beta_b(t, b):
    """beta_b(t) = b^{-1} sum_{|m|<=h} e^{imt} (real, entire) [bus 56]."""
    h = (b - 1) // 2
    out = np.full_like(t, 1.0 / b)
    for m in range(1, h + 1):
        out = out + (2.0 / b) * np.cos(m * t)
    return out


def g_of(t):
    """g(t) = sin t/(omega + k), stable for k < 0 [bus 58]."""
    s = np.sin(t)
    k = np.sum(1 - np.cos(t), -1) - 1
    ss = np.sum(s * s, -1)
    om = np.sqrt(k * k + ss)
    pos = k >= 0
    inv = np.where(pos, 1.0 / np.where(pos, om + k, 1.0), (om - k) / np.where(ss > 0, ss, 1.0))
    return s * inv[..., None]


def v_mine(P, b, K=None, budget=300_000):
    """v_L at real points P (n,4); b finite odd: [aal (2.1)]; b = 0 (L = infinity): [bus 226], |n|_inf <= K."""
    P = np.atleast_2d(np.asarray(P, float))
    h = K if b == 0 else (b - 1) // 2
    w = 2 * h + 1
    tot = w ** 4
    out = np.zeros_like(P)
    m = max(1, budget // len(P))
    for s0 in range(0, tot, m):
        idx = np.arange(s0, min(tot, s0 + m), dtype=np.int64)
        n = np.empty((len(idx), 4))
        for mu in (3, 2, 1, 0):
            idx, r = np.divmod(idx, w)
            n[:, mu] = r - h
        q = P[None, :, :] + TWO_PI * n[:, None, :]          # (m, n_p, 4)
        if b == 0:
            sincs = np.prod(np.sinc(q / (2 * np.pi)) ** 2, -1)   # np.sinc(x) = sin(pi x)/(pi x)
            qq = np.sum(q * q, -1)
            out += 4 * np.sum((sincs / np.where(qq > 0, qq, 1.0))[..., None] * q, 0)
        else:
            t = q / b
            wt = np.prod(beta_b(t, b) ** 2, -1)
            out += (2.0 / (b + 1)) * np.sum(wt[..., None] * g_of(t), 0)
    return out


def c_of_v(v):
    """c = chir (1 + i v.g)^2/(1 + v.v), (...,4,4)."""
    vs = np.einsum('...m,mab->...ab', v.astype(complex), GAMMA)
    M = I4 + i_ * vs
    vv = np.sum(v * v, -1)
    return CHIR @ (M @ M) / (1.0 + vv)[..., None, None]


rng = np.random.default_rng(20261205)
pts = rng.uniform(-np.pi, np.pi, size=(12, 4))
symb = {}
for b, K in ((3, None), (9, None), (27, None), (0, 13)):
    vp = v_mine(pts, b, K)
    vm = v_mine(-pts, b, K)
    vr = W30.v_direct(pts, b, KT=K if b == 0 else None)
    cp = c_of_v(vp)
    cm = c_of_v(vm)
    symb["inf" if b == 0 else str(b)] = {
        "v_mine_vs_w30_v_direct": float(np.abs(vp - vr).max()),
        "max|v(p)+v(-p)|": float(np.abs(vp + vm).max()),
        "max|v|": float(np.abs(vp).max()),
        "max||tau_s c(p) - c(-p)||": mx([nrm(tau_s(cp[j]) - cm[j]) for j in range(len(pts))]),
        "max||tau_s c(p) - c(p)||": mx([nrm(tau_s(cp[j]) - cp[j]) for j in range(len(pts))]),
        "max||c^2-1||": mx([nrm(cp[j] @ cp[j] - I4) for j in range(len(pts))]),
        "max||c-c^*||": mx([nrm(cp[j] - cp[j].conj().T) for j in range(len(pts))]),
    }
A["symbols"] = symb
# negative control N3: Clifford-equivalent gammas U g U^+ (not spinJ-compatible)
Ur, _ = np.linalg.qr(rng.normal(size=(4, 4)) + 1j * rng.normal(size=(4, 4)))
G2 = np.einsum('ab,mbc,cd->mad', Ur, GAMMA, Ur.conj().T)
CH2 = Ur @ CHIR @ Ur.conj().T
v3 = v_mine(pts, 3)
v3m = v_mine(-pts, 3)


def c_alt(v):
    vs = np.einsum('...m,mab->...ab', v.astype(complex), G2)
    M = I4 + i_ * vs
    return CH2 @ (M @ M) / (1.0 + np.sum(v * v, -1))[..., None, None]


A["N3_rotated_gamma_max||tau_s c'(p)-c'(-p)||"] = mx([nrm(tau_s(c_alt(v3[j])) - c_alt(v3m[j])) for j in range(len(pts))])
R["A"] = A
print("A done", round(time.time() - T0, 1), flush=True)


# ---------------- kernels E_L(z) by DFT on a symmetric odd grid ----------------
def kernel(b, N, Rz, K=None):
    """E(z) = N^{-4} sum_j c(p_j) e^{-i p_j.z}, p_j = 2 pi j/N, j in {-(N-1)/2..(N-1)/2}^4 (symmetric, odd N),
    returned for |z|_1 <= Rz; c(0) = -chir [aal (2.6)]."""
    assert N % 2 == 1 and Rz <= (N - 1) // 2
    js = np.arange(-(N - 1) // 2, (N - 1) // 2 + 1)
    pg = np.stack(np.meshgrid(js, js, js, js, indexing="ij"), -1).reshape(-1, 4) * (TWO_PI / N)
    zero = np.all(pg == 0, -1)
    v = np.zeros_like(pg)
    v[~zero] = v_mine(pg[~zero], b, K)
    c = c_of_v(v)
    c[zero] = -CHIR
    zs = [z for z in itertools.product(range(-Rz, Rz + 1), repeat=4) if sum(map(abs, z)) <= Rz]
    cg = np.zeros((N, N, N, N, 4, 4), complex)          # sample j stored at j mod N (bijection, phases N-periodic)
    jm = np.mod(np.rint(pg * N / TWO_PI).astype(int), N)
    cg[jm[:, 0], jm[:, 1], jm[:, 2], jm[:, 3]] = c
    del c
    F = np.fft.fftn(cg, axes=(0, 1, 2, 3)) / N ** 4     # sum_j c(p_j) e^{-2 pi i j.z/N}/N^4
    del cg
    E = {z: F[z[0] % N, z[1] % N, z[2] % N, z[3] % N].copy() for z in zs}
    del F
    dsym = mx([nrm(tau_s(E[z]) - E[tuple(-x for x in z)]) for z in zs])
    dher = mx([nrm(E[z].conj().T - E[tuple(-x for x in z)]) for z in zs])
    m0 = float(sum(nrm(E[z]) for z in zs))
    return E, {"N": N, "Rz": Rz, "K": K, "n_z": len(zs), "max||tau_s E(z) - E(-z)||": dsym,
               "max||E(z)^* - E(-z)||": dher, "sum||E(z)|| (kept)": m0}


# ---------------- lattice ----------------
class Lat:
    def __init__(self, L, signs=None):
        self.L = tuple(L)
        self.n = int(np.prod(L))
        self.x = np.array(list(itertools.product(*[range(l) for l in L])))
        if signs is None:                          # antiperiodic time [mc 25-26]
            signs = np.ones((self.n, 4))
            signs[self.x[:, 3] == L[3] - 1, 3] = -1.0
        self.s = signs

    def idx(self, x):
        x = np.mod(x, self.L)
        return ((x[..., 0] * self.L[1] + x[..., 1]) * self.L[2] + x[..., 2]) * self.L[3] + x[..., 3]

    def sh(self, mu, d):
        e = np.zeros(4, int)
        e[mu] = d
        return self.idx(self.x + e)


def su2_near1(n, eps, rng):
    a = rng.normal(size=(n, 4, 3)) * eps
    th = np.linalg.norm(a, axis=-1)
    u = a / np.where(th > 0, th, 1)[..., None]
    return np.cos(th)[..., None, None] * np.eye(2) + 1j * np.sin(th)[..., None, None] * np.einsum('xma,aij->xmij', u, PAULI)


def su2_haar(n, rng):
    q = rng.normal(size=(n, 4, 4))
    q /= np.linalg.norm(q, axis=-1, keepdims=True)
    return q[..., 0, None, None] * np.eye(2) + 1j * np.einsum('xma,aij->xmij', q[..., 1:], PAULI)


def Ad(U):
    """Ad(U)_{ab} = (1/2) tr(sigma_a U sigma_b U^+), real orthogonal [mc 152]."""
    M = 0.5 * np.einsum('aij,...jk,bkl,...li->...ab', PAULI, U, PAULI, np.conj(np.swapaxes(U, -1, -2)))
    return M.real, float(np.abs(M.imag).max())


def eta_of(lat, U):
    e = 0.0
    for mu in range(4):
        for nu in range(mu + 1, 4):
            P = U[:, mu] @ U[lat.sh(mu, 1), nu] @ np.conj(np.swapaxes(U[lat.sh(nu, 1), mu], -1, -2)) \
                @ np.conj(np.swapaxes(U[:, nu], -1, -2))
            e = max(e, float(np.max(np.linalg.norm(np.eye(2) - P, ord=2, axis=(-2, -1)))))
    return e


def step(lat, Rm, mu, d):
    """(T_mu psi)(x) = s_mu(x) R_mu(x) psi(x+mu); T_mu^{-1} = T_mu^* (W, sigma) representation."""
    if d > 0:
        return lat.s[:, mu, None, None] * Rm[:, mu], lat.sh(mu, 1)
    xm = lat.sh(mu, -1)
    return lat.s[xm, mu, None, None] * np.conj(np.swapaxes(Rm[xm, mu], -1, -2)), xm


def compose(O1, O2):
    W1, s1 = O1
    W2, s2 = O2
    return np.einsum('xab,xbc->xac', W1, W2[s1]), s2[s1]


def theta_all(lat, Rm, zs, orders):
    d = Rm.shape[-1]
    steps = {(mu, sg): step(lat, Rm, mu, sg) for mu in range(4) for sg in (1, -1)}
    out = {}
    for z in zs:
        acc = None
        for o in orders:
            O = (np.broadcast_to(np.eye(d, dtype=Rm.dtype), (lat.n, d, d)).copy(), np.arange(lat.n))
            for mu in o:
                for _ in range(abs(z[mu])):
                    O = compose(O, steps[(mu, 1 if z[mu] > 0 else -1)])
            if acc is None:
                acc, sig = O[0].copy(), O[1]
            else:
                assert np.array_equal(sig, O[1])
                acc += O[0]
        out[z] = (acc / len(orders), sig)
    return out


def assemble(lat, E, TH, d):
    A_ = np.zeros((lat.n, 4, d, lat.n, 4, d), complex)
    xs = np.arange(lat.n)
    for z, Ez in E.items():
        W, sig = TH[z]
        A_[xs, :, :, sig, :, :] += np.einsum('st,xab->xsatb', Ez, W)
    D = lat.n * 4 * d
    return A_.reshape(D, D)


def SJbig(n, d):
    return np.kron(np.eye(n), np.kron(SJ, np.eye(d)))


def spin_conj(X, nl, nr, d, Al, Ar):
    """(1 (x) Al (x) 1) X (1 (x) Ar (x) 1) for X : H_r -> H_l, order site -> spin -> colour."""
    X6 = X.reshape(nl, 4, d, nr, 4, d)
    return np.einsum('sp,xpayqb,qt->xsaytb', Al, X6, Ar).reshape(X.shape)


def tau_mat(X, n, d):
    """tau(X) = spinJ X^T spinJ^{-1} [maj 11] on H = l^2(n sites) (x) C^4 (x) C^d."""
    return spin_conj(X.T, n, n, d, SJ, SJI)


def sgn_herm(X):
    lam, U = np.linalg.eigh(0.5 * (X + X.conj().T))
    return (U * np.sign(lam)) @ U.conj().T, float(np.abs(lam).min()), float(np.abs(lam).max())


def maj_checks(P, n, d):
    """[maj T2.4(b),(c)]: (1-P) + N^+ conj(P) N = 1, N = C chir = spinJ^{-1}; [maj T2.1]: C P^T C^{-1} = chir P chir."""
    one = np.eye(P.shape[0])
    NdagPbarN = spin_conj(P.conj(), n, n, d, SJI.conj().T, SJI)
    CPTC = spin_conj(P.T, n, n, d, C4, np.linalg.inv(C4))
    chPch = spin_conj(P, n, n, d, CHIR, CHIR)
    return {"||tau P - P||": nrm(tau_mat(P, n, d) - P),
            "||(1-P)+N^+ conj(P) N - 1||": nrm((one - P) + NdagPbarN - one),
            "||C P^T C^-1 - chir P chir||": nrm(CPTC - chPch),
            "||P^2-P||,||P-P^*||": [nrm(P @ P - P), nrm(P - P.conj().T)]}


def block_Q(lat, latc, U):
    """Q''(U) [ca D2]: rows (1/9) A_X^{-1/2} Tbar_x, Tbar_x = mean over shortest paths x -> c_X [ca 13-15, 27-32]."""
    AdU, _ = Ad(U)
    Tbar = np.zeros((lat.n, 3, 3))
    for xi in range(lat.n):
        x = lat.x[xi]
        o = (x % 3) - 1
        J = [mu for mu in range(4) if o[mu] != 0]
        acc = np.zeros((3, 3))
        perms = list(itertools.permutations(J))
        for pi in perms:
            y = x.copy()
            Tp = np.eye(3)
            for mu in pi:
                st = -o[mu]
                ynew = y.copy()
                ynew[mu] += st
                if st < 0:      # y_k = y_{k-1} - mu: A_k = Ad U(y_k, mu)
                    Ak = AdU[lat.idx(ynew), mu]
                else:           # y_k = y_{k-1} + mu: A_k = Ad U(y_{k-1}, mu)^T
                    Ak = AdU[lat.idx(y), mu].T
                Tp = Ak @ Tp
                y = ynew
            assert np.array_equal(y, 3 * (x // 3) + 1)
            acc += Tp
        Tbar[xi] = acc / len(perms)
    Xc = latc.idx(lat.x // 3)
    Q = np.zeros((latc.n, 4, 3, lat.n, 4, 3))
    for X in range(latc.n):
        mem = np.where(Xc == X)[0]
        assert len(mem) == 81
        AX = sum(Tbar[x] @ Tbar[x].T for x in mem) / 81.0
        lam, Vv = np.linalg.eigh(AX)
        AXm = (Vv / np.sqrt(lam)) @ Vv.T
        for x in mem:
            for s in range(4):
                Q[X, s, :, x, s, :] = AXm @ Tbar[x] / 9.0
    D, Dc = lat.n * 12, latc.n * 12
    return Q.reshape(Dc, D)


def coarse_field(lat, latc, U):
    """V'(X,mu) = U(c_X,mu) U(c_X+mu,mu) U(c_X+2mu,mu) [ca D1]; coarse signs = product of the three fine signs."""
    cX = 3 * latc.x + 1
    Vc = np.zeros((latc.n, 4, 2, 2), complex)
    sc = np.ones((latc.n, 4))
    for mu in range(4):
        e = np.zeros(4, int)
        e[mu] = 1
        i0, i1, i2 = lat.idx(cX), lat.idx(cX + e), lat.idx(cX + 2 * e)
        Vc[:, mu] = U[i0, mu] @ U[i1, mu] @ U[i2, mu]
        sc[:, mu] = lat.s[i0, mu] * lat.s[i1, mu] * lat.s[i2, mu]
    return Vc, sc


# ---------------- Part B: lattice (3,3,3,6) -> (1,1,1,2) ----------------
KER = {}
kinfo = {}
for key, (b, N, Rz, K) in {"3": (3, 19, 6, None), "9": (9, 13, 6, None), "27": (27, 5, 2, None),
                            "inf": (0, 11, 5, 6)}.items():
    KER[key], kinfo[key] = kernel(b, N, Rz, K)
    print("kernel", key, round(time.time() - T0, 1), flush=True)
R["kernels"] = kinfo

lat = Lat((3, 3, 3, 6))
latc0 = Lat((1, 1, 1, 2))
nf, nc = lat.n, latc0.n
orders = list(itertools.permutations(range(4)))
Zfine = sorted(set().union(*[set(KER[k].keys()) for k in ("3", "9", "inf")]))
Zc = sorted(set().union(*[set(KER[k].keys()) for k in ("9", "27", "inf", "3")]))
chi_f = np.kron(np.eye(nf), np.kron(CHIR, np.eye(3)))
chi_c = np.kron(np.eye(nc), np.kron(CHIR, np.eye(3)))
Sc = SJbig(nc, 3)


def sgn_eigs(X):
    lam, U = np.linalg.eigh(0.5 * (X + X.conj().T))
    return (U * np.sign(lam)) @ U.conj().T, lam


fields = {"near1": su2_near1(nf, 2e-3, np.random.default_rng(11)), "haar": su2_haar(nf, np.random.default_rng(12))}
B = {}
for fname, U in fields.items():
    rec = {"eta": eta_of(lat, U)}
    AdU, imAd = Ad(U)
    rec["max|Im Ad U|"] = imAd
    TH = theta_all(lat, AdU, Zfine, orders)
    dth = []
    for z in Zfine:
        W, sg = TH[z]
        Wm, sgm = TH[tuple(-a for a in z)]
        inv = np.argsort(sg)
        assert np.array_equal(inv, sgm)
        dth.append(np.abs(np.swapaxes(W, -1, -2)[inv] - Wm).max())
    rec["max||Theta_z^T - Theta_-z|| (blocks)"] = mx(dth)
    Vc, sc = coarse_field(lat, latc0, U)
    rec["coarse_signs_eq_rule"] = bool(np.array_equal(sc, latc0.s))
    latc = Lat((1, 1, 1, 2), signs=sc)
    rec["eta_coarse"] = eta_of(latc, Vc)
    AdV, _ = Ad(Vc)
    THc = theta_all(latc, AdV, Zc, orders)
    Q = block_Q(lat, latc, U)
    Yr = rng.normal(size=(nc * 12,) * 2) + 1j * rng.normal(size=(nc * 12,) * 2)
    P = Q.conj().T @ Q
    one = np.eye(nf * 12)
    rec["Q"] = {"||QQ^*-1||": nrm(Q @ Q.conj().T - np.eye(nc * 12)), "max|Im Q|": float(np.abs(Q.imag).max()),
                "||Q spinJ - spinJ' Q||_F": float(np.linalg.norm(spin_conj(Q, nc, nf, 3, I4, SJ) - spin_conj(Q, nc, nf, 3, SJ, I4))),
                "||Q chi - chi' Q||_F": float(np.linalg.norm(Q @ chi_f - chi_c @ Q)),
                "||tau(Q^*YQ) - Q^* tau'(Y) Q||_F": nrm(tau_mat(Q.conj().T @ Yr @ Q, nf, 3) - Q.conj().T @ tau_mat(Yr, nc, 3) @ Q),
                "||tau(P)-P||_F": nrm(tau_mat(P, nf, 3) - P), "||[chi,P]||_F": nrm(chi_f @ P - P @ chi_f)}
    for b in ("1", "3", "9", "inf"):
        r = {}
        if b == "1":   # H = chir(3 - sum(P^-_mu T_mu + P^+_mu T_mu^*)) [biva 11]
            n3 = nf * 3
            Af = 3 * np.eye(nf * 12, dtype=complex)
            for mu in range(4):
                W, sig = step(lat, AdU.astype(complex), mu, 1)
                T = np.zeros((nf, 3, nf, 3), complex)
                T[np.arange(nf), :, sig, :] = W
                T = T.reshape(n3, n3)
                Pm, Pp = (I4 - GAMMA[mu]) / 2, (I4 + GAMMA[mu]) / 2
                for S_, T_ in ((Pm, T), (Pp, T.conj().T)):
                    Af -= np.einsum('st,xayb->xsaytb', S_, T_.reshape(nf, 3, nf, 3)).reshape(nf * 12, -1)
            Af = chi_f @ Af
            cb = "3"
        else:
            Af = assemble(lat, KER[b], TH, 3)
            cb = {"3": "9", "9": "27", "inf": "inf"}[b]
        r["||tau(A_f)-A_f||_F/||A_f||_F"] = nrm(tau_mat(Af, nf, 3) - Af) / nrm(Af)
        r["||A_f-A_f^*||_F"] = nrm(Af - Af.conj().T)
        eps_b, lam = sgn_eigs(Af)
        r["min|eig A_f|"], r["max|eig A_f|"] = float(np.abs(lam).min()), float(np.abs(lam).max())
        r["max|eig^2-1| (=||A_f^2-1||)"] = float(np.abs(lam ** 2 - 1).max())
        del Af
        if r["min|eig A_f|"] > 1e-8:
            Pf = 0.5 * (one + eps_b)
            r["||tau(eps_b)-eps_b||_F"] = nrm(tau_mat(eps_b, nf, 3) - eps_b)
            r["P_f"] = maj_checks(Pf, nf, 3)
            r["1-P_f"] = maj_checks(one - Pf, nf, 3)
            del Pf
        del eps_b
        Ac = assemble(latc, KER[cb], THc, 3)
        r["coarse_L"] = cb
        r["||tau'(A_c)-A_c||/||A_c||"] = nrm(tau_mat(Ac, nc, 3) - Ac) / nrm(Ac)
        eps_c, lamc = sgn_eigs(Ac)
        r["min|eig A_c|"], r["max|eig A_c|"] = float(np.abs(lamc).min()), float(np.abs(lamc).max())
        r["||A_c^2-1||"] = float(np.abs(lamc ** 2 - 1).max())
        if r["min|eig A_c|"] > 1e-8:
            r["||tau'(eps_c)-eps_c||"] = nrm(tau_mat(eps_c, nc, 3) - eps_c)
            for u, sg in (("+", 1), ("-", -1)):
                r["Pi_c" + u] = maj_checks(0.5 * (np.eye(nc * 12) + sg * eps_c), nc, 3)
            epsW = Q.conj().T @ eps_c @ Q + chi_f @ (one - P)
            r["||eps_W^2-1||_F"] = nrm(epsW @ epsW - one)
            r["||tau(eps_W)-eps_W||_F"] = nrm(tau_mat(epsW, nf, 3) - epsW)
            r["W"] = maj_checks(0.5 * (one + epsW), nf, 3)
            del epsW
            for u, sg in (("+", 1), ("-", -1)):
                Wu = Q.conj().T @ (0.5 * (np.eye(nc * 12) + sg * eps_c)) @ Q + 0.5 * (one + sg * chi_f) @ (one - P)
                r["W_" + u] = maj_checks(Wu, nf, 3)
                del Wu
        rec["b=" + b] = r
        print(fname, "b", b, round(time.time() - T0, 1), flush=True)
    # negative controls N1 (single ordering), N2 (fundamental colour), kernel E_3
    TH1 = theta_all(lat, AdU, list(KER["3"].keys()), [(0, 1, 2, 3)])
    A1 = assemble(lat, KER["3"], TH1, 3)
    rec["N1_single_order_||tau(art)-art||_F/||art||_F"] = nrm(tau_mat(A1, nf, 3) - A1) / nrm(A1)
    del A1, TH1
    THf = theta_all(lat, U, list(KER["3"].keys()), orders)
    A2 = assemble(lat, KER["3"], THf, 2)
    rec["N2_fundamental_||tau(art)-art||_F/||art||_F"] = nrm(tau_mat(A2, nf, 2) - A2) / nrm(A2)
    del A2, THf, TH
    B[fname] = rec
R["B"] = B
R["time_s"] = round(time.time() - T0, 1)
with open(OUT, "w") as f:
    json.dump(R, f, indent=1)
print(json.dumps(R, indent=1))
