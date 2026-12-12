#!/usr/bin/env python3
"""W27 scratch (Issue #305, adjoint_overlap, C15 'coarse-level gaps', donor Along/massive).
Free field (U=1), infinite volume, block b=3, momentum space. Coarse momentum k; fine aliases p_l=(k+2 pi l)/3, l in {0,1,2}^4.
Route conventions (W24 w24_lattice.py): H=chir(-1+sum(1-cos p)+i gamma.sin p), eps=sgn H, D=(1+chir eps)/2;
Q''(1) symbol q(p)=exp(i p.1) prod (1+2cos p_mu)/3; P''=Q''^dag Q''; D''=1-Q''(D+P'')^{-1}Q''^dag; Dc=2D''; eps''=chir(2Dc-1).
W = Q''^dag (1+eps'')/2 Q'' + (1+chir)/2 (1-P'');  P_f=(1+eps)/2.  delta(k)=||P_f-W||;  Kato X_K=W P_f+(1-W)(1-P_f).
X_0 = Dfrak^* D, Dfrak = Q''^dag Dc Q'' + (1-P'')  (k != 0: no zero modes).
"""
import os
for v in ("OPENBLAS_NUM_THREADS", "OMP_NUM_THREADS", "VECLIB_MAXIMUM_THREADS"):
    os.environ[v] = "1"
import itertools, json, sys, time, math
import numpy as np
import warnings
warnings.filterwarnings('ignore', message='.*encountered in matmul')
from scipy.optimize import minimize
i_ = 1j
GAMMA = [np.array(g, complex) for g in (
    [[0, 0, 0, -i_], [0, 0, -i_, 0], [0, i_, 0, 0], [i_, 0, 0, 0]],
    [[0, 0, 0, -1], [0, 0, 1, 0], [0, 1, 0, 0], [-1, 0, 0, 0]],
    [[0, 0, -i_, 0], [0, 0, 0, i_], [i_, 0, 0, 0], [0, -i_, 0, 0]],
    [[0, 0, 1, 0], [0, 0, 0, 1], [1, 0, 0, 0], [0, 1, 0, 0]])]
CHIR = np.diag([1, 1, -1, -1]).astype(complex)
I4 = np.eye(4)
LS = np.array(list(itertools.product(range(3), repeat=4)))      # 81 aliases


def fine_eps(p):
    H0 = (-1 + np.sum(1 - np.cos(p))) * I4 + 1j * sum(np.sin(p[m]) * GAMMA[m] for m in range(4))
    H = CHIR @ H0
    w, v = np.linalg.eigh((H + H.conj().T) / 2)
    return (v * np.sign(w)) @ v.conj().T, w


def eps_form(pp, b=3):
    """W24/BAS closed form of eps_3 (symbol_art1.epsform), for cross-check."""
    v = np.zeros(4)
    for l in itertools.product(range(b), repeat=4):
        t = [(pp[m] + 2 * np.pi * l[m]) / b for m in range(4)]
        w_ = np.prod([((1 + 2 * np.cos(x)) / 3) ** 2 for x in t])
        bb = -1 + sum(1 - np.cos(x) for x in t); s = np.array([np.sin(x) for x in t]); om = np.sqrt(bb * bb + s @ s)
        den = om + bb if bb >= 0 else (s @ s) / (om - bb)
        v += w_ * s / den
    v *= 2 / (b + 1); v2 = v @ v
    return CHIR @ (((1 - v2) * np.eye(4) + 2j * sum(v[m] * GAMMA[m] for m in range(4))) / (1 + v2))


def blocks(k):
    P = (np.asarray(k)[None, :] + 2 * np.pi * LS) / 3.0               # (81,4)
    q = np.exp(1j * P.sum(1)) * np.prod((1 + 2 * np.cos(P)) / 3, axis=1)
    n = 81 * 4
    Q = np.kron(q[None, :], I4)                                        # 4 x 324
    E = np.zeros((n, n), complex); Dm = np.zeros((n, n), complex); hmin = np.inf
    for a in range(81):
        e, w = fine_eps(P[a]); hmin = min(hmin, np.min(np.abs(w)))
        E[4 * a:4 * a + 4, 4 * a:4 * a + 4] = e
        Dm[4 * a:4 * a + 4, 4 * a:4 * a + 4] = (I4 + CHIR @ e) / 2
    chi = np.kron(np.eye(81), CHIR)
    Pp = Q.conj().T @ Q
    M = Dm + Pp
    G = np.linalg.inv(M)
    Dpp = np.eye(4) - Q @ G @ Q.conj().T
    Dc = 2 * Dpp
    epc = CHIR @ (2 * Dc - np.eye(4))
    W = Q.conj().T @ ((np.eye(4) + epc) / 2) @ Q + (np.eye(n) + chi) / 2 @ (np.eye(n) - Pp)
    Pf = (np.eye(n) + E) / 2
    return dict(P=P, q=q, Q=Q, E=E, D=Dm, chi=chi, Pp=Pp, M=M, Dc=Dc, epc=epc, W=W, Pf=Pf, hmin=hmin)


def delta(k):
    B = blocks(k)
    return np.linalg.norm(B['Pf'] - B['W'], 2)


def full(k, with_x0=True):
    B = blocks(k); n = 324
    r = {"k": [float(x) for x in k]}
    r["|sum|q|^2-1|"] = float(abs(np.sum(np.abs(B['q']) ** 2) - 1))
    r["delta=||Pf-W||"] = float(np.linalg.norm(B['Pf'] - B['W'], 2))
    XK = B['W'] @ B['Pf'] + (np.eye(n) - B['W']) @ (np.eye(n) - B['Pf'])
    r["sigma_min(X_K)"] = float(np.linalg.svd(XK, compute_uv=False)[-1])
    r["sqrt(1-delta^2)"] = float(math.sqrt(max(0.0, 1 - r["delta=||Pf-W||"] ** 2)))
    if np.linalg.norm(k) > 1e-12:
        r["||eps''-eps_form||"] = float(np.linalg.norm(B['epc'] - eps_form(k), 2))
    r["||Dc+Dc*-2Dc*Dc||"] = float(np.linalg.norm(B['Dc'] + B['Dc'].conj().T - 2 * B['Dc'].conj().T @ B['Dc'], 2))
    r["s_c=sigma_min(Dc)"] = float(np.linalg.svd(B['Dc'], compute_uv=False)[-1])
    r["s_f=sigma_min(D)"] = float(np.linalg.svd(B['D'], compute_uv=False)[-1])
    if with_x0:
        Df = B['Q'].conj().T @ B['Dc'] @ B['Q'] + np.eye(n) - B['Pp']
        X0 = Df.conj().T @ B['D']
        ew = B['Q'].conj().T @ B['epc'] @ B['Q'] + B['chi'] @ (np.eye(n) - B['Pp'])
        r["||X0 eps - epsW X0||"] = float(np.linalg.norm(X0 @ B['E'] - ew @ X0, 2))
        sv = np.linalg.svd(X0, compute_uv=False)
        r["||X0||"] = float(sv[0]); r["sigma_min(X0)"] = float(sv[-1])
        r["s_f*min(s_c,1)"] = r["s_f=sigma_min(D)"] * min(r["s_c=sigma_min(Dc)"], 1.0)
    return r


def main():
    T0 = time.time()
    npts = int(sys.argv[1]) if len(sys.argv) > 1 else 13
    xs = np.linspace(0, np.pi, npts)
    grid = [k for k in itertools.combinations_with_replacement(range(npts), 4)]
    vals = []
    for idx in grid:
        k = xs[list(idx)]
        vals.append((delta(k), tuple(float(x) for x in k)))
    vals.sort(reverse=True)
    out = {"npts": npts, "grid_points": len(grid), "top5_grid": vals[:5]}
    # local maximization from the top 5 (box [0,pi]^4)
    best = []
    for d0, k0 in vals[:5]:
        res = minimize(lambda k: -delta(np.clip(k, 0, np.pi)), np.array(k0), method='Nelder-Mead',
                       options=dict(xatol=1e-6, fatol=1e-10, maxiter=1500))
        kk = np.clip(res.x, 0, np.pi); best.append((float(-res.fun), [float(x) for x in kk]))
    best.sort(reverse=True)
    out["local_max"] = best
    out["sup_delta_found"] = best[0][0]
    # detail at selected momenta
    sel = [best[0][1], [0, 0, 0, 0], [np.pi, 0, 0, 0], [np.pi] * 4, [0, 0, 0, np.pi / 3], [0, 0, 0, 0.05], [0.3, 0.2, 0.1, 0.05],
           [np.pi / 2, np.pi / 2, 0, 0]]
    out["detail"] = []
    for k in sel:
        r = full(np.array(k, float), with_x0=(np.linalg.norm(k) > 1e-12))
        out["detail"].append(r)
    # small-k scaling of sigma_min(X0) vs s_f (volume dependence)
    out["small_k"] = []
    for t in (0.4, 0.2, 0.1, 0.05, 0.025):
        r = full(np.array([0, 0, 0, t]))
        out["small_k"].append({"k4": t, "sigma_min(X0)": r["sigma_min(X0)"], "s_f": r["s_f=sigma_min(D)"], "s_c": r["s_c=sigma_min(Dc)"],
                               "delta": r["delta=||Pf-W||"], "sigma_min(X_K)": r["sigma_min(X_K)"]})
    # sign choice sigma=-1 on the complement, for comparison (grid max only)
    out["time_s"] = time.time() - T0
    json.dump(out, open('free_out_%d.json' % npts, 'w'), indent=1)
    print(json.dumps(out, indent=1))


if __name__ == "__main__":
    main()
