"""Finite exact tests on coarse-grid temporal perturbations."""
from fractions import Fraction as F
from itertools import product
from math import prod

count = 0


def check(value):
    global count
    if not value:
        raise AssertionError(count)
    count += 1


def signs():
    # Circular distances in turns, with an arbitrary small rational change.
    for i in range(-1000, 1001):
        phi = F(i, 391)
        for shift in (F(1, 100), F(1, 91), F(1, 707)):
            v = shift*F(26, 27)
            def dist(x):
                return abs(x-round(x))
            for sign in (-1, 1):
                check(dist(F(1, 2)+sign*phi) == dist(F(1, 2)-sign*phi))
            check(max(dist(F(1, 2)+phi), dist(F(1, 2)+phi+v)) >= v/2)


def pattern():
    # Third roots of unity represented in 1,w coordinates.
    roots = [(1, 0), (0, 1), (-1, -1)]
    points = list(product(range(3), repeat=3))
    w = {x: 27*int(any(x))-26 for x in points}
    for x in points:
        if not any(x):
            check(w[x]+26 == 0)
    for k in points:
        a, b = 0, 0
        for x in points:
            r = sum(i*j for i, j in zip(x, k)) % 3
            a += w[x]*roots[r][0]
            b += w[x]*roots[r][1]
        check((a, b) == ((-27, 0) if any(k) else (0, 0)))
    for n in (12, 24, 48, 96, 288, 864):
        def cyclic(x):
            return (x+n//2) % n-n//2
        for phi in range(-6, 7):
            for j in range(n):
                if abs(cyclic(j+phi)) < F(n, 12):
                    for k in (-1, 1):
                        check(abs(cyclic(j+phi+k*(n//3))) > F(n, 12))
        check(3*(240*n**4//81) == F(80, 9)*n**4)


def schur():
    for n, a, b, c, d in product((96, 288, 864), range(1, 7),
                                   range(-6, 7), range(-6, 7), range(1, 6)):
        lo = F(a, n)
        # Low compression of the first perturbation vanishes.
        high = F(d)+F(b, n)
        corr = F(c, n**2)-F(b*c, n**2)/high
        check(high > F(1, 2))
        check(abs(corr) <= F(45, n**2))
        check(lo+corr >= lo/2)
        check(high*(lo+corr) == high*(lo+F(c, n**2))-F(b*c, n**2))
        check(F(3*n**4, 2**(n//2)) < F(1, 2))


if __name__ == "__main__":
    signs()
    pattern()
    schur()
    print("Overlap flat first links:", count, "exact assertions passed")
