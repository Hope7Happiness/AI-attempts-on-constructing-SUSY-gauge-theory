#!/usr/bin/env python3
"""Finite checks for overlap_stress_generators_dec26.md: the tensor, the vacuum vector, the cutoffs, the signs."""
import itertools
import math

import numpy as np

COUNT = 0


def check(ok, what):
    global COUNT
    COUNT += 1
    if not bool(ok):
        raise SystemExit("FAILED: " + what)


def close(x, y, tol, what):
    check(np.max(np.abs(np.asarray(x) - np.asarray(y))) <= tol, what)


def mul(*x):
    out = x[0]
    for y in x[1:]:
        out = np.dot(out, y)
    return out


RNG = np.random.default_rng(20261227)

# ---------------------------------------------------------------- (13): the tensor at the momentum p
# real time, metric (+,-,-,-), indices 0, 1, 2, 3


def boost(p, m):
    """the pure boost that maps (m, 0) to (E, p)"""
    e = math.sqrt(m * m + np.dot(p, p))
    out = np.empty((4, 4))
    out[0, 0] = e / m
    out[0, 1:] = out[1:, 0] = p / m
    out[1:, 1:] = np.eye(3) + np.outer(p, p) / (m * (m + e))
    return out


def rest_form(s2, s0):
    """the positive form s2 P_2 + s0 P_0 on the spatial tensors, as a tensor with four indices"""
    d = np.eye(3)
    sym = (np.einsum("ik,jl->ijkl", d, d) + np.einsum("il,jk->ijkl", d, d)) / 2
    tr = np.einsum("ij,kl->ijkl", d, d) / 3
    out = np.zeros((4, 4, 4, 4))
    out[1:, 1:, 1:, 1:] = s2 * (sym - tr) + s0 * tr
    return out


def moved(form, lam):
    return np.einsum("ma,nb,kc,ld,abcd->mnkl", lam, lam, lam, lam, form)


G4 = np.diag([1.0, -1.0, -1.0, -1.0])
for _ in range(40):
    m, p = 10 ** RNG.uniform(-1, 1), RNG.normal(size=3) * 10 ** RNG.uniform(-1, 1)
    s2, s0 = RNG.uniform(0, 1, size=2)
    e = math.sqrt(m * m + np.dot(p, p))
    f = moved(rest_form(s2, s0), boost(p, m))
    p2 = np.dot(p, p)
    close(f[0, 0, 0, 0] / (p2 ** 2 / m ** 4), 2 * s2 / 3 + s0 / 3, 1e-9, "(13), the component 44,44")
    for mu, nu in itertools.product(range(4), repeat=2):
        check(f[mu, nu, mu, nu] <= (s2 + s0) * e ** 4 / m ** 4 * (1 + 1e-9), "(13), the bound")
    pl = mul(G4, np.concatenate([[e], p]))
    close(np.einsum("m,mnkl->nkl", pl, f) / (e ** 5 / m ** 4), 0, 1e-9, "conservation")
    v = np.array([0, 0, 1.0]) + (e / m - 1) * p[2] / p2 * p
    close(f[3, 3, 3, 3] / ((2 * s2 / 3 + s0 / 3) * np.dot(v, v) ** 2), 1, 1e-9, "(15) of the rotation note")
    mom = sum(f[0, k, 0, k] for k in (1, 2, 3))
    close(mom / (p2 / m ** 2 * (s2 + (2 * s2 + s0) / 3 * e * e / m ** 2)), 1, 1e-9, "(23)")
    check(mom >= (5 * s2 + s0) / 3 * p2 / m ** 2 * (1 - 1e-9), "(23), lower bound")
    # the density T^{0k} at small momentum
    q = p * 1e-4 * m / math.sqrt(p2)
    f = moved(rest_form(s2, s0), boost(q, m))
    val = sum(f[0, k, 0, k] for k in (1, 2, 3)) / (np.dot(q, q) / m ** 2)
    close(val, (5 * s2 + s0) / 3, 1e-6, "momentum density at small momentum")
    check(f[0, 0, 0, 0] < 1e-6 * val, "the energy density is smaller")
    # the vector field R
    vec = np.zeros((4, 4))
    vec[0, 0], vec[1:, 1:] = s0, s2 * np.eye(3)
    lam = boost(p, m)
    vec = mul(lam, vec, lam.T)
    check(np.max(np.diag(vec)) <= 2 * (s0 + s2) * e * e / m ** 2 * (1 + 1e-9), "bound for the vector field")

# mass zero: symmetric tensors invariant under null rotations, and conservation
KV = np.array([1.0, 0, 0, 1.0])


def null_generators():
    out = []
    for i in (1, 2):
        g = np.zeros((4, 4))
        # e_i -> k, and the partner that keeps the metric
        g[0, i] = g[i, 0] = 1.0
        g[3, i], g[i, 3] = 1.0, -1.0
        close(mul(g.T, G4) + mul(G4, g), 0, 0, "null rotation is in the Lorentz algebra")
        close(mul(g, KV), 0, 0, "null rotation fixes k")
        out.append(g)
    return out


BASIS = []
for i, j in itertools.combinations_with_replacement(range(4), 2):
    b = np.zeros((4, 4))
    b[i, j] = b[j, i] = 1.0
    BASIS.append(b)
rows = []
for g in null_generators():
    rows.append(np.array([(mul(g, b) + mul(b, g.T)).ravel() for b in BASIS]).T)
A = np.concatenate(rows)
check(len(BASIS) - np.linalg.matrix_rank(A) == 2, "two invariant symmetric tensors")
cons = np.array([mul(mul(G4, KV), b) for b in BASIS]).T
B = np.concatenate([A, cons])
check(len(BASIS) - np.linalg.matrix_rank(B) == 1, "one of them is conserved")
kk_vec = np.array([KV[i] * KV[j] for i, j in itertools.combinations_with_replacement(range(4), 2)])
close(mul(B, kk_vec), 0, 1e-12, "it is k k")
check(abs(mul(KV, G4, KV)) == 0, "k k has no trace")
RV = np.concatenate(null_generators())
check(4 - np.linalg.matrix_rank(RV) == 1, "one invariant vector")

# a free massless scalar field: the two-particle part of T^{00} Omega is p^4 times a constant
XG, WG = np.polynomial.legendre.leggauss(24)
for xi in (0.0, 0.7, 2.0, 9.0):
    m = 1.3
    p = np.array([0.0, 0.0, xi])
    e = math.sqrt(m * m + xi * xi)
    lam = boost(p, m)
    tot = np.zeros((4, 4))
    nphi = 24
    for c, w in zip(XG, WG):
        for n in range(nphi):
            ph = 2 * math.pi * n / nphi
            s = math.sqrt(1 - c * c)
            d = np.array([s * math.cos(ph), s * math.sin(ph), c])
            k1 = mul(lam, m / 2 * np.concatenate([[1.0], d]))
            k2 = mul(lam, m / 2 * np.concatenate([[1.0], -d]))
            dot = mul(k1, G4, k2)
            amp = np.outer(k1, k2) + np.outer(k2, k1) - G4 * dot
            check(abs(amp[0, 0] - (k1[0] * k2[0] + np.dot(k1[1:], k2[1:]))) < 1e-9 * e * e, "energy density amplitude")
            close(mul(np.array([e, 0, 0, -xi]), amp), 0, 1e-9 * e ** 3, "the free tensor is conserved")
            tot += w * 2 * math.pi / nphi * amp ** 2 / (4 * math.pi)
    # at rest: traceless and trace part of the amplitude
    base_a = -(m * m / 2)                       # spatial part: -(m^2/2) (n n) + delta m^2/2
    s0 = (m * m / 2 * (3 - 1)) ** 2 / 3
    s2 = base_a ** 2 * (2 / 3)
    ref = (2 / 3 * s2 / 5 + s0 / 3) * xi ** 4 / m ** 4
    # rotation average of (n n - 1/3)(n n - 1/3) is (2/3)/5 P_2
    check(abs(tot[0, 0] - ref) < 1e-9 * max(1, xi ** 4), "(11) for the free scalar field")

# ---------------------------------------------------------------- Lemma 1: free tensors with two spinor letters
PAULI = [np.array([[0, 1], [1, 0]], complex), np.array([[0, -1j], [1j, 0]]), np.array([[1, 0], [0, -1]], complex)]
SPIN = [mul(np.array([[0, 1], [-1, 0]], complex), v) for v in PAULI + [1j * np.eye(2)]]


def spin():
    return RNG.normal(size=2) + 1j * RNG.normal(size=2)


def bil(x, y):
    return np.array([mul(x, v, y) for v in SPIN])


POINTS = []
for _ in range(220):
    x1, y1, x2, y2 = spin(), spin(), spin(), spin()
    k1, k2, rv = bil(x1, y1), bil(x2, y2), bil(x1, y2)
    check(abs(np.sum(k1 * k1)) + abs(np.sum(k2 * k2)) + abs(np.sum((k1 + k2) * rv)) < 1e-9, "free letters")
    POINTS.append((k1 + k2, k1 - k2, rv))
# j_mu = c_{mu a b} R_a k_b with both momenta: rows are the values on the free two-particle states
val = np.array([np.concatenate([np.outer(rv, ks).ravel(), np.outer(rv, kd).ravel()]) for ks, kd, rv in POINTS])
space = np.linalg.matrix_rank(val, tol=1e-8 * np.linalg.norm(val))
div = np.array([np.concatenate([ks[mu] * v for mu in range(4)]) for (ks, _, _), v in zip(POINTS, val)])
kernel = 4 * val.shape[1] - np.linalg.matrix_rank(div, tol=1e-8 * np.linalg.norm(div))
check(kernel - 4 * (val.shape[1] - space) == 28, "28 conserved free currents with two spinor letters")


def tensors(ks, kd, rv):
    out = [np.outer(rv, kd) + np.outer(kd, rv)]
    for i, j in itertools.combinations(range(4), 2):
        a = np.zeros((4, 4))
        a[i, j], a[j, i] = 1, -1
        out.append(np.outer(mul(a, ks), rv) + np.outer(rv, mul(a, ks)))
    return out


TT = [tensors(*pt) for pt in POINTS]
for pt, tt in zip(POINTS, TT):
    for t in tt:
        close(mul(pt[0], t), 0, 1e-7, "symmetric free tensors are conserved")
flat = np.array([[t.ravel() for t in tt] for tt in TT]).transpose(1, 0, 2).reshape(7, -1)
check(np.linalg.matrix_rank(flat, tol=1e-8 * np.linalg.norm(flat)) == 7, "seven independent symmetric tensors")
SYM = [(i, j) for i in range(4) for j in range(i, 4)]
unknown = len(SYM) * val.shape[1]
rows = []
for (ks, _, _), v in zip(POINTS, val):
    for nu in range(4):
        row = np.zeros((len(SYM), len(v)), complex)
        for n, (i, j) in enumerate(SYM):
            row[n] += (ks[i] * (j == nu) + ks[j] * (i == nu and i != j)) * v
        rows.append(row.ravel())
rows = np.array(rows)
kernel = unknown - np.linalg.matrix_rank(rows, tol=1e-8 * np.linalg.norm(rows))
check(kernel - len(SYM) * (val.shape[1] - space) == 7, "there are no others")
# proper signed permutations: the first tensor is covariant, and the others contain no covariant one
count = trace = 0
for perm in itertools.permutations(range(4)):
    for signs in itertools.product((1, -1), repeat=4):
        g = np.zeros((4, 4))
        for i in range(4):
            g[perm[i], i] = signs[i]
        if np.linalg.det(g) < 0:
            continue
        count += 1
        trace += (np.trace(g) ** 2 - np.trace(mul(g, g))) / 2        # the character on the antisymmetric matrices A
        if count % 16 == 0:
            for pt, tt in zip(POINTS[:3], TT[:3]):
                turned = tensors(*[mul(g, v) for v in pt])
                close(mul(g, tt[0], g.T), turned[0], 1e-9, "the first tensor is covariant")
check(count == 192 and abs(trace) < 1e-9, "no invariant matrix A")

# ---------------------------------------------------------------- the cutoffs: (17), (19), (20)
CUT = 2.0


def smooth(x):
    x = np.clip(x, 1e-12, 1 - 1e-12)
    f, g = np.exp(-1 / x), np.exp(-1 / (1 - x))
    return g / (f + g)


rr = np.linspace(0, CUT, 4001)
CHI = np.where(rr <= 1, 1.0, smooth((rr - 1) / (CUT - 1)))
wr = np.full(len(rr), rr[1])
wr[0] = wr[-1] = rr[1] / 2
KN = np.concatenate([[0.0], np.geomspace(1e-7, 1e-2, 400), np.linspace(1e-2, 90, 9001)[1:]])
CH = np.array([4 * math.pi * np.sum(wr * CHI * rr ** 2 * np.sinc(x * rr / math.pi)) for x in KN])


def chihat(k):
    return np.interp(k, KN, CH, right=0.0)


# integrals over |k| in the variable log |k|
LK = np.linspace(math.log(1e-14), math.log(90.0), 24001)
KE = np.exp(LK)
DL = LK[1] - LK[0]


def integral(f):
    """int f(|k|) d^3k"""
    return 4 * math.pi * np.sum(f * KE ** 3) * DL


I3 = integral(KE ** 3 * chihat(KE) ** 2)
C20 = np.max(np.abs(CH)) * integral(KE ** 3 * np.abs(chihat(KE)))
PAIR = []
for n in range(0, 13):
    s = 2.0 ** (-n)
    pair = s ** 3 * integral(KE ** 3 * chihat(s * KE) * chihat(KE))
    PAIR.append(pair * 8.0 ** n)
    # directly, with two radii
    if n in (1, 3):
        r1, r2 = 1.0, 2.0 ** n
        q = KE / r2
        direct = 4 * math.pi * np.sum(q ** 6 * r1 ** 3 * chihat(r1 * q) * r2 ** 3 * chihat(r2 * q)) * DL
        check(abs(direct / pair - 1) < 1e-6, "(20), the substitution")
LIM = CH[0] * integral(KE ** 3 * chihat(KE))
check(abs(PAIR[12] / LIM - 1) < 1e-2 and max(np.abs(PAIR)) <= C20, "(20), the power of the ratio")
VALS, TAIL = [], []
for n in (4, 8, 16):
    q = KE / 2.0 ** (n + 1)
    tot = sum(2.0 ** (3 * j) * chihat(2.0 ** j * q) for j in range(n + 1, 2 * n + 1)) / n
    VALS.append(n * 4 * math.pi * np.sum(q ** 6 * tot ** 2) * DL)
    grad = 4 * math.pi * np.sum(q ** 5 * tot ** 2) * DL
    TAIL.append(4 * math.pi * np.sum((q ** 5 * tot ** 2)[q > 0.1]) * DL / grad)
    check(grad >= (2 * math.pi) ** 3 * 4 * math.pi * 2.0 ** (n + 1), "the mean over scales for the momentum density")
check(TAIL[0] < 0.1 and TAIL[1] < 1e-6 and TAIL[2] < 1e-10, "the integral comes from small momentum")
check(VALS[2] < 1.15 * VALS[0] and VALS[2] > 0.8 * I3, "the square decreases like 1/N and not faster")
ZETA = 3.6009377504588624


def ghat(e, tau=1.0, n=1500):
    a = tau / ZETA
    aj = a * np.arange(1, n + 1) ** (-4 / 3)
    e = np.atleast_1d(e)
    out = np.array([np.prod(np.sinc(aj * x / np.pi)) for x in e])
    return out * np.exp(-(a * e) ** 2 / 10 * (n + 0.5) ** (-5 / 3))


ETAB = np.concatenate([[0.0], np.geomspace(1e-8, 100, 6000)])
GTAB = ghat(ETAB)
DTAB = np.gradient(GTAB, ETAB)


def usual(e):
    return np.interp(e, ETAB, GTAB)


def norm00(big, m, k=0):
    """(11) for eta (fixed) and chi_R, one mass with weight one"""
    e = np.sqrt(m * m + (KE / big) ** 2)
    return integral(KE ** 4 * chihat(KE) ** 2 * usual(e) ** 2 * (1 + e) ** (2 * k) / (big * e))


for k in (0, 2):
    for r in (1e2, 1e4):
        check(abs(norm00(r, 0.0, k) / I3 - 1) < 30 / r, "(17): the atom at zero")
I4 = integral(KE ** 4 * chihat(KE) ** 2)
for m in (0.3, 2.0):
    for r in (1e2, 1e4):
        ref = I4 * usual(m) ** 2 / (m * r)
        check(abs(norm00(r, m) / ref - 1) < 300 / (r * m) ** 2 + 1e-6, "one mass: the square decreases like 1/R")
        check(norm00(r, m) <= I4 / (r * m), "bound for a gap")
    I2 = integral(KE ** 2 * chihat(KE) ** 2)
    check(abs(I2 / ((2 * math.pi) ** 3 * 4 * math.pi * np.sum(np.gradient(CHI, rr) ** 2 * rr ** 2 * wr)) - 1) < 1e-3,
          "the norm of the gradient")
    for s2, s0 in ((0.7, 0.4), (0.0, 1.0)):
        for r, tol in ((1e2, 0.05), (1e4, 1e-4)):
            pp = KE / r
            e = np.sqrt(m * m + pp ** 2)
            dens = np.zeros(len(pp))
            sel = np.arange(0, len(pp), 200)
            for n in sel:
                f = moved(rest_form(s2, s0), boost(np.array([0.0, 0.6, 0.8]) * pp[n], m))
                dens[n] = sum(f[0, k, 0, k] for k in (1, 2, 3)) / pp[n] ** 2
            dens = np.interp(LK, LK[sel], dens[sel])
            got = 4 * math.pi * np.sum(pp ** 5 / e * dens * r ** 6 * chihat(KE) ** 2 * usual(e) ** 2) * DL
            check(abs(got / (r * (5 * s2 + s0) / (3 * m ** 3) * usual(m) ** 2 * I2) - 1) < tol, "growth for T^{0k}")
# masses near zero without an atom: tends to zero, but slower than 1/R
ms = np.geomspace(1e-9, 1, 80)
wm = np.gradient(ms ** 0.2)
slow = [sum(w * norm00(r, m) for m, w in zip(ms, wm)) for r in (1e1, 1e3, 1e5)]
check(slow[0] > 2 * slow[1] > 4 * slow[2] and slow[2] > 1e-3 * slow[0], "masses near zero")

# ---------------------------------------------------------------- the profile and Theorem 4
DCH = np.gradient(CH, KN)
# the transform of x_3 chi_R at p = k e_3 / R, by a direct integral over |x| and the angle
for r, k in ((3.0, 1.7), (40.0, 4.0)):
    cs, wc = np.polynomial.legendre.leggauss(60)
    rad = rr * r
    direct = 2 * math.pi * sum(w * c * np.sum(wr * r * rad ** 3 * CHI * np.sin(k / r * rad * c)) for c, w in zip(cs, wc))
    check(abs(direct / (-r ** 4 * np.interp(k, KN, DCH)) - 1) < 1e-3, "(25)")


def form(i1):
    """the mean over the angles of |hat chi|^2 or of |d_3 hat chi|^2"""
    return chihat(KE) ** 2 if i1 == 0 else np.interp(KE, KN, DCH, right=0.0) ** 2 / 3


for i1 in (0, 1):
    space = 4 * math.pi * np.sum(wr * rr ** (2 + 2 * i1) * CHI ** 2) * (2 * math.pi) ** 3 / (1 if i1 == 0 else 3)
    check(abs(4 * math.pi * np.sum(KE ** 3 * form(i1)) * DL / space - 1) < 1e-3, "the theorem of Plancherel for x_3 chi")


def profile(e, p, r):
    """f_R and its derivative"""
    b, big_m = 2 * p * math.log(r), (2 * p * math.log(r)) ** 2 * r ** p
    w = big_m * e - b * b
    lo, hi = np.sqrt(np.maximum(-w, 0)), np.sqrt(np.maximum(w, 0))
    den = 1 + math.exp(-2 * b)
    f = np.where(w < 0, (np.exp(lo - b) + np.exp(-lo - b)) / den, 2 * math.exp(-b) * np.cos(hi) / den)
    sh = np.where(lo > 1e-6, (np.exp(lo - b) - np.exp(-lo - b)) / np.maximum(lo, 1e-6), 2 * math.exp(-b)) / den
    return f, -big_m / 2 * np.where(w < 0, sh, 2 * math.exp(-b) * np.sinc(hi / math.pi) / den)


def eta_hat(e, i, p, r):
    """hat eta_R = hat g f_R (i = 0) and its derivative (i = 1)"""
    f, df = profile(e, p, r)
    g = usual(e)
    return g * f if i == 0 else np.interp(e, ETAB, DTAB) * f + g * df


def vacuum(m, i, i1, p, r):
    e = np.sqrt(m * m + (KE / r) ** 2)
    return 4 * math.pi * np.sum((KE / r) ** 3 * e ** 3 * eta_hat(e, i, p, r) ** 2 * r ** (6 + 2 * i1) * form(i1)) * DL


ee = np.linspace(0.5, 3.0, 400)
step = 1e-5
numeric = (eta_hat(ee + step, 0, 3, 3.0) - eta_hat(ee - step, 0, 3, 3.0)) / (2 * step)
check(np.max(np.abs(numeric - eta_hat(ee, 1, 3, 3.0))) < 2e-3 * np.max(np.abs(numeric)), "the derivative of the profile")
for p in (3, 4):
    first = {}
    for r in (10.0, 100.0, 1000.0):
        b, e0 = 2 * p * math.log(r), r ** (-p)
        big_m = b * b / e0
        lowe = np.linspace(0, e0, 2001)
        f, df = profile(lowe, p, r)
        check(np.max(np.abs(f)) <= 1 + 1e-12 and np.max(np.abs(df)) <= big_m / 2, "(26) below E_0")
        close(np.max(np.abs(df)) * 2 * b / (big_m * math.tanh(b)), 1, 1e-9, "(26) below E_0, the maximum")
        num = np.gradient(f, lowe)
        check(np.max(np.abs(num - df)[2:-2]) < 1e-3 * np.max(np.abs(df)), "the derivative of f")
        highe = e0 * np.geomspace(1, 1e12, 20001)
        f, df = profile(highe, p, r)
        check(np.max(np.abs(f)) <= 2 * math.exp(-b) * (1 + 1e-12), "(26) above E_0")
        check(np.max(np.abs(df)) <= big_m * math.exp(-b) * (1 + 1e-12), "(26) above E_0, derivative")
        for i, i1 in ((0, 0), (1, 0), (0, 1)):
            tot = sum(vacuum(m, i, i1, p, r) for m in (0.0, 0.1 * e0, 1e-3, 0.5, 5.0))
            check(tot <= 1e-3 * I3 * r ** (3 - 2 * p) * b ** 4, "(24), the vacuum vector")
            if r == 100.0:
                first[i, i1] = tot
            if r == 1000.0:
                check(tot < first[i, i1] * 10 ** (4 - 2 * p), "(24), the rate")
    # the powers of R for masses near 1/2, where the oscillations average out
    masses = np.linspace(0.4, 0.6, 41)
    for i, i1, power in ((0, 0, 3 - 4 * p), (0, 1, 5 - 4 * p), (1, 0, 3 - 3 * p)):
        few = [sum(vacuum(m, i, i1, p, r) for m in masses) / (math.log(r) ** 2 if i else 1) for r in (100.0, 1000.0)]
        check(abs(math.log10(few[1] / few[0]) - power) < 0.1, "(24), the power for a single mass")
    ex = [5 - 4 * p, 8 - 6 * p, 3 - 2 * p, 6 - 4 * p]
    check(max(ex) == 3 - 2 * p, "the largest exponent")

# ---------------------------------------------------------------- signs: (5), (6), the relations
# derivations on points as matrices on (x_1, x_2, x_3, x_4, 1); the words are functions of the points,
# so the product of derivations has the reversed order


def lin(rho, sig):
    """x_rho d_sigma - x_sigma d_rho as the matrix V with (V x)_sigma = x_rho"""
    v = np.zeros((5, 5), complex)
    v[sig, rho] = 1
    v[rho, sig] = -1
    return v


def tra(nu):
    v = np.zeros((5, 5), complex)
    v[nu, 4] = 1
    return v


def bracket(x, y):
    """commutator of the operators: vector fields act on functions, [X, Y] f <-> -[Vx, Vy], reversed once more"""
    return mul(x, y) - mul(y, x)


H = -tra(3)
P = [1j * tra(k) for k in range(3)]
K = [-lin(3, k) for k in range(3)]
J = {(j, k): 1j * lin(j, k) for j in range(3) for k in range(3) if j != k}
for j in range(3):
    close(bracket(H, P[j]), 0, 0, "[H, P]")
    close(bracket(H, K[j]), 1j * P[j], 0, "[H, K_k] = i P_k")
    for k in range(3):
        close(bracket(P[j], K[k]), 1j * H * (j == k), 0, "[P_j, K_k] = i delta H")
        if j != k:
            close(bracket(K[j], K[k]), -1j * J[(j, k)], 0, "[K_j, K_k] = -i J_jk")
            for n in range(3):
                close(bracket(J[(j, k)], P[n]), 1j * ((n == j) * P[k] - (n == k) * P[j]), 0, "[J, P]")
                close(bracket(J[(j, k)], K[n]), 1j * ((n == j) * K[k] - (n == k) * K[j]), 0, "[J, K]")


def dagger_sum(v):
    out = np.eye(5, dtype=complex)
    term = np.eye(5, dtype=complex)
    for n in range(1, 60):
        term = mul(term, v) / n
        out = out + term
    return out


for beta in (0.3, -1.1):
    for k in range(3):
        u, ui = dagger_sum(1j * beta * K[k]), dagger_sum(-1j * beta * K[k])
        # U^{-1} H U = cosh H + (+-) sinh P_k, a real Lorentz transformation of (H, P)
        got = mul(ui, H, u)
        coef = np.vdot(P[k], got).real / np.vdot(P[k], P[k]).real
        close(got, math.cosh(beta) * H + coef * P[k], 1e-12, "a boost of H")
        check(abs(abs(coef) - math.sinh(abs(beta))) < 1e-12, "sinh")
        other = mul(u, H, ui)
        close((got - other) / (2 * coef), P[k], 1e-12, "(22)")

# the densities (6) and the action (8): a free massless field in two dimensions at the time t
NX = 48
grid = (np.arange(NX) - NX / 2) * 0.35
X1, X2 = np.meshgrid(grid, grid, indexing="ij")
WAVE = 2 * math.pi * np.fft.fftfreq(NX, 0.35)
W1, W2 = np.meshgrid(WAVE, WAVE, indexing="ij")
CELL = 0.35 ** 2


def der(f, k):
    return np.real(np.fft.ifft2(1j * (W1, W2)[k] * np.fft.fft2(f)))


def lap(f):
    return np.real(np.fft.ifft2(-(W1 ** 2 + W2 ** 2) * np.fft.fft2(f)))


def bump():
    c, d = RNG.normal(size=2) * 0.8, RNG.normal(size=3)
    y1, y2 = X1 - c[0], X2 - c[1]
    return (d[0] + d[1] * y1 + d[2] * y2) * np.exp(-(y1 ** 2 + y2 ** 2) / 1.2)


def energy(ph, q):
    return (q ** 2 + der(ph, 0) ** 2 + der(ph, 1) ** 2) / 2


# the sign of T^{0k} = sign * phi_t d_k phi from the conservation law, tested with a function
ph, q, test = bump(), bump(), bump()
dt_energy = q * lap(ph) + der(ph, 0) * der(q, 0) + der(ph, 1) * der(q, 1)
flux = sum(np.sum(q * der(ph, k) * der(test, k)) for k in (0, 1))
SIGN = np.sum(dt_energy * test) / flux
close(SIGN, -1, 1e-9, "conservation fixes the sign of the momentum density")
XX = (X1, X2)


def density(kind, t, ph, q):
    """(6): the component M_4 for the Killing field kind"""
    t00 = energy(ph, q)
    t0 = [SIGN * q * der(ph, k) for k in (0, 1)]
    if kind == "e4":
        return -t00
    if kind[0] == "e":
        return -1j * t0[kind[1]]
    if kind[0] == "boost":
        return XX[kind[1]] * t00 - t * t0[kind[1]]
    return -1j * (X1 * t0[1] - X2 * t0[0])


def action(kind, t, ph, q):
    """(4) on a scalar with x_4 = -it and d_4 = i d_t, and its time derivative"""
    x4 = -1j * t
    if kind == "e4":
        return 1j * q, 1j * lap(ph)
    if kind[0] == "e":
        return der(ph, kind[1]), der(q, kind[1])
    if kind[0] == "boost":
        k = kind[1]
        return x4 * der(ph, k) - XX[k] * 1j * q, -1j * der(ph, k) + x4 * der(q, k) - XX[k] * 1j * lap(ph)
    return X1 * der(ph, 1) - X2 * der(ph, 0), X1 * der(q, 1) - X2 * der(q, 0)


for t in (0.0, 0.9, -1.7):
    for kind in ("e4", ("e", 0), ("e", 1), ("boost", 0), ("boost", 1), ("turn",)):
        ph, q, u, v = bump(), bump(), bump(), bump()
        gen = lambda a, b: np.sum(density(kind, t, a, b)) * CELL
        # [G, phi(u)] = -i dG/dpi(u) and [G, pi(v)] = i dG/dphi(v); G is quadratic, so differences are exact
        by_pi = (gen(ph, q + u) - gen(ph, q - u)) / 2
        by_phi = (gen(ph + v, q) - gen(ph - v, q)) / 2
        d_phi, d_pi = action(kind, t, ph, q)
        close(-1j * by_pi, np.sum(d_phi * u) * CELL, 1e-8, "(6) and (8) on the field, " + str(kind))
        close(1j * by_phi, np.sum(d_pi * v) * CELL, 1e-8, "(6) and (8) on its time derivative, " + str(kind))

# ---------------------------------------------------------------- the improvements
EPS = np.zeros((4, 4, 4, 4))
for perm in itertools.permutations(range(4)):
    sgn = 1
    for i, j in itertools.combinations(range(4), 2):
        if perm[i] > perm[j]:
            sgn = -sgn
    EPS[perm] = sgn
for _ in range(20):
    k, rv = RNG.normal(size=4), RNG.normal(size=4)           # d_mu -> k_mu, index 3 is the fourth direction
    c1 = np.outer(rv, k) - np.eye(4) * np.dot(k, rv)
    c3 = np.einsum("mnrs,r,s->mn", EPS, k, rv)
    close(np.einsum("m,mn->n", k, c1), 0, 1e-12, "C^1 is conserved")
    close(np.einsum("m,mn->n", k, c3), 0, 1e-12, "C^3 is conserved")
    # no derivative in the direction 4 in the components with mu = 4
    k0 = k.copy()
    k0[3] = 0
    c10 = np.outer(rv, k0) - np.eye(4) * np.dot(k0, rv)
    c30 = np.einsum("mnrs,r,s->mn", EPS, k0, rv)
    close(c1[3], c10[3], 1e-12, "C^1_{4 nu} has derivatives in space only")
    close(c3[3], c30[3], 1e-12, "C^3_{4 nu} has derivatives in space only")
    anti = np.array([((c - c.T) / 2).ravel() for c in (c1, c3)])
    check(np.linalg.matrix_rank(anti) == 2, "the antisymmetric parts are independent")
    check(np.max(np.abs(c1[0] - c10[0])) > 1e-9, "the other components have it")
    extra = np.zeros((4, 4))
    extra[0, 0], extra[1, 0] = k[1] * rv[2], -k[0] * rv[2]
    close(mul(k, extra), 0, 1e-12, "the example after Lemma 1 is conserved")
    span = np.array([c1.ravel(), c3.ravel()]).T
    best = np.linalg.lstsq(span, extra.ravel(), rcond=None)[0]
    check(np.linalg.norm(mul(span, best) - extra.ravel()) > 0.1 * np.linalg.norm(extra), "it is not of the form (1)")

# ---------------------------------------------------------------- the argument with the identity of Jacobi


def gcom(a, pa, b, pb):
    return mul(a, b) - (-1) ** (pa * pb) * mul(b, a)


NN = 3
GR = np.diag(np.concatenate([np.ones(NN), -np.ones(NN)]))


def graded(parity):
    m = RNG.normal(size=(2 * NN, 2 * NN))
    sg = np.diag(GR)
    return m * (np.multiply.outer(sg, sg) == (1 if parity == 0 else -1))


def charge(inside, outside):
    """a local density summed over two regions: the second region carries the sign of the first"""
    return np.kron(inside, np.eye(2 * NN)) + np.kron(GR, outside)


for pa in (0, 1):
    qin, bin_ = graded(1), graded(1)
    q, qb = charge(qin, graded(1)), charge(bin_, graded(1))
    cut = charge(qin, graded(1))                       # agrees with q in the first region only
    a = np.kron(graded(pa), np.eye(2 * NN))
    close(gcom(cut, 1, a, pa), gcom(q, 1, a, pa), 1e-10, "the localized charge acts as the charge")
    tensor, full = gcom(qb, 1, cut, 1), gcom(qb, 1, q, 1)
    check(np.max(np.abs(tensor - full)) > 0.1, "the two anticommutators are different")
    close(gcom(tensor, 0, a, pa), gcom(full, 0, a, pa), 1e-9, "(9) gives (8) for the translations")
    inner = gcom(gcom(qb, 1, a, pa), pa + 1, cut, 1)
    close(inner, gcom(gcom(qb, 1, a, pa), pa + 1, q, 1), 1e-9, "the variation of A is local too")
# (18): the shell part grows and moves away, so it converges on finite vectors and not on the vector used here
SIZE = 280
HD = np.diag(np.arange(SIZE, dtype=float) / 40)
base = 1 / (1.0 + np.arange(SIZE)) ** 2
for s in (0.5, 2.0):
    errs, push = [], []
    for n in (16, 64, 256):
        shell = np.zeros((SIZE, SIZE))
        shell[n + 1, n] = shell[n, n + 1] = 10.0 * n ** 3
        shell[0, 1] = shell[1, 0] = n ** (-0.5)
        w, v = np.linalg.eigh(HD + shell)
        un = np.einsum("ij,j,kj->ik", v, np.exp(1j * s * w), v)
        errs.append(np.linalg.norm(mul(un, base) - np.exp(1j * s * np.diag(HD)) * base))
        push.append(np.linalg.norm(mul(shell, base)))
    check(errs[2] < 0.3 * errs[0] and errs[2] < 0.15, "(18) in a finite model")
    check(push[2] > 10 * push[0], "the approximants do not converge on this vector")

# (28) and (29) with t^nu = gamma_nu C^{-1}
ZZ = np.zeros((2, 2))
GAM = [np.block([[ZZ, -1j * v], [1j * v, ZZ]]) for v in PAULI] + [np.block([[ZZ, np.eye(2)], [np.eye(2), ZZ]])]
CC = mul(GAM[1], GAM[3])
for v in GAM:
    close(mul(CC, v), -mul(v.T, CC), 1e-12, "charge matrix")
TN = [mul(v, np.linalg.inv(CC))[:2, 2:] for v in GAM]
EPS2 = np.array([[0, 1], [-1, 0]])
both = sum(np.einsum("ab,cd->abcd", v, v) for v in TN)
ratio = both[0, 0, 1, 1]
close(both, ratio * np.einsum("ac,bd->abcd", EPS2, EPS2), 1e-12, "(3) of the algebra note, the form")
check(abs(abs(ratio) - 2) < 1e-12, "(3) of the algebra note, the size")
SS = np.linalg.inv(TN[3]).T
SIG = [1j * mul(v, SS.T) for v in TN[:3]]
for i in range(3):
    close(SIG[i], SIG[i].conj().T, 1e-12, "sigma_k is Hermitian")
    for j in range(3):
        close(mul(SIG[i], SIG[j]) + mul(SIG[j], SIG[i]), 2 * (i == j) * np.eye(2), 1e-12, "sigma_k")
for _ in range(5):
    mass, p = RNG.uniform(0, 2), RNG.normal(size=3)
    e = math.sqrt(mass ** 2 + np.dot(p, p))
    right = -(TN[3] * e + 1j * sum(c * v for c, v in zip(p, TN)))      # (28) divided by a
    star = -mul(right, SS.T)                                          # Q* = - S Qbar
    close(star, e * np.eye(2) + sum(c * v for c, v in zip(p, SIG)), 1e-12, "from (28) to (29)")
    ev = np.sort(np.linalg.eigvalsh(star))
    close(ev, [e - math.sqrt(np.dot(p, p)), e + math.sqrt(np.dot(p, p))], 1e-10, "the spectrum of the anticommutator")

print("PASS", COUNT, "comparisons")
