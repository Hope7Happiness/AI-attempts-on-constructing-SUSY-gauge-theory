"""W28: float check of the exact free-symbol identities (2.1)-(2.6) of along_uniform_inverse.md against W27 w27_free.blocks.
X_K = D + Q^dag chir (Dc-1) Q E ;  Dc = (1 - i v.g)^{-1} ;  b = X_K^{-1} = 1 + i H_b, H_b Hermitian ;
det X_K = prod_l det D(p_l) (1+2v^2)^4/(1+v^2)^2 ;  delta = ||H_b||/sqrt(1+||H_b||^2) ;  X_K normal."""
import os, sys, json, math
HERE = os.path.dirname(os.path.abspath(__file__))
R = os.path.join(HERE, "..") if os.path.isdir(os.path.join(HERE, "..", "along_transfer")) else os.path.join(HERE, "route")
sys.path.insert(0, HERE)
sys.path.insert(0, os.path.join(R, "along_transfer"))
import numpy as np
import w28_sym as S
import w27_free as W27

rng = np.random.default_rng(28)
ks = [np.array(x, float) for x in ([0.33554, 0.33554, 0.33554, np.pi], [0.1, 0.2, 0.3, 0.4], [np.pi, 0, 0, 0],
                                    [np.pi] * 4, [0, 0, 0, 0.05], [0.3, 0.2, 0.1, 0.05], [np.pi / 2, np.pi / 2, 0, 0], [1e-3, 0, 0, 0])]
ks += [rng.uniform(-np.pi, np.pi, 4) for _ in range(6)]
out = []
for k in ks:
    B = W27.blocks(k)
    n = 324
    XK = B['W'] @ B['Pf'] + (np.eye(n) - B['W']) @ (np.eye(n) - B['Pf'])
    H, aux = S.Hb(k)
    v = aux['v']
    Dc_form = np.linalg.inv(S.I4 - 1j * S.slash(v))
    chi = B['chi']
    Xstr = B['D'] + B['Q'].conj().T @ S.CHIR @ (B['Dc'] - np.eye(4)) @ B['Q'] @ B['E']
    binv = np.linalg.inv(XK)
    bform = np.eye(n) + 1j * H
    sv = np.linalg.svd(XK, compute_uv=False)
    nH = np.linalg.norm(H, 2)
    A = aux['A']
    detD = np.prod([((A['rho'][l] + A['a'][l]) / (2 * A['rho'][l])) ** 2 for l in range(81)])
    vv = float(np.real(v @ v))
    sgn, logdet = np.linalg.slogdet(XK)
    r = {"k": [float(x) for x in k],
         "||Dc - (1-iv.g)^-1||": float(np.linalg.norm(B['Dc'] - Dc_form, 2)),
         "||X_K - [D+Q^dag chi(Dc-1)Q E]||": float(np.linalg.norm(XK - Xstr, 2)),
         "||X_K^-1 - (1+iH_b)||": float(np.linalg.norm(binv - bform, 2)),
         "||H_b-H_b^dag||": float(np.linalg.norm(H - H.conj().T, 2)),
         "||X_K X_K^dag - X_K^dag X_K||": float(np.linalg.norm(XK @ XK.conj().T - XK.conj().T @ XK, 2)),
         "delta(W27)": float(W27.delta(k)), "||H_b||/sqrt(1+||H_b||^2)": float(nH / math.sqrt(1 + nH * nH)),
         "||H_b||": float(nH), "1/sigma_min(X_K)": float(1 / sv[-1]), "sqrt(1+||H_b||^2)": float(math.sqrt(1 + nH * nH)),
         "sigma_max(X_K)": float(sv[0]),
         "log|det X_K| - log(prod detD (1+2v2)^4/(1+v2)^2)": float(logdet - math.log(abs(detD * (1 + 2 * vv) ** 4 / (1 + vv) ** 2)))}
    out.append(r)
    print(json.dumps(r), flush=True)
mx = {key: max(abs(r[key]) for r in out) for key in out[0] if key.startswith("||") or key.startswith("log")}
mx["max |delta(W27) - ||H_b||/sqrt(1+||H_b||^2)|"] = max(abs(r["delta(W27)"] - r["||H_b||/sqrt(1+||H_b||^2)"]) for r in out)
mx["max |1/sigma_min - sqrt(1+||H_b||^2)|"] = max(abs(r["1/sigma_min(X_K)"] - r["sqrt(1+||H_b||^2)"]) for r in out)
print(json.dumps({"max": mx}, indent=1))
json.dump({"points": out, "max": mx}, open(os.path.join(HERE, "check_sym_out.json"), "w"), indent=1)
