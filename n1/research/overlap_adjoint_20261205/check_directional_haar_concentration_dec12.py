"""Exact finite tests for the directional concentration proof. Python 3."""
from collections import Counter
from fractions import Fraction as F
from itertools import product
from random import Random

rng = Random(530201)
passed = 0


def check(condition):
    global passed
    assert condition
    passed += 1


# Unit quaternions in the defining representation.
G = (-4, -3, -2, -1, 1, 2, 3, 4)
table = ((1, 2, 3, 4), (2, -1, 4, -3), (3, -4, -1, 2), (4, 3, -2, -1))


def mul(*word):
    q = 1
    for a in word:
        q = table[abs(q) - 1][abs(a) - 1] * (1 if q * a > 0 else -1)
    return q


def inv(a):
    return a if abs(a) == 1 else -a


def prefix(line, start, length):
    return mul(*(line[(start + i) % len(line)] for i in range(length)))


for n, b in product(range(2, 9), (2, 3, 5, 9, 17)):
    N = n * b
    line = rng.choices(G, k=N)
    for x, j in product(range(N), range(b + 1)):
        check(prefix(line, x + j, b) ==
              mul(inv(prefix(line, x, j)), prefix(line, x, b), prefix(line, x + b, j)))
        if j == b:
            check(prefix(line, x + j, N) ==
                  mul(inv(prefix(line, x, j)), prefix(line, x, N), prefix(line, x, j)))


def add(x, y):
    return tuple((a + b) % N for a, b in zip(x, y))


def sub(x, y):
    return tuple((a - b) % N for a, b in zip(x, y))


# Axis zero. Enumerate conflicts both from the fine links and from the origin formula.
for n, b in ((2, 2), (2, 3), (3, 2), (3, 3)):
    N = n * b
    lattice = list(product(range(N), repeat=4))
    roots = list(product(range(0, N, b), repeat=4))
    steps = [(0,) * 4] + [tuple(s * (i == j) for j in range(4))
                          for i in (1, 2, 3) for s in (-1, 1)]
    for vertices in (roots[:2], rng.sample(roots, 5), roots):
        v = len(vertices)
        sites = [add(a, (i, 0, 0, 0)) for a in vertices for i in range(b)]
        check(len(set(sites)) == v * b)
        check(all(add(a, s) not in set(sites) for a in sites for s in steps[1:]))
        diff = {sub(a, z) for a in vertices for z in vertices}
        bad = {add(add(d, (t, 0, 0, 0)), s)
               for d in diff for t in range(1 - b, b) for s in steps}
        check(bad == {add(sub(a, z), s) for a in sites for z in sites for s in steps})
        check(len(bad) <= 7 * (2 * b - 1) * min(v * v, n**4))
        marked, pack = set(), []
        for x in lattice:
            if x not in marked:
                marked.update(add(x, a) for a in bad)
                pack.append(x)
        check(len(pack) * len(bad) >= N**4)
        check(all(sub(x, y) not in bad for x in pack for y in pack if x != y))
        check(all(add(x, s) in lattice_set for lattice_set in (set(lattice),)
                  for x in pack for s in sites))
        counts = Counter(add(x, s) for x in lattice for s in sites)
        check(len(counts) == N**4 and set(counts.values()) == {v * b})

# Conditional on first and last refresh: full products and middle states are independent,
# with both edge orientations present on a two-cycle.
for middle in ((2, 3), (4, -2), (-3, 1)):
    counts = Counter()
    for a, b, c, d in product(G, repeat=4):
        raw = (mul(a, middle[0], c), mul(b, middle[1], d))
        g, h = mul(a, middle[0]), mul(b, middle[1])
        out = mul(inv(g), raw[0], h), mul(inv(h), raw[1], g)
        check(out == (mul(c, h), mul(d, g)))
        check(mul(*out) == mul(inv(g), mul(*raw), g))
        counts[raw, (g, h)] += 1
    check(len(counts) == len(G)**4 and set(counts.values()) == {1})

# Ineligible budget for short and long pieces, all possible remainders.
for k, ell in product(range(8, 42), range(1, 17)):
    for rem in range(3 * ell):
        b = 3 * k * ell + rem
        check(4 * k * ell >= b)
        lost = (b // 32) // (1 + ell // 2)
        check(2 * lost <= k)
        check(lost * b <= 8 * k * (b // 32))
    check(4 * (1 - F(1, 4)**k) / F(3, 4) <= F(16, 3))
    check(2 * F(1, 4)**((k + 1) // 2) <= 2 * F(1, 2)**k)

for l in range(2, 181):
    check(3 * sum((l - 1 - 2 * j)**2 for j in range(l)) == l * (l * l - 1))

print(f"{passed} finite assertions passed")
