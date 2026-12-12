#!/usr/bin/env python3
"""W27 scratch. Synthetic exact-algebra check of Theorem A for general Schur weight s>0 (no lattice):
eps any Hermitian involution with tr eps = 2 nu (forces exact zero modes of D=(1+chi eps)/2), chi=diag(+1,-1),
Q a coisometry with Q chi = chi' Q.  D'_s = 1 - s Q (D+sP)^{-1} Q^dag;  claim D'_s+D'_s* = (2+2s) D'_s* D'_s;
Dc=(1+s)D'_s, eps'=chi'(2Dc-1); Dfrak=Q^dag Dc Q+1-P; epsW=Q^dag eps' Q+chi(1-P); X0=Dfrak^* D + Q^dag Pi_c Q Pi_f.
"""
import os
for v in ("OPENBLAS_NUM_THREADS", "OMP_NUM_THREADS", "VECLIB_MAXIMUM_THREADS"):
    os.environ[v] = "1"
import json, warnings
warnings.filterwarnings('ignore', message='.*encountered in matmul')
import numpy as np
rng = np.random.default_rng(27)
nrm = lambda A: float(np.linalg.norm(A, 2))


def haar_u(n):
    Z = (rng.normal(size=(n, n)) + 1j * rng.normal(size=(n, n))) / np.sqrt(2)
    q, r = np.linalg.qr(Z); return q * (np.diag(r) / np.abs(np.diag(r)))


def case(n, nc, nu, s, tol=1e-9):
    h = n // 2; hc = nc // 2
    chi = np.r_[np.ones(h), -np.ones(h)]; chic = np.r_[np.ones(hc), -np.ones(hc)]
    # eps = U diag(+1 x (h+nu), -1 x (h-nu)) U^*  (random), tr eps = 2 nu
    Uu = haar_u(n); d = np.r_[np.ones(h + nu), -np.ones(h - nu)]
    eps = (Uu * d) @ Uu.conj().T
    I = np.eye(n); Ic = np.eye(nc)
    D = (I + chi[:, None] * eps) / 2
    # coisometry commuting with chirality
    Qp = haar_u(h)[:hc, :]; Qm = haar_u(h)[:hc, :]
    Q = np.zeros((nc, n), complex); Q[:hc, :h] = Qp; Q[hc:, h:] = Qm
    P = Q.conj().T @ Q
    M = D + s * P; G = np.linalg.inv(M)
    Dps = Ic - s * Q @ G @ Q.conj().T
    r = {"n": n, "nc": nc, "nu": nu, "s": s, "sigma_min(D+sP)": float(np.linalg.svd(M, compute_uv=False)[-1])}
    r["||D'_s+D'_s*-(2+2s)D'_s*D'_s||"] = nrm(Dps + Dps.conj().T - (2 + 2 * s) * Dps.conj().T @ Dps)
    r["||D'_s+D'_s*-4D'_s*D'_s|| (T6 form)"] = nrm(Dps + Dps.conj().T - 4 * Dps.conj().T @ Dps)
    Dc = (1 + s) * Dps; epc = chic[:, None] * (2 * Dc - Ic)
    r["||chi'D'_s chi'-D'_s*||"] = nrm(chic[:, None] * Dps * chic[None, :] - Dps.conj().T)
    r["||eps'^2-1||"] = nrm(epc @ epc - Ic); r["||eps'-eps'^*||"] = nrm(epc - epc.conj().T)
    r["||D eps - chi D||"] = nrm(D @ eps - chi[:, None] * D); r["||Dc eps' - chi' Dc||"] = nrm(Dc @ epc - chic[:, None] * Dc)
    epsW = Q.conj().T @ epc @ Q + chi[:, None] * (I - P)
    Dfr = Q.conj().T @ Dc @ Q + I - P
    r["||Dfrak epsW - chi Dfrak||"] = nrm(Dfr @ epsW - chi[:, None] * Dfr)
    sv = np.linalg.svd(D, compute_uv=False); kf = int(np.sum(sv < tol))
    svc = np.linalg.svd(Dc, compute_uv=False); kc = int(np.sum(svc < tol))
    r["dim ker D, dim ker Dc"] = [kf, kc]
    w, Vf = np.linalg.eigh(D.conj().T @ D); Vf = Vf[:, :kf]
    w, Vc = np.linalg.eigh(Dc.conj().T @ Dc); Vc = Vc[:, :kc]
    def cnt(V, c):
        if V.shape[1] == 0: return [0, 0]
        e = np.linalg.eigvalsh(V.conj().T @ (c[:, None] * V)); return [int(np.sum(e > .5)), int(np.sum(e < -.5))]
    r["chir(ker D), chir(ker Dc)"] = [cnt(Vf, chi), cnt(Vc, chic)]
    r["tr eps, tr eps'"] = [float(np.trace(eps).real), float(np.trace(epc).real)]
    Pif = Vf @ Vf.conj().T; Pic = Vc @ Vc.conj().T
    if kf:
        QV = Q @ Vf; r["||proj(Q ker D)-Pi_c||"] = nrm(QV @ np.linalg.pinv(QV) - Pic)
        r["kappa0"] = float(np.linalg.svd(QV, compute_uv=False)[-1])
    X0 = Dfr.conj().T @ D + Q.conj().T @ Pic @ Q @ Pif
    r["||X0 eps - epsW X0||"] = nrm(X0 @ eps - epsW @ X0)
    sx = np.linalg.svd(X0, compute_uv=False); r["||X0||, sigma_min(X0)"] = [float(sx[0]), float(sx[-1])]
    sf = float(sv[sv >= tol][-1]); sc = float(svc[svc >= tol][-1]); k0 = r.get("kappa0", 1.0)
    r["s_f*min(s_c,kappa0)"] = sf * min(sc, k0)
    r["s_f, s_c"] = [sf, sc]
    r["proven kappa0*s_f*s_c"] = k0 * sf * sc
    r["sigma_min(X0) >= kappa0 s_f s_c"] = bool(float(sx[-1]) >= k0 * sf * sc)
    Pf = (I + eps) / 2; Wp = (I + epsW) / 2; X0i = np.linalg.inv(X0)
    lake = X0 @ Pf; pine = Pf @ X0i @ Wp
    r["Along residual max"] = max(nrm(pine @ lake - Pf), nrm(lake @ pine - Wp), nrm(Pf @ pine - pine), nrm(pine @ Wp - pine))
    r["||D'_s|| <= 1/(1+s)?"] = [nrm(Dps), 1 / (1 + s)]
    wq, vq = np.linalg.eigh(X0.conj().T @ X0); U0 = X0 @ ((vq * wq ** -0.5) @ vq.conj().T)
    r["polar U0: ||U0^*U0-1||, ||U0 eps - epsW U0||"] = [nrm(U0.conj().T @ U0 - I), nrm(U0 @ eps - epsW @ U0)]
    res = []
    for u in (1, -1):
        Pu = (I + u * eps) / 2; Wu = (I + u * epsW) / 2; lk = Wu @ U0 @ Pu; pn = Pu @ U0.conj().T @ Wu
        res += [nrm(pn @ lk - Pu), nrm(lk @ pn - Wu), nrm(Pu @ pn - pn), nrm(pn @ Wu - pn)]
    r["Along with U0 (both u): max residual, ||pine||"] = [max(res), nrm(pn)]
    return r


out = []
for (n, nc, nu, s) in [(48, 12, 0, 1.0), (48, 12, 2, 1.0), (48, 12, -3, 1.0), (48, 12, 2, 1 / 3), (48, 12, 1, 2.5), (96, 24, 4, 0.7)]:
    r = case(n, nc, nu, s); out.append(r); print(json.dumps(r))
json.dump(out, open('synth_out.json', 'w'), indent=1)


def compose_check(n, n1, n2, nu, s, s2):
    """one-step(s2, Q1) of Dc=(1+s)D'_s(D,Q)  vs  direct (1+s9)D'_{s9}(D, Q1 Q), 1+1/s9=(1+1/s)(1+1/s2)."""
    h = n // 2; h1 = n1 // 2; h2 = n2 // 2
    chi = np.r_[np.ones(h), -np.ones(h)]; chi1 = np.r_[np.ones(h1), -np.ones(h1)]
    Uu = haar_u(n); d = np.r_[np.ones(h + nu), -np.ones(h - nu)]
    eps = (Uu * d) @ Uu.conj().T; D = (np.eye(n) + chi[:, None] * eps) / 2
    def cois(a, b):
        Qp = haar_u(a // 2)[:b // 2, :]; Qm = haar_u(a // 2)[:b // 2, :]
        Q = np.zeros((b, a), complex); Q[:b // 2, :a // 2] = Qp; Q[b // 2:, a // 2:] = Qm; return Q
    Q = cois(n, n1); Q1 = cois(n1, n2)
    def step(Dm, Qm, sm):
        P = Qm.conj().T @ Qm
        return (1 + sm) * (np.eye(Qm.shape[0]) - sm * Qm @ np.linalg.inv(Dm + sm * P) @ Qm.conj().T)
    Dc = step(D, Q, s); Dcc = step(Dc, Q1, s2)
    s9 = 1.0 / ((1 + 1 / s) * (1 + 1 / s2) - 1)
    Dd = step(D, Q1 @ Q, s9)
    return {"n,n1,n2,nu,s,s2": [n, n1, n2, nu, s, s2], "s9": s9, "||two-step - direct||": nrm(Dcc - Dd),
            "dim ker D": int(np.sum(np.linalg.svd(D, compute_uv=False) < 1e-9)),
            "dim ker Dcc": int(np.sum(np.linalg.svd(Dcc, compute_uv=False) < 1e-9))}


comp = [compose_check(96, 24, 8, 0, 1.0, 1.0), compose_check(96, 24, 8, 2, 1.0, 1.0), compose_check(96, 24, 8, -1, 0.5, 2.0), compose_check(96, 24, 8, 2, 1.0, 2.0 / 3.0)]
for c in comp:
    print(json.dumps(c))
json.dump({"theoremA": out, "composition": comp}, open('synth_out.json', 'w'), indent=1)
