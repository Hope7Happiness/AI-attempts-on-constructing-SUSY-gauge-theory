"""Unsquared quartic costs from exact low spectral and saturated sectors."""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations, permutations, product
from math import prod

counts = Counter()


def check(label, b):
    if not b:
        raise ArithmeticError(label)
    counts[label] += 1


orders = [(t, (-1)**sum(u > v for i, u in enumerate(t) for v in t[i+1:]))
          for t in permutations(range(4))]


def det4(a):
    return sum(s*prod(row[j] for row, j in zip(a, t)) for t, s in orders)


for seed in range(1, 9):
    # Three sites with four slots per site. The columns of H/d are
    # orthonormal, with H integer. All four source slots are retained.
    x = [(seed*i**2+4*i+seed) % 15 - 7 for i in range(12)]
    d = sum(v*v for v in x)
    h = [[d*(i == j)-2*x[i]*x[j] for j in range(4)] for i in range(12)]
    for i, j in product(range(4), repeat=2):
        check("kernel", sum(row[i]*row[j] for row in h) == d*d*(i == j))
    minors = [(a, det4([h[i] for i in a])**2)
              for a in combinations(range(12), 4)]
    check("unweighted", sum(t for _, t in minors) == d**8)
    for k in range(9):
        w = [(i*k+seed*i*i+1) % 8-4 for i in range(12)] if k else [1]*12
        bound = 0
        for z in range(3):
            u = w[4*z:]+w[:4*z]
            g = [[sum(t*t*row[i]*row[j] for t, row in zip(u, h))
                  for j in range(4)] for i in range(4)]
            a = sum(t*prod(u[i]**2 for i in p) for p, t in minors)
            check("Gram", a == det4(g))
            trace = sum(g[i][i] for i in range(4))
            b = sum(t**4*sum(v*v for v in row) for row, t in zip(h, u))
            check("AGM", 4**4*a <= trace**4)
            check("rows", trace**2 <= 4*d*d*b)
            check("unsquared", 16*a <= d**4*b*b)
            bound += b
            if not k:
                check("equal", a == d**8)
        check("translation", bound <= 4*d*d*sum(t**4 for t in w))

for n, seed in product(range(9), range(15)):
    l = [F(i+seed**2+1, (seed*i+i+1) % 5+1) for i in range(n)]
    e = sum(x*y for x, y in combinations(l+l, 2))
    check("pair count", e == sum(x*x for x in l)+4*sum(
        x*y for x, y in combinations(l, 2)))
    check("positive lower", sum(l)**2 <= e <= 2*sum(l)**2)

# Count each possible marked quartet with its original product weight.
for n in range(1, 5):
    for v in product((F(0), F(1, 12), F(1, 6), F(1, 2), F(1)), repeat=n):
        base = prod(v)
        p = [(1-x)*prod(v[:j]+v[j+1:]) for j, x in enumerate(v)]
        zero = sum(t for t, x in zip(p, v) if not x)
        raw = sum(t for t, x in zip(p, v) if 0 < x <= F(1, 6))
        pos = sum(t/(1-x) for t, x in zip(p, v) if 0 < x <= F(1, 6))
        check("erase", pos == base*sum(1/x for x in v if 0 < x <= F(1, 6)))
        check("forced", zero == (prod(x for x in v if x) if v.count(0) == 1 else 0))
        check("strata", not (zero and pos))
        check("high odds", sum(p)-zero-raw == base*sum(
            (1-x)/x for x in v if x > F(1, 6)))
        check("paid interval", 5*pos <= 6*raw <= 6*pos)
print("Overlap quartic saturation:", sum(counts.values()), "exact checks passed")
