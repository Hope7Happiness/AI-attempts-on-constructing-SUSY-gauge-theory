"""Exact finite geometry for overlap_sparse_carry_dec13.md.

OpenAI Codex GPT-6 /root under Li Botao. Coordinates live on a cyclic
grid. The anchor restriction and the auxiliary translations are separate.
"""

from collections import Counter
from fractions import Fraction as Q
from itertools import product
from math import isqrt

checks = 0


def check(b):
    global checks
    if not b:
        raise AssertionError(checks)
    checks += 1


# Disjoint-gap coloring: in each of the two varying coordinates,
# count starts with multiplicity within the given cyclic interval.
# A transverse coordinate is fixed. Use the product of the four counts.
for l in (3, 9, 27, 81):
    N = 5*l
    t = 1
    while t <= 2*l:
        v = Counter((x+z)%N for x in range(0, N, l) for z in range(-2*t, 2*t+1))
        check(sum(v.values()) == (N//l)*(4*t+1))
        fixed = max(v.values())
        check(fixed <= 9)
        for d in (1, l//3, l, 2*l):
            span = max(sum(v[(x+i)%N] for i in range(1-d, d)) for x in v)
            check(span <= 13*(4*t+1))
            check(span**2*fixed**2 <= 13**2*5**2*9**2*t*t)
        t *= 2

# Actual multiplicities in four dimensions factor as four copies of
# this integer convolution. In particular no uniformity is assumed.
counts = Counter([0])
for k in range(10):
    t = 2**k
    total = sum(counts.values())
    check(max(counts) < 2*t)
    check(max(counts.values())**4*t**4 <= total**4)
    new = Counter()
    for x, n in counts.items():
        for j in range(2*t):
            new[x+j] += n
    counts = new
    check(sum(counts.values()) == 2*t*total)


def path(x, l):
    return [(i, 3**j) for j in range(l-1, -1, -1)
            for i in range(4) for _ in range((x[i]//(3**j))%3)]


def sort_runs(runs):
    runs = list(enumerate(runs))
    swapped = set()
    for j in range(1, len(runs)):
        while j and runs[j][1][0] < runs[j-1][1][0]:
            key = (runs[j-1][0], runs[j][0])
            check(key not in swapped)
            swapped.add(key)
            runs[j-1], runs[j] = runs[j], runs[j-1]
            j -= 1
    check(all(a[1][0] <= b[1][0] for a, b in zip(runs, runs[1:])))
    return [sum(k for _, (i, k) in runs if i == j) for j in range(4)]


for l in range(1, 6):
    h = 3**l
    for axis, digit in product(range(4), (1, 2)):
        for seed in range(28):
            x = [(seed*(j+2)+j*j*7+1)%h for j in range(4)]
            x[axis] = digit*(h//3)-1
            y = x.copy()
            y[axis] += 1
            r = path(x, l)+[(axis, 1)]
            s = path(y, l)
            check(sort_runs(r) == sort_runs(s) == y)
            for seq in (r, s):
                check(sum(a for _, a in seq) <= 4*h)
                check(max(Counter(a for _, a in seq).values()) <= 9)
                check(sum(isqrt(a)+1 for _, a in seq)**2 <= 2500*h)
    # Ternary carry planes across the whole parent.
    check(sum(8*(3**j)**3*(h//(3**j))**4 for j in range(1, l+1))
          == 4*h**3*(h-1))

alpha, p = Q(221, 220), 6
z = (1+alpha)/5
check(z == Q(441, 1100) < Q(p-1, 2*p))
check(Q(3, 2)*z-(1+alpha)/2 == -z)
check(2*z < 1 and 2*z < alpha)
for j in range(1, 45):
    S = sum(3**(3*k) for k in range(j+1))
    check(S*26 == 27**(j+1)-1)
    check(sum(Q(1, 3**k) for k in range(j, 2*j+1)) <= Q(3, 2*3**j))

print(f"Overlap sparse carry: {checks} exact checks passed")
