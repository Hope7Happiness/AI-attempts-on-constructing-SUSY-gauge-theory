"""Exact Casimir, walk and reflection inequalities for the thermal rate."""
from fractions import Fraction as Q
from itertools import product
from collections import Counter
from pathlib import Path


def check(ok):
    global count
    if not ok:
        raise ArithmeticError(count)
    count += 1


def C(k):
    return Q(k*(k+2), 4)


count = 0
check(Path(__file__).with_name('wilson_holonomy_pairs_dec20.md').is_file())
for k in range(1, 29):
    check(sum(1+j for j in range(0, 2*k+1, 2)) == (1+k)**2)
    # Count highest spins by adding fundamentals one at a time.
    mult = Counter({0: 1})
    for n in range(k):
        nxt = Counter()
        for j, copies in mult.items():
            for r in range(abs(j-1), j+2, 2):
                nxt[r] += copies
        mult = nxt
        check(sum((1+r)*t for r, t in mult.items()) == 2**(n+1))
        check(mult[n+1] == 1)
    check(C(k) == k*C(1)+Q(k*(k-1), 4))
    for j, g, gd in product(range(0, 2*k+1, 2), (Q(1, 4), Q(127, 500)),
                            (Q(1, 36), Q(7, 63), Q(1, 6))):
        mixed = (C(j)-2*C(k))/2
        energy = 4*g*C(k)+4*gd*mixed
        check(4*g*C(k)-energy == 2*gd*(2*C(k)-C(j)))
        check(energy == 4*(g-gd)*C(k)+2*gd*C(j))
    check(2*C(k)-C(2*k) == Q(-k*k, 2))

# Every walk to its last site contributes to the next level at each neighbor.
steps = [v for v in product((-1, 0, 1), repeat=3) if sum(map(abs, v)) == 1]
walk = Counter({(0, 0, 0): 1})
sums = Counter()
for t in range(15):
    nxt = Counter()
    for x, c in walk.items():
        sums[x] += Q(c, 6**(t+1))
        for e in steps:
            y = tuple(u+v for u, v in zip(x, e))
            nxt[y] += c
    check(sum(walk.values()) == 6**t)
    for r in range(0, t):
        x = (r+1, 0, 0)
        rhs = sum(sums[tuple(u+v for u, v in zip(x, e))] for e in steps)
        check(6*sums[x] + Q(nxt[x], 6**(t+1)) == rhs)
        check(rhs >= sums[r, 0, 0])
    walk = nxt

# Scale by a so the exact interval for b/a has the following endpoints.
for k in range(1, 111):
    for b in (Q(1, 36*(k+1)), Q(1, k+1), Q(37, 72*(k+1))):
        previous = None
        for j in range(2*k+1):
            val = j+b*(2*C(k)-C(j))
            check(val <= (2-Q(1, 144))*k)
            check(1-b*(j+1)/2 >= Q(1, 2*(k+1)))
            if previous is not None:
                check(val > previous)
            previous = val
        check(2*k-previous == b*k*k/2)
    check(Q(1, 18) >= Q(3, 2)/(36*(k+1)))
print(f'PASS {count} exact assertions')
