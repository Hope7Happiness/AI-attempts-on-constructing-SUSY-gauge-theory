"""Finite orbit, variation and normalization tests. No physical Haar quadrature."""
from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import comb
from random import Random

passed = 0
rng = Random(53914)


def check(condition):
    global passed
    assert condition
    passed += 1


# Binary dihedral group inside SU(2): r^i j^a where r^8 = 1,
# j r j^{-1} = r^{-1} and j^2 = r^4. Full conjugacy classes are used here.
G = tuple(product(range(8), (0, 1)))
one = (0, 0)


def mul(*elements):
    i, a = one
    for h, b in elements:
        i, a = (i + (-1)**a * h + 4 * a * b) % 8, (a + b) % 2
    return i, a


def inv(g):
    i, a = g
    return (4 * a - i * (-1)**a) % 8, a


def rotate(edges, frames):
    return tuple(mul(inv(frames[i]), w, frames[(i + 1) % len(frames)])
                 for i, w in enumerate(edges))


def conjugate(g, w):
    return mul(inv(g), w, g)


def conjclass(g):
    return min(conjugate(a, g) for a in G)


for w in G:
    check(mul(w, inv(w)) == one and mul(inv(w), w) == one)
    for a in G:
        check(conjugate(a, conjugate(inv(a), w)) == w)

for length in (1, 2, 3):
    edges = rng.choices(G, k=length)
    fixed = rng.choice(G)
    path = Counter(rotate(edges, (fixed,) + h) for h in product(G, repeat=length))
    check(len(path) == len(G)**length and set(path.values()) == {1})
    full = mul(*edges)
    circle = Counter()
    for h in product(G, repeat=length):
        candidate = rotate(edges, h)
        check(mul(*candidate) == conjugate(h[0], full))
        circle[candidate] += 1
    reference = Counter()
    for first in product(G, repeat=length - 1):
        for a in G:
            reference[first + (mul(inv(mul(*first)), conjugate(a, full)),)] += 1
    check(reference == circle)

# Correlated distribution on two cycles.
classes = {g: conjclass(g) for g in G}
buckets = Counter()
for u, v in product(G, repeat=2):
    buckets[classes[mul(u, v)]] += 1
for c, size in buckets.items():
    check(size == len(G) * sum(t == c for t in classes.values()))
for trial in range(55):
    mass = Counter()
    for _ in range(24):
        a, b, c, d = rng.choices(G, k=4)
        mass[a, b, c, d] += rng.randint(1, 15)
    total = sum(mass.values())
    pushed = Counter()
    reduced = {}
    for z, weight in mass.items():
        a, b, c, d = z
        label = classes[mul(a, b)], classes[mul(c, d)]
        pushed[label] += weight
        reduced[z] = label
    edges = len(G)**4
    tv0 = sum(abs(F(w, total) - F(1, edges)) for w in mass.values())
    tv0 += 1 - F(len(mass), edges)
    tv1 = tv2 = tv3 = 0
    for i, j in product(buckets, repeat=2):
        cardinality = buckets[i] * buckets[j]
        prob = F(pushed[i, j], total)
        tv1 += abs(prob - F(cardinality, edges))
        tv2 += cardinality * abs(prob / cardinality - F(1, edges))
        inside = [F(w, total) for z, w in mass.items() if reduced[z] == (i, j)]
        tv3 += sum(abs(p - prob / cardinality) for p in inside)
        tv3 += (cardinality - len(inside)) * prob / cardinality
        check(prob == sum(inside))
    check(tv1 == tv2)
    check(0 <= tv0 - tv1 <= tv3)

# Original coefficients and clipped products, including zeros and repeated values.
for a in range(1, 11):
    for b, beta in product((3, 9, 27, 81), (2, 4, 9, 27)):
        u, cb = F(1, beta), F(b - 1, 2 * b)
        check(cb >= F(1, 3))
        sig = sorted([F(0), F(0)] + [F(rng.randrange(1, 21), 20) for _ in range(a + 2)])
        W, clipped = [F(1)], F(1)
        for s in sig[::-1]:
            W.append(s * W[-1])
            clipped *= max(s, u)
        W = W[::-1]
        check(max(u**k * w for k, w in enumerate(W)) == clipped)
        check(all(w <= beta**k * clipped for k, w in enumerate(W)))
        top = sum(comb(a, k) * cb**a * (1 / (b * cb))**k * W[k] for k in range(a + 1))
        check(top <= cb**a * (1 + beta / (b * cb))**a * clipped)
check(1 + 2 * F(1, 440) == F(221, 220))
check(1 - F(221, 220) < 0)
print(f"{passed} finite assertions passed")
