"""Exact identities and finite cell and pressure tests."""
from fractions import Fraction as F
from itertools import combinations, product
from math import comb, prod

checks = 0


def check(statement):
    global checks
    if not statement:
        raise AssertionError(checks)
    checks += 1


for d in (1, 2, 3, 7, 9, 16):
    for n in (2, 4, 8):
        # A d-cell of closed sites has d choices along a
        # traversed edge, d+1 along either transverse direction.
        N = n*d
        counts = {}
        for edge in (0, 1):
            a = [0]*N
            for i in range(n):
                for z in range(d+1-edge):
                    a[(i*d+z) % N] += 1
            check(max(a) == 2-edge)
            check(sum(a) == n*(d+1-edge))
            counts[edge] = a
        for i, j in combinations(range(4), 2):
            check(prod(max(counts[int(q in (i, j))]) for q in range(4)) == 4)
            check(prod(sum(counts[int(q in (i, j))]) for q in range(4))
                  == d**2*(d+1)**2*n**4)
            check(6*d**2*(d+1)**2 <= 24*d**4)
        for k in (1, 2, 3, 4):
            L = k*d
            for orientation in (1, -1):
                # Reflection preserves the grid, including both ends.
                for i in range(k):
                    sites = [i*d+r for r in range(d+1)]
                    if orientation < 0:
                        sites = [L-z for z in sites]
                    check(abs(max(sites)-min(sites)) == d)
                    check(min(sites) % d == 0)
                    check(max(sites) % d == 0)

for n in range(1, 13):
    for r in (F(0), F(2, 5), F(1, 9), F(1, 30)):
        masks = list(product((0, 1), repeat=n))
        check(sum((-r)**sum(s) for s in masks) == (1-r)**n)
        check(sum(r**sum(s) for s in masks) == (1+r)**n)
        check(sum(comb(n, j)*r**j for j in range(n+1)) == (1+r)**n)
        for s in masks:
            # The log loss is n times a uniform single-cell hit.
            check(sum(F(v*n, n) for v in s) == sum(s))

for n in (8, 16, 24, 40):
    for direction in product((0, 1), repeat=4):
        # 1 for an interior entry and 0 for a shared slice.
        check(prod((1 if v else 2)*(n if v else n//2)
                   for v in direction) == n**4)
        check(prod(n if v else n//2 for v in direction) >= n**4//16)

for face1, face2 in product((0, 1), repeat=2):
    check(F(2*(face1+face2), 16) <= F(1, 4))
check(F(1, 2)/4/16 == F(1, 128))
check(F(1, 128)-F(1, 512)-F(1, 256) > 0)
check(4*(F(1, 2)+F(1, 1760))-F(221, 220) == 1-F(1, 440))
print("Wilson cell vacuum:", checks, "exact checks")
