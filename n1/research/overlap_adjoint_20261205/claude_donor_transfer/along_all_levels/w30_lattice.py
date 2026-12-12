"""W30 (Issue #305, adjoint_overlap, C15 'coarse-level gaps', route `massive`, all block factors).  Float64 dense check.
Level-b lattice L = (3,3,3,6) (dim 1944, time-antiperiodic) with links V (random near 1 / with holonomy), coarse (1,1,1,2):
  eps_b = sgn art_b(V),  art_b(V) = sum_{|z|_1<=RA} E_b(z) (x) Theta_z(V)          (E_b: FFT of c_b on the antiperiodic NE^4 grid)
  V' = Phi'_3(V),  eps_c = sgn art_3b(V'),  art_3b(V') = sum_{|Z|_1<=RC, |Z|_inf<=NE/2-1} E_3b(Z) (x) Theta'_Z(V')
  Q = Q''(V) (centre block), P = Q^dag Q,  eps_W = Q^dag eps_c Q + chi(1-P),  X_K = (1 + eps_W eps_b)/2;
  C_R(V) = C_V(b_b 1_{|z|_inf<=R}) (level-b free inverse kernel from the N = 3 Nc torus),  Y_R = 1 - X_K C_R.
Lattice helpers copied from W28 w28_lattice.py (= W24 w24_lattice.py 33-161): imported from along_uniform_inverse/.
usage: python3 -B w30_lattice.py b R Nc RA RC NE
"""
import os
for _v in ("OPENBLAS_NUM_THREADS", "OMP_NUM_THREADS", "VECLIB_MAXIMUM_THREADS"):
    os.environ[_v] = "2"
import sys, json, time, math, itertools, gc, warnings
warnings.filterwarnings('ignore', message='.*encountered in matmul')
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import numpy as np
import w30_sym as S
import w30_kernels as WK
sys.path.insert(0, S.route_dir("along_uniform_inverse"))
import w28_lattice as L28                                           # noqa: E402
import w28_kernels2 as K2                                           # noqa: E402

CHIR, GAMMA = S.CHIR, S.GAMMA
CG = [CHIR] + [CHIR @ g for g in GAMMA]                              # E(z) = c0 chir + sum_mu c_mu chir gamma_mu


def ekernel(b, NE):
    """real coefficients (5, NE,NE,NE,NE) of E_b(z) = sum_a c_a(z) CG[a], centred lifts zl; imag residual."""
    v = S.vtable(b, NE)                                              # (NE,)*4 x 4
    v2 = np.sum(v * v, -1)
    zl = np.arange(NE); zl = np.where(zl > NE // 2, zl - NE, zl)
    tw1 = np.exp(-1j * np.pi * zl / NE)
    tw = tw1[:, None, None, None] * tw1[None, :, None, None] * tw1[None, None, :, None] * tw1[None, None, None, :]
    C = np.zeros((5,) + (NE,) * 4); imax = 0.0
    for a in range(5):
        f = (1 - v2) / (1 + v2) if a == 0 else 2j * v[..., a - 1] / (1 + v2)
        F = tw * np.fft.fftn(f) / NE ** 4
        C[a] = F.real; imax = max(imax, float(np.abs(F.imag).max()))
        del F, f
    del v, v2
    return C, zl, imax


def enorm(C):
    """spectral norms of E(z) (flattened)."""
    flat = C.reshape(5, -1).T
    out = np.empty(len(flat))
    for i in range(0, len(flat), 200000):
        c = flat[i:i + 200000]
        M = sum(c[:, a, None, None] * CG[a] for a in range(5))
        out[i:i + 200000] = np.sqrt(np.maximum(np.linalg.eigvalsh(np.conj(np.swapaxes(M, 1, 2)) @ M)[:, -1], 0))
    return out


def select(C, zl, R1, Rinf):
    NE = len(zl)
    Z = np.stack(np.meshgrid(zl, zl, zl, zl, indexing='ij'), -1).reshape(-1, 4)
    a = np.abs(Z)
    sel = (a.sum(-1) <= R1) & (a.max(-1) <= Rinf)
    return Z[sel], C.reshape(5, -1)[:, sel].T, sel


def art_fine(lat, V, Zs, Cs, chunk=400):
    """art_b(V) on lat (dense 12V x 12V): sum_z sum_a c_a(z) CG[a] (x) Theta_z(V)."""
    Rt = int(np.abs(Zs).max())
    tr = L28.Transports(lat, V, Rt)
    nV = lat.V; n3 = 3 * nV
    A = np.zeros((5, n3 * n3))
    xs = np.arange(nV)
    ii, jj = np.meshgrid(np.arange(3), np.arange(3), indexing='ij')
    for c0 in range(0, len(Zs), chunk):
        Z = Zs[c0:c0 + chunk]; nz = len(Z)
        xi = np.tile(xs, nz); Zr = np.repeat(Z, nV, axis=0)
        W, end = tr.theta(xi, Zr)                                   # (nz*nV,3,3), (nz*nV,)
        flat = ((3 * xi)[:, None, None] + ii[None]) * n3 + (3 * end)[:, None, None] + jj[None]
        cz = np.repeat(Cs[c0:c0 + nz], nV, axis=0)                  # (nz*nV,5)
        for a in range(5):
            A[a] += np.bincount(flat.ravel(), weights=(cz[:, a, None, None] * W).ravel(), minlength=n3 * n3)
        del W, end, flat, cz
    A = A.reshape(5, nV, 3, nV, 3)
    art = np.zeros((nV, 4, 3, nV, 4, 3), complex)
    for a in range(5):
        art += np.einsum('st,xcyd->xscytd', CG[a], A[a])
    return art.reshape(12 * nV, 12 * nV)


def art_coarse(clat, Vc, Zs, Cs, chunk=20000):
    T = L28_coarse_hops(clat, Vc)
    R = int(np.abs(Zs).max()); n = T[0].shape[0]
    pw = []
    for mu in range(4):
        P = np.zeros((2 * R + 1, n, n)); P[R] = np.eye(n)
        for k in range(1, R + 1):
            P[R + k] = P[R + k - 1] @ T[mu]; P[R - k] = P[R - k + 1] @ T[mu].T
        pw.append(P)
    acc = np.zeros((5, n * n))
    for i in range(0, len(Zs), chunk):
        Z = Zs[i:i + chunk] + R
        Th = np.zeros((len(Z), n, n))
        for o in itertools.permutations(range(4)):
            M = pw[o[0]][Z[:, o[0]]]
            for m in o[1:]:
                M = M @ pw[m][Z[:, m]]
            Th += M
        Th /= 24.0
        acc += Cs[i:i + chunk].T @ Th.reshape(-1, n * n)
    Vn = clat.V
    A = acc.reshape(5, Vn, 3, Vn, 3)
    art = np.zeros((Vn, 4, 3, Vn, 4, 3), complex)
    for a in range(5):
        art += np.einsum('st,xcyd->xscytd', CG[a], A[a])
    return art.reshape(12 * Vn, 12 * Vn), T


def L28_coarse_hops(clat, V):
    n = 3 * clat.V; T = []
    for mu in range(4):
        M = np.zeros((n, n))
        for X in clat.sites:
            Y = clat.sh(X, mu); s = -1 if (mu == 3 and X[3] == clat.L[3] - 1) else 1
            M[3 * clat.idx[X]:3 * clat.idx[X] + 3, 3 * clat.idx[Y]:3 * clat.idx[Y] + 3] = s * L28.adj(V[X, mu])
        T.append(M)
    return T


def coarse_links(lat, U):
    clat = L28.Lat(tuple(l // 3 for l in lat.L)); V = {}
    for X in clat.sites:
        c = tuple(3 * X[m] + 1 for m in range(4))
        for mu in range(4):
            y1 = lat.sh(c, mu); y2 = lat.sh(y1, mu)
            V[X, mu] = U[c, mu] @ U[y1, mu] @ U[y2, mu]
    return clat, V


def kernel_rows(LV, Nc, R):
    """as W28 kernel_rows, level-b symbols (w30_kernels.forms)."""
    T = WK.Torus(Nc, LV); N = T.N
    assert R <= N // 2 - 2
    P, d, al, be = WK.forms(LV, 'b', T.nidx, Nc)
    Yc = T.Y
    tw = np.exp(-1j * np.pi * Yc.sum(-1) / Nc)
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


def sgn(Hm):
    w, v = np.linalg.eigh(0.5 * (Hm + Hm.conj().T))
    out = (v * np.sign(w)) @ v.conj().T
    return out, float(np.min(np.abs(w)))


def main():
    t0 = time.time()
    b, R, Nc, RA, RC, NE = (int(a) for a in sys.argv[1:7])
    b3 = 0 if b == 0 else 3 * b
    nrm = lambda A: float(np.linalg.norm(A, 2))
    out = {"b": b, "3b": b3, "lattice": [3, 3, 3, 6], "R": R, "Nc": Nc, "RA": RA, "RC": RC, "NE": NE}
    # kernels E_b, E_3b
    tails = {}
    EK = {}
    for bb, R1 in ((b, RA), (b3, RC)):
        C, zl, imax = ekernel(bb, NE)
        n = enorm(C)
        Z = np.stack(np.meshgrid(zl, zl, zl, zl, indexing='ij'), -1).reshape(-1, 4); l1 = np.abs(Z).sum(-1); linf = np.abs(Z).max(-1)
        tails[str(bb)] = {"imag_residual": imax, "m0": float(n.sum()),
                          "tau(|z|_1>R1 or |z|_inf>NE/2-1)": float(n[(l1 > R1) | (linf > NE // 2 - 1)].sum()),
                          "tau_l1": {str(r): float(n[l1 > r].sum()) for r in (8, 12, 16, 20, 24)},
                          "max|E| at |z|_inf=NE/2": float(n[linf == NE // 2].max())}
        Zs, Cs, _ = select(C, zl, R1, NE // 2 - 1)
        EK[bb] = (Zs, Cs)
        del C, n, Z, l1, linf
        gc.collect()
    out["E_kernels"] = tails
    print("E kernels", json.dumps(tails), "t=%.1f" % (time.time() - t0), flush=True)
    LV = S.Level(b)
    lat = L28.Lat((3, 3, 3, 6)); nV = lat.V; N = 12 * nV
    offs_idx = {o: [] for o in K2.OFFS}
    for x in lat.sites:
        offs_idx[tuple((x[m] % 3) - 1 for m in range(4))].append(lat.idx[x])
    near_b, near_t = L28.family(lat, False)
    hol_b, hol_t = L28.family(lat, True)
    cases = [("V=1", near_b, 0.0), ("near1_eta=1e-4", near_b, near_t(1e-4)), ("near1_eta=1e-3", near_b, near_t(1e-3)),
             ("near1_eta=1e-2", near_b, near_t(1e-2)), ("hol_flat", hol_b, 0.0), ("hol_eta=1e-3", hol_b, hol_t(1e-3))]
    fields = [(lab, bld(t), t) for lab, bld, t in cases]
    # C_R for all fields (one pass over the kernel rows)
    TR = [L28.Transports(lat, U, R) for _lab, U, _t in fields]
    C = [np.zeros((nV, nV, 12, 12), complex) for _ in fields]
    for o, Z, Bk in kernel_rows(LV, Nc, R):
        for xi0 in offs_idx[o]:
            xi = np.full(len(Z), xi0)
            for f, tr in enumerate(TR):
                W, end = tr.theta(xi, Z)
                order = np.argsort(end, kind='stable')
                uniq, start = np.unique(end[order], return_index=True)
                blk = np.einsum('nab,nij->naibj', Bk[order], W[order]).reshape(-1, 12, 12)
                C[f][xi0, uniq] += np.add.reduceat(blk, start, axis=0)
    del TR; gc.collect()
    print("C_R done t=%.1f" % (time.time() - t0), flush=True)
    # free reference at V=1: blocks X_hat(k), k = (0,0,0,pi/2), (0,0,0,3pi/2)
    A = LV.alias_from_k(np.array([[0, 0, 0, np.pi / 2], [0, 0, 0, 3 * np.pi / 2]]))
    smin_free = min(float(np.linalg.svd(S.dense(A, i)['XK'], compute_uv=False)[-1]) for i in range(2))
    delta_free = max(0.5 * nrm(S.dense(A, i)['E'] - S.dense(A, i)['eW']) for i in range(2))
    out["free_symbol_V=1"] = {"sigma_min(X_K)": smin_free, "delta": delta_free}
    out["cases"] = []
    Y0 = {}
    chi = np.tile(np.kron(np.diag(CHIR).real, np.ones(3)), nV)
    g = lambda s_: s_ * math.sqrt(4 - s_ * s_)
    I = np.eye(N)
    for f, (lab, V, t) in enumerate(fields):
        tf = time.time()
        eta, e_adj = L28.plaq_chords(lat, V)
        clat, Vc = coarse_links(lat, V)
        etac, e_adjc = L28.plaq_chords(clat, Vc)
        r = {"label": lab, "t": t, "eta_b": float(eta), "e=g(eta_b)": g(eta), "eta_3b": float(etac), "e'=g(eta_3b)": g(etac),
             "eta_3b/eta_b": (float(etac / eta) if eta > 1e-14 else None)}
        art = art_fine(lat, V, *EK[b])
        r["||art_b-art_b^*||"] = nrm(art - art.conj().T)
        r["||art_b^2-1||"] = nrm(art @ art - I)
        eps, r["min|eig art_b|"] = sgn(art)
        r["||sgn art_b - art_b||"] = nrm(eps - art); del art; gc.collect()
        artc, Tc = art_coarse(clat, Vc, *EK[b3])
        r["||art_3b^2-1||"] = nrm(artc @ artc - np.eye(artc.shape[0]))
        epc, r["min|eig art_3b|"] = sgn(artc)
        r["||sgn art_3b - art_3b||"] = nrm(epc - artc); del artc
        _Qp, Qpp_c, clat2, Amin = L28.centre_block(lat, V)
        Q = L28.spin_full(Qpp_c, clat.V, nV); r["lam_min(A)"] = float(Amin)
        Pp = Q.T @ Q
        epsW = Q.T @ epc @ Q; epsW -= chi[:, None] * Pp; epsW[np.diag_indices(N)] += chi
        del Pp, Q, epc; gc.collect()
        r["||eps_W^2-1||"] = nrm(epsW @ epsW - I)
        r["delta=||P_f-W||"] = 0.5 * nrm(eps - epsW)
        r["tr eps_b, tr eps_W"] = [float(np.trace(eps).real), float(np.trace(epsW).real)]
        XK = 0.5 * (I + epsW @ eps)
        sv = np.linalg.svd(XK, compute_uv=False)
        r["sigma_min(X_K)"] = float(sv[-1]); r["||X_K^-1||"] = float(1 / sv[-1])
        r["sqrt(1-delta^2)"] = math.sqrt(max(0.0, 1 - r["delta=||P_f-W||"] ** 2))
        r["||X_K X_K^*-X_K^* X_K||"] = nrm(XK @ XK.conj().T - XK.conj().T @ XK)
        XKi = np.linalg.inv(XK)
        r["||X_K^-1 + X_K^-* - 2||"] = nrm(XKi + XKi.conj().T - 2 * I)
        Cm = C[f].transpose(0, 2, 1, 3).reshape(N, N); C[f] = None
        r["||C_R||"] = nrm(Cm); r["||C_R - X_K^-1||"] = nrm(Cm - XKi)
        Y = I - XK @ Cm; del Cm; gc.collect()
        r["||Y_R||"] = nrm(Y)
        key = lab.split("_")[0] if lab != "V=1" else "near1"
        if t == 0.0:
            Y0[key] = Y
            if lab == "V=1":
                r["free sigma_min (symbol)"] = smin_free; r["free delta (symbol)"] = delta_free
        else:
            dY = nrm(Y - Y0[key]); r["||Y_R(V)-Y_R(V_0)||"] = dY; r["||Y_R(V)-Y_R(V_0)||/e"] = dY / g(eta)
            r["||art_b^2-1||/e"] = r["||art_b^2-1||"] / g(eta); r["||art_3b^2-1||/e'"] = r["||art_3b^2-1||"] / g(etac)
        del Y; gc.collect()
        # Along identities (W27 (1.19), W28 Cor. 3): lake = X_K P_f, pine = P_f X_K^-1 W
        Pf = 0.5 * (I + eps); del eps
        Wp = 0.5 * (I + epsW); del epsW
        pine = Pf @ XKi @ Wp
        lake = XK @ Pf
        res = [nrm(pine @ lake - Pf), nrm(lake @ pine - Wp), nrm(Pf @ pine - pine), nrm(pine @ Wp - pine)]
        del lake
        res.append(nrm(XK @ Pf @ XKi - Wp))
        r["Along residuals [pine lake-P_f, lake pine-W, P_f pine-pine, pine W-pine, X_K P_f X_K^-1-W]"] = res
        r["||pine||"] = nrm(pine)
        r["time_s"] = time.time() - tf
        del XK, XKi, Pf, Wp, pine; gc.collect()
        print(json.dumps(r), flush=True); out["cases"].append(r)
    out["time_s"] = time.time() - t0
    json.dump(out, open(os.path.join(HERE, "lattice_b%d_R%d_Nc%d.json" % (b, R, Nc)), "w"), indent=1)
    print("done %.1f" % out["time_s"])


if __name__ == "__main__":
    main()
