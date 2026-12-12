#!/usr/bin/env python3
"""Finite complex-mass tests in exact arithmetic."""
from fractions import Fraction as F
from itertools import product
from collections import Counter

cnt = Counter()


def check(k, x):
    if not x:
        raise AssertionError(k)
    cnt[k] += 1


def mul(a, b):
    x, y = a
    u, v = b
    return x*u-y*v, x*v+y*u


def div(a, b):
    z = mul(a, (b[0], -b[1]))
    h = b[0]**2+b[1]**2
    return F(z[0], h), F(z[1], h)


def mult(a, b):
    def entry(row, col):
        z = [mul(i, j) for i, j in zip(row, col)]
        return tuple(map(sum, zip(*z)))
    return [[entry(r, c) for c in zip(*b)] for r in a]


def times(*arrays):
    a = arrays[0]
    for b in arrays[1:]:
        a = mult(a, b)
    return a


def inverse(a):
    x, y = a[0]
    u, v = a[1]
    d = tuple(i-j for i, j in zip(mul(x, v), mul(y, u)))
    return [[div(v, d), div(mul((-1, 0), y), d)],
            [div(mul((-1, 0), u), d), div(x, d)]]


def matrix(x, y, u, v):
    def number(p):
        return p if isinstance(p, tuple) else (p, 0)
    return [[number(x), number(y)], [number(u), number(v)]]


one = (1, 0)
for t in (F(1, 9), F(2, 7), F(1, 2), F(2, 3)):
    phase = (F(1-t*t, 1+t*t), F(2*t, 1+t*t))
    for w in ((0, 1, 2), (0, 0, 0, 0), (F(5, 8), 1, 6, 4, 2)):
        for e in (1, 2, 3, 5):
            for subset in product(range(2), repeat=len(w)):
                actual, reference = one, 1
                for weight, take in zip(w, subset):
                    if take:
                        actual = mul(actual, (weight+e*phase[0], e*phase[1]))
                        reference *= weight+e
                check("hole subset", actual[0]**2+actual[1]**2 <= reference**2)
                check("no zero", actual != (0, 0))

# Test the reordered multiplication on a positive real sandwich.
# The complex matrix is obtained by a common real triangular congruence.
for u, v, a in product(range(1, 4), range(1, 4), range(1, 4)):
    h = matrix(u+a*a, a, a, v+1)
    f = times(matrix(1, a, 0, 1), matrix((u, 1), 0, 0, (v, 2)), matrix(1, 0, a, 1))
    ih, invf = inverse(h), inverse(f)
    k = times(ih, f, ih)
    check("inverse", times(f, invf) == matrix(1, 0, 0, 1))
    for l, r in product((matrix(0, 1, 0, 0), matrix(0, 0, 1, 0), matrix(1, 2, 0, 1)), repeat=2):
        a1 = times(ih, l, h)
        a2 = times(ih, f, r, invf, h)
        check("conjugation order", times(a1, a2, k) == times(ih, l, f, r, ih))
        check("ordered pair", times(a1, a1, a2, a2, k) == times(ih, l, l, f, r, r, ih))
    check("noncommuting", times(ih, f) != times(f, ih))

for u, v in product(range(0, 45), repeat=2):
    r = F(1, 8*(1+u+v))
    check("real radius", 2*u*r+v*v*r*r/2 <= F(1, 4)+F(1, 128))
for n in range(2, 120):
    check("Cauchy sum", sum(F(2, 4**j) for j in range(2, n+1)) <= F(1, 6))

# p'' is replaced by a finite positive measure. Check the exact length of
# the set of centers carrying more than the allowed local mass.
for b, r, step, shift in product(range(1, 8), (F(1, 5), F(1, 3), F(1, 2)), range(1, 6), (0, 1)):
    atoms = [(F(i+shift, 7), F(2+i % 5, 9)) for i in range(-6, 7*b+7, step)]
    pts = sorted({0, b}.union(y for x, w in atoms for y in (x-r, x+r) if 0 < y < b))
    total = bad = F(0)
    for x, y in zip(pts, pts[1:]):
        center = (x+y)*F(1, 2)
        p = sum(w for t, w in atoms if abs(center-t) < r)
        total += p*(y-x)
        if r*p > F(1, 2):
            bad += y-x
    check("covering", total <= 2*r*sum(w for x, w in atoms if -r <= x <= b+r))
    check("Markov", bad <= 2*r*total)
    for eta, A in product((F(1, 2), F(1, 15)), (F(1, 5), F(4, 3))):
        unit = eta*b/(16*(b+A))
        check("exceptional length", 4*unit*(b+2*r+2*A) <= eta*b)
print(dict(cnt))
print("Total", sum(cnt.values()))
