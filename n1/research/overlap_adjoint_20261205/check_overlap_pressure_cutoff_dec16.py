"""Rational pressure powers, exceptional costs, changing rank and mark sums."""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations, combinations_with_replacement, product
from math import prod, factorial

counts = Counter()


def test(name, ok):
    if not ok:
        raise AssertionError(name)
    counts[name] += 1


def scales():
    s = -F(221, 220)
    test("square root", (s-1)/2 == -F(441, 440))
    test("first endpoint", 1+(s-1)/2+3*F(1, 1320) == 0)
    test("second endpoint", (s-1)/2+3*F(147, 440) == 0)
    test("rank transition", F(1, 4)-F(1, 6) == F(1, 12))
    test("late bands", -3*F(1, 12) == -F(1, 4))
    test("tilt", F(3, 2)/2-1 == -F(1, 4))
    for a in range(3, 33):
        N = 2**(24*a)
        m = F(64, 2**(6*a))
        d = F(1, 2**(4*a))
        test("mass range", m*m == F(64**2*2**(36*a), N**2))
        for j in range(18):
            v = d*d*F(j, 17)
            test("massive coordinate", v+m*m*(1-v) <= 4*d*d)
        for h in range(1, 5):
            for q in range(2*a-1, 4*a):
                t = F(2**q, 2**(6*a+h))
                test("late threshold", 4*t <= d or 2**q > F(2**(2*a), 4))
        J = 2*a-2
        test("translated series", sum(F(1+j, 8**j) for j in range(J, J+80))
             <= F(2*(1+J), 8**J))


def mass_product(V, weights, degree, y):
    out = 0
    for j in range(degree+1):
        for S in combinations(range(len(V)), j):
            out += prod(y*weights[i] if i in S else v for i, v in enumerate(V))
    return out


def comparisons():
    for V in combinations_with_replacement((0, F(1, 100), F(1, 4), F(1)), 5):
        W = [(1-v)*F(1, 9)/(1+64*v*v) for v in V]
        for d in (F(1, 200), F(1, 100), F(1, 4)):
            low = [w if v <= d else 0 for w, v in zip(W, V)]
            eta = sum((w/v for w, v in zip(W, V) if v > d), F(0))
            for y in (0, F(1, 27), F(2), F(100)):
                sea = prod(v+y*(1-v)*F(1, 9) for v in V)
                for k in (0, 1, 2, 4, 5):
                    full = mass_product(V, W, k, y)
                    cut = mass_product(V, low, k, y)
                    test("exceptional domination", 0 <= cut <= full <= sea)
                    test("degree independent", full <= cut*
                         sum(F((eta*y)**p, factorial(p)) for p in range(k+1)))


if __name__ == "__main__":
    scales()
    comparisons()
    print(dict(counts))
    print(sum(counts.values()), "exact checks passed")
