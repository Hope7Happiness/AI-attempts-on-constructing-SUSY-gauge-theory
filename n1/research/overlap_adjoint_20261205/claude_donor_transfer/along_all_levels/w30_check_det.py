"""W30 (Issue #305, adjoint_overlap, C15 'coarse-level gaps', route `massive`).  Float64 check of (2.5)-(2.6) of along_all_levels.md:
  det X_K(k) = prod_l (1+v_l^2)^{-2} (1+v_c^2/t)^4 (1+v_c^2)^{-2}          (k not in 2 pi Z^4)
  k -> 0: ||H_b(k)|| bounded, det X_K(k) -> prod_{l != 0} (1+v_b(2 pi l/3)^2)^{-2},  c_b(p_0) -> -chi.
usage: python3 -B w30_check_det.py b      (b in 1,3,9,27,81,0)
"""
import os
for _v in ("OPENBLAS_NUM_THREADS", "OMP_NUM_THREADS", "VECLIB_MAXIMUM_THREADS"):
    os.environ[_v] = "1"
import sys, json, time, math
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import numpy as np
import warnings
warnings.filterwarnings('ignore', message='.*encountered in matmul')
import w30_sym as S


def main():
    t0 = time.time()
    b = int(sys.argv[1]); LV = S.Level(b)
    rng = np.random.default_rng(20261205 + 300)
    pts = [[0.33554, 0.33554, 0.33554, np.pi], [0.1, 0.2, 0.3, 0.4], [np.pi, 0, 0, 0], [0, 0, 0, 2.78]] + list(rng.uniform(-np.pi, np.pi, size=(4, 4)))
    dirs = [np.array([0, 0, 0, 1.0]), np.array([0.3, -0.5, 0.7, 0.4])]
    dirs = [d / np.linalg.norm(d) for d in dirs]
    small = [s * d for d in dirs for s in (1e-1, 1e-2, 1e-3, 1e-4)]
    K = np.array(pts + small, float)
    A = LV.alias_from_k(K)
    # k = 0 limit value: prod_{l != 0} (1 + v_b(2 pi l/3)^2)^{-2}
    A0 = LV.alias_from_k(np.array([[1e-9, 0, 0, 0]]))
    v0 = A0['v'][0]
    lim = float(np.prod((1 + np.sum(v0[1:] ** 2, -1)) ** -2.0))
    rows = []
    for i in range(len(K)):
        d = S.dense(A, i)
        sgn, ld = np.linalg.slogdet(d['XK'])
        v = A['v'][i]; vv = A['vv'][i]; t = LV.t
        ldf = float(np.sum(-2 * np.log1p(np.sum(v * v, -1))) + 4 * np.log1p(vv / t) - 2 * np.log1p(vv))
        H = d['H']; hn = float(np.max(np.abs(np.linalg.eigvalsh(0.5 * (H + H.conj().T)))))
        r = {"k": [float(x) for x in K[i]], "|k|": float(np.linalg.norm(K[i])), "|log|det X_K| - log formula|": abs(float(ld) - ldf),
             "det X_K": float(np.exp(ld)), "phase(det)": complex(sgn).__repr__(), "||H_b||": hn,
             "||c_b(p_0)+chi||": float(np.linalg.norm(d['E'][:4, :4] + S.CHIR, 2)), "|v_0|": float(np.linalg.norm(v[0]))}
        rows.append(r)
    out = {"b": b, "t": LV.t, "KT": LV.KT, "det_limit_k->0": lim, "rows": rows,
           "max |log|det|-formula| (k != 0)": max(r["|log|det X_K| - log formula|"] for r in rows),
           "max ||H_b|| on |k|<=0.1": max(r["||H_b||"] for r in rows if r["|k|"] <= 0.1 + 1e-12),
           "time_s": time.time() - t0}
    print(json.dumps({k: v for k, v in out.items() if k != "rows"}), flush=True)
    for r in rows:
        print(" |k|=%.1e det=%.6e lim=%.6e |H|=%.6f |c_b(p0)+chi|=%.2e dlog=%.1e" % (
            r["|k|"], r["det X_K"], lim, r["||H_b||"], r["||c_b(p_0)+chi||"], r["|log|det X_K| - log formula|"]))
    json.dump(out, open(os.path.join(HERE, "det_b%d.json" % b), "w"), indent=1)


if __name__ == "__main__":
    main()
