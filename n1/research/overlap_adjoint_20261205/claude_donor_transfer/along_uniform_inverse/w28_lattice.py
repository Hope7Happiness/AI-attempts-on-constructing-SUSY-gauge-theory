"""W28 (Issue #305, adjoint_overlap, C15 'coarse-level gaps', route Along uniformity).  Float64 dense check on L=(3,3,3,6).
  X_K(U) = (1 + eps_W eps)/2 (W27 conventions), sigma_min, delta = ||P_f - W||, ||X_K^{-1}||;
  C_R(U) = C_U(b_R) = sum_{|z|_inf<=R} M_{b(z)} Theta_z(U),  b = free inverse of x_K (kernel from the N=3Nc antiperiodic torus);
  Y_R(U) = 1 - X_K(U) C_R(U);  ||Y_R(U)||, ||Y_R(U) - Y_R(U_0)|| (U_0: same family at t=0, flat, Y(U_0)=0 exactly).
Lattice functions copied from W24 w24_lattice.py (route blocked_involution_vs_art/, lines 33-161; that module loads
ekernel_N48_R24.npz at import, not needed here): su2_exp, haar_su2, adj, chord, Lat, plaq_chords, transport, inv_sqrt_sym,
centre_block, overlap (+ returns sgn H), spin_full; field families as W24 field() with fixed (alpha, fl) and gauge g = 1.
usage: python3 w28_lattice.py R Nc
"""
import os
for _v in ("OPENBLAS_NUM_THREADS", "OMP_NUM_THREADS", "VECLIB_MAXIMUM_THREADS"):
    os.environ[_v] = "2"
import sys, json, time, math, itertools, gc, warnings
warnings.filterwarnings('ignore', message='.*encountered in matmul')
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import numpy as np
import w28_sym as S
import w28_kernels2 as K2

rng = np.random.default_rng(20261205 + 28)
PAULI = [np.array([[0, 1], [1, 0]], complex), np.array([[0, -1j], [1j, 0]], complex), np.diag([1, -1]).astype(complex)]
GAMMA = [g for g in S.GAMMA]
CHIR = S.CHIR


# ---- copied from W24 w24_lattice.py (lines 33-161) ----
def su2_exp(v):
    th = np.linalg.norm(v)
    if th == 0:
        return np.eye(2, dtype=complex)
    n = v / th
    return np.cos(th) * np.eye(2) + 1j * np.sin(th) * sum(n[k] * PAULI[k] for k in range(3))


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
    return eps, w


def spin_full(Qsc, Vc, V):
    return np.einsum('XaYb,st->XsaYtb', Qsc.reshape(Vc, 3, V, 3), np.eye(4)).reshape(12 * Vc, 12 * V)
# ---- end of copy ----


def family(lat, holonomy):
    """W24 field() family with gauge g = 1: U(x,mu) = B_mu exp(t fl(x,mu)); build(t), tune(target eta)."""
    alpha = rng.uniform(0, 2 * np.pi, size=4) if holonomy else np.zeros(4)
    B = [su2_exp(np.array([0, 0, alpha[mu]])) for mu in range(4)]
    fl = {(x, mu): rng.normal(size=3) for x in lat.sites for mu in range(4)}

    def build(t):
        return {(x, mu): B[mu] @ su2_exp(t * fl[x, mu]) for x in lat.sites for mu in range(4)}

    def tune(target):
        t = 1e-3
        for _ in range(60):
            U = build(t); fu, _a = plaq_chords(lat, U)
            t *= target / fu
            if abs(fu / target - 1) < 1e-6:
                break
        return t
    return build, tune


def kernel_rows(Nc, R):
    """generator over row offsets o: (o, Z (nz,4) int, b_o(z) (nz,4,4)) with |z|_inf <= R; b(x, x+z), x = c + o."""
    T = K2.Torus(Nc); N = T.N
    assert R <= N // 2 - 2
    P, d, al, be = K2.forms('b', T.K)
    Yc = T.Y                                                     # centred lifts, FFT order
    tw = np.exp(-1j * np.pi * Yc.sum(-1) / Nc)                    # antiperiodic twist, k = 2pi(m+1/2)/Nc
    BO = {op: np.einsum('klra,kl->kra', be, np.exp(-1j * (P @ (np.array(op, float) + 1)))) for op in K2.OFFS}
    for o in K2.OFFS:
        x = np.array(o, float) + 1
        phx = np.exp(1j * (P @ x))
        Ao = np.einsum('kl,klar->kar', phx, al)
        Zl, Bl = [], []
        for op in K2.OFFS:
            z = 3 * Yc + np.array(op) - np.array(o)
            sel = np.nonzero(np.abs(z).max(-1) <= R)[0]
            if sel.size == 0:
                continue
            y0 = np.array(op, float) + 1
            phd = np.exp(1j * (P @ (x - y0)))
            Sk = np.einsum('kl,klab->kab', phd, d) + np.einsum('kar,krb->kab', Ao, BO[op])
            F = np.fft.fftn(Sk.reshape(Nc, Nc, Nc, Nc, 4, 4), axes=(0, 1, 2, 3)).reshape(-1, 4, 4) / float(N) ** 4
            Zl.append(z[sel]); Bl.append(F[sel] * tw[sel, None, None])
        yield o, np.concatenate(Zl), np.concatenate(Bl)


class Transports:
    """P[mu][n+R] (V,3,3): colour transport of T_mu^n from x, sh[mu][n+R] (V,): end site; seam sign included."""
    def __init__(self, lat, U, R):
        V = lat.V; self.R = R
        Ad = {k: adj(v) for k, v in U.items()}
        self.P, self.sh = [], []
        for mu in range(4):
            Pm = np.zeros((2 * R + 1, V, 3, 3)); Sm = np.zeros((2 * R + 1, V), int)
            for x in lat.sites:
                i = lat.idx[x]
                M = np.eye(3); y = x; Pm[R, i] = M; Sm[R, i] = i
                for n in range(1, R + 1):
                    seam = -1 if (mu == 3 and y[3] == lat.L[3] - 1) else 1
                    M = M @ (seam * Ad[y, mu]); y = lat.sh(y, mu, 1)
                    Pm[R + n, i] = M; Sm[R + n, i] = lat.idx[y]
                M = np.eye(3); y = x
                for n in range(1, R + 1):
                    yp = lat.sh(y, mu, -1)
                    seam = -1 if (mu == 3 and yp[3] == lat.L[3] - 1) else 1
                    M = M @ (seam * Ad[yp, mu]).T; y = yp
                    Pm[R - n, i] = M; Sm[R - n, i] = lat.idx[y]
            self.P.append(Pm); self.sh.append(Sm)

    def theta(self, xi, Z):
        """W_z(x) for sites xi (m,) and shifts Z (m,4): (1/24) sum over orders; returns (m,3,3), end sites (m,)."""
        R = self.R; W = np.zeros((len(xi), 3, 3)); end = None
        for ordr in itertools.permutations(range(4)):
            M = np.broadcast_to(np.eye(3), (len(xi), 3, 3)); y = xi
            for mu in ordr:
                n = Z[:, mu] + R
                M = M @ self.P[mu][n, y]; y = self.sh[mu][n, y]
            W += M
            if end is None:
                end = y
            else:
                assert np.array_equal(end, y)
        return W / 24.0, end


def main():
    t0 = time.time()
    R = int(sys.argv[1]); Nc = int(sys.argv[2])
    lat = Lat((3, 3, 3, 6)); V = lat.V; N = 12 * V
    offs_idx = {o: [] for o in K2.OFFS}
    for x in lat.sites:
        offs_idx[tuple((x[m] % 3) - 1 for m in range(4))].append(lat.idx[x])
    near_b, near_t = family(lat, False)
    hol_b, hol_t = family(lat, True)
    cases = [("U=1", near_b, 0.0), ("near1_eta=1e-5", near_b, near_t(1e-5)), ("near1_eta=1e-3", near_b, near_t(1e-3)),
             ("hol_flat", hol_b, 0.0), ("hol_eta=1e-5", hol_b, hol_t(1e-5)), ("hol_eta=1e-3", hol_b, hol_t(1e-3))]
    fields = [(lab, bld(t), t) for lab, bld, t in cases]
    TR = [Transports(lat, U, R) for _lab, U, _t in fields]
    C = [np.zeros((V, V, 12, 12), complex) for _ in fields]
    nz_tot = 0
    for o, Z, Bk in kernel_rows(Nc, R):
        nz_tot += len(Z)
        for xi0 in offs_idx[o]:
            xi = np.full(len(Z), xi0)
            for f, tr in enumerate(TR):
                W, end = tr.theta(xi, Z)
                order = np.argsort(end, kind='stable')
                uniq, start = np.unique(end[order], return_index=True)
                blk = np.einsum('nab,nij->naibj', Bk[order], W[order]).reshape(-1, 12, 12)
                C[f][xi0, uniq] += np.add.reduceat(blk, start, axis=0)
        print("o", o, "nz", len(Z), "t=%.1f" % (time.time() - t0), flush=True)
    del TR; gc.collect()
    out = {"lattice": [3, 3, 3, 6], "R": R, "Nc_kernel": Nc, "N_kernel": 3 * Nc, "nz_per_row": nz_tot // 81, "cases": []}
    Y0 = {}
    for f, (lab, U, t) in enumerate(fields):
        Cm = C[f].transpose(0, 2, 1, 3).reshape(N, N); C[f] = None
        eta, e_adj = plaq_chords(lat, U)
        eps, hev = overlap(lat, U)
        _Qp, Qpp_c, clat, Amin = centre_block(lat, U)
        Vc = clat.V; Ncz = 12 * Vc
        Q = spin_full(Qpp_c, Vc, V)
        chi = np.tile(np.kron(np.diag(CHIR).real, np.ones(3)), V)
        chic = np.tile(np.kron(np.diag(CHIR).real, np.ones(3)), Vc)
        D = 0.5 * (np.eye(N) + chi[:, None] * eps)
        Pp = Q.T @ Q
        G = np.linalg.inv(D + Pp)
        epc = chic[:, None] * (3 * np.eye(Ncz) - 4 * (Q @ G @ Q.T)); del G
        epsW = Q.T @ epc @ Q; epsW -= chi[:, None] * Pp; epsW[np.diag_indices(N)] += chi
        XK = 0.5 * (np.eye(N) + epsW @ eps)
        sv = np.linalg.svd(XK, compute_uv=False)
        Y = np.eye(N) - XK @ Cm
        dCX = np.linalg.norm(Cm - np.linalg.inv(XK), 2)
        r = {"label": lab, "t": t, "eta": float(eta), "e_adj": float(e_adj), "g(eta)": float(eta * math.sqrt(4 - eta * eta)),
             "lam_min(A)": float(Amin), "sigma_min(X_K)": float(sv[-1]), "||X_K^-1||": float(1 / sv[-1]),
             "delta=||P_f-W||": float(0.5 * np.linalg.norm(eps - epsW, 2)), "||C_R(U)||": float(np.linalg.norm(Cm, 2)),
             "||C_R(U) - X_K^-1||": float(dCX),
             "||Y_R(U)||": float(np.linalg.norm(Y, 2)), "||X_K X_K^* - X_K^* X_K||": float(np.linalg.norm(XK @ XK.conj().T - XK.conj().T @ XK, 2))}
        if t == 0.0:
            Y0[lab.split("_")[0] if lab != "U=1" else "near1"] = Y
        else:
            key = lab.split("_")[0]
            dY = np.linalg.norm(Y - Y0[key], 2)
            r["||Y_R(U)-Y_R(U_0)||"] = float(dY); r["||Y_R(U)-Y_R(U_0)||/g(eta)"] = float(dY / r["g(eta)"])
        del eps, D, Pp, epc, epsW, XK, Y, Cm, Q; gc.collect()
        print(json.dumps(r), flush=True); out["cases"].append(r)
    out["time_s"] = time.time() - t0
    json.dump(out, open(os.path.join(HERE, "lattice_R%d_Nc%d.json" % (R, Nc)), "w"), indent=1)


if __name__ == "__main__":
    main()
