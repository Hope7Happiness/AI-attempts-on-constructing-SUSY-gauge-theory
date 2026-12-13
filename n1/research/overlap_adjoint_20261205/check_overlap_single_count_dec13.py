"""Exact count, forced marks, mixed ratios and filter errors."""
from fractions import Fraction as F
from itertools import combinations_with_replacement, product
from math import prod

checks = 0


def check(ok):
    global checks
    if not ok:
        raise AssertionError(checks)
    checks += 1


# Squared values in twelfths. Intervening values are unmarked.
# The shapes in the finite model keep a subset of the low slots.
for n in range(1, 7):
    masks = list(product((0, 1), repeat=n))
    for v in combinations_with_replacement((0, 1, 3, 4, 6, 12), n):
        weights = [prod(12-x if a else x for x, a in zip(v, s)) for s in masks]
        w = [((12-x)//x if x > 3 else 0) for x in v]
        high = [sum(prod(y for y, a in zip(w, s) if a)
                    for s in masks if sum(s) == k) for k in range(n+1)]
        for cut in (1, 3):
            marked_low = [sum(a for x, a in zip(v, s) if x <= cut) for s in masks]
            allowed = [not any(a and cut < x <= 3 for x, a in zip(v, s)) for s in masks]
            low = [0]*(n+1)
            terminal = [0]*(n+1)
            rows = [[0]*(k+1) for k in range(n+1)]
            visible = [[0]*(k+1) for k in range(n+1)]
            for s, p, j, ok in zip(masks, weights, marked_low, allowed):
                if not ok:
                    continue
                k = sum(s)
                seen = all(not a or x > cut or i % 3 != 1
                           for i, (x, a) in enumerate(zip(v, s)))
                rows[k][j] += p
                visible[k][j] += p*seen
                if k == j:
                    low[j] += p
                    terminal[j] += p*seen
            for k in range(n+1):
                for j in range(k+1):
                    check(rows[k][j] == low[j]*high[k-j])
                    check(visible[k][j] == terminal[j]*high[k-j])
                    check(0 <= visible[k][j] <= rows[k][j])
                    if low[j]:
                        check(rows[k][j]*terminal[j] == visible[k][j]*low[j])
                    if not j:
                        check(visible[k][j] == rows[k][j])
                        if 0 in v:
                            check(rows[k][j] == 0)
# Test positive ratios in a mixture with a forced-zero component.
# Multiplicative errors per joint atom and a small additive exceptional mass.
for n in range(4, 18):
    eps = F(1, n)
    for a, b, c in product((0, 1, n, n**2), repeat=3):
        target = [F(1), F(a), F(b), F(c)]
        prob = [F(1), F(1, 3), F(1, 2), F(2, 3)]
        ideal = sum(x*y for x, y in zip(target, prob))
        for sign in (-1, 1):
            tilted = [x*(1+sign*(-1)**j*eps) for j, x in enumerate(target)]
            tilted[-1] += eps**3
            success = [x*y for x, y in zip(tilted, prob)]
            actual = sum(success)
            check((1-eps)*ideal <= actual <= (1+2*eps)*ideal)
            check(abs(sum(tilted)-sum(target)) <= 2*eps*sum(target))
            check(abs(actual/(tilted[0]*ideal)-1) <= 4*eps)
            dist = sum(abs(z/actual-x*y/ideal)
                       for x, y, z in zip(target, prob, success))/2
            check(dist <= 3*eps)
            p0 = tilted[0]/sum(tilted)
            accept_low = sum(success[1:])/sum(tilted)
            check(1/(success[0]/actual) == 1+accept_low/p0)
print("Overlap single count:", checks, "exact checks")
