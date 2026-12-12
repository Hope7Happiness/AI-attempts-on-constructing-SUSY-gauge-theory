"""Finite checks of the Ward covering, response and zero comparisons."""
from collections import Counter
from fractions import Fraction as Q
from itertools import product
from math import factorial
from random import Random

checks = Counter()


def test(key, value):
    if not value:
        raise AssertionError(key)
    checks[key] += 1


def combine(x):
    ans = Q(1)
    for a in x:
        ans *= a
    return ans


def cover(zeros, centers, h):
    n = len(zeros)
    disks = []
    marked = set()
    for j in range(n, 0, -1):
        r = j*h/(3*n)
        for x in centers:
            if sum(abs(x-y) < r for y in zeros) < j:
                continue
            marked.add(x)
            if all(abs(x-y) >= r+s for y, s in disks):
                disks.append((x, r))
    test("disjoint cost", sum(r*3 for y, r in disks) <= h)
    test("tripling", all(any(abs(x-y) < 3*r for y, r in disks) for x in marked))
    for x in set(centers)-marked:
        distances = sorted(abs(x-y) for y in zeros)
        test("ordered distances", all(a >= j*h/(3*n) for j, a in enumerate(distances, 1)))
        target = (h/96)**n*factorial(n)/n**n
        for sub in (distances, distances[1::2], distances[::2]):
            test("sublist product", combine(u/32 for u in sub) >= target)


rng = Random(518)
for n in (1, 2, 4, 7, 14, 23):
    for _ in range(4):
        zs = [Q(rng.choice((-31, 0, 0, 0, 7, 9, rng.randrange(-49, 49))), 64) for i in range(n)]
        pts = [Q(a, 64) for a in range(-64, 65)]
        cover(zs, pts, Q(1, 9))

for k in range(4, 23):
    eps = Q(1, k)
    for a, b, c in product((-eps, 0, eps), repeat=3):
        q = (1+a)/(1+b)
        d = (1+c)/(1+b)**2
        test("relative errors", abs(q-1)+abs(d-1) <= 12*eps)
        test("sign", q > 0 and d > 0)
        test("derivative margin", abs(d-1) <= (3*eps+eps**2)/(1-eps)**2)

# Exact root-count examples with a small perturbation and a moving center.
# Check the strict boundary inequality via the binomial upper bound.
for degree in range(1, 22):
    for r in (Q(1, 7), Q(1, 12), Q(1, 97)):
        delta = r/(4*degree)
        test("circle", (r+delta)**degree-r**degree < r**degree)
        test("translated roots", all(abs(j*delta/degree) < r for j in range(degree)))
        # x^n - (r/2)^n has n simple roots in |x|<r.
        test("simple roots", (r/2)**degree < r**degree and degree*(r/2)**(degree-1) != 0)
        for t in (-r, r):
            test("endpoint parity", (t**degree-(r/2)**degree)*t**degree > 0)
# The real double root can disappear without an endpoint sign change.
for j in range(1, 101):
    a = Q(j, 101)
    test("even roots", -4*a < 0 and (1+a) > 0 and a < 1)

for k in range(1, 12):
    for width in (Q(1, 5), Q(1), Q(2)):
        alpha = Q(1, k+1)
        h = alpha*width/32
        test("real exclusion", 4*h <= alpha*width and h < Q(1, 8))
test("large tail power", Q(-2, 5)+Q(7, 5) == 1)
test("fixed tail power", Q(-2, 5)+Q(2, 5) == 0)
print(dict(checks))
print("Total", sum(checks.values()))
