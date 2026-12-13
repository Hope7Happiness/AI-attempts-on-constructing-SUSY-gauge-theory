"""Exact conditional tests. Squared values v/12, high if v>3."""
from itertools import combinations_with_replacement
from math import prod

checks = 0


def check(ok):
    global checks
    if not ok:
        raise AssertionError(checks)
    checks += 1


for n in range(1, 7):
    all_indices = (1 << n)-1
    masks = list(range(1 << n))
    labels = [1 << i for i in range(n)]
    count = [bin(s).count("1") for s in masks]
    for v in combinations_with_replacement((0, 1, 3, 4, 6, 12), n):
        odds = [((12-x)//x if x > 3 else 0) for x in v]
        high = sum(t for t, x in zip(labels, v) if x > 3)
        a = [prod(12-x if s & t else x for x, t in zip(v, labels)) for s in masks]
        xs = [sum(w for w, t in zip(odds, labels) if not s & t) for s in masks]
        for j in range(n+1):
            row = [s for s in masks if count[s] == j and a[s]]
            z = sum(a[s] for s in row)
            check(sum(xs[s]*a[s] for s in row) ==
                  sum(a[s]*count[s & high] for s in masks if count[s] == j+1))
            if not row:
                continue
            for i, mask in enumerate(labels):
                if mask & high:
                    check(sum(a[s]*xs[s] for s in row if s & mask) <=
                          j*odds[i]*sum(a[s] for s in row if not s & mask))
            for complement in (0, all_indices):
                mass = [sum(a[s] for s in row if (s ^ complement) & t) for t in labels]
                for k in masks[1:]:
                    left = sum(a[s] for s in row if (s ^ complement) & k == k)
                    check(left*z**(count[k]-1) <= prod(m for t, m in zip(labels, mass) if t & k))
                # Product domination also after expanding generating factors.
                check(sum(a[s]*prod(1+w for w, t in zip(odds, labels)
                                    if (s ^ complement) & t)
                          for s in row)*z**(n-1)
                      <= prod(z+w*b for w, b in zip(odds, mass)))
            check(sum(a[s]*xs[s]**2 for s in row)*z -
                  sum(a[s]*xs[s] for s in row)**2 <= z*z*sum(w*w for w in odds))
# Elementary symmetric sums after fixing included or absent labels.
for n in range(1, 9):
    for wt in combinations_with_replacement((1, 2, 4, 9), n):
        a = [1]+[0]*n
        for w in wt:
            for i in range(n, 0, -1):
                a[i] += w*a[i-1]
        for i in range(1, n):
            check(a[i]**2 >= a[i-1]*a[i+1])
        check(sum(a) == prod(1+w for w in wt))
print("Overlap unmarked odds:", checks, "exact checks")
