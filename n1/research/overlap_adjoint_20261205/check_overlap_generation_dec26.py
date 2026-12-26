#!/usr/bin/env python3
"""Finite checks for overlap_generation_dec26.md.  Free theory and bookkeeping only."""
import itertools
import math

import numpy as np

COUNT = 0


def check(ok, what):
    global COUNT
    COUNT += 1
    if not bool(ok):
        raise SystemExit("FAILED: " + what)


def close(a, b, tol, what):
    check(np.max(np.abs(np.asarray(a) - np.asarray(b))) <= tol, what)


def rank(rows, tol=1e-8):
    m = np.array(rows)
    if m.size == 0:
        return 0
    s = np.linalg.svd(m, compute_uv=False)
    return int(np.sum(s > tol * max(1.0, s[0])))


RNG = np.random.default_rng(20261226)

# ---------------------------------------------------------------- gamma matrices
ID = np.eye(2, dtype=complex)
Z = np.zeros((2, 2), dtype=complex)
SIG = [np.array([[0, 1], [1, 0]], complex), np.array([[0, -1j], [1j, 0]]), np.diag([1, -1]).astype(complex)]
GAM = [np.block([[Z, -1j * s], [1j * s, Z]]) for s in SIG] + [np.block([[Z, ID], [ID, Z]])]
for m in range(4):
    for n in range(4):
        close(np.dot(GAM[m], GAM[n]) + np.dot(GAM[n], GAM[m]), 2 * (m == n) * np.eye(4), 1e-13, "Clifford")
G5 = np.dot(np.dot(GAM[0], GAM[1]), np.dot(GAM[2], GAM[3]))
EPS2 = np.array([[0, 1], [-1, 0]], complex)
C = np.block([[EPS2, Z], [Z, -EPS2]])
CI = np.linalg.inv(C)
for g in GAM:
    close(np.dot(np.dot(C, g), CI), -g.T, 1e-13, "charge matrix")
T = [np.dot(g, CI) for g in GAM]
for t in T:
    close(t, t.T, 1e-13, "t symmetric, as the propagator of anticommuting letters needs")
# plus letters 0,1 and minus letters 2,3 (X_1,X_2 and X_3,X_4 in the note)
close(np.abs(np.diag(G5)), np.ones(4), 1e-13, "chirality")
check(abs(G5[0, 0] - G5[1, 1]) < 1e-13 and abs(G5[0, 0] + G5[2, 2]) < 1e-13, "chirality blocks")
EPS = CI
for a, b in itertools.product(range(2), repeat=2):
    for ad, bd in itertools.product((2, 3), repeat=2):
        lhs = sum(t[a, ad] * t[b, bd] for t in T)
        close(lhs, -2 * EPS[a, b] * EPS[ad, bd], 1e-13, "(3) of the algebra note")


def slash(v):
    """v_{alpha alphadot} = sum t^mu v_mu, as a 4x4 matrix"""
    return sum(v[m] * T[m] for m in range(4))


# (16)
KAPPA = None
for _ in range(20):
    x = RNG.normal(size=4) + 1j * RNG.normal(size=4)
    y = RNG.normal(size=4) + 1j * RNG.normal(size=4)
    X, Y = slash(x), slash(y)
    br = X[0, 2] * Y[1, 3] - X[0, 3] * Y[1, 2] - X[1, 2] * Y[0, 3] + X[1, 3] * Y[0, 2]
    k = np.sum(x * y) / br
    KAPPA = k if KAPPA is None else KAPPA
    close(k, KAPPA, 1e-10, "(16)")
check(abs(KAPPA) > 0.1, "kappa_0 is not zero")
# For x=y=e_4 the displayed bracket is 2 in this gamma convention.
close(2 * KAPPA, 1, 1e-13, "(16), absolute signed coefficient")

# coefficients: vector component x_mu as a linear function of the x_{alpha alphadot}
PAIRS = [(0, 2), (0, 3), (1, 2), (1, 3)]
MAT = np.array([[T[m][p] for m in range(4)] for p in PAIRS])
MATI = np.linalg.inv(MAT)            # x_mu = sum_p MATI[mu,p] x_p

# ---------------------------------------------------------------- V_{7/2}
PLANES = list(itertools.combinations(range(4), 2))
SIGF = [np.dot(GAM[a], GAM[b]) for a, b in PLANES]


def currents(chir):
    """vectors in C^{6 x 4} (F_p . X_a) of gamma(F) gamma_mu X with output spin of one chirality"""
    out = []
    for mu in range(4):
        for al in ((0, 1) if chir > 0 else (2, 3)):
            v = np.array([np.dot(SIGF[p], GAM[mu])[al] for p in range(6)])
            out.append(v)
    return out


JP, JM = currents(1), currents(-1)
check(rank([v.ravel() for v in JP]) == 6, "J spans six dimensions")
check(rank([v.ravel() for v in JM]) == 6, "Jbar spans six dimensions")
check(rank([v.ravel() for v in JP + JM]) == 12, "J and Jbar are independent")
check(all(np.max(np.abs(v[:, :2])) < 1e-13 for v in JP), "J has minus letters")


def contract_current(v, d, e, n):
    """F_p.X_c (xi) X_d.X_e (0): one contraction, propagator matrix n (integrated with h)"""
    out = np.zeros((6, 4), complex)
    for c in range(4):
        out[:, e] += v[:, c] * n[c, d]
        out[:, d] -= v[:, c] * n[c, e]
    return out


rows = [v.ravel() for v in JP + JM]
unit = []
for p in PAIRS:
    n = np.zeros((4, 4), complex)
    n[p] = 1
    n[p[1], p[0]] = 1
    unit.append(n)
for n in unit:
    rows += [contract_current(v, 0, 1, n).ravel() for v in JP]
rows_phi = list(rows)
for n in unit:
    rows += [contract_current(v, 2, 3, n).ravel() for v in JM]
check(rank(rows_phi) == 18, "pairs (J, phi) add six dimensions")
check(rank(rows) == 24, "Lemma 3 (a)")
bad = [v.ravel() for v in JP + JM]
for n in unit:
    bad += [contract_current(v, 2, 3, n).ravel() for v in JP] + [contract_current(v, 0, 1, n).ravel() for v in JM]
G3 = np.zeros((6, 4), complex)
G3[0, 2] = 1                       # F_1 . X_3
XI = RNG.normal(size=4)
N17 = slash(XI) / np.sum(XI * XI) ** 2
one = contract_current(G3, 0, 1, N17)
close(one[0], np.array([-N17[1, 2], N17[0, 2], 0, 0]), 1e-13, "(17)")
close(one, -contract_current(G3, 1, 0, N17), 1e-13, "(17), antisymmetry of the bilinear")
check(rank(bad) == 12, "the pairs (J, phibar), (Jbar, phi) give nothing at the leading order")

# F.F from the contraction of the letters of two currents
SYM = list(itertools.combinations_with_replacement(range(6), 2))


def contract_ff(v, w, n):
    m = np.dot(np.dot(v, n), w.T)
    m = m + m.T
    return np.array([m[i, j] for i, j in SYM])


ALL72 = []
for q in range(6):
    for al in range(4):
        v = np.zeros((6, 4), complex)
        v[q, al] = 1
        ALL72.append(v)
check(rank([contract_ff(v, w, n) for v in ALL72 for w in ALL72 for n in unit]) == 21, "Lemma 3 (b), F.F")
# Direct units in the symmetric matrix convention m + m.T (not an interacting normalisation).
ff_off = np.zeros(len(SYM)); ff_off[SYM.index((0, 2))] = 1
ff_diag = np.zeros(len(SYM)); ff_diag[SYM.index((0, 0))] = 2
close(contract_ff(ALL72[1], ALL72[11], unit[3]), ff_off, 1e-13, "F.F symmetric off-diagonal coefficient")
close(contract_ff(ALL72[1], ALL72[3], unit[3]), ff_diag, 1e-13, "F.F symmetric diagonal coefficient")
check(rank([contract_ff(v, w, n) for v in JP + JM for w in JP + JM for n in unit]) == 9,
      "the current alone gives nine dimensions of F.F")

# ---------------------------------------------------------------- two letters: amplitudes
# a letter X_alpha with on-shell momentum k = lam x lamt has the amplitude lam (plus) or lamt (minus)


def state():
    lam = RNG.normal(size=2) + 1j * RNG.normal(size=2)
    lat = RNG.normal(size=2) + 1j * RNG.normal(size=2)
    kk = np.zeros((4, 4), complex)
    for a in range(2):
        for b in range(2):
            kk[a, 2 + b] = lam[a] * lat[b]
    return lam, lat, kk


STATES = []
for _ in range(60):
    (l1, m1, k1), (l2, m2, k2) = state(), state()
    for h1, h2 in itertools.product((0, 1), repeat=2):
        s1 = np.concatenate([l1, 0 * l1]) if h1 == 0 else np.concatenate([0 * m1, m1])
        s2 = np.concatenate([l2, 0 * l2]) if h2 == 0 else np.concatenate([0 * m2, m2])
        STATES.append((s1, k1, s2, k2))


def on_shell():
    for s1, k1, _, _ in STATES[:40]:
        lam, lat = s1[:2], s1[2:]
        # Weyl equation: eps contraction of k with the spinor vanishes
        close(k1[0, 2:] * lam[1] - k1[1, 2:] * lam[0], 0 * k1[0, 2:], 1e-12, "field equation, plus")
        close(k1[:2, 2] * lat[1] - k1[:2, 3] * lat[0], 0 * k1[:2, 2], 1e-12, "field equation, minus")


on_shell()


def amp0(a, b):
    """X_a . X_b"""
    return np.array([s1[a] * s2[b] - s2[a] * s1[b] for s1, k1, s2, k2 in STATES])


def amp1(p, a, b):
    """(d_p X_a) . X_b, p a pair (alpha, alphadot)"""
    return np.array([k1[p] * s1[a] * s2[b] - k2[p] * s2[a] * s1[b] for s1, k1, s2, k2 in STATES])


def ampd(p, a, b):
    """d_p (X_a . X_b)"""
    return np.array([(k1[p] + k2[p]) * (s1[a] * s2[b] - s2[a] * s1[b]) for s1, k1, s2, k2 in STATES])


V3 = [amp0(a, b) for a, b in itertools.combinations(range(4), 2)]
VD = [ampd(p, a, b) for p in PAIRS for a, b in itertools.combinations(range(4), 2)]
VX = [amp1(p, a, b) for p in PAIRS for a in range(4) for b in range(4)]
check(rank(V3) == 6, "V_3 has no null fields")
for a, b in itertools.product(range(4), repeat=2):
    close(amp0(a, b) + amp0(b, a), 0 * amp0(a, b), 1e-12, "anticommuting letters")
check(rank(VD) == 23, "one of the 24 derivatives is null, the divergence of the axial current")
check(rank(VX) == 48, "rank of X dX")
check(rank(VX + VD) == 48, "derivatives are among X dX modulo null fields")
check(48 - 23 == 25 == 9 + 8 + 8, "(1,1)+(3/2,1/2)+(1/2,3/2)")
for p in PAIRS:
    for a, b in itertools.combinations(range(4), 2):
        close(amp1(p, a, b) - amp1(p, b, a), ampd(p, a, b), 1e-10, "Leibniz")


def ope(u, v, quad):
    """terms of first order in xi in X_a.X_b(xi) X_c.X_d(0); quad[p][q] is the integral of
    h with xi_p xi_q / |xi|^4.  Returned as amplitudes, c_S = 1."""
    (a, b), (c, d) = u, v
    # one contraction: sign, contracted pair, remaining letter at xi, remaining letter at 0
    terms = [(+1, b, c, a, d), (-1, a, c, b, d), (-1, b, d, a, c), (+1, a, d, b, c)]
    out = np.zeros(len(STATES), complex)
    for sg, i, j, r, s in terms:
        pr = (i, j) if (i, j) in PAIRS else (j, i)
        if pr not in PAIRS:
            continue
        ip = PAIRS.index(pr)
        # xi.d = kappa (xi13 d24 - xi14 d23 - xi23 d14 + xi24 d13)
        for iq, (w, dual) in enumerate(((1, 3), (-1, 2), (-1, 1), (1, 0))):
            if quad[ip][iq] != 0:
                out = out + sg * KAPPA * w * quad[ip][iq] * amp1(PAIRS[dual], r, s)
    return out


def quads():
    for i in range(4):
        for j in range(i, 4):
            m = np.zeros((4, 4))
            m[i, j] = m[j, i] = 1
            yield m


BIL = list(itertools.combinations(range(4), 2))
base = VD + V3
check(rank(base) == 29, "V_3 and derivatives")
att = [ope(u, v, m) for u in BIL for v in BIL for m in quads()]
check(rank(base + att) == 29 + 25, "Lemma 3 (b), fields with two letters")
att_phi = [ope(u, v, m) for u in ((0, 1), (2, 3)) for v in ((0, 1), (2, 3)) for m in quads()]
check(rank(base + att_phi) == 29 + 9, "phi and phibar alone give the part (1,1) only")
att_half = [ope((0, 1), v, m) for v in BIL for m in quads()]
check(rank(base + att_half) == 29 + 9 + 8, "phi with all bilinears gives two of the three parts")
NOBAR = [u for u in BIL if u != (2, 3)]
att_no = [ope(u, v, m) for u in NOBAR for v in NOBAR for m in quads()]
check(rank(base + att_no) == 29 + 9 + 8, "without phibar one part is missing")

# (18)
only = np.zeros((4, 4))
only[3, 3] = 1
e1 = ope((0, 1), (2, 3), only)
e2 = ope((0, 1), (0, 3), only)
e3 = ope((3, 2), (2, 1), only)
close(e1, -KAPPA * amp1((0, 2), 0, 2), 1e-9, "(18), first line")
close(e2, -KAPPA * amp1((0, 2), 0, 0), 1e-9, "(18), second line")
close(e3, KAPPA * amp1((0, 2), 2, 2), 1e-9, "(18), third line")
for n, e in enumerate((e1, e2, e3)):
    check(rank(base + [e]) == 30, "(18) is not zero modulo V_3, derivatives and null fields")
# highest weight: raising operators replace index 2 by 1 and 4 by 3
S12, S34 = -0.5j * np.dot(GAM[0], GAM[1]), -0.5j * np.dot(GAM[2], GAM[3])
W1 = {}
for sgn in (1, -1):
    jp, jm = (S12 + sgn * S34) / 2, (S12 - sgn * S34) / 2
    close(jp, np.diag(np.diag(jp)), 1e-13, "generators are diagonal")
    if abs(jp[0, 0]) > 0.1:
        W1 = {i: (float(np.real(jp[i, i])), float(np.real(jm[i, i]))) for i in range(4)}
check(W1 == {0: (0.5, 0), 1: (-0.5, 0), 2: (0, 0.5), 3: (0, -0.5)}, "weights of the letters")


def weight(*idx):
    return tuple(sum(W1[i][j] for i in idx) for j in (0, 1))


check(weight(0, 2, 0, 2) == (1, 1) and weight(0, 2, 0, 0) == (1.5, 0.5) and weight(0, 2, 2, 2) == (0.5, 1.5),
      "weights of (18)")

# (22): multiplicities of weights, from the ranks of the amplitudes in each weight space


def char(parts):
    out = {}
    for mult, j1, j2 in parts:
        for a in range(int(2 * j1) + 1):
            for b in range(int(2 * j2) + 1):
                w = (j1 - a, j2 - b)
                out[w] = out.get(w, 0) + mult
    return out


groups = {}
for p in PAIRS:
    for a in range(4):
        for b in range(4):
            groups.setdefault(weight(p[0], p[1], a, b), []).append(amp1(p, a, b))
    for a, b in itertools.combinations(range(4), 2):
        groups.setdefault(weight(p[0], p[1], a, b), []).append(ampd(p, a, b))
two = {w: rank(r) for w, r in groups.items()}
H = 0.5
expected = char([(2, 1, 1), (1, 1, 0), (1, 0, 1), (2, H, H), (1, 1.5, H), (1, H, 1.5)])
check({w: n for w, n in two.items() if n} == expected, "(22), two letters and one derivative")
# F.F: symmetric square of (1,0)+(0,1)
wf = [(1, 0), (0, 0), (-1, 0), (0, 1), (0, 0), (0, -1)]
ff = {}
for i, j in itertools.combinations_with_replacement(range(6), 2):
    w = (wf[i][0] + wf[j][0], wf[i][1] + wf[j][1])
    ff[w] = ff.get(w, 0) + 1
check(ff == char([(2, 0, 0), (1, 2, 0), (1, 0, 2), (1, 1, 1)]), "(22), F.F")
sh = {}
for w in wf:
    for i in range(4):
        ww = (w[0] + W1[i][0], w[1] + W1[i][1])
        sh[ww] = sh.get(ww, 0) + 1
check(sh == char([(1, 1, H), (1, 0, 1.5), (1, 0, H), (1, H, 1), (1, 1.5, 0), (1, H, 0)]), "(22), V_7/2")
total = char([(4, 0, 0), (1, 2, 0), (1, 0, 2), (3, 1, 1), (1, 1, 0), (1, 0, 1), (3, H, H), (1, 1.5, H), (1, H, 1.5)])
bil = {}
for a, b in BIL:
    bil[weight(a, b)] = bil.get(weight(a, b), 0) + 1
summed = {}
for part in (two, ff, bil):
    for w, n in part.items():
        if n:
            summed[w] = summed.get(w, 0) + n
check(summed == total and sum(total.values()) == 75, "(22), the space V modulo null fields")

# ---------------------------------------------------------------- linear independence of the ten + four functions
pts = RNG.normal(size=(60, 4))
fun = []
for x in pts:
    s = slash(x)
    q = [s[p] for p in PAIRS]
    r4 = np.sum(x * x) ** 2
    fun.append([z / r4 for z in q] + [q[i] * q[j] / r4 for i in range(4) for j in range(i, 4)])
check(rank(np.array(fun).T, 1e-7) == 14, "the integrals of h can be prescribed")

# ---------------------------------------------------------------- the expansion of a free correlation function


def prop(x):
    """<X_a(x) X_b(0)>, c_S = 1"""
    return slash(x) / np.sum(x * x) ** 2


def wick(ops):
    """color singlet pairs: ops = list of (position, (a, b)); connected chains, three colors"""
    n = len(ops)
    letters = [(i, 0) for i in range(n)] + [(i, 1) for i in range(n)]
    order = sorted(letters)
    tot = 0.0

    def rec(rest):
        if not rest:
            return [((), 1)]
        first, others = rest[0], rest[1:]
        res = []
        for k, o in enumerate(others):
            if o[0] == first[0]:
                continue
            sg = (-1) ** k
            for tail, s2 in rec(others[:k] + others[k + 1:]):
                res.append((((first, o),) + tail, sg * s2))
        return res

    for pairing, sg in rec(order):
        val = sg
        for (i, a), (j, b) in pairing:
            xi, xj = ops[i][0], ops[j][0]
            val = val * prop(xi - xj)[ops[i][1][a], ops[j][1][b]]
        # number of color loops
        adj = {i: [] for i in range(n)}
        for (i, _), (j, _) in pairing:
            adj[i].append(j)
            adj[j].append(i)
        seen, loops = set(), 0
        for i in range(n):
            if i not in seen:
                loops += 1
                stack = [i]
                while stack:
                    z = stack.pop()
                    if z not in seen:
                        seen.add(z)
                        stack += adj[z]
        tot = tot + val * 3 ** loops
    return tot


def expansion(xi, u, v, Wops, order):
    """one contraction between u at xi and v at 0, Taylor expansion of the letter at xi"""
    (a, b), (c, d) = u, v
    s = prop(xi)
    out = 0.0
    for sg, i, j, r, t in ((+1, b, c, a, d), (-1, a, c, b, d), (-1, b, d, a, c), (+1, a, d, b, c)):
        if s[i, j] == 0:
            continue

        def two_pt(eta):
            # <X_r(eta) . X_t(0)  W>, W one bilinear
            y, (e, f) = Wops
            p1, p2 = prop(eta - y), prop(-y)
            return 3 * (-p1[r, e] * p2[t, f] + p1[r, f] * p2[t, e])

        val = two_pt(0 * xi)
        if order >= 1:
            hh = 1e-3
            val = val + (8 * (two_pt(hh * xi) - two_pt(-hh * xi)) - (two_pt(2 * hh * xi) - two_pt(-2 * hh * xi))) / (12 * hh)
        out = out + sg * s[i, j] * val
    return out


y0 = np.array([0.3, -0.9, 0.5, 1.1])
xi0 = np.array([0.4, 0.2, -0.5, 0.3])
for u, v, w in (((0, 1), (2, 3), (0, 2)), ((0, 1), (0, 3), (2, 3)), ((2, 3), (0, 3), (0, 1)), ((0, 2), (1, 3), (0, 3))):
    errs0, errs1 = [], []
    for sc in (0.08, 0.04, 0.02):
        x = sc * xi0
        exact = wick([(x, u), (0 * x, v), (y0, w)])
        # subtract the terms without contraction between u and v: there are none for a bilinear W
        errs0.append(abs(exact - expansion(x, u, v, (y0, w), 0)) / np.linalg.norm(prop(x)))
        errs1.append(abs(exact - expansion(x, u, v, (y0, w), 1)) / np.linalg.norm(prop(x)))
    check(errs0[0] > 1e-6 and 1.7 < errs0[0] / errs0[1] < 2.4, "first order term is needed")
    check(3.2 < errs1[0] / errs1[1] < 4.9 and 3.2 < errs1[1] / errs1[2] < 4.9, "expansion through first order")

# with two bilinears in W the uncontracted term is smaller by two powers of the distance
y1 = np.array([-0.8, 0.7, 0.2, -0.6])
vals = []
for sc in (0.08, 0.04):
    x = sc * xi0
    full = wick([(x, (0, 1)), (0 * x, (2, 3)), (y0, (0, 2)), (y1, (1, 3))])
    number = wick([(x, (0, 1)), (0 * x, (2, 3))]) * wick([(y0, (0, 2)), (y1, (1, 3))])
    vals.append(abs(full - number) * np.sum(x * x) ** 1.5)
check(0.8 < vals[0] / vals[1] < 1.25, "the connected value scales like one propagator")

# ---------------------------------------------------------------- Proposition 2, the exponents with saturated bounds
LL = 2.0          # log L in units where levels are integers; only ratios matter
D29 = 2.9


def recursion(K, K0, use_difference, two_block=True):
    """log of |D_s(J')|_1 with p_q = 1, all bounds saturated.  e^{-8E_s} for s >= q'+K0."""
    def gain(j):           # j = s - q'
        return -8 * math.exp(LL * 0.95 * (j - K0) + math.log(1 + 12 * LL * (K0 + 1))) if j >= K0 else 0.0

    def lse(*a):
        m = max(a)
        return m + math.log(sum(math.exp(z - m) for z in a)) if m > -1e300 else -1e301

    def delta(j):          # log |Delta_s|_1, (11) and below
        d = LL * (4 * j - (K - j) / 3) if j >= 0 else LL * (-K / 3 + D29 * j)
        if not use_difference:
            d = LL * (4 * j) if j >= 0 else LL * (D29 * j)
        return d

    def blocks(j):         # sum over x of two factors
        return LL * (4 * K - 2 * D29 * K + 10 * max(j, 0) + 2 * D29 * min(j, 0)) if two_block else -1e301

    cur = -LL * K - 8 * math.exp(LL * 0.95 * (K - K0))
    scal = []
    for j in range(K - 1, -4 * K, -1):
        lin = math.log(0.5) - (D29 * LL) + cur
        new = lse(lin, delta(j + 1), blocks(j + 1)) + gain(j)
        if j < 0:
            # at least one more label of W in a product below q'
            new = lse(lin, delta(j + 1) + LL * D29 * (j + 1), blocks(j + 1))
        cur = new
        scal.append(cur)
    return lse(*scal) / LL


# Independent positive-arithmetic check at K=K0=2, where the two-block term is not negligible.
k_small = 2
raw = math.exp(-LL * k_small - 8)
total = 0.0
for j in range(k_small - 1, -4 * k_small, -1):
    t = j + 1
    d = math.exp(LL * (4 * t - (k_small - t) / 3 if t >= 0 else -k_small / 3 + D29 * t))
    if j < 0:
        d *= math.exp(LL * D29 * t)
    b = math.exp(LL * (4 * k_small - 2 * D29 * k_small + 10 * max(t, 0) + 2 * D29 * min(t, 0)))
    raw = .5 * math.exp(-D29 * LL) * raw + d + b
    total += raw
close(recursion(k_small, k_small, True), math.log(total) / LL, 1e-12, "(9), direct recurrence with both blocks")

rates = [(recursion(K, 2, True) - recursion(K + 12, 2, True)) / 12 for K in (12, 24, 36)]
for r in rates:
    close(r, 1 / 3, 0.02, "(9): the rate is 1/3")
flat = [(recursion(K, 2, False) - recursion(K + 12, 2, False)) / 12 for K in (12, 24)]
for r in flat:
    check(abs(r) < 0.02, "without (6) there is no decay")
# ---------------------------------------------------------------- the choice of K
LOGL = math.log(3.0) * 3


def errors(logx, power, C1=6.0, u=0.9):
    """logs of the two errors in Proposition 3: p_q L^{-K/3} and L^{CK} e^{-(log x)^u}"""
    y = math.log(logx)
    K = (1 + y) ** power
    return C1 * (1 + y) ** 2 - LOGL * K / 3, C1 * LOGL * K - logx ** u


for lx in (1e9, 1e12, 1e16):
    a, b = errors(lx, 3)
    check(a < -10 and b < -10, "K = (1+loglog x)^3 serves both estimates")
    check(errors(lx, 1.5)[0] > 0, "K = (loglog x)^{3/2} is too small")
# property (1) for the larger scale polynomials
sup = []
for llx in (2.0, 4.0, 8.0, 12.0):
    lx = math.exp(llx)
    sup.append(max((1 + llx + math.log1p(math.log1p(n) / lx)) ** 4 - (1 + llx) ** 4 - 0.05 * n for n in range(0, 20001, 7)))
check(max(sup) == sup[0] < 100 and sup[-1] < 1, "p_s <= C p_q L^{delta(s-q)} with C independent of q")

# ---------------------------------------------------------------- weak limits do not suffice
N = 400
mvec = np.array([1.0 / (n + 1) ** 1.0 for n in range(N)])
uvec = np.concatenate([[1.0], mvec])           # w = e_0 is orthogonal to all E_q


def eq(q):
    v = np.zeros(N + 1)
    v[1:q + 1] = mvec[:q]
    v[q] += 1.0 / mvec[q - 1]
    return v


for q in (50, 100, 200):
    for r in (q + 50, q + 150):
        close(np.dot(eq(q), eq(r)), np.dot(eq(q), uvec), 1e-9, "scalar products with fixed E_q converge")
    close(np.dot(eq(q), uvec), np.dot(uvec, uvec), 0.05, "and then to the norm of the limit")
    check(eq(q)[0] == 0 and np.linalg.norm(eq(q)) > q / 2, "but the limit is not in the span, and the norms grow")

print("PASS", COUNT, "comparisons")
