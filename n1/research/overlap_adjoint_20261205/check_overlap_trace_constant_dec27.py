#!/usr/bin/env python3
"""Finite checks for overlap_trace_constant_dec27.md and for the review of PR 1010.

Exact rational arithmetic, except for the two blocks marked "floating point".
Finite identities and models only. No estimate of the packets is tested.
"""
from fractions import Fraction as Q
from itertools import combinations, product
import math
import random

COUNT = {}


def ok(block, cond, text=""):
    if not cond:
        raise SystemExit(f"FAIL {block}: {text}")
    COUNT[block] = COUNT.get(block, 0) + 1


PLANES = list(combinations(range(4), 2))


# ---------------------------------------------------------------- free curvature
class Jet:
    """Second-order Taylor polynomials in four variables with rational coefficients."""

    def __init__(self, c, g=None, h=None):
        self.c = Q(c)
        self.g = g or [Q(0)] * 4
        self.h = h or [[Q(0)] * 4 for _ in range(4)]

    def __add__(self, o):
        return Jet(self.c + o.c, [a + b for a, b in zip(self.g, o.g)],
                   [[self.h[i][j] + o.h[i][j] for j in range(4)] for i in range(4)])

    def __mul__(self, o):
        g = [self.c * o.g[i] + o.c * self.g[i] for i in range(4)]
        h = [[self.c * o.h[i][j] + o.c * self.h[i][j] + self.g[i] * o.g[j] + self.g[j] * o.g[i]
              for j in range(4)] for i in range(4)]
        return Jet(self.c * o.c, g, h)

    def inv(self):
        c = 1 / self.c
        g = [-c * c * self.g[i] for i in range(4)]
        h = [[-c * c * self.h[i][j] + 2 * c ** 3 * self.g[i] * self.g[j] for j in range(4)] for i in range(4)]
        return Jet(c, g, h)


def curvature_pairs(x):
    """<F_p(x) F_p'(0)> for the propagator delta/|x|^2, by exact differentiation."""
    var = [Jet(x[i], [Q(i == j) for j in range(4)]) for i in range(4)]
    r2 = Jet(0)
    for v in var:
        r2 = r2 + v * v
    d2 = r2.inv().h                       # second derivatives of 1/|x|^2
    # A_mu(x) A_rho(y): d/dx_mu d/dy_rho = - d2
    def prop(i, j):
        return -d2[i][j]
    c = []
    for (m, n) in PLANES:
        row = []
        for (r, s) in PLANES:
            row.append(prop(m, r) * (n == s) - prop(m, s) * (n == r) - prop(n, r) * (m == s) + prop(n, s) * (m == r))
        c.append(row)
    return c


def star(p):
    rest = tuple(i for i in range(4) if i not in p)
    perm = p + rest
    inv = sum(1 for i in range(4) for j in range(i + 1, 4) if perm[i] > perm[j])
    return PLANES.index(rest), (-1) ** inv


def test_free():
    pts = [(1, 0, 0, 0), (1, 2, 2, 0), (1, 1, 1, 1), (2, 3, 6, 0), (1, 2, 4, 10), (3, -1, 2, 5)]
    for x in pts:
        x = [Q(v) for v in x]
        r2 = sum(v * v for v in x)
        c = curvature_pairs(x)
        # c = 4/r^4 times an orthogonal symmetric matrix that anticommutes with the dual
        for i in range(6):
            for j in range(6):
                s = sum(c[i][k] * c[j][k] for k in range(6))
                ok("free", s == (16 / r2 ** 4 if i == j else 0), "orthogonality")
                ok("free", c[i][j] == c[j][i], "symmetry")
        tot = sum(v * v for row in c for v in row)
        ok("free", tot * r2 ** 4 == 96, "sum of squares")
        # S = 1/2 sum F^2 in orthonormal colors, propagator 1/(4 pi^2 x^2), three colors
        gram = Q(1, 4) * 2 * 3 * tot / 16
        ok("free", gram * r2 ** 4 == 9, "9/pi^4")
        # the same in the basis of square length 1/4: propagator factor 4, S = 1/8 sum F^2
        gram2 = Q(1, 64) * 2 * 3 * tot
        ok("free", gram2 == gram, "color basis")
        # dual density 1/2 sum F * dual F
        dual = Q(0)
        for i in range(6):
            si, ei = star(PLANES[i])
            for j in range(6):
                sj, ej = star(PLANES[j])
                dual += c[i][j] * ei * ej * c[si][sj]
        gd = Q(1, 4) * 2 * 3 * dual / 16
        ok("free", gd == -gram, "the dual density has the opposite sign")
        mixed = Q(0)
        for i in range(6):
            for j in range(6):
                sj, ej = star(PLANES[j])
                mixed += c[i][j] * ej * c[i][sj]
        ok("free", mixed == 0, "no mixed two-point function")
        # control: without the term 8 n n the value is different
        ok("free", tot != 6 * 16 * 4 / r2 ** 4, "control")


# ---------------------------------------------------------------- unit price
def qmul(a, b):
    return (a[0] * b[0] - a[1] * b[1] - a[2] * b[2] - a[3] * b[3],
            a[0] * b[1] + a[1] * b[0] + a[2] * b[3] - a[3] * b[2],
            a[0] * b[2] - a[1] * b[3] + a[2] * b[0] + a[3] * b[1],
            a[0] * b[3] + a[1] * b[2] - a[2] * b[1] + a[3] * b[0])


def ser_mul(a, b, n=4):
    """product of quaternion valued power series in t up to order n-1"""
    out = [(Q(0),) * 4 for _ in range(n)]
    for i in range(n):
        for j in range(n - i):
            p = qmul(a[i], b[j])
            out[i + j] = tuple(u + v for u, v in zip(out[i + j], p))
    return out


def ser_exp(v, n=4):
    """exp(t v.T) with T_a = -i sigma_a/2, that is the unit quaternion of v/2"""
    q = (Q(0), Q(v[0]) / 2, Q(v[1]) / 2, Q(v[2]) / 2)
    out, cur = [], (Q(1), Q(0), Q(0), Q(0))
    for k in range(n):
        out.append(cur)
        cur = tuple(c / (k + 1) for c in qmul(cur, q))
    return out


def test_price():
    rnd = random.Random(1)
    for _ in range(40):
        a = [[Q(rnd.randint(-5, 5), rnd.randint(1, 4)) for _ in range(3)] for _ in range(4)]
        u = ser_mul(ser_mul(ser_exp(a[0]), ser_exp(a[1])),
                    ser_mul(ser_exp([-x for x in a[2]]), ser_exp([-x for x in a[3]])))
        curl = [a[0][i] + a[1][i] - a[2][i] - a[3][i] for i in range(3)]
        price = [Q(1) * (k == 0) - u[k][0] for k in range(4)]     # 1 - Tr U/2
        ok("price", price[0] == 0 and price[1] == 0, "orders zero and one")
        ok("price", price[2] == sum(c * c for c in curl) / 8, "t^2 curl^2 / 8")
    # 24 plaquettes at a site with weight 1/4: six planes
    ok("price", Q(24, 4) == 6, "planes per root")


# ---------------------------------------------------------------- constants
class Pi:
    """rational number times a power of pi and of beta"""

    def __init__(self, c, p=0, b=0):
        self.c, self.p, self.b = Q(c), p, b

    def __mul__(self, o):
        o = o if isinstance(o, Pi) else Pi(o)
        return Pi(self.c * o.c, self.p + o.p, self.b + o.b)

    def __truediv__(self, o):
        return Pi(self.c / o.c, self.p - o.p, self.b - o.b)

    def __eq__(self, o):
        return (self.c, self.p, self.b) == (o.c, o.p, o.b)


def test_constants():
    price = Pi(9, -4, -2)                       # <S S> |x|^8 at coupling beta
    theta = Pi(3, -2)                           # theta = 3/pi^2 S
    beta_log = Pi(3, -2)                        # beta = 3/pi^2 log
    tt = theta * theta * price                  # 81/pi^8 beta^-2
    ok("constants", tt == Pi(81, -8, -2), "theta theta at coupling beta")
    tt_log = Pi(tt.c, tt.p) / (beta_log * beta_log)
    ok("constants", tt_log == Pi(9, -4), "log^2 theta theta")
    # algebra (18), (41): X Xbar -> 96 s, X X -> 0, theta = (X + Xbar)/2, dR = (X - Xbar)/3
    s_unit = Q(1)
    xx = {("X", "Y"): 96 * s_unit, ("Y", "X"): 96 * s_unit, ("X", "X"): Q(0), ("Y", "Y"): Q(0)}
    def pair(u, v):
        return sum(u[a] * v[b] * xx[a, b] for a in u for b in v)
    th = {"X": Q(1, 2), "Y": Q(1, 2)}
    dr = {"X": Q(1, 3), "Y": Q(-1, 3)}
    ok("constants", pair(th, th) == 48, "48")
    ok("constants", pair(dr, dr) == Q(-64, 3), "-64/3")
    ok("constants", pair(dr, dr) / 16 == Q(-4, 3), "one quarter of the density")
    ok("constants", pair(dr, th) == 0, "no mixed term")
    s = tt_log / Pi(48)
    ok("constants", s == Pi(Q(3, 16), -4), "r rbar b = 3/(16 pi^4)")
    ok("constants", s * Q(-4, 3) == Pi(Q(-1, 4), -4), "law of the density")
    # the same constant from the topological density, without the trace
    # q = g^2/(32 pi^2) F_{mu nu} dual F_{mu nu} = g^2/(16 pi^2) * 2 * (1/2 sum_p F_p dual F_p) * ...
    # F_{mu nu} dual F_{mu nu} = 2 sum_p F_p dual F_p = 4 D with D = 1/2 sum_p F_p dual F_p
    g2 = Pi(4, 0, -1)
    coeff = g2 * Pi(Q(4, 32), -2)
    dd = Pi(-9, -4)                             # canonical <D D> |x|^8
    qq = coeff * coeff * dd
    ok("constants", qq == Pi(Q(-9, 4), -8, -2), "topological density at coupling beta")
    qq_log = Pi(qq.c, qq.p) / (beta_log * beta_log)
    ok("constants", qq_log == Pi(Q(-1, 4), -4), "topological density, log^2 law")
    ok("constants", (qq / tt) == Pi(Q(-1, 36)), "ratio at equal coupling")
    ok("constants", Q(-4, 3) / 48 == Q(-1, 36), "the same ratio from the algebra")
    # controls: index normalization, or the wrong trace factor, break the agreement
    ok("constants", Q(16) * Q(-1, 36) != Q(-1, 36), "control")
    ok("constants", (Pi(1, -2) * Pi(1, -2) * price) * Q(-1, 36) != qq, "control: factor 1/pi^2")


# ---------------------------------------------------------------- packings
def test_packings():
    """A row S_Y of the action joins the exceptional entries that meet Y (Lemma 1)."""
    rnd = random.Random(3)
    n = 6
    sites = range(n)
    supports = [frozenset(range(i, min(n, i + l))) for i in sites for l in (1, 2, 3) if i + l <= n]
    entries = []
    for x in supports:
        for k in range(1, len(x) + 1):
            for j in combinations(sorted(x), k):
                if rnd.random() < 0.7:
                    entries.append((x, frozenset(j), Q(rnd.randint(-3, 3), rnd.randint(1, 5))))
    entries = [e for e in entries if e[2]]

    def packings(d, avoid=frozenset(), start=0):
        """all sets of disjoint supports outside avoid whose flags are exactly d"""
        if not d:
            yield (), Q(1)
        for i in range(start, len(entries)):
            x, j, v = entries[i]
            if x & avoid or not j <= d or (x & d) != j:
                continue
            for rest, w in packings(d - j, avoid | x, i + 1):
                yield (i,) + rest, v * w

    def packsum(d, avoid=frozenset()):
        if avoid & d:
            return Q(0)
        return sum((w for _, w in packings(d, avoid)), Q(0))

    rows = [frozenset(y) for y in [(0,), (2, 3), (1, 2, 3), (4, 5), (0, 1, 2, 3, 4)]]
    for bits in product((0, 1), repeat=n):
        d = frozenset(i for i in sites if bits[i])
        total = packsum(d)
        for y in rows:
            sy = Q(1 + len(y & d), 7)            # any function of the flags near Y
            if not y & d:                        # regular entry: good indicator of Y
                continue
            # joined entries: disjoint supports that all meet Y and contain all flags of Y
            joined = {}
            def grow(i, xs, js, v):
                if y & d <= js:
                    key = (y | xs, js)
                    joined[key] = joined.get(key, Q(0)) + v * sy
                for k in range(i, len(entries)):
                    x, j, w = entries[k]
                    if x & y and not x & xs and j <= d and (x & d) == j:
                        grow(k + 1, xs | x, js | j, v * w)
            grow(0, frozenset(), frozenset(), Q(1))
            val = sum(v * packsum(d - js, xs) for (xs, js), v in joined.items())
            ok("packings", val == sy * total, "joined entries")
            bad = sum(v * packsum(d - js, xs - y) for (xs, js), v in joined.items())
            if bad != val:
                COUNT["packings, control"] = COUNT.get("packings, control", 0) + 1
    if not COUNT.get("packings, control"):
        raise SystemExit("FAIL packings: the control never differs")


def test_marked_packings():
    """(3) and (7) with packing coefficients K + eta1 A(1) + eta2 A(2) + eta1 eta2 A(12)."""
    rnd = random.Random(5)
    n = 5
    sites = range(n)
    subs = [frozenset(c) for k in range(1, 4) for c in combinations(sites, k)]
    table = {}

    def mul(a, b):
        return [a[0] * b[0], a[0] * b[1] + a[1] * b[0], a[0] * b[2] + a[2] * b[0],
                a[0] * b[3] + a[3] * b[0] + a[1] * b[2] + a[2] * b[1]]

    def coefficient(x, j, marks=True):
        v = table.setdefault((x, j), [rnd.randint(-9, 9) for _ in range(4)])
        return v if marks else [v[0], 0, 0, 0]

    def packsum(flags, avoid):
        if not flags:
            return [1, 0, 0, 0]
        first, total = min(flags), [0] * 4
        for x in subs:
            if first in x and not x & avoid:
                term = mul(coefficient(x, x & flags), packsum(flags - x, avoid | x))
                total = [a + b for a, b in zip(total, term)]
        return total

    def joined(y, sy, flags, marks):
        total = [0] * 4
        cand = [x for x in subs if x & y and x & flags]

        def grow(i, used, val):
            nonlocal total
            if y & flags <= used:
                total = [a + b for a, b in zip(total, mul(val, packsum(flags - used, used | y)))]
            for k in range(i, len(cand)):
                x = cand[k]
                if not x & used:
                    grow(k + 1, used | x, mul(val, coefficient(x, x & flags, marks)))
        grow(0, frozenset(), [sy, 0, 0, 0])
        return total

    lost = 0
    for k in range(1, n + 1):
        for flags in map(frozenset, combinations(sites, k)):
            full = packsum(flags, frozenset())
            for y in subs[::3]:
                if not y & flags:
                    continue
                sy = rnd.randint(1, 9)
                ok("marked packings", joined(y, sy, flags, True) == [sy * v for v in full], "marks kept")
                lost += joined(y, sy, flags, False) != [sy * v for v in full]
    if not lost:
        raise SystemExit("FAIL marked packings: the control never differs")
    COUNT["marked packings, control"] = lost


# ---------------------------------------------------------------- derivative of the marked state
def test_labels():
    """d/d delta of the coefficient of eta_1 eta_2 = one more label (Lemma 2)."""
    rnd = random.Random(5)
    # states with three configurations; E, A1, A2, A12 polynomials in delta (value, slope)
    for _ in range(60):
        m = 3
        val = lambda: [Q(rnd.randint(-4, 4), rnd.randint(1, 3)) for _ in range(m)]
        w = [Q(rnd.randint(1, 5)) for _ in range(m)]            # weight at delta_0
        de, a1, d1, a2, d2, a12, d12 = (val() for _ in range(7))
        # rho = w (1 + eps de), generating function w exp(eta1 a1 + eta2 a2 + eta1 eta2 a12)
        z0 = sum(w)
        z1 = sum(w[i] * de[i] for i in range(m))
        v0 = sum(w[i] * (a1[i] * a2[i] + a12[i]) for i in range(m))
        v1 = sum(w[i] * (de[i] * (a1[i] * a2[i] + a12[i]) + d1[i] * a2[i] + a1[i] * d2[i] + d12[i]) for i in range(m))
        lhs = (v1 * z0 - v0 * z1) / z0 ** 2
        # label family {0}=de, {0,i}=d_i, {0,1,2}=d12: coefficient of zeta eta1 eta2 in the logarithm rule
        blocks = {(0,): de, (1,): a1, (2,): a2, (0, 1): d1, (0, 2): d2, (1, 2): a12, (0, 1, 2): d12}
        parts = [((0,), (1,), (2,)), ((0, 1), (2,)), ((0, 2), (1,)), ((1, 2), (0,)), ((0, 1, 2),)]
        tot = sum(w[i] * math.prod((blocks[b][i] for b in p), start=Q(1)) for p in parts for i in range(m))
        rhs = tot / z0 - (v0 / z0) * (z1 / z0)
        ok("labels", lhs == rhs, "derivative of the normalized value")
        wrong = sum(w[i] * math.prod((blocks[b][i] for b in p), start=Q(1)) for p in parts[:1] + parts[3:4]
                    for i in range(m)) / z0 - (v0 / z0) * (z1 / z0)
        if wrong != rhs:
            COUNT["labels, control"] = COUNT.get("labels, control", 0) + 1


# ---------------------------------------------------------------- the tangent of a flow
def test_flow():
    """An exact model: a two-parameter flow with one redundant direction.

    State (b, y), maps b' = b - l + k/b + y^2/7, y' = y/3 + 1/b. The response of a function of the last
    state to delta, written at every level, is the pairing of the tangent there with the pulled-back
    covector. If the covector space is the span of (theta, null), the coefficient of theta does not
    depend on the level at which the tangent is taken.
    """
    rnd = random.Random(7)
    for _ in range(12):
        l, k = Q(rnd.randint(1, 3), 5), Q(rnd.randint(1, 4), 3)
        b, y = Q(rnd.randint(20, 30)), Q(rnd.randint(-2, 2), 3)
        tb, ty = Q(1), Q(rnd.randint(-2, 2), 5)
        tang, jac = [(tb, ty)], []
        for _ in range(5):
            j = ((1 - k / b ** 2, 2 * y / 7), (-1 / b ** 2, Q(1, 3)))
            b, y = b - l + k / b + y * y / 7, y / 3 + 1 / b
            tb, ty = j[0][0] * tb + j[0][1] * ty, j[1][0] * tb + j[1][1] * ty
            tang.append((tb, ty))
            jac.append(j)
        cov = [(Q(rnd.randint(1, 5)), Q(rnd.randint(-5, 5)))]
        for j in reversed(jac):
            c = cov[0]
            cov.insert(0, (c[0] * j[0][0] + c[1] * j[1][0], c[0] * j[0][1] + c[1] * j[1][1]))
        vals = {t[0] * c[0] + t[1] * c[1] for t, c in zip(tang, cov)}
        ok("flow", len(vals) == 1, "one response at all levels")
        ok("flow", len({t[0] for t in tang}) > 1, "the tangent itself changes")


# ---------------------------------------------------------------- two scales (floating point)
def test_two_scales():
    """(X + kappa) d log G = C + err determines X from the scales T, 2T, 4T if G ~ 1/tau^2."""
    for kappa in (3.29, 1.7):
        for c1 in (0.0, 0.8, -1.3):
            G = lambda t: (1 + c1 / t) / t ** 2
            for T in (40.0, 160.0, 640.0):
                a = math.log(G(2 * T) / G(T))
                b = math.log(G(4 * T) / G(2 * T))
                ok("two scales", abs(a + 2 * math.log(2)) < 3 / T and abs(b + 2 * math.log(2)) < 3 / T, "logarithms")
                for X, C in ((-kappa, 0.0), (-kappa + 0.3, 0.4), (0.5, -2.0)):
                    e1, e2 = (X + kappa) * a - C * T, (X + kappa) * b - 2 * C * T
                    ok("two scales", abs((2 * e1 - e2) - (X + kappa) * (2 * a - b)) < 1e-8 * (1 + abs(C) * T), "elimination")
                    ok("two scales", abs(2 * a - b) > 1, "the coefficient does not vanish")
            # control: a power of the distance would not separate the two functions
            P = lambda t: math.exp(-0.7 * t)
            a, b = math.log(P(80) / P(40)), math.log(P(160) / P(80))
            ok("two scales", abs(2 * a - b) < 1e-9, "control: a pure power gives no information")


# ---------------------------------------------------------------- lattice Maxwell field (floating point)
def test_lattice():
    """|x|^8 pi^4/3 times the two-point function of S = 1/2 sum_p <F_p, h F_p> for one free lattice color."""
    import numpy as np
    n = 28
    k = 2 * np.pi * np.fft.fftfreq(n)
    g = np.meshgrid(k, k, k, k, indexing="ij", sparse=True)
    d = [np.exp(1j * x) - 1 for x in g]
    k2 = np.broadcast_to(sum(abs(x) ** 2 for x in d), (n,) * 4).copy()
    k2[0, 0, 0, 0] = 1.0
    points = [(4, 4, 0, 0), (5, 5, 0, 0), (3, 3, 3, 3), (4, 4, 4, 4)]

    def gram(h):
        out = {r: 0.0 for r in points}
        for (m, v) in PLANES:
            for (r, s) in PLANES:
                num = 0
                for (i, a, sa) in ((v, m, 1), (m, v, -1)):
                    for (j, c, sc) in ((s, r, 1), (r, s, -1)):
                        if i == j:
                            num = num + sa * sc * d[a] * np.conj(d[c])
                if isinstance(num, int):
                    continue
                c0, c1, c2 = (np.fft.fftn(num / k2 * f) / n ** 4 for f in (1.0, h, h * h))
                for x in points:
                    out[x] += (abs(c1[x]) ** 2 + (c0[x] * np.conj(c2[x])).real) / 2
        return {x: v * 0.5 * sum(t * t for t in x) ** 4 * math.pi ** 4 / 3 for x, v in out.items()}

    unit = gram(np.ones_like(k2))
    smooth = gram(1 + 0.15 * k2 / (1 + 0.1 * k2))
    half = gram(0.5 * np.ones_like(k2))
    ok("lattice", abs(unit[5, 5, 0, 0] - 1) < 0.01, "constant 9/pi^4 for three colors")
    ok("lattice", 1 < unit[5, 5, 0, 0] < unit[4, 4, 0, 0], "approach from above")
    ok("lattice", unit[3, 3, 3, 3] < unit[4, 4, 4, 4] < 1, "approach from below")
    for x in points:
        ok("lattice", abs(smooth[x] - unit[x]) < 1e-3, "only h(0) matters")
        ok("lattice", abs(half[x] / unit[x] - 0.25) < 1e-9, "control: h(0) = 1/2 gives another constant")


if __name__ == "__main__":
    test_free()
    test_price()
    test_constants()
    test_packings()
    test_marked_packings()
    test_labels()
    test_flow()
    test_two_scales()
    test_lattice()
    for name, c in COUNT.items():
        print(f"{name:22s} {c}")
    print(f"PASS, {sum(c for b, c in COUNT.items() if 'control' not in b)} comparisons")
