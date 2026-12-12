"""Exact two-quartet complementary minors and four-row checks."""
from collections import Counter
from fractions import Fraction as F
from itertools import permutations, product
from math import prod
from random import Random

counts = Counter()
rng = Random(841006)


def ok(case, result):
    if not result:
        raise AssertionError(case)
    counts[case] += 1


def sign(p):
    return (-1)**sum(x > y for i, x in enumerate(p) for y in p[i+1:])


def pf(a, ix):
    if not ix:
        return 1
    return sum((-1)**(j+1)*a[ix[0]][ix[j]]*pf(a, ix[1:j]+ix[j+1:])
               for j in range(1, len(ix)))


def block(x, y):
    return [[0, x, 0, y], [-x, 0, -y, 0], [0, y, 0, -x], [-y, 0, x, 0]]


def combine(aa, bb):
    return [r+[0]*4 for r in aa]+[[0]*4+r for r in bb]


def det4(rows):
    return sum(sign(p)*prod(rows[i][j] for i, j in enumerate(p))
               for p in permutations(range(4)))


def dot(a, b):
    return sum(x*y for x, y in zip(a, b))


def exterior(rows):
    # Ordered wedge of all four rows, in the original fixed basis.
    coeff = {(): 1}
    for row in rows:
        out = Counter()
        for ix, v in coeff.items():
            for j, a in enumerate(row):
                if j not in ix:
                    out[tuple(sorted(ix+(j,)))] += a*v*(-1)**sum(i > j for i in ix)
        coeff = out
    return coeff


def test_minors():
    modes = [(F(0), F(0))]+[(F(1, 1+j*j), F(j, 1+j*j)) for j in range(4)]
    ix = tuple(range(8))
    c = combine(block(1, 0), block(1, 0))
    ok("charge orientation", pf(c, ix) == 1)
    for (x, y), (z, w), m in product(modes, modes, (F(0), F(1, 3), F(1))):
        a, b, h, k = m+(1-m)*x, (1-m)*y, m+(1-m)*z, (1-m)*w
        u, v = a*a+b*b, h*h+k*k
        q = combine(block(a, b), block(h, k))
        ok("quartet spectrum", u == m*m+(1-m*m)*x and v == m*m+(1-m*m)*z)
        ok("density", pf(q, ix) == u*v)
        for i, j in product(ix, repeat=2):
            ok("charge congruence", dot(q[i], q[j]) == (i == j)*(u if i < 4 else v))
        rows = [[rng.randrange(-2, 3) for j in ix] for i in range(4)]
        value = 0
        for ids, r in exterior(rows).items():
            other = tuple(i for i in ix if i not in ids)
            value += r*sign(ids+other)*pf(q, other)
        if u*v:
            # q^{-1}=-q/u or -q/v on the two orthogonal blocks.
            def read(i, j):
                return sum(rows[i][l]*dot(q[l], rows[j])/(u if l < 4 else v) for l in ix)
            paired = read(0, 1)*read(2, 3)-read(0, 2)*read(1, 3)+read(0, 3)*read(1, 2)
            ok("Berezin four-row order", paired*u*v == value)
        elif u or v:
            null = [r[:4] if not u else r[4:] for r in rows]
            ok("saturated wedge", value == -(u+v)*det4(null))
            ok("restricted norm", value**2 <= (u+v)**2*prod(dot(r, r) for r in null))
        else:
            ok("higher nullity", not value)


def projector():
    probs = [F(0), F(1, 17), F(1, 4), F(1, 3), F(1)]
    m2 = F(1, 2)
    for v in product(probs, repeat=3):
        p = prod(v)
        u = [x+m2*(1-x) for x in v]
        for h2 in (F(1, 9), F(1, 4), F(2, 3)):
            # Site traces sum to four on every rank-four subspace.
            first = [F(rng.randint(0, 16), 4) for i in v]
            local = [first, [4-a for a in first]]
            weights = [sum(t for t, x in zip(y, v) if x <= h2)*(s+2)**2
                       for s, y in enumerate(local)]
            zero = one = expected = F(0)
            for bits in product((0, 1), repeat=3):
                mass = prod(u)*prod((m2*(1-x) if mark else x)/a
                                    for mark, x, a in zip(bits, v, u))
                if not sum(bits):
                    zero += mass
                if sum(bits) == 1 and v[bits.index(1)] <= h2:
                    one += mass*sum(t*row[bits.index(1)] for t, row in zip(weights, local))
            for i, x in enumerate(v):
                if x > h2:
                    continue
                if p:
                    coef = p*(1/x-1)
                elif v.count(0) == 1 and not x:
                    coef = prod(a for a in v if a)
                else:
                    coef = 0
                expected += coef*sum(t*row[i] for t, row in zip(weights, local))/2
            ok("zero probability density", zero == p)
            ok("local one-mark response", one == expected)


def moments():
    # Scalar measure on 0,+2,-2,+1,-1 with exact Gaussian moments through four.
    law = [(0, F(1, 2)), (2, F(1, 12)), (-2, F(1, 12)),
           (1, F(1, 6)), (-1, F(1, 6))]
    for i, m in enumerate((1, 0, 1, 0, 3)):
        ok("moment", sum(p*x**i for x, p in law) == m)
    for _ in range(128):
        rows = [[rng.randint(-3, 3) for k in range(2)] for i in range(4)]
        a = sum(p*q*prod(dot(row, (x, y)) for row in rows)
                for (x, p), (y, q) in product(law, repeat=2))
        b = sum(dot(rows[0], rows[i])*dot(rows[j], rows[k])
                for i, j, k in ((1, 2, 3), (2, 1, 3), (3, 1, 2)))
        ok("shared Gaussian pairings", a == b)
    for x, y, u, v in product(range(1, 8), repeat=4):
        ok("geometric soft bound", min(x*v, y*u)**2 <= x*u*y*v)
    e = F(1, 100000)
    ok("spectral cutoff", -4*e/3 < -e)
    ok("hard error", (-e+2*e/3)/2 == -e/6)
    ok("fourth tail", 4-(4+2*e) == -2*e)


if __name__ == "__main__":
    test_minors()
    projector()
    moments()
    print(dict(counts))
    print("Total", sum(counts.values()))
