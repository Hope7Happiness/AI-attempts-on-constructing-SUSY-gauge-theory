"""W32 numeric checks (float64, numpy, seed fixed). usage: python3 -I w32_check.py <route folder> -> check_out.json (cwd)
(A) Theorem P: Clad(P_f,W,1,1,pine), Clad(1-P_f,1-W,1,1,pine_n), Clad.cave / Clad.sprint forms, (1.19).
(B) Theorem S2: F(I), |I|=6: X=(1-P)AP, X^2=0, UnitR(dG(X)), conjugation, Gamma(1+X), graph formula.
(C) Theorem M: block-diagonal unitary U, U*PU=cutM(lows), U*chi U=lobe pattern, U*W_u U=cutM(reefS u)+desk f(Pi_c^u).
The route folder argument is only hashed (provenance)."""
import sys, os, json, hashlib, itertools, math
import numpy as np
route = sys.argv[1]
sha = {f: hashlib.sha256(open(os.path.join(route, f), "rb").read()).hexdigest()
       for f in ["along_all_levels.md", "along_transfer.md", "majorana_fock_and_projector.md", "centre_anchored_block.md"]}
rng = np.random.default_rng(20261205)
H = lambda A: A.conj().T
nrm = lambda A: float(np.max(np.abs(A))) if A.size else 0.0
def herm(n): A = rng.normal(size=(n, n)) + 1j * rng.normal(size=(n, n)); return (A + H(A)) / 2
def proj(n, r):
    Q, _ = np.linalg.qr(rng.normal(size=(n, n)) + 1j * rng.normal(size=(n, n))); return Q[:, :r] @ H(Q[:, :r])
def expi(Hm, t):
    w, V = np.linalg.eigh(Hm); return V @ np.diag(np.exp(1j * t * w)) @ H(V)
out = {"route_sha256": sha}

# (A)
n, r = 12, 6; I = np.eye(n)
Pf = proj(n, r); V = expi(herm(n), 0.15); Wp = V @ Pf @ H(V)
XK = Wp @ Pf + (I - Wp) @ (I - Pf); XKi = np.linalg.inv(XK)
pine = Pf @ XKi @ Wp; pine_n = (I - Pf) @ XKi @ (I - Wp); lake = XK @ Pf
Lp = (I - Wp) @ pine                                   # laneP(W,1,pine) = prism(1)
A = {
 "delta=||P_f-W||": float(np.linalg.norm(Pf - Wp, 2)),
 "pine=XK^-1 W": nrm(pine - XKi @ Wp), "pine=P_f XK^-1": nrm(pine - Pf @ XKi),
 "lake=W XK": nrm(lake - Wp @ XK), "pine lake=P_f": nrm(pine @ lake - Pf), "lake pine=W": nrm(lake @ pine - Wp),
 "Clad.left": nrm(pine @ (Wp @ Pf) - Pf), "Clad.right": nrm(Wp @ Pf @ pine - Wp),
 "Clad.tray": nrm(Pf @ pine - pine), "Clad.stem": nrm(pine @ Wp - pine),
 "Clad_neg.left": nrm(pine_n @ ((I - Wp) @ (I - Pf)) - (I - Pf)), "Clad_neg.right": nrm((I - Wp) @ (I - Pf) @ pine_n - (I - Wp)),
 "Clad_neg.tray": nrm((I - Pf) @ pine_n - pine_n), "Clad_neg.stem": nrm(pine_n @ (I - Wp) - pine_n),
 "cave: W(1+L*)P_f=pine*": nrm(Wp @ (I + H(Lp)) @ Pf - H(pine)),
 "sprint: (1-W)(1-L)(1-P_f)=pine_n*": nrm((I - Wp) @ (I - Lp) @ (I - Pf) - H(pine_n)),
}
out["A_theorem_P"] = A

# (B) Fock, Jordan-Wigner, |I| = 6
m = 6; D = 2 ** m
def ann(i):
    Z = np.diag([1., -1.]); a = np.array([[0., 1.], [0., 0.]]); ops = [Z] * i + [a] + [np.eye(2)] * (m - i - 1)
    M = np.array([[1.]])
    for o in ops: M = np.kron(M, o)
    return M.astype(complex)
a = [ann(i) for i in range(m)]; ad = [H(x) for x in a]
vac = np.zeros(D, complex); vac[0] = 1.0
assert nrm(a[0] @ ad[1] + ad[1] @ a[0]) < 1e-14 and nrm(a[2] @ ad[2] + ad[2] @ a[2] - np.eye(D)) < 1e-14
def adag(v): return sum(v[i] * ad[i] for i in range(m))
P = proj(m, 3); Am = rng.normal(size=(m, m)) + 1j * rng.normal(size=(m, m)); Im = np.eye(m)
X = (Im - P) @ Am @ P
Ah = sum(X[i, j] * ad[i] @ a[j] for i in range(m) for j in range(m))
def comm(x, y): return x @ y - y @ x
pw = [np.eye(D, dtype=complex)]
for k in range(m + 1): pw.append(pw[-1] @ Ah)
eA = sum(pw[k] / math.factorial(k) for k in range(m + 1)); emA = sum((-1) ** k * pw[k] / math.factorial(k) for k in range(m + 1))
w, U3 = np.linalg.eigh(P); u = U3[:, w > 0.5]
Om = adag(u[:, 0]) @ adag(u[:, 1]) @ adag(u[:, 2]) @ vac
G = (Im + X) @ u; Om2 = adag(G[:, 0]) @ adag(G[:, 1]) @ adag(G[:, 2]) @ vac
# Gamma(1+X) on basis kets |s> = a^dag_{s1}..a^dag_{sk}|0>, s1<..<sk
Gam = np.zeros((D, D), complex)
for k in range(m + 1):
    for s in itertools.combinations(range(m), k):
        ket = vac.copy(); src = vac.copy()
        for i in reversed(s): src = ad[i] @ src; ket = adag((Im + X)[:, i]) @ ket
        Gam[:, int(np.argmax(np.abs(src)))] = ket * np.conj(src[int(np.argmax(np.abs(src)))])
B = {
 "X^2": nrm(X @ X), "P X": nrm(P @ X), "X P - X": nrm(X @ P - X),
 "[A,a^dag_k]-a^dag(Xe_k)": max(nrm(comm(Ah, ad[k]) - adag(X[:, k])) for k in range(m)),
 "[A,a_k]+sum_j X_kj a_j": max(nrm(comm(Ah, a[k]) + sum(X[k, j] * a[j] for j in range(m))) for k in range(m)),
 "stall (double commutators)": max(max(nrm(comm(Ah, comm(Ah, ad[k]))), nrm(comm(Ah, comm(Ah, a[k])))) for k in range(m)),
 "A^(|I|+1)": nrm(pw[m + 1]), "A^(rank P+1)": nrm(pw[4]),
 "e^A a^dag_k e^-A - a^dag((1+X)e_k)": max(nrm(eA @ ad[k] @ emA - adag((Im + X)[:, k])) for k in range(m)),
 "e^A a_k e^-A - sum_j (1-X)_kj a_j": max(nrm(eA @ a[k] @ emA - sum((Im - X)[k, j] * a[j] for j in range(m))) for k in range(m)),
 "e^A - Gamma(1+X)": nrm(eA - Gam),
 "graph: e^A Omega_P - Slater((1+X)u)": nrm(eA @ Om - Om2),
 "graph: |e^A Omega_P|^2 - det(1+u*X*Xu)": abs(np.vdot(eA @ Om, eA @ Om).real - np.linalg.det(np.eye(3) + H(X @ u) @ (X @ u)).real),
 "det(1+u*X*Xu)": float(np.linalg.det(np.eye(3) + H(X @ u) @ (X @ u)).real),
}
out["B_theorem_S2"] = B

# (C) two blocks x two sites x 4 spins; coarse: two blocks x 4 spins
chi4 = np.diag([1., 1., -1., -1.]); nb, ns = 2, 2; nf, nc = nb * ns * 4, nb * 4
fidx = lambda X_, x, s: (X_ * ns + x) * 4 + s; cidx = lambda X_, s: X_ * 4 + s
chi = np.kron(np.eye(nb * ns), chi4).astype(complex)
Q = np.zeros((nc, nf), complex)
for X_ in range(nb):
    al = rng.normal(size=ns) + 1j * rng.normal(size=ns); al /= np.linalg.norm(al)
    for x in range(ns):
        for s in range(4): Q[cidx(X_, s), fidx(X_, x, s)] = al[x]
chic = np.kron(np.eye(nb), chi4).astype(complex)
P = H(Q) @ Q; If = np.eye(nf)
lows = [fidx(X_, 0, s) for X_ in range(nb) for s in range(4)]
f = {cidx(X_, s): fidx(X_, 0, s) for X_ in range(nb) for s in range(4)}
Uu = np.zeros((nf, nf), complex)
for k, i in f.items(): Uu[:, i] = H(Q)[:, k]
for X_ in range(nb):
    blk = [fidx(X_, x, s) for x in range(ns) for s in range(4)]
    for sgn, spins in ((1, [0, 1]), (-1, [2, 3])):
        Mb = (((If + sgn * chi) / 2) @ (If - P))[np.ix_(blk, blk)]
        w, Vb = np.linalg.eigh((Mb + H(Mb)) / 2); Vb = Vb[:, w > 0.5]
        targets = [fidx(X_, x, s) for x in range(1, ns) for s in spins]
        for c_, t in enumerate(targets):
            col = np.zeros(nf, complex); col[blk] = Vb[:, c_]; Uu[:, t] = col
epsc = proj(nc, 4) * 2 - np.eye(nc); Pic = (np.eye(nc) + epsc) / 2
res = {"QQ^dag-1": nrm(Q @ H(Q) - np.eye(nc)), "Q chi - chi' Q": nrm(Q @ chi - chic @ Q), "U unitary": nrm(H(Uu) @ Uu - If)}
blockdiag = max(abs(Uu[i, j]) for i in range(nf) for j in range(nf) if i // (ns * 4) != j // (ns * 4))
res["U block-diagonal (off-block max)"] = float(blockdiag)
cut = lambda S: np.diag([1. if i in S else 0. for i in range(nf)]).astype(complex)
res["U*PU-cutM(lows)"] = nrm(H(Uu) @ P @ Uu - cut(lows))
res["U*chi U-chi"] = nrm(H(Uu) @ chi @ Uu - chi)
for u_, Pc in ((True, Pic), (False, np.eye(nc) - Pic)):
    sg = 1 if u_ else -1
    Wu = H(Q) @ Pc @ Q + ((If + sg * chi) / 2) @ (If - P)
    reef = [i for i in range(nf) if i not in lows and abs(((If + sg * chi) / 2)[i, i] - 1) < 1e-12]
    desk = np.zeros((nf, nf), complex)
    for k, i in f.items():
        for l, j in f.items(): desk[i, j] = Pc[k, l]
    res[f"U*W_{u_}U-(cutM(reefS)+desk f Pi_c)"] = nrm(H(Uu) @ Wu @ Uu - (cut(reef) + desk))
    res[f"Deck: lows cap reefS ({u_})"] = len(set(lows) & set(reef))
out["C_theorem_M"] = res
assert all(np.isfinite(Z).all() for Z in [XK, XKi, Ah, eA, emA, Gam, Uu, Om, Om2])
out["finite_asserted"] = True
json.dump(out, open("check_out.json", "w"), indent=1)
print(json.dumps(out, indent=1))
