"""Finite rational tests of profile.md using real 4 by 4 quaternion blocks.

Run python3 -I -B check_profile.py. Standard library only.
"""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations
from math import comb, factorial, isqrt, lcm, prod
from random import Random

rng = Random(305)
counts = Counter()


def check(label, ok):
    if not ok:
        raise AssertionError((label, counts))
    counts[label] += 1


def tr(a):
    return list(zip(*a))


def mul(a, b):
    cols = tr(b)
    return [[sum(x*y for x, y in zip(row, col)) for col in cols] for row in a]


def shift(a, c):
    return [[int(i == j) + c*x for j, x in enumerate(row)] for i, row in enumerate(a)]


def frame(n, m, randomize):
    """A quaternion Householder reflection, keeping m of its n rows."""
    v = []
    for _ in range(n):
        a, b, c, d = [rng.randrange(-2, 3) for _ in range(4)]
        v.extend([[a, -b, -c, -d], [b, a, -d, c],
                  [c, d, a, -b], [d, -c, b, a]])
    gram = mul(v, tr(v))
    scale = sum(row[0]**2 for row in v)
    a = shift(gram, F(-2 if randomize else 0, scale))[:4*m]
    check("coisometry", mul(a, tr(a)) == shift([[0]*(4*m)]*(4*m), 0))
    return a


def volume(a):
    """Fourth root of a positive real determinant via fraction-free elimination."""
    d = lcm(*(x.denominator for row in a for x in row))
    b = [[int(d*x) for x in row] for row in a]
    last = 1
    for i in range(len(b) - 1):
        pivot = b[i][i]
        if not pivot:  # positive semidefinite, singular leading minor
            return F(0)
        for j in range(i+1, len(b)):
            for k in range(i+1, len(b)):
                b[j][k] = (b[j][k]*pivot - b[j][i]*b[i][k]) // last
        last = pivot
    det = b[-1][-1]
    root = isqrt(isqrt(det))
    check("fourth root", root**4 == det)
    return F(root, d**(len(b)//4))


def weights(a, k):
    cols = tr(a)
    out = {}
    for I in combinations(range(len(cols)//4), k):
        b = [col for i in I for col in cols[4*i:4*i+4]]
        out[I] = volume(mul(b, tr(b)))
    return out


def lower_root(x):
    # An exact rational lower bound. Using it on the RHS strengthens each test.
    d = 10**30
    return F(isqrt((x*d*d).__floor__()), d)


def test(n, p, q, randomize):
    a, b = frame(n, p, randomize), frame(n, q, randomize)
    j = [0, 1, 1, 7, 5, 3][:n]
    rng.shuffle(j)
    t = F(1, 2)

    def block(R):
        return mul([[x*j[i//4] if i//4 not in R else 0
                     for i, x in enumerate(row)] for row in a], tr(b))

    def top(k):
        return volume(shift(mul(k, tr(k)), t*t))

    k0 = block(())
    lhs = top(k0)
    poly = 1
    for k in range(1, min(p, q)+1):
        e = sum(weights(k0, k).values())
        poly += e*t**(2*k)
        u, v = weights(a, k), weights(b, k)
        js = {I: prod(j[i] for i in I) for I in u}
        for w, m in ((u, p), (v, q)):
            check("Gram sum", sum(w.values()) == comb(m, k))
            check("one side", e <= sum(w[I]*js[I]**2 for I in w))
        check("both sides", e <= sum(lower_root(u[I]*v[I])*js[I]**2 for I in u))
        c = [u[I]*v[I]*js[I]**2 for I in u]
        check("squared sum", e <= sum(c) + 2*sum(lower_root(x*y)
                                                for x, y in combinations(c, 2)))
    check("polynomial", poly == lhs)
    for x, m in ((a, p), (b, q)):
        rhs = sum(w*prod(1+t*t*j[i]**2 for i in I) for I, w in weights(x, m).items())
        check("mixture", lhs <= rhs)
    u, v = weights(a, 1), weights(b, 1)
    for R in [(0,), (1,), tuple(range(0, n, 2)), tuple(range(n))]:
        projected = top(block(R))
        size = t*sum(j[i]*lower_root(u[i,]*v[i,]) for i in R)
        cost = sum(size**k/factorial(k) for k in range(15))
        check("deletion", projected <= cost*lhs and lhs <= cost*projected)


for n, p, q in [(3, 1, 1), (4, 1, 3), (4, 2, 2), (5, 3, 1), (6, 3, 3)]:
    for mode in range(4):
        test(n, p, q, bool(mode))
print(dict(counts), "total", sum(counts.values()))

