"""W37 numeric check (float64, numpy, seeds fixed). usage: python3 -I -B w37_check.py <route folder> -> check_out.json (cwd)
Lemma G (route analogue of Urn.clear_s at V=1, ticket=1): P=P_f, Q=W star projections, X=QP+(1-Q)(1-P) invertible,
K=pine=P X^-1=X^-1 Q, L=laneP(Q,1,K)=(1-Q)K:
 (G0) Q K=Q, X^-1 Q P=P;  (G1') (1+L)Q=K;  (G1) Q(1+L)^*(1-P)=0;  (G2') (1-L)P=QP;  (G2) (1-Q)(1-L)P=0;
 cave form Q(1+L)^*P=K^* (W32 (P4)); Clad fields of Clad(P,Q,1,1,K).
The route folder argument is only hashed (provenance)."""
import sys, os, json, hashlib
import numpy as np
route = sys.argv[1]
sha = {f: hashlib.sha256(open(os.path.join(route, f), "rb").read()).hexdigest()
       for f in ["along_consumers.md", "along_all_levels.md", "along_levels_uniform.md"]}
H = lambda A: A.conj().T
nrm = lambda A: float(np.max(np.abs(A)))
out = {"route_sha256": sha, "cases": []}
worst = 0.0
for seed, n, r, t in [(20261205, 12, 6, 0.15), (1, 16, 5, 0.6), (2, 20, 10, 1.0), (3, 9, 4, 1.4)]:
    rng = np.random.default_rng(seed); I = np.eye(n)
    def proj(k):
        Qm, _ = np.linalg.qr(rng.normal(size=(n, n)) + 1j * rng.normal(size=(n, n))); return Qm[:, :k] @ H(Qm[:, :k])
    A = rng.normal(size=(n, n)) + 1j * rng.normal(size=(n, n)); Hm = (A + H(A)) / 2
    w, V = np.linalg.eigh(Hm); U = V @ np.diag(np.exp(1j * t * w)) @ H(V)
    P = proj(r); Q = U @ P @ H(U)
    X = Q @ P + (I - Q) @ (I - P); Xi = np.linalg.inv(X)
    K = P @ Xi; L = (I - Q) @ K
    c = {"seed": seed, "n": n, "rank": r, "delta=||P-Q||": float(np.linalg.norm(P - Q, 2)),
         "K=X^-1 Q": nrm(K - Xi @ Q),
         "Clad.left K Q P=P": nrm(K @ Q @ P - P), "Clad.right Q P K=Q": nrm(Q @ P @ K - Q),
         "Clad.tray P K=K": nrm(P @ K - K), "Clad.stem K Q=K": nrm(K @ Q - K),
         "G0 Q K=Q": nrm(Q @ K - Q), "G0 X^-1 Q P=P": nrm(Xi @ Q @ P - P),
         "G1' (1+L)Q=K": nrm((I + L) @ Q - K), "G1 Q(1+L)^*(1-P)=0": nrm(Q @ H(I + L) @ (I - P)),
         "G2' (1-L)P=QP": nrm((I - L) @ P - Q @ P), "G2 (1-Q)(1-L)P=0": nrm((I - Q) @ (I - L) @ P),
         "cave Q(1+L)^*P=K^*": nrm(Q @ H(I + L) @ P - H(K)),
         "clear_s true: Q(1+L)^* = Q(1+L)^* P": nrm(Q @ H(I + L) - Q @ H(I + L) @ P),
         "clear_s false: (1-Q)(1-L) = (1-Q)(1-L)(1-P)": nrm((I - Q) @ (I - L) - (I - Q) @ (I - L) @ (I - P))}
    worst = max(worst, max(v for k, v in c.items() if k not in ("seed", "n", "rank", "delta=||P-Q||")))
    out["cases"].append(c)
out["max_residual"] = worst
json.dump(out, open("check_out.json", "w"), indent=1)
print("max residual", worst, "deltas", [c["delta=||P-Q||"] for c in out["cases"]])
