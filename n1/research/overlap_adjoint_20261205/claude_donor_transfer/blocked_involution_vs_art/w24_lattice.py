#!/usr/bin/env python3
"""W24 scratch (Issue #305, adjoint_overlap, C15 row painter). Not committed.
Dense float64 check on L=(3,3,3,6) (fine dim 1944, coarse (1,1,1,2), dim 24):
  Delta = eps''(U) - art_3(Phi'_3(U)),  eps'' = chir(4D''-1), D'' = 1 - Q''(D+P'')^{-1}Q''^dag,
  art_3(V) = sum_{|Z|_1<=24} E_3(Z) (x) Theta'_Z(V)   (E_3 from w24_ekernel.py N=48, truncation tail tau),
and the intermediate claims of the note (Y_A, ||Q''GQ''^dag||, ||GQ''^dag||, ||GQ'^dag||, ||Q''-Q'||, ||P''-Q'^dag Q'||).
Fine conventions copied from W22 w22_check.py (W16 / verify_overlap.py): order (site, spin, colour), donor gammas,
Ad(u)_ab = tr(s_a u s_b u^dag)/2, (T_mu psi)(x) = seam Ad U(x,mu) psi(x+mu), seam -1 on temporal link L4-1 -> 0.
Coarse: (T'_mu phi)(X) = s'_mu(X) Ad V(X,mu) phi(X+mu), V(X,mu) = U(c,mu)U(c+mu,mu)U(c+2mu,mu), c = 3X+1, s' = -1 at X4=1 -> 0.
"""
import os
os.environ["OPENBLAS_NUM_THREADS"] = "2"
os.environ["OMP_NUM_THREADS"] = "2"
os.environ["VECLIB_MAXIMUM_THREADS"] = "2"
import itertools, json, sys, time, math
import numpy as np
import os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import w24_assemble as AS

import os; W = os.path.dirname(os.path.abspath(__file__)) + '/'
OUT = {}
rng = np.random.default_rng(20261205 + 24)
PAULI = [np.array([[0, 1], [1, 0]], complex), np.array([[0, -1j], [1j, 0]], complex), np.diag([1, -1]).astype(complex)]
i_ = 1j
GAMMA = [np.array(g, complex) for g in (
    [[0, 0, 0, -i_], [0, 0, -i_, 0], [0, i_, 0, 0], [i_, 0, 0, 0]],
    [[0, 0, 0, -1], [0, 0, 1, 0], [0, 1, 0, 0], [-1, 0, 0, 0]],
    [[0, 0, -i_, 0], [0, 0, 0, i_], [i_, 0, 0, 0], [0, -i_, 0, 0]],
    [[0, 0, 1, 0], [0, 0, 0, 1], [1, 0, 0, 0], [0, 1, 0, 0]])]
CHIR = np.diag([1, 1, -1, -1]).astype(complex)


def su2_exp(v):
    th = np.linalg.norm(v)
    if th == 0:
        return np.eye(2, dtype=complex)
    n = v / th
    return np.cos(th) * np.eye(2) + 1j * np.sin(th) * sum(n[k] * PAULI[k] for k in range(3))


def haar_su2():
    q = rng.normal(size=4); q /= np.linalg.norm(q)
    return np.array([[q[0] + 1j * q[3], q[2] + 1j * q[1]], [-q[2] + 1j * q[1], q[0] - 1j * q[3]]])


def adj(u):
    return np.array([[np.trace(PAULI[a] @ u @ PAULI[b] @ u.conj().T).real / 2 for b in range(3)] for a in range(3)])


def chord(P):
    return np.linalg.norm(P - np.eye(2)) / np.sqrt(2)


class Lat:
    def __init__(self, L):
        self.L = tuple(L); self.V = int(np.prod(L))
        self.sites = list(itertools.product(*[range(l) for l in L]))
        self.idx = {x: k for k, x in enumerate(self.sites)}

    def sh(self, x, mu, s=1):
        y = list(x); y[mu] = (y[mu] + s) % self.L[mu]; return tuple(y)


def plaq_chords(lat, U):
    fu, ad = 0.0, 0.0
    for x in lat.sites:
        for mu in range(4):
            for nu in range(mu + 1, 4):
                p = U[x, mu] @ U[lat.sh(x, mu), nu] @ U[lat.sh(x, nu), mu].conj().T @ U[x, nu].conj().T
                fu = max(fu, chord(p))
                ad = max(ad, np.linalg.norm(adj(p) - np.eye(3), 2))
    return fu, ad


def field(lat, target, holonomy=True, gauge=True):
    """g B exp(t fl) g^-1-type field: B_mu constant commuting (flat, nontrivial Polyakov loops) if holonomy,
    t tuned so that max_p ||1-U_p|| = target (target 0: flat)."""
    g = {x: (haar_su2() if gauge else np.eye(2, dtype=complex)) for x in lat.sites}
    alpha = rng.uniform(0, 2 * np.pi, size=4) if holonomy else np.zeros(4)
    B = [su2_exp(np.array([0, 0, alpha[mu]])) for mu in range(4)]
    fl = {(x, mu): rng.normal(size=3) for x in lat.sites for mu in range(4)}

    def build(t):
        return {(x, mu): g[x] @ B[mu] @ su2_exp(t * fl[x, mu]) @ g[lat.sh(x, mu)].conj().T
                for x in lat.sites for mu in range(4)}
    if target == 0:
        return build(0.0)
    t = 1e-3
    for _ in range(60):
        U = build(t); fu, _a = plaq_chords(lat, U)
        t *= target / fu
        if abs(fu / target - 1) < 1e-6:
            break
    return build(t)


def transport(lat, M_fwd, x, steps):
    M = np.eye(3); y = x
    for mu, s in steps:
        if s == -1:
            yp = lat.sh(y, mu, -1); A = M_fwd[yp, mu][0]
        else:
            yp = lat.sh(y, mu, 1); A = M_fwd[y, mu][1]
        M = A @ M; y = yp
    return M, y


def inv_sqrt_sym(A):
    w, v = np.linalg.eigh((A + A.T) / 2)
    return (v * w ** -0.5) @ v.T


def centre_block(lat, U):
    """returns Q' (unpolarized, rows (1/9) Tbar_x), Q'' = A^{-1/2} Q', min eig A; colour-site parts (3Vc x 3V)."""
    Mf = {k: (adj(v), adj(v).T) for k, v in U.items()}
    Lc = tuple(l // 3 for l in lat.L); clat = Lat(Lc)
    Qp = np.zeros((3 * clat.V, 3 * lat.V))
    for X in clat.sites:
        c = tuple(3 * X[m] + 1 for m in range(4)); r = clat.idx[X]
        for o in itertools.product((-1, 0, 1), repeat=4):
            x = tuple((c[m] + o[m]) % lat.L[m] for m in range(4))
            Aax = [m for m in range(4) if o[m] != 0]
            Ts = []
            for perm in itertools.permutations(Aax):
                M, end = transport(lat, Mf, x, [(m, -o[m]) for m in perm])
                assert end == c
                Ts.append(M)
            Qp[3 * r:3 * r + 3, 3 * lat.idx[x]:3 * lat.idx[x] + 3] = np.mean(Ts, axis=0) / 9
    Qpp = Qp.copy(); Amin = np.inf
    for X in clat.sites:
        r = clat.idx[X]; blk = Qp[3 * r:3 * r + 3]
        A = blk @ blk.T
        Amin = min(Amin, np.linalg.eigvalsh(A)[0])
        Qpp[3 * r:3 * r + 3] = inv_sqrt_sym(A) @ blk
    return Qp, Qpp, clat, Amin


def overlap(lat, U):
    Vn = lat.V; N = 12 * Vn
    AdU = {k: adj(v) for k, v in U.items()}
    H0 = -np.eye(N, dtype=complex)
    for mu in range(4):
        T = np.zeros((N, N), complex)
        for x in lat.sites:
            y = lat.sh(x, mu); seam = -1 if (mu == 3 and x[3] == lat.L[3] - 1) else 1
            r, c = 12 * lat.idx[x], 12 * lat.idx[y]
            T[r:r + 12, c:c + 12] = seam * np.kron(np.eye(4), AdU[x, mu])
        G = np.kron(np.eye(Vn), np.kron(GAMMA[mu], np.eye(3)))
        H0 += np.eye(N) - (T + T.conj().T) / 2 + G @ (T - T.conj().T) / 2
        del T, G
    chir = np.kron(np.eye(Vn), np.kron(CHIR, np.eye(3)))
    H = chir @ H0; del H0
    w, v = np.linalg.eigh((H + H.conj().T) / 2)
    eps = (v * np.sign(w)) @ v.conj().T
    del v
    D = (np.eye(N) + chir @ eps) / 2
    return D, w


def spin_full(Qsc, Vc, V):
    return np.einsum('XaYb,st->XsaYtb', Qsc.reshape(Vc, 3, V, 3), np.eye(4)).reshape(12 * Vc, 12 * V)


def big(M, V):
    return np.kron(np.eye(V), np.kron(M, np.eye(3)))


# ---------------- coarse side: art_3 on (1,1,1,2)
EK = np.load(W + 'ekernel_N48_R24.npz')
EZ = EK['Z']                                                    # (nZ, 4) int
ECOEF = (EK['C0'], EK['CM'])
TAU = json.load(open(W + 'ekernel_N48_R24.json'))['tail_beyond']['24']


def E_matrices():
    C0, CM = ECOEF
    M = C0[:, None, None] * CHIR
    for mu in range(4):
        M = M + CM[:, mu][:, None, None] * (CHIR @ GAMMA[mu])
    return M                                                    # (nZ, 4, 4)


EMAT = E_matrices()


def coarse_links(lat, U):
    Lc = tuple(l // 3 for l in lat.L); clat = Lat(Lc)
    V = {}
    for X in clat.sites:
        c = tuple(3 * X[m] + 1 for m in range(4))
        for mu in range(4):
            y1 = lat.sh(c, mu); y2 = lat.sh(y1, mu)
            V[X, mu] = U[c, mu] @ U[y1, mu] @ U[y2, mu]
    return clat, V


def coarse_hops(clat, V):
    n = 3 * clat.V
    T = []
    for mu in range(4):
        M = np.zeros((n, n))
        for X in clat.sites:
            Y = clat.sh(X, mu); s = -1 if (mu == 3 and X[3] == clat.L[3] - 1) else 1
            M[3 * clat.idx[X]:3 * clat.idx[X] + 3, 3 * clat.idx[Y]:3 * clat.idx[Y] + 3] = s * adj(V[X, mu])
        T.append(M)
    return T


def art3(clat, V, chunk=60000):
    T = coarse_hops(clat, V)
    R = int(np.abs(EZ).max())
    n = T[0].shape[0]
    pw = []
    for mu in range(4):
        P = np.zeros((2 * R + 1, n, n))
        P[R] = np.eye(n)
        for k in range(1, R + 1):
            P[R + k] = P[R + k - 1] @ T[mu]
            P[R - k] = P[R - k + 1] @ T[mu].T
        pw.append(P)
    acc = np.zeros((16, n * n), complex)
    for i in range(0, EZ.shape[0], chunk):
        Z = EZ[i:i + chunk] + R
        Th = np.zeros((Z.shape[0], n, n))
        for o in itertools.permutations(range(4)):
            M = pw[o[0]][Z[:, o[0]]]
            for m in o[1:]:
                M = M @ pw[m][Z[:, m]]
            Th += M
        Th /= 24.0
        acc += EMAT[i:i + chunk].reshape(-1, 16).T @ Th.reshape(-1, n * n)
        del Th, M
    Vc = clat.V
    art = acc.reshape(4, 4, Vc, 3, Vc, 3)                        # (s, s', X, c, Y, d)
    return np.einsum('stXcYd->XscYtd', art).reshape(12 * Vc, 12 * Vc), T


def symbol_art1(clat):
    """exact eps_3 at the torus momenta P=(0,0,0,P4), P4 in {pi/2, 3pi/2}, via the BAS formula (scalar)."""
    def epsform(pp, b=3):
        v = np.zeros(4)
        for l in itertools.product(range(b), repeat=4):
            t = [(pp[m] + 2 * np.pi * l[m]) / b for m in range(4)]
            w_ = np.prod([((1 + 2 * np.cos(x)) / 3) ** 2 for x in t])
            bb = -1 + sum(1 - np.cos(x) for x in t); s = np.array([np.sin(x) for x in t]); om = np.sqrt(bb * bb + s @ s)
            den = om + bb if bb >= 0 else (s @ s) / (om - bb)
            v += w_ * s / den
        v *= 2 / (b + 1); v2 = v @ v
        return CHIR @ (((1 - v2) * np.eye(4) + 2j * sum(v[m] * GAMMA[m] for m in range(4))) / (1 + v2))
    Vc = clat.V
    out = np.zeros((12 * Vc, 12 * Vc), complex)
    for P4 in (np.pi / 2, 3 * np.pi / 2):
        ph = np.array([np.exp(1j * P4 * X[3]) for X in clat.sites]) / np.sqrt(Vc)
        e = epsform([0, 0, 0, P4])
        out += np.kron(np.outer(ph, ph.conj()), np.kron(e, np.eye(3)))
    return out


def run_case(lat, U, label):
    t0 = time.time()
    eta, e = plaq_chords(lat, U)
    D, hev = overlap(lat, U)
    Qp_c, Qpp_c, clat, Amin = centre_block(lat, U)
    V, Vc = lat.V, clat.V
    Qp = spin_full(Qp_c, Vc, V); Qpp = spin_full(Qpp_c, Vc, V)
    N, Nc = 12 * V, 12 * Vc
    Ppp = Qpp.T @ Qpp
    M = D + Ppp
    mu_min = np.linalg.eigvalsh(D.conj().T @ D + Ppp)[0]
    G = np.linalg.inv(M)
    K = Qpp @ G @ Qpp.T
    Kp = Qp @ G @ Qp.T
    chc = big(CHIR, Vc)
    epsp = chc @ (3 * np.eye(Nc) - 4 * K)
    _, Vlink = coarse_links(lat, U)
    art, Tc = art3(clat, Vlink)
    Delta = epsp - art
    YA = K - Kp
    YBC = Kp - (3 * np.eye(Nc) - chc @ art) / 4
    nrm = lambda A: float(np.linalg.norm(A, 2))
    gam = AS.gam(e)
    Fe, parts = AS.F(e)
    wA, vA = np.linalg.eigh((art + art.conj().T) / 2)
    sgn_art = (vA * np.sign(wA)) @ vA.conj().T
    comm_c = max(nrm(Tc[m] @ Tc[n] - Tc[n] @ Tc[m]) for m in range(4) for n in range(m + 1, 4))
    r = {"label": label, "eta_fund": float(eta), "e_adj": float(e), "g(eta)": float(eta * math.sqrt(4 - eta * eta)),
         "coarse_comm_max": comm_c, "min_H2": float(np.min(hev ** 2)), "1-30e": 1 - 30 * e,
         "lam_min_A": float(Amin), "gamma(e)": gam, "mu=lam_min(D*D+P'')": float(mu_min),
         "||Delta||": nrm(Delta), "||Delta||/e": (nrm(Delta) / e if e > 0 else None), "F(e)": Fe, "F(e)/e": (Fe / e if e > 0 else None),
         "||Delta + 4chir(YA+YBC)||": nrm(Delta + 4 * chc @ (YA + YBC)),
         "||YA||": nrm(YA), "2(1-sqrt(lam_min A))": 2 * (1 - math.sqrt(Amin)), "2(1-sqrt(gamma))": 2 * (1 - math.sqrt(gam)),
         "||YBC||": nrm(YBC), "F/4-2(1-sqrt(gamma))": Fe / 4 - 2 * (1 - math.sqrt(gam)),
         "||Q''GQ''^T||": nrm(K), "||GQ''^T||": nrm(G @ Qpp.T), "mu^-1/2": float(mu_min ** -0.5),
         "||GQ'^T||": nrm(G @ Qp.T), "K_GQ(e)": parts.get("KGQ"),
         "||Q''-Q'||": nrm(Qpp_c - Qp_c), "1-sqrt(lam_min A)": 1 - math.sqrt(Amin), "1-sqrt(gamma)": 1 - math.sqrt(gam),
         "||P''-Q'^TQ'||": nrm(Ppp - Qp.T @ Qp), "1-lam_min A": 1 - Amin,
         "||art-art^dag||": nrm(art - art.conj().T), "||eps''^2-1||": nrm(epsp @ epsp - np.eye(Nc)),
         "||art^2-1||": nrm(art @ art - np.eye(Nc)), "2D+D^2": 2 * nrm(Delta) + nrm(Delta) ** 2,
         "||sgn(art)-eps''||": nrm(sgn_art - epsp), "D/sqrt(1-D)": nrm(Delta) / math.sqrt(max(1e-300, 1 - nrm(Delta))),
         "min|eig art|": float(np.min(np.abs(wA))), "tau_trunc": TAU, "time_s": time.time() - t0}
    return r, epsp, art, clat


def main():
    T0 = time.time()
    lat = Lat((3, 3, 3, 6))
    OUT["E_kernel"] = {"file": "ekernel_N48_R24.npz", "points": int(EZ.shape[0]), "tau=sum_{|Z|_1>24}||E||": TAU}
    U1 = {(x, mu): np.eye(2, dtype=complex) for x in lat.sites for mu in range(4)}
    r, epsp, art, clat = run_case(lat, U1, "U=1")
    sym = symbol_art1(clat)
    r["||art_trunc(1)-eps_3 symbol||"] = float(np.linalg.norm(art - sym, 2))
    r["||eps''(1)-eps_3 symbol||"] = float(np.linalg.norm(epsp - sym, 2))
    print(json.dumps(r), flush=True); OUT["cases"] = [r]
    h = {x: haar_su2() for x in lat.sites}
    Uh = {(x, mu): h[x] @ h[lat.sh(x, mu)].conj().T for x in lat.sites for mu in range(4)}
    r, *_ = run_case(lat, Uh, "U=1^h"); print(json.dumps(r), flush=True); OUT["cases"].append(r)
    cases = [("flat_holonomy", 0.0, True), ("near1_eta=1e-3", 1e-3, False), ("near1_eta=8.25e-3", 8.25e-3, False),
             ("hol_eta=1e-5", 1e-5, True), ("hol_eta=1e-4", 1e-4, True), ("hol_eta=1e-3", 1e-3, True),
             ("hol_eta=3e-3", 3e-3, True), ("hol_eta=8.25e-3", 8.25e-3, True)]
    for label, tgt, hol in cases:
        U = field(lat, tgt, holonomy=hol)
        r, *_ = run_case(lat, U, label)
        print(json.dumps(r), flush=True); OUT["cases"].append(r)
    OUT["time_s"] = time.time() - T0
    json.dump(OUT, open(W + 'lattice_out.json', 'w'), indent=1)
    print("done", OUT["time_s"])


if __name__ == "__main__":
    main()
