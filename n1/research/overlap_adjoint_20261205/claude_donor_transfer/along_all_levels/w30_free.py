"""W30 (Issue #305, adjoint_overlap, C15 'coarse-level gaps', route `massive`, all block factors).  Float64, not certified.
Free step level b -> 3b, dense 324x324 symbols at coarse momentum k (w30_sym.dense):
  (F1) composition [at (3.13)]: v_c = t sum_l |q_l|^2 v_b(p_l) vs direct v_{3b}(k);  D_c^{-1} = (1-t) + t Q D_b^{-1} Q^dag;
  (F2) X_K = (1 + eps_W c_b)/2 = D_b + Q^dag chi (D_c - 1) Q c_b;  X_K b_hat = 1;  b_hat = 1 + i H_b, H_b = H_b^*;  X_K normal;
  (F3) delta = ||P_f - W|| = ||c_b - eps_W||/2 = ||H_b||/(1+||H_b||^2)^{1/2},  sigma_min(X_K) = (1-delta^2)^{1/2};
  (F4) sup_k ||H_b(k)||: grid 0<=k1<=k2<=k3<=k4<=pi (step pi/12) + Nelder-Mead from the 5 largest grid values
       (search with alias cutoff KT_s = min(KT, 4) for b >= 27, final values and refinement with the full KT of w30_sym).
usage: python3 -B w30_free.py b      (b in 1,3,9,27,81,0)
"""
import os
for _v in ("OPENBLAS_NUM_THREADS", "OMP_NUM_THREADS", "VECLIB_MAXIMUM_THREADS"):
    os.environ[_v] = "1"
import sys, json, time, itertools, math
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import numpy as np
from scipy.optimize import minimize
import warnings
warnings.filterwarnings('ignore', message='.*encountered in matmul')
import w30_sym as S

nrm = lambda A: float(np.linalg.norm(A, 2))


def checks(LV, k, b3_direct=True):
    A = LV.alias_from_k(k)
    out = []
    for i in range(len(k)):
        d = S.dense(A, i)
        n = 324; I = np.eye(n)
        t = LV.t
        Dc_schur_inv = (1 - t) * S.I4 + t * d['Q'] @ d['Dinv'] @ d['Q'].conj().T
        XK2 = d['D'] + d['Q'].conj().T @ S.CHIR @ (d['Dc'] - S.I4) @ d['Q'] @ d['E']
        H = d['H']; hn = float(np.max(np.abs(np.linalg.eigvalsh(0.5 * (H + H.conj().T)))))
        sv = np.linalg.svd(d['XK'], compute_uv=False)
        delta = 0.5 * nrm(d['E'] - d['eW'])
        r = {"k": [float(x) for x in k[i]],
             "||Dc^-1 - [(1-t)+tQ Db^-1 Q^dag]||": nrm(np.linalg.inv(d['Dc']) - Dc_schur_inv),
             "||X_K - [D+Q^dag chi(Dc-1)Q c_b]||": nrm(d['XK'] - XK2),
             "||X_K b_hat - 1||": nrm(d['XK'] @ d['bhat'] - I),
             "||H_b - H_b^*||": nrm(H - H.conj().T),
             "||X_K X_K^* - X_K^* X_K||": nrm(d['XK'] @ d['XK'].conj().T - d['XK'].conj().T @ d['XK']),
             "||eps_W^2-1||": nrm(d['eW'] @ d['eW'] - I), "||c_b^2-1||": nrm(d['E'] @ d['E'] - I),
             "delta": delta, "||H_b||": hn, "||H||/sqrt(1+||H||^2)": hn / math.sqrt(1 + hn * hn),
             "sigma_min(X_K)": float(sv[-1]), "sqrt(1-delta^2)": math.sqrt(max(0.0, 1 - delta * delta)),
             "sup||b_hat(k)||=1/sigma_min": float(1 / sv[-1])}
        if b3_direct:
            b3 = 0 if LV.b == 0 else 3 * LV.b
            vd = S.v_direct(k[i:i + 1], b3, KT=(LV.KT if b3 in (0, 81, 243) else None))[0]
            r["|v_c - v_3b direct|"] = float(np.abs(A['vc'][i] - vd).max())
            r["|v_3b|"] = float(np.abs(vd).max())
        out.append(r)
    return out


def Hn(LV, k):
    A = LV.alias_from_k(np.atleast_2d(k))
    return S.Hb_norm(A, 0)


def main():
    t0 = time.time()
    b = int(sys.argv[1])
    LV = S.Level(b)
    out = {"b": b, "t": LV.t, "KT": LV.KT}
    kstar = np.array([0.33554, 0.33554, 0.33554, np.pi])
    rng = np.random.default_rng(20261205 + 30)
    pts = [kstar, [0.1, 0.2, 0.3, 0.4], [np.pi, 0, 0, 0], [np.pi] * 4, [0, 0, 0, 0.05], [np.pi / 2, np.pi / 2, 0, 0],
           [1e-3, 0, 0, 0]] + list(rng.uniform(-np.pi, np.pi, size=(3, 4)))
    pts = np.array(pts, float)
    out["checks"] = checks(LV, pts, b3_direct=(b in (1, 3, 9, 81, 0)))   # b=81, inf: v_3b direct with KT=13 (b=inf: fixed point v_c = v_inf)
    if b == 27:
        out["checks_v81_exact"] = checks(LV, pts[:2], b3_direct=False)
        A = LV.alias_from_k(pts[:2])
        vd = S.v_direct(pts[:2], 81, KT=None)
        out["|v_c - v_81 exact|"] = float(np.abs(A['vc'] - vd).max()); out["|v_81|"] = float(np.abs(vd).max())
    print("checks done t=%.1f" % (time.time() - t0), flush=True)
    mx = {key: max(r[key] for r in out["checks"]) for key in out["checks"][0] if key.startswith("||") or key.startswith("|v")}
    out["checks_max"] = mx
    print(json.dumps(mx), flush=True)
    # symmetry of ||H_b|| under signed permutations
    kr = rng.uniform(-np.pi, np.pi, size=4); h0 = Hn(LV, kr); dev = 0.0
    for _ in range(4):
        perm = rng.permutation(4); sg = rng.choice([-1, 1], size=4)
        dev = max(dev, abs(Hn(LV, sg * kr[perm]) - h0))
    out["symmetry_dev"] = dev
    # sup search
    LVs = S.Level(b, KT=(min(LV.KT, 4) if LV.KT is not None else (4 if b >= 27 else None)))
    g1 = np.arange(13) * np.pi / 12; g1[0] = 1e-3                      # k = 0: p_0 = 0 (v_b singular, b_hat continuous)
    grid = np.array([c for c in itertools.combinations_with_replacement(g1, 4)])
    vals = np.zeros(len(grid))
    B = 20
    for i in range(0, len(grid), B):
        A = LVs.alias_from_k(grid[i:i + B])
        for j in range(len(grid[i:i + B])):
            vals[i + j] = S.Hb_norm(A, j)
    print("grid done t=%.1f max %.6f" % (time.time() - t0, vals.max()), flush=True)
    top = np.argsort(vals)[::-1][:5]
    out["grid_top"] = [{"k": [float(x) for x in grid[i]], "||H||": float(vals[i])} for i in top]
    best = []
    for i in top:
        res = minimize(lambda x: -Hn(LVs, x), grid[i], method='Nelder-Mead', options={'xatol': 1e-6, 'fatol': 1e-10, 'maxiter': 400})
        best.append((-res.fun, res.x))
    best.sort(key=lambda z: -z[0])
    out["NM_search"] = [{"k": [float(x) for x in kk], "||H|| (search KT)": float(h)} for h, kk in best]
    # refine top 2 with full KT
    fin = []
    for h, kk in best[:2]:
        if LVs.KT != LV.KT:
            res = minimize(lambda x: -Hn(LV, x), kk, method='Nelder-Mead', options={'xatol': 1e-5, 'fatol': 1e-9, 'maxiter': 80})
            fin.append((-res.fun, res.x))
        else:
            fin.append((h, kk))
    fin.sort(key=lambda z: -z[0])
    hs, ks = fin[0]
    out["sup"] = {"k_*": [float(x) for x in ks], "sup||H_b||": float(hs), "sup||b_hat||": math.sqrt(1 + hs * hs),
                  "delta_free": hs / math.sqrt(1 + hs * hs), "min sigma_min(X_K)": 1 / math.sqrt(1 + hs * hs)}
    out["time_s"] = time.time() - t0
    print(json.dumps(out["sup"]), flush=True)
    json.dump(out, open(os.path.join(HERE, "free_b%d.json" % b), "w"), indent=1)
    print("done %.1f" % out["time_s"])


if __name__ == "__main__":
    main()
