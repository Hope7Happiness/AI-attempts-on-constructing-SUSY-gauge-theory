#!/usr/bin/env python3
"""Finite checks for overlap_norm_charges_dec26.md: the profile, the vacuum vector, the products."""
import cmath
import itertools
import math

import numpy as np

COUNT = 0


def check(ok, what):
    global COUNT
    COUNT += 1
    if not bool(ok):
        raise SystemExit("FAILED: " + what)


ZETA = sum(j ** (-4 / 3) for j in range(1, 200001)) + 3 * 200000.5 ** (-1 / 3)
check(abs(ZETA - 3.6009377504588624) < 1e-9, "zeta(4/3)")
RNG = np.random.default_rng(20261226)

# ---------------------------------------------------------------- the profile (6)


def log_ghat(z, tau, n=4000):
    """log |ghat(z)| for complex z; the factors with j > n are treated to second order"""
    a = tau / ZETA
    aj = a * np.arange(1, n + 1) ** (-4 / 3)
    w = aj * z
    small = np.abs(w) < 1e-3
    im = np.abs(np.imag(w))
    with np.errstate(divide="ignore", invalid="ignore"):
        # sin w = e^{|Im w|} (...) to avoid overflow
        s = np.abs((np.exp(1j * w - im) - np.exp(-1j * w - im)) / 2) / np.abs(w)
    lg = np.where(small, np.real(-w * w / 6), im + np.log(np.maximum(s, 1e-300)))
    tail = -(a * z) ** 2 / 6 * (3 / 5) * (n + 0.5) ** (-5 / 3)
    return float(np.sum(lg) + np.real(tail))


def ghat(e, tau, n=4000):
    """ghat for real e, with sign"""
    a = tau / ZETA
    aj = a * np.arange(1, n + 1) ** (-4 / 3)
    out = np.empty(len(e))
    for i, x in enumerate(e):
        out[i] = np.prod(np.sinc(aj * x / np.pi)) * math.exp(-(a * x) ** 2 / 10 * (n + 0.5) ** (-5 / 3))
    return out


def second(e, b, e0):
    """cos sqrt(M e - b^2) / cosh b for real e"""
    m = b * b / e0
    w = m * np.asarray(e, float) - b * b
    r, s = np.sqrt(np.maximum(w, 0)), np.sqrt(np.maximum(-w, 0))
    return np.where(w >= 0, np.cos(r) / math.cosh(b), (np.exp(s - b) + np.exp(-s - b)) / (1 + math.exp(-2 * b)))


for tau in (1.0, 3.0):
    a = tau / ZETA
    for _ in range(200):
        z = complex(*(RNG.normal(size=2))) * 10 ** RNG.uniform(-1, 3.5)
        check(log_ghat(z, tau) <= tau * abs(z.imag) + 1 - (a * abs(z) / math.e) ** 0.75 + 1e-6, "(7)")
    # log ghat(iy) = tau y - c (a y)^{3/4} + ..., c = int (x - log(sinh x / x)) (3/4) x^{-7/4} dx
    xs = np.geomspace(1e-14, 1e14, 400001)
    lsh = np.where(xs < 1e-3, xs - xs ** 2 / 6, np.log(2 * np.maximum(xs, 1e-3))
                   - np.log1p(-np.exp(-2 * np.maximum(xs, 1e-3))))
    dl = math.log(xs[1] / xs[0])
    cst = np.sum(lsh * 0.75 * xs ** (-0.75)) * dl
    for y in (2e3, 2e4, 2e5):
        lost = tau * y - log_ghat(1j * y, tau, 200000)
        check(lost > 0 and abs(lost / (cst * (a * y) ** 0.75) - 1) < 6 / (a * y) ** 0.5, "exponential type tau")
for _ in range(200):
    w = complex(*(RNG.normal(size=2))) * 10 ** RNG.uniform(-1, 3)
    check(abs(cmath.cos(cmath.sqrt(w))) <= math.exp(abs(w) ** 0.5) * (1 + 1e-12), "bound for cos sqrt w")
# An absolute signed real-frequency test of the finite sinc product and its tail.
for z, tau in ((.8, 1.0), (1.0, 3.0), (2.0, 1.0)):
    direct = math.log(abs(ghat([z], tau, n=8)[0]))
    check(abs(log_ghat(z, tau, n=8) - direct) < 1e-10, "finite product and signed tail correction")

for b, e0 in ((2.0, 0.5), (5.0, 0.01), (9.0, 1e-4)):
    check(abs(second([0.0], b, e0)[0] - 1) < 1e-12, "value one at zero")
    # Above threshold choose the point where sqrt(M E - b^2)=pi; this checks the oscillatory sign.
    e_pi = e0 * (1 + (math.pi / b) ** 2)
    check(abs(second([e_pi], b, e0)[0] + 1 / math.cosh(b)) < 1e-12, "signed cosine at its first minimum")
    low = second(np.linspace(0, e0, 200), b, e0)
    check(np.max(low) <= 1 + 1e-12 and np.min(low) > 0, "Lemma 2 (b), below E_0")
    high = second(e0 * np.geomspace(1, 1e6, 4000), b, e0)
    check(np.max(np.abs(high)) <= 2 * math.exp(-b), "Lemma 2 (b), above E_0")
    check(second([-e0], b, e0)[0] > math.exp(0.4 * b), "large at negative energy")

# the function eta itself: support, integral, not real
TAU, B, E0 = 4.0, 1.5, 0.7
LIM, NE = 400.0, 160001
grid = np.linspace(-LIM, LIM, NE)
de = grid[1] - grid[0]
hat = ghat(grid, TAU, 1500) * second(grid, B, E0)
check(max(abs(hat[0]), abs(hat[-1])) < 1e-12 * np.max(np.abs(hat)), "cut in energy is harmless")


def eta(t):
    return np.sum(hat * np.exp(-1j * grid * t)) * de / (2 * math.pi)


top = max(abs(eta(t)) for t in np.linspace(-TAU, TAU, 81))
for t in (-7.0, -5.0, -4.05, 4.05, 4.6, 6.0, 9.0):
    check(abs(eta(t)) < 1e-9 * top, "support of eta")
check(max(abs(eta(2.0)), abs(eta(-2.0))) > 1e-4 * top, "eta is not zero inside")
ts = np.linspace(-TAU, TAU, 1601)
vals = np.array([eta(t) for t in ts])
check(abs(np.sum(vals) * (ts[1] - ts[0]) - 1) < 1e-6, "integral of eta")
check(np.max(np.abs(vals.imag)) > 0.1 * top, "eta is not real")
for e in (-1.0, 0.4, 2.0):
    back = np.sum(vals * np.exp(1j * e * ts)) * (ts[1] - ts[0])
    ref = ghat([e], TAU)[0] * second([e], B, E0)[0]
    check(abs(back - ref) < 1e-6 * max(1, abs(ref)), "transform of eta")

# Lemma 2 (c): maximum of (M E)^{1/2} - c E^{3/4}
for m, c in ((10.0, 0.3), (1e4, 0.7), (1e7, 0.2)):
    e = np.geomspace(1e-3, 1e22, 400001)
    num = np.max(np.sqrt(m * e) - c * e ** 0.75)
    check(abs(num / (4 * m ** 1.5 / (27 * c * c)) - 1) < 1e-4, "maximum is a multiple of M^{3/2}")

# ---------------------------------------------------------------- the vacuum vector (4), (8)
CUT = 2.0                                     # chi = 1 on |x| <= 1, 0 for |x| >= CUT


def smooth(x):
    x = np.clip(x, 1e-12, 1 - 1e-12)
    f, g = np.exp(-1 / x), np.exp(-1 / (1 - x))
    return g / (f + g)


rr = np.linspace(0, CUT, 4001)
chi = np.where(rr <= 1, 1.0, smooth((rr - 1) / (CUT - 1)))
wr = np.full(len(rr), rr[1])
wr[0] = wr[-1] = rr[1] / 2


def chihat(k):
    return np.array([4 * math.pi * np.sum(wr * chi * rr ** 2 * np.sinc(x * rr / math.pi)) for x in np.atleast_1d(k)])


INTCHI = chihat(0.0)[0]
kk = np.concatenate([np.geomspace(1e-9, 1e-2, 1200), np.linspace(1e-2, 60, 6001)[1:]])
wk = np.gradient(kk)
CH2 = 4 * math.pi * kk ** 4 * chihat(kk) ** 2           # with d^3k k^2
grad = np.gradient(chi, rr)
check(abs(np.sum(wk * CH2) / ((2 * math.pi) ** 3 * 4 * math.pi * np.sum(wr * grad ** 2 * rr ** 2)) - 1) < 2e-3,
      "the weight is the square of the gradient of the cutoff")
# masses: an atom at zero and a density m^{-1/2} near zero, which grows at large m
ms = np.concatenate([[0.0], np.geomspace(1e-12, 30, 60)])
wm = np.concatenate([[0.5], np.gradient(np.sqrt(ms[1:])) * (1 + ms[1:]) ** 2])


def norm2(big, prof, k, sign=1):
    tot = 0.0
    for m, w in zip(ms, wm):
        e = np.sqrt(m * m + (kk / big) ** 2)
        tot += w * np.sum(wk * CH2 * (1 + e) ** (2 * k) * prof(sign * e) ** 2)
    return big * tot


# Absolute norm in the synthetic spectral model: cancel the energy weight using the profile.
# The independent spatial normalization is Parseval's gradient integral, not norm2 at another R.
for k in (0, 1, 2):
    r = 10.0
    expected = r * np.sum(wm) * (2 * math.pi) ** 3 * 4 * math.pi * np.sum(wr * grad ** 2 * rr ** 2)
    val = norm2(r, lambda e: (1 + e) ** (-k), k)
    check(abs(val / expected - 1) < 2e-3, "absolute spectral and Sobolev normalization")

ETAB = np.concatenate([[0.0], np.geomspace(1e-8, 100, 6000)])
for tau in (1.0,):
    gtab = ghat(ETAB, tau, 1500)

    def usual(e):
        return np.interp(np.abs(e), ETAB, gtab)

    for k in (0, 2):
        old = [norm2(r, usual, k) for r in (10.0, 100.0, 1000.0)]
        check(abs(old[2] / old[1] / 10 - 1) < 0.1, "a fixed real profile: the square grows like R")
        for p in (2, 3):
            new = []
            for r in (10.0, 100.0, 1000.0):
                b, e0 = p * math.log(r), r ** (-p)
                new.append(norm2(r, lambda e: usual(e) * second(e, b, e0), k) * r ** (2 * p - 1))
            ref = 4 * norm2(1000.0, usual, k) / 1000.0
            check(max(new) < 1.05 * ref, "(8)")
            check(min(new) > 0.02 * ref, "(8), the power of R is reached")
# the part below E_0 is phase space only
for r, p in ((30.0, 2), (100.0, 2), (30.0, 3)):
    ks = (np.arange(400) + 0.5) / 400 * r ** (1 - p)
    val = r * np.sum(4 * math.pi * ks ** 4 * chihat(ks) ** 2) * r ** (1 - p) / 400
    check(0.97 < val / (4 * math.pi / 5 * INTCHI ** 2 * r ** (6 - 5 * p)) < 1.01, "phase space below E_0")
# a wrong choice: E_0 = 1/R leaves the low energies as they are
bad = [norm2(r, lambda e: usual(e) * second(e, 2 * math.log(r), 1 / r), 0) for r in (100.0, 1000.0)]
check(bad[1] > bad[0] > 1e-3, "with E_0 = 1/R there is no decrease")

# a single mass at the first zero of ghat: with the fixed profile the norm decreases, the exceptional width
MZ = math.pi * ZETA
check(abs(ghat([MZ], 1.0)[0]) < 1e-12, "zero of ghat")
sub = np.linspace(1e-3, 40, 1500)
CS = 4 * math.pi * sub ** 4 * chihat(sub) ** 2
exc = [r * np.sum(CS * ghat(np.sqrt(MZ ** 2 + (sub / r) ** 2), 1.0, 1500) ** 2) * (sub[1] - sub[0]) for r in (100.0, 1000.0)]
check(abs(exc[0] / exc[1] / 1e3 - 1) < 0.05, "exceptional width: the square decreases like R^{-3}")


def log_adjoint(big, p, mass):
    """log of the sum of the squares in Proposition 2 (b), for one mass"""
    b, e0 = p * math.log(big), big ** (-p)
    e = np.sqrt(mass ** 2 + (sub / big) ** 2)
    root = np.sqrt(b * b + b * b / e0 * e)
    lg = np.log(CS * (sub[1] - sub[0]) + 1e-300) + 2 * np.log(np.abs(ghat(e, 1.0, 1500)) + 1e-300)
    lg = lg + 2 * (root - b + np.log1p(np.exp(-2 * root)) - math.log1p(math.exp(-2 * b)))
    return math.log(big) + np.max(lg) + math.log(np.sum(np.exp(lg - np.max(lg))))


for mass in (0.0, 1.0, MZ):
    for p in (2, 3):
        vals3 = [log_adjoint(r, p, mass) / math.log(r) for r in (30.0, 100.0, 300.0, 1000.0)]
        check(all(y > 1.3 * x for x, y in zip(vals3, vals3[1:])) and vals3[0] > 0, "the adjoint: faster than each power")
        power = 0.5 * p if mass > 0 else 0.5 * (p - 1)
        gr = math.log(vals3[3] / vals3[2]) / math.log(1000 / 300)
        check(abs(gr - power) < 0.12 * power + 0.02, "the adjoint: the exponent of R in the exponent")

# ---------------------------------------------------------------- Proposition 2


def two_sided(theta, prof):
    """left side of (14) for the atom of weight one, R = 1, eta with support |t| <= theta"""
    return float(np.sum(wk * CH2 * (np.abs(prof(kk)) ** 2 + np.abs(prof(-kk)) ** 2)))


def bump_hat(e, width):
    return np.interp(np.abs(e) * width, ETAB, gtab)


for theta in (0.3, 1.0, 2.0):
    low = 180 * math.pi ** 2 * (theta + CUT) ** (-5) * INTCHI ** 2
    for trial in range(40):
        n = RNG.integers(1, 6)
        sh = RNG.uniform(-0.7, 0.7, size=n) * theta
        co = RNG.normal(size=n) + 1j * RNG.normal(size=n)
        co = co / np.sum(co)

        def prof(e):
            return bump_hat(e, 0.3 * theta) * sum(c * np.exp(1j * s * e) for c, s in zip(co, sh))

        check(two_sided(theta, prof) >= low, "(14)")
    for b, e0 in ((1.0, 1.0), (2.0, 1.0), (3.0, 2.0)):
        def prof(e):
            return bump_hat(e, theta) * second(e, b, e0)
        pos = float(np.sum(wk * CH2 * np.abs(prof(kk)) ** 2))
        neg = float(np.sum(wk * CH2 * np.abs(prof(-kk)) ** 2))
        check(pos + neg >= low, "(14) for the profile (6)")
        check(neg > 5 * pos, "the adjoint pays for the charge")
# a profile for which the charge alone is far below the bound
def far(e):
    return bump_hat(e, 2.0) * second(e, 8.0, 0.6)


LOW = 180 * math.pi ** 2 * (2.0 + CUT) ** (-5) * INTCHI ** 2
pos = float(np.sum(wk * CH2 * np.abs(far(kk)) ** 2))
neg = float(np.sum(wk * CH2 * np.abs(far(-kk)) ** 2))
check(pos < LOW / 5 and pos + neg > 5 * LOW, "one charge can be below (14), not both")
# (15): random functions with two zeros at the ends, and the case of equality
for kappa in (1.0, 2.5):
    t = np.linspace(-kappa, kappa, 20001)
    dt = t[1] - t[0]
    for trial in range(30):
        co = RNG.normal(size=4) + 1j * RNG.normal(size=4)
        if trial == 0:
            co = np.array([1.0, 0, 0, 0])
        g = (kappa ** 2 - t ** 2) ** 2 * sum(c * (t / kappa) ** n for n, c in enumerate(co))
        g2 = np.gradient(np.gradient(g, dt, edge_order=2), dt, edge_order=2)
        ratio = 0.25 * 8 * kappa ** 5 / 45 * np.sum(np.abs(g2) ** 2) * dt / abs(np.sum(g) * dt) ** 2
        check(ratio > 1 - 1e-3, "(15)")
        if trial == 0:
            check(ratio < 1 + 1e-3, "(15), equality")
# (14) for a long time and the best profile: the constant is right
THETA = 200.0
s_ = np.linspace(1e-6, 0.3, 30001)
t = np.linspace(-THETA, THETA, 4001)
best = (THETA ** 2 - t ** 2) ** 2
best = best / np.sum(best)
hh = np.array([np.sum(best * np.cos(x * t)) for x in s_])
left = 2 * 4 * math.pi * np.sum(s_ ** 4 * chihat(s_) ** 2 * hh ** 2) * (s_[1] - s_[0])
check(1 < left / (180 * math.pi ** 2 * (THETA + CUT) ** (-5) * INTCHI ** 2) < 1.1, "constant in (14)")

# ---------------------------------------------------------------- (3) and the induction (12) in a finite model
NM = 7


def fermi(n):
    sz, sm = np.diag([1.0, -1.0]), np.array([[0.0, 1.0], [0.0, 0.0]])
    out = []
    for i in range(n):
        m = np.eye(1)
        for j in range(n):
            m = np.kron(m, sz if j < i else (sm if j == i else np.eye(2)))
        out.append(m)
    return out


C = fermi(NM)
DIM = 2 ** NM
VAC = np.zeros(DIM)
VAC[0] = 1.0
PAR = np.eye(DIM)
for c in C:
    PAR = np.dot(PAR, np.eye(DIM) - 2 * np.dot(c.T, c))


def mul(*x):
    out = x[0]
    for y in x[1:]:
        out = np.dot(out, y)
    return out


def comm(x, px, y, py):
    return mul(x, y) - (-1) ** (px * py) * mul(y, x)


# modes 0..3 are local, 4, 5, 6 are the shells of three localized charges with small vacuum part
QG = mul(C[1].T, C[0]) * 0 + mul(C[0].T, C[1], C[2]) + 0.7 * mul(C[3].T, C[1], C[0]) + 0.4 * C[2] * 0
check(np.max(np.abs(np.dot(QG, VAC))) == 0, "the global charge annihilates the vacuum")
SMALL = [1e-2, 1e-4, 1e-9]
XS = [QG + s * C[4 + i].T + 30.0 * C[4 + i] for i, s in enumerate(SMALL)]
AS = [(C[0].T + 0.3 * C[1], 1), (mul(C[1].T, C[2].T) + 0.2 * mul(C[3].T, C[0]), 0), (C[2].T + C[3].T, 1)]
for x, s in zip(XS, SMALL):
    check(abs(np.linalg.norm(np.dot(x, VAC)) - s) < 1e-15, "size of the vacuum vector")
    for a_, pa in AS:
        check(np.max(np.abs(comm(x, 1, a_, pa) - comm(QG, 1, a_, pa))) < 1e-12, "(2)")
        left = mul(x, a_, VAC)
        right = mul(QG, a_, VAC) + (-1) ** pa * mul(a_, x, VAC)
        check(np.max(np.abs(left - right)) < 1e-12, "(3)")


# a word A_0 T_1 A_1 T_2 A_2 Omega that is not zero in the limit
W0 = np.eye(DIM) + 0.2 * mul(C[0].T, C[3].T)
W1, W2 = C[1].T + 0.5 * C[0].T, mul(C[1].T, C[2].T)


def word(t1, t2):
    return mul(W0, t1, W1, t2, W2, VAC)


exact = word(QG, QG)
check(np.linalg.norm(exact) > 0.5, "the limit is not zero")


def allowed(i, j):
    return 1.5 * (SMALL[i] + SMALL[j])


for i, j in itertools.permutations(range(3), 2):
    check(np.linalg.norm(word(XS[i], XS[j]) - exact) <= allowed(i, j), "Theorem 2 for different indices")
    check(np.linalg.norm(word(XS[i], 0 * QG) - exact) > allowed(i, j), "a wrong limit is seen")
for i in range(3):
    check(np.linalg.norm(word(XS[i], XS[i]) - exact) > 4 * allowed(i, i), "equal indices are worse")
same = np.linalg.norm(mul(XS[2], XS[2], VAC) - mul(QG, QG, VAC))
check(abs(same - 30 * SMALL[2]) < 1e-12, "equal index: small factor times the large one")
# (12): the word D with the smaller charge inside
d_op = mul(XS[0], AS[1][0], AS[2][0])
check(np.max(np.abs(mul(XS[1], d_op, VAC) - mul(QG, d_op, VAC) - mul(d_op, XS[1], VAC))) < 1e-9, "(12)")

# (10) in logarithms: the other factors are exp(K (p log R)^3 R^{3p/2}), the small vector is R_n^{1/2 - p}
for p in (2, 3):
    for big_k in (1.0, 50.0):
        def others(lr):
            """log of the logarithm of the other factors at log R = lr"""
            return math.log(big_k) + 3 * math.log(p * lr) + 1.5 * p * lr

        margins = [math.log(p - 0.5) + 2 * p * lr - others(lr) for lr in (20.0, 40.0, 80.0)]
        check(margins[0] > 0 and margins[1] > margins[0] + 5 and margins[2] > margins[1] + 10, "(10) is enough")
        # with R_{n+1} = R_n^q the logarithm of the small vector is (p - 1/2) q log R_n only
        for q in (10.0, 1e6):
            check(math.log((p - 0.5) * q * 40.0) < others(40.0), "a power of R_n in (10) is not enough for the proof")

print("PASS", COUNT, "comparisons")
