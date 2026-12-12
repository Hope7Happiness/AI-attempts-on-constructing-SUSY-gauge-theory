#!/usr/bin/env python3
"""W27 scratch (Issue #305, adjoint_overlap, C15 row 'coarse-level gaps', donor Along/massive). Not committed.
Dense float64 checks on L=(3,3,3,6) (fine dim 1944, coarse (1,1,1,2), dim 24) of the claims of along_transfer.md:
 (A) GW intertwiners D eps = chir D, Dc eps'' = chir_c Dc (Dc = 2D''), T6, Dfrak epsW = chir Dfrak;
     ker D'' = Q'' ker D with chiralities, tr eps = tr eps'';
     X0 = Dfrak^* D + Q''^dag Pi_c Q'' Pi_f: X0 eps = epsW X0, invertible, ||X0||<=1, sigma_min(X0) >= s_f min(s_c, kappa0);
     Along identities for lake = X0 P_f, pine = P_f X0^{-1} W (both signs u).
 (B) Pi_art = (1+sgn art_3(Phi'_3 U))/2 vs Pi'' = (1+eps'')/2: ||Pi_art-Pi''|| <= ||Delta||/(2-||Delta||);
     Kato/Sz.-Nagy unitary U_c, lift, composite X = Ufrak X0, Along with W_art.
 (C) fine Kato distance ||P_f - W||, ||P_f - W_art||, sigma_min of X_K = W P_f + (1-W)(1-P_f).
Reuses W24 w24_lattice.py (../blocked_involution_vs_art/; E_3 kernel ekernel_N48_R24.npz from w24_ekernel.py 48 24, field(), overlap(), centre_block(), art3()).
"""
import os
for v in ("OPENBLAS_NUM_THREADS", "OMP_NUM_THREADS", "VECLIB_MAXIMUM_THREADS"):
    os.environ[v] = "2"
import sys, json, time, math, warnings
warnings.filterwarnings('ignore', message='.*encountered in matmul')
import gc
import numpy as np
import scipy.linalg as sla
import os; W24 = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'blocked_involution_vs_art') + '/'
sys.path.insert(0, W24)
import w24_lattice as L24
L24.rng = np.random.default_rng(20261205 + 27)
HERE = os.path.dirname(os.path.abspath(__file__)) + '/'
def nrm(A):
    if not np.all(np.isfinite(A)):
        return float('nan')
    try:
        return float(np.linalg.norm(A, 2))
    except np.linalg.LinAlgError:
        return float(np.sqrt(max(np.linalg.eigvalsh(A.conj().T @ A)[-1], 0.0)))


def su2_exp3(a):
    return np.array([[np.exp(1j * a), 0], [0, np.exp(-1j * a)]], complex)


def flux_field(lat, n12=1, n34=1):
    """abelian exp(i theta sigma3) links, constant flux pi n/(L_mu L_nu) in planes 12 and 34 with 't Hooft corner twist
    (adjoint sees smooth flux 2 pi n/(L_mu L_nu) per plaquette)."""
    L = lat.L
    f12 = np.pi * n12 / (L[0] * L[1]); f34 = np.pi * n34 / (L[2] * L[3])
    th = {}
    for x in lat.sites:
        t = [0.0] * 4
        t[1] = f12 * x[0]
        if x[0] == L[0] - 1:
            t[0] = -f12 * L[0] * x[1]
        t[3] = f34 * x[2]
        if x[2] == L[2] - 1:
            t[2] = -f34 * L[2] * x[3]
        for mu in range(4):
            th[x, mu] = t[mu]
    return {(x, mu): su2_exp3(th[x, mu]) for x in lat.sites for mu in range(4)}


def flat_kernel_field(lat):
    """W16 kernel_and_nesting_check field: U(x,4) = h(x) exp(i pi/12 sigma3) h(x+4)^{-1}, other links h(x)h(x+mu)^{-1}."""
    h = {x: L24.haar_su2() for x in lat.sites}
    B4 = su2_exp3(np.pi / 12)
    return {(x, mu): h[x] @ (B4 if mu == 3 else np.eye(2)) @ h[lat.sh(x, mu)].conj().T for x in lat.sites for mu in range(4)}


def perturb(lat, U, t):
    return {(x, mu): U[x, mu] @ L24.su2_exp(t * L24.rng.normal(size=3)) for x in lat.sites for mu in range(4)}


def kernel_basis(A, tol):
    u, s, vh = np.linalg.svd(A)
    k = int(np.sum(s < tol))
    V = vh[len(s) - k:].conj().T if k else np.zeros((A.shape[1], 0), complex)
    nz = s[s >= tol]
    return V, (float(nz[-1]) if nz.size else None), s


def chir_counts(V, chi_vec):
    if V.shape[1] == 0:
        return 0, 0, 0.0
    C = V.conj().T @ (chi_vec[:, None] * V)
    w = np.linalg.eigvalsh((C + C.conj().T) / 2)
    return int(np.sum(w > 0.5)), int(np.sum(w < -0.5)), float(np.max(np.minimum(np.abs(w - 1), np.abs(w + 1))))


def sgn_h(A):
    w, v = np.linalg.eigh((A + A.conj().T) / 2)
    return (v * np.sign(w)) @ v.conj().T, w


def along_res(lake, pine, P, Wp):
    return {"||pine lake - P||": nrm(pine @ lake - P), "||lake pine - W||": nrm(lake @ pine - Wp),
            "||P pine - pine||": nrm(P @ pine - pine), "||pine W - pine||": nrm(pine @ Wp - pine)}


def addI(A, c=1.0):
    A[np.diag_indices(A.shape[0])] += c
    return A


def run_case(lat, U, label, tolk=1e-9):
    """memory-economical version: chir kept as a diagonal vector, identities added in place, temporaries deleted."""
    t0 = time.time(); r = {"label": label}
    eta, e = L24.plaq_chords(lat, U); r["eta_fund"] = float(eta); r["e_adj"] = float(e)
    D, hev = L24.overlap(lat, U); gc.collect()
    r["min|eig H|"] = float(np.min(np.abs(hev))); del hev
    Qp_c, Qpp_c, clat, Amin = L24.centre_block(lat, U)
    V, Vc = lat.V, clat.V; N, Nc = 12 * V, 12 * Vc
    Q = L24.spin_full(Qpp_c, Vc, V); del Qp_c                                   # real
    chi = np.tile(np.kron(np.diag(L24.CHIR).real, np.ones(3)), V)
    chic = np.tile(np.kron(np.diag(L24.CHIR).real, np.ones(3)), Vc)
    Ic = np.eye(Nc)
    eps = chi[:, None] * addI(2 * D, -1.0)
    r["||QQ^dag-1||"] = nrm(Q @ Q.T - Ic); r["||Q chi - chi_c Q||"] = nrm(Q * chi[None, :] - chic[:, None] * Q)
    T = eps @ eps; r["||eps^2-1||"] = nrm(addI(T, -1.0)); del T
    r["||eps-eps^*||"] = nrm(eps - eps.conj().T)
    T = D.conj().T @ D; T *= -2; T += D; T += D.conj().T; r["||D+D*-2D*D||"] = nrm(T); del T
    T = D @ eps; T -= chi[:, None] * D; r["||D eps - chi D||"] = nrm(T); del T
    Pp = Q.T @ Q                                                                 # real
    T = D.conj().T @ D; T += Pp; r["c''=lam_min(D*D+P'')"] = float(np.linalg.eigvalsh(T)[0]); del T
    M = D + Pp; G = np.linalg.inv(M); del M; gc.collect()
    QG = Q @ G
    Dpp = Ic - QG @ Q.T
    r["||D'' Q - Q G D||"] = nrm(Dpp @ Q - QG @ D)
    r["||Q^dag D'' - D G Q^dag||"] = nrm(Q.T @ Dpp - D @ (G @ Q.T)); del G, QG; gc.collect()
    Dc = 2 * Dpp
    epc = chic[:, None] * (2 * Dc - Ic)
    r["T6 ||D''+D''*-4D''*D''||"] = nrm(Dpp + Dpp.conj().T - 4 * Dpp.conj().T @ Dpp)
    r["||chi_c D'' chi_c - D''*||"] = nrm(chic[:, None] * Dpp * chic[None, :] - Dpp.conj().T)
    r["||Dc eps'' - chi_c Dc||"] = nrm(Dc @ epc - chic[:, None] * Dc)
    # W-frame:  epsW = Q^T eps'' Q + chi (1-P'') ;  Dfrak = Q^T Dc Q + 1 - P''
    epsW = Q.T @ epc @ Q; epsW -= chi[:, None] * Pp; epsW[np.diag_indices(N)] += chi
    T = epsW @ epsW; r["||epsW^2-1||"] = nrm(addI(T, -1.0)); del T
    Dfr = Q.T @ Dc @ Q; Dfr -= Pp; addI(Dfr, 1.0)
    T = Dfr @ epsW; T -= chi[:, None] * Dfr; r["||Dfrak epsW - chi Dfrak||"] = nrm(T); del T
    # zero modes
    svD = np.linalg.svd(D, compute_uv=False); svDc = np.linalg.svd(Dc, compute_uv=False)
    kf = int(np.sum(svD < tolk)); kc = int(np.sum(svDc < tolk))
    r["dim ker D"] = kf; r["dim ker Dc"] = kc
    r["s_f (min nonzero sv D)"] = float(svD[svD >= tolk][-1]); r["s_c (min nonzero sv Dc)"] = float(svDc[svDc >= tolk][-1])
    r["largest sv below tol (D, Dc)"] = [float(svD[svD < tolk].max()) if kf else None, float(svDc[svDc < tolk].max()) if kc else None]
    if kf:
        T = D.conj().T @ D; wv, Vf = sla.eigh(T, subset_by_index=[0, kf - 1]); del T
    else:
        Vf = np.zeros((N, 0), complex)
    if kc:
        wv, Vcz = np.linalg.eigh(Dc.conj().T @ Dc); Vcz = Vcz[:, :kc]
    else:
        Vcz = np.zeros((Nc, 0), complex)
    r["chir counts ker D (+,-,dev)"] = chir_counts(Vf, chi); r["chir counts ker Dc (+,-,dev)"] = chir_counts(Vcz, chic)
    r["tr eps"] = float(np.trace(eps).real); r["tr eps''"] = float(np.trace(epc).real)
    r["tr P_f"] = float((N + np.trace(eps).real) / 2); r["tr W"] = float((N + np.trace(epsW).real) / 2)
    Pic = Vcz @ Vcz.conj().T
    if kf:
        QV = Q @ Vf
        r["kappa0=sigma_min(Q|ker D)"] = float(np.linalg.svd(QV, compute_uv=False)[-1])
        r["||proj(Q ker D) - Pi_c||"] = nrm(QV @ np.linalg.pinv(QV) - Pic)
    else:
        r["kappa0=sigma_min(Q|ker D)"] = None
    # X0 = Dfrak^* D + (Q^T Pi_c Q V_f) V_f^*
    X0 = Dfr.conj().T @ D; del Dfr; gc.collect()
    if kf:
        X0 += (Q.T @ (Pic @ (Q @ Vf))) @ Vf.conj().T
    T = X0 @ eps; T -= epsW @ X0; r["||X0 eps - epsW X0||"] = nrm(T); del T
    sv = np.linalg.svd(X0, compute_uv=False)
    r["||X0||"] = float(sv[0]); r["sigma_min(X0)"] = float(sv[-1])
    k0 = r["kappa0=sigma_min(Q|ker D)"] if kf else 1.0
    sc_ = r["s_c (min nonzero sv Dc)"]
    r["bound s_f*min(s_c,kappa0)"] = r["s_f (min nonzero sv D)"] * min(sc_, k0)
    X0i = np.linalg.inv(X0); gc.collect()
    r["Along u=+"], r["||lake||"], r["||pine||"] = along_eps(X0, X0i, eps, epsW, +1)
    r["Along u=-"], _a, _b = along_eps(X0, X0i, eps, epsW, -1)
    # (C) fine Kato, exact W
    T = eps - epsW; r["Kato ||P_f - W||"] = 0.5 * nrm(T); del T
    T = epsW @ eps; addI(T, 1.0); T *= 0.5; r["sigma_min(X_K)"] = float(np.linalg.svd(T, compute_uv=False)[-1]); del T
    gc.collect()
    # (B) art step
    _, Vlink = L24.coarse_links(lat, U)
    art, _Tc = L24.art3(clat, Vlink)
    r["||art-art^*||"] = nrm(art - art.conj().T)
    dl = nrm(epc - art); r["||Delta||=||eps''-art_3||"] = dl
    sg, wA = sgn_h(art); r["min|eig art|"] = float(np.min(np.abs(wA)))
    Pia = (Ic + sg) / 2; Pic2 = (Ic + epc) / 2
    r["delta_c=||Pi_art-Pi''||"] = nrm(Pia - Pic2)
    r["DK bound ||Delta||/(2-||Delta||)"] = dl / (2 - dl) if dl < 1 else None
    r["||(1-Pi'')Pi_art||, ||Pi''(1-Pi_art)||"] = [nrm((Ic - Pic2) @ Pia), nrm(Pic2 @ (Ic - Pia))]
    Yc = Pia @ Pic2 + (Ic - Pia) @ (Ic - Pic2)
    S2 = (Pic2 - Pia) @ (Pic2 - Pia)
    r["||Yc^*Yc - (1-(Pi''-Pi_art)^2)||"] = nrm(Yc.conj().T @ Yc - (Ic - S2))
    wS, vS = np.linalg.eigh(Ic - S2)
    r["lam_min(1-(Pi''-Pi_art)^2)"] = float(wS.min())
    if wS.min() <= 1e-10:
        r["Kato step"] = "undefined: ||Pi''-Pi_art|| = 1"
        del X0, X0i, epsW, eps, D, Pp, Q; gc.collect()
        r["time_s"] = time.time() - t0
        return r
    Uc = Yc @ ((vS * wS ** -0.5) @ vS.conj().T)
    r["||Uc^*Uc-1||"] = nrm(Uc.conj().T @ Uc - Ic); r["||Uc Pi'' Uc^* - Pi_art||"] = nrm(Uc @ Pic2 @ Uc.conj().T - Pia)
    r["||Uc-1||"] = nrm(Uc - Ic)
    # Ufrak = Q^T Uc Q + 1 - P'' (unitary);  X = Ufrak X0;  X^{-1} = X0^{-1} Ufrak^*;  eps_art = Q^T sgn(art) Q + chi(1-P'')
    Ufr = Q.T @ Uc @ Q; Ufr -= Pp; addI(Ufr, 1.0)
    T = Ufr.conj().T @ Ufr; r["||Ufrak^*Ufrak-1||"] = nrm(addI(T, -1.0)); del T
    X = Ufr @ X0; del X0; gc.collect()
    Xi = X0i @ Ufr.conj().T; del X0i, Ufr; gc.collect()
    epsA = Q.T @ sg @ Q; epsA -= chi[:, None] * Pp; epsA[np.diag_indices(N)] += chi
    T = X @ eps; T -= epsA @ X; r["||X eps - eps_art X||"] = nrm(T); del T
    T = X @ Xi; r["||X Xi - 1||"] = nrm(addI(T, -1.0)); del T
    r["Along_art u=+"], r["||lake_art||"], r["||pine_art||"] = along_eps(X, Xi, eps, epsA, +1)
    T = eps - epsA; r["Kato ||P_f - W_art||"] = 0.5 * nrm(T); del T
    r["tr W_art"] = float((N + np.trace(epsA).real) / 2)
    del X, Xi, epsA, epsW, eps, D, Pp, Q; gc.collect()
    r["time_s"] = time.time() - t0
    return r


def along_eps(X, Xi, eps, epsW, u):
    """lake = X P, pine = P X^{-1} W with P=(1+u eps)/2, W=(1+u epsW)/2; returns the four Along residuals, ||lake||, ||pine||."""
    N = X.shape[0]
    P = u * eps; addI(P, 1.0); P *= 0.5
    Wp = u * epsW; addI(Wp, 1.0); Wp *= 0.5
    lake = X @ P
    pine = P @ Xi @ Wp
    res = {}
    T = pine @ lake; T -= P; res["||pine lake - P||"] = nrm(T); del T
    T = lake @ pine; T -= Wp; res["||lake pine - W||"] = nrm(T); del T
    T = P @ pine; T -= pine; res["||P pine - pine||"] = nrm(T); del T
    T = pine @ Wp; T -= pine; res["||pine W - pine||"] = nrm(T); del T
    nl, npn = nrm(lake), nrm(pine)
    del lake, pine, P, Wp; gc.collect()
    return res, nl, npn


def main():
    which = sys.argv[1:] or ["all"]
    lat = L24.Lat((3, 3, 3, 6))
    cases = []
    U1 = {(x, mu): np.eye(2, dtype=complex) for x in lat.sites for mu in range(4)}
    cases.append(("U=1", lambda: U1))
    def gauge1():
        h = {x: L24.haar_su2() for x in lat.sites}
        return {(x, mu): h[x] @ h[lat.sh(x, mu)].conj().T for x in lat.sites for mu in range(4)}
    cases.append(("U=1^h", gauge1))
    cases.append(("hol_eta=1e-5", lambda: L24.field(lat, 1e-5, holonomy=True)))
    cases.append(("hol_eta=1e-3", lambda: L24.field(lat, 1e-3, holonomy=True)))
    cases.append(("near1_eta=8.25e-3", lambda: L24.field(lat, 8.25e-3, holonomy=False)))
    cases.append(("hol_eta=8.25e-3", lambda: L24.field(lat, 8.25e-3, holonomy=True)))
    cases.append(("flat_kernel(W16)", lambda: flat_kernel_field(lat)))
    cases.append(("flat_kernel+pert(t=1e-3)", lambda: perturb(lat, flat_kernel_field(lat), 1e-3)))
    cases.append(("flux(1,1)", lambda: flux_field(lat, 1, 1)))
    cases.append(("flux(1,1)+pert(t=0.05)", lambda: perturb(lat, flux_field(lat, 1, 1), 0.05)))
    cases.append(("Haar", lambda: {(x, mu): L24.haar_su2() for x in lat.sites for mu in range(4)}))
    OUT = {"lattice": [3, 3, 3, 6], "E_kernel": "W24 ekernel_N48_R24.npz", "tau_trunc": L24.TAU, "cases": []}
    T0 = time.time()
    for label, mk in cases:
        U = mk()
        if "all" not in which and label not in which:
            continue
        r = run_case(lat, U, label)
        print(json.dumps(r), flush=True); OUT["cases"].append(r)
    OUT["time_s"] = time.time() - T0
    tag = "all" if "all" in which else "sel"
    json.dump(OUT, open(HERE + 'lattice_out_%s.json' % tag, 'w'), indent=1)
    print("done", OUT["time_s"])


if __name__ == "__main__":
    main()
