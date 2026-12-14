"""Rational finite checks for both laws of low marks, with forced and tied labels."""
from fractions import Fraction as F
from itertools import combinations, combinations_with_replacement, product
from math import prod, comb

count = 0


def check(test):
    global count
    if not test:
        raise ArithmeticError("ordered selection")
    count += 1


n = 6
mass2 = F(1, 25)
h2 = F(1, 3)
cases = (0, F(1, 26), F(1, 3), F(1, 2), 1)
subsets = {j: list(combinations(range(n), j)) for j in range(n+1)}
for v in combinations_with_replacement(cases, n):
    low = sum(x <= h2 for x in v)
    weight = {s: prod(1-x if i in s else x for i, x in enumerate(v))
              for group in subsets.values() for s in group}
    high_factor = prod(1+mass2*(F(1)/x-1) for x in v[low:])
    check(1 <= high_factor <= (1+mass2/h2)**n)
    for j in (1, 2, 3):
        l, K = 3, 3
        # Terminal coordinate compression. Test every possible l-plane of
        # the diagonal quartet fixture, not just the first l coordinates.
        allowed = {s: weight[s] if max(s) < low else 0 for s in subsets[j]}
        p = sum(allowed.values())
        first, tail = (allowed[tuple(range(i, i+j))] for i in (0, K))
        check(first <= p <= comb(n, j)*first)
        check(tail <= first and comb(K+j, j)*tail <= p)
        for sites in subsets[l]:
            q = len([i for i in sites if i < K])
            proj = sum(allowed[s] for s in combinations(sites, j))
            check(proj <= min(p, q*comb(l-1, j-1)*first + comb(l, j)*tail))
        # Compare direct joint weights of each low event with high erasure.
        for require_total in (False, True):
            groups = {s: F(0) for s in subsets[j]}
            for s, value in weight.items():
                chosen = tuple(i for i in s if i < low)
                if len(chosen) == j and (not require_total or len(s) == j):
                    groups[chosen] += value*mass2**len(s)
            for s in subsets[j]:
                check(groups[s] == mass2**j*allowed[s] *
                      (1 if require_total else high_factor))
            if p:
                total = sum(groups.values())
                check(groups[tuple(range(j))]/total == F(first, p))
                check(groups[tuple(range(K, K+j))]/total == F(tail, p))
for l, K in product(range(1, 18), range(1, 25)):
    for j in range(1, l+1):
        check(comb(K+j, j)*prod(range(1, j+1)) >= K**j)
        for z in range(1, j+1):
            check(l*comb(l-z, j-z) <= j*comb(l, j))
for i in range(1, 15):
    delta = F(i, 14)
    for k in range(1, 30):
        eps = F(k, 14)
        check((4-eps + 2*(-3+delta+1) > 0) == (eps < 2*delta))
print(f"Overlap two ordered events: {count} exact checks passed")
