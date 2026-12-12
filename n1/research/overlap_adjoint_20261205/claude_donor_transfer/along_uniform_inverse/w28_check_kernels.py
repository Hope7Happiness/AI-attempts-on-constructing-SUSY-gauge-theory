"""W28: checks of the kernel forms of w28_kernels2.py (float64).
(1) forms (d, alpha, beta) of b, bdag, xK, w, s, c, c2 vs dense 324x324 symbols from W27 w27_free.blocks at 6 real k:
    xK <-> W Pf + (1-W)(1-Pf), w <-> 2W-1, s <-> 2Pf-1, b <-> X_K^{-1}, bdag <-> X_K^{-1 dag}, c <-> b^dag b, c2 <-> (b^dag b)^2.
(2) w28_kernels.py (all 81 offsets, full fine FFT) vs w28_kernels2.py (5 representative offsets) at Nc=4: R, Msig, Schur, Pi.
"""
import os, sys, json
HERE = os.path.dirname(os.path.abspath(__file__))
R = os.path.join(HERE, "..") if os.path.isdir(os.path.join(HERE, "..", "along_transfer")) else os.path.join(HERE, "route")
sys.path.insert(0, HERE)
sys.path.insert(0, os.path.join(R, "along_transfer"))
import numpy as np
import w28_kernels2 as K2
import w27_free as W27

rng = np.random.default_rng(2805)
ks = [np.array([0.33554, 0.33554, 0.33554, np.pi]), np.array([0.1, 0.2, 0.3, 0.4]), np.array([np.pi, 0, 0, 0.01])]
ks += [rng.uniform(-np.pi, np.pi, 4) for _ in range(3)]
out = {"forms_vs_dense": []}
n = 324
for k in ks:
    B = W27.blocks(k)
    XK = B['W'] @ B['Pf'] + (np.eye(n) - B['W']) @ (np.eye(n) - B['Pf'])
    b = np.linalg.inv(XK)
    ref = {"xK": XK, "w": 2 * B['W'] - np.eye(n), "s": 2 * B['Pf'] - np.eye(n), "b": b, "bdag": b.conj().T,
           "c": b.conj().T @ b, "c2": (b.conj().T @ b) @ (b.conj().T @ b)}
    r = {"k": [float(x) for x in k]}
    for nm, M in ref.items():
        _P, d, al, be = K2.forms(nm, k[None, :])
        F = np.zeros((n, n), complex)
        for l in range(81):
            F[4 * l:4 * l + 4, 4 * l:4 * l + 4] = d[0, l]
        A = al[0].reshape(n, -1); Bt = be[0].transpose(1, 0, 2).reshape(-1, n)
        F += A @ Bt
        r[nm] = float(np.linalg.norm(F - M, 2) / max(1.0, np.linalg.norm(M, 2)))
    out["forms_vs_dense"].append(r)
    print(json.dumps(r), flush=True)
out["max_rel_forms"] = max(v for r in out["forms_vs_dense"] for kk, v in r.items() if kk != "k")
o1 = json.load(open(os.path.join(HERE, "kernels_Nc4_4_4_4.json")))
o2 = json.load(open(os.path.join(HERE, "kernels2_Nc4.json")))
cmp = {}
for nm in ("b", "bdag", "xK", "xKdag", "w", "s"):
    r1 = o1["kernels"][nm]["R=max_o M0"]; r2 = o2["kernels"][nm]["R=max_o M0"]
    s1 = o1["kernels"][nm]["max_o Msig"]; s2 = max(v["Msig"] for v in o2["kernels"][nm]["reps"].values())
    cmp[nm] = {"R (kernels, kernels2)": [r1, r2], "max Msig": [s1, s2], "rel": max(abs(r1 - r2) / r1, abs(s1 - s2) / s1)}
for key in ("Pi(xK,b)", "Pi(w,s)"):
    p1 = o1[key]["Pi"] if isinstance(o1[key], dict) else o1[key]
    p2 = o2[key]["Pi"]
    cmp[key] = {"(kernels, kernels2)": [p1, p2], "rel": abs(p1 - p2) / p1}
out["kernels_vs_kernels2_Nc4"] = cmp
out["max_rel_kernels_vs_kernels2"] = max(v["rel"] for v in cmp.values())
print(json.dumps({k: v for k, v in out.items() if k != "forms_vs_dense"}, indent=1))
json.dump(out, open(os.path.join(HERE, "check_kernels_out.json"), "w"), indent=1)
