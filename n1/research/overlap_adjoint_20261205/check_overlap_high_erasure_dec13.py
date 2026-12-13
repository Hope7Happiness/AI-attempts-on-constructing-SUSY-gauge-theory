"""Exact hard erasure on original, conditioned and free-weighted lists."""
from fractions import Fraction as F
from itertools import combinations_with_replacement
from math import comb, factorial, prod

checks = 0


def check(ok):
    global checks
    if not ok:
        raise AssertionError(checks)
    checks += 1


for n in range(1, 7):
    labels = [1 << i for i in range(n)]
    masks = range(1 << n)
    count = [bin(s).count("1") for s in masks]
    free = [sum(prod(i+1 if s & t else 1 for i, t in enumerate(labels))
                for s in masks if count[s] == j) for j in range(n+1)]
    for v in combinations_with_replacement((0, 1, 3, 4, 6, 12), n):
        high = sum(t for t, x in zip(labels, v) if x > 3)
        low = (1 << n)-1-high
        a = [prod(12-x if s & t else x for x, t in zip(v, labels)) for s in masks]
        w = [((12-x)//x if x > 3 else 0) for x in v]
        pw = [prod(z for z, t in zip(w, labels) if s & t) for s in masks]
        by_count = [[s for s in masks if count[s] == j] for j in range(n+1)]
        elementary = [sum(pw[s] for s in row) for row in by_count]
        for j in range(n):
            for k in range(1, n-j+1):
                outcomes = {}
                for s in by_count[j]:
                    ek = sum(pw[t] for t in by_count[k] if not (t & s))
                    up = sum(a[s | t] for t in by_count[k]
                             if not (t & s) and not (t & low))
                    check(up == a[s]*ek)
                    if a[s]:
                        f = s & low
                        z, mass = outcomes.get(f, (0, 0))
                        outcomes[f] = (z+a[s], mass+up)
                    if k >= 2:
                        total = sum(z for z, t in zip(w, labels) if not (s & t))
                        sq = sum(z*z for z, t in zip(w, labels) if not (s & t))
                        loss = total**k-factorial(k)*ek
                        check(0 <= loss <= comb(k, 2)*total**(k-2)*sq)
                for f, (z, mass) in outcomes.items():
                    r = j-count[f]
                    check(mass*elementary[r] == z*comb(r+k, k)*elementary[r+k])
                    if mass:
                        rat = prod(F((r+h+1)*elementary[r+h+1]*free[j+h],
                                     (j+h+1)*elementary[r+h]*free[j+h+1])
                                   for h in range(k))
                        check(rat == F(mass*free[j], z*comb(j+k, k)*free[j+k]))
                check(sum(b for _, b in outcomes.values()) ==
                      sum(a[u]*comb(count[u & high], k) for u in by_count[j+k]))
for n in range(1, 33):
    for j in range(n):
        for f in range(j+1):
            check(prod(F(n-h-f, n-h) for h in range(n-j)) ==
                  F(comb(j, f), comb(n, f)) ==
                  F(comb(n-f, n-j), comb(n, n-j)))
print("Overlap high erasure:", checks, "exact checks")
