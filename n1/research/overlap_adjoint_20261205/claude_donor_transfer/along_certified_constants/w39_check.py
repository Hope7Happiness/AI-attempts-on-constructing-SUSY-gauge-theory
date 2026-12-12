"""W39 checks (float64 comparisons; not part of any bound).
usage: python3 -I w39_check.py ROUTE_DIR [out.json]
 (a) point enclosures of v_b (w39_cert, v-form) contain W30 v_direct (along_all_levels/w30_sym.py), b = 1, 3;
 (b) lambda_min(Re X_K(k)) of W30 `dense` at the (2.7) maximisers k_* and random k vs w39_cert point test
     (certified for mu = lambda - 1e-6, not certified for mu = lambda + 1e-6);
 (c) (C.2): lambda_min(Re X_K) = 1/(1 + ||H_b||^2) with W30 H_b;
 (d) (C.1): ||H_b(k)|| under the 384 signed permutations of k (b = 1, 3), 4 random k.
"""
import os, sys, json, itertools
sys.dont_write_bytecode = True
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
ROUTE = os.path.abspath(sys.argv[1])
OUT = sys.argv[2] if len(sys.argv) > 2 else os.path.join(HERE, "check.json")
sys.argv = [sys.argv[0], ROUTE]
sys.path.insert(0, HERE)
sys.path.insert(0, os.path.join(ROUTE, "along_all_levels"))
import w39_cert as W                                              # noqa: E402
import w30_sym as S                                               # noqa: E402

rng = np.random.default_rng(20261205)
KSTAR = {1: [0.3355, 0.3355, 0.3355, np.pi], 3: [0.4152, 0.4152, 0.4152, np.pi]}
res = {}
for b in (1, 3):
    lev = W.Level(b); L30 = S.Level(b)
    # (a)
    ks = np.sort(rng.uniform(0, np.pi, (6, 4)), 1)
    P = (ks[:, None, :] + 2 * np.pi * W.LS[None]) / 3.
    v30 = S.v_direct(P.reshape(-1, 4), b).reshape(P.shape)
    Pa = [W.const(W.R(P[..., m])) for m in range(4)]
    Aa, ws, g0, r = lev.symbol(Pa)
    _, _, v = W.alpha_beta(Aa, ws, g0, r)
    inside = all(bool(np.all((v[m].v.l <= v30[..., m]) & (v30[..., m] <= v[m].v.u))) for m in range(4))
    wid = max(float(np.max(v[m].v.u - v[m].v.l)) for m in range(4))
    # (b), (c)
    kk = [np.array(KSTAR[b])] + list(np.sort(rng.uniform(0, np.pi, (5, 4)), 1))
    rows = []
    for k in kk:
        A30 = L30.alias_from_k(k[None]); d = S.dense(A30, 0)
        X = d["XK"]; lam = float(np.linalg.eigvalsh(0.5 * (X + X.conj().T)).min())
        H = 0.5 * (d["H"] + d["H"].conj().T); nH = float(np.max(np.abs(np.linalg.eigvalsh(H))))
        t1 = bool(W.box_test(lev, lam - 1e-6, k[None].copy(), k[None].copy())[0][0])
        t2 = bool(W.box_test(lev, lam + 1e-6, k[None].copy(), k[None].copy())[0][0])
        rows.append({"k": list(map(float, k)), "lambda_min(Re X_K)": lam, "1/(1+||H||^2)": 1 / (1 + nH ** 2),
                     "cert(lam-1e-6)": t1, "cert(lam+1e-6)": t2})
    # (d)
    dev = 0.
    for k in np.sort(rng.uniform(0, np.pi, (4, 4)), 1):
        base = None
        for perm in itertools.permutations(range(4)):
            for sg in itertools.product((1, -1), repeat=4):
                kp = np.array(sg) * k[list(perm)]
                d = S.dense(L30.alias_from_k(kp[None]), 0)
                n = float(np.max(np.abs(np.linalg.eigvalsh(0.5 * (d["H"] + d["H"].conj().T)))))
                base = n if base is None else base
                dev = max(dev, abs(n - base))
    res[str(b)] = {"(a) v30 inside enclosure": inside, "(a) max enclosure width": wid, "(b,c)": rows,
                   "(d) max | ||H(sk)|| - ||H(k)|| |": dev}
    print(b, json.dumps(res[str(b)]), flush=True)
json.dump(res, open(OUT, "w"), indent=1)
