"""Exact tests for the many-line cancellation argument, no gauge simulation."""
from collections import Counter
from fractions import Fraction as F
from itertools import product
from random import Random

passed = 0
rng = Random(431002)


def check(condition):
    global passed
    assert condition
    passed += 1


# Quaternion subgroup with noncentral circle rotations along the i-axis.
G = (-4, -3, -2, -1, 1, 2, 3, 4)
circle = (1, 2, -1, -2)
table = ((1, 2, 3, 4), (2, -1, 4, -3), (3, -4, -1, 2), (4, 3, -2, -1))


def mul(*word):
    z = 1
    for y in word:
        z = table[abs(z)-1][abs(y)-1] * (1 if z*y > 0 else -1)
    return z


def inv(z):
    return z if abs(z) == 1 else -z


# A nonuniform finite marginal, with a different residual conditional on each prefix.
weights = {u: F(1 + i, 36) for i, u in enumerate(G)}
success = F(1, 16)
base = (-2, 3, 4)
for p in G:
    counts = Counter(mul(inv(p), z, p, v) for z, v in product(circle, base))
    residual = {u: (weights[u] - success * F(counts[u], len(circle) * len(base))) /
                (1 - success) for u in G}
    check(min(residual.values()) >= 0 and sum(residual.values()) == 1)
    for u in G:
        check((1 - success) * residual[u] + success * F(counts[u], 12) == weights[u])

for length in range(1, 7):
    for _ in range(3):
        links, before = rng.choices(G, k=length), rng.choices(G, k=length)
        for angles in product(circle, repeat=length):
            p = physical = 1
            for a, v, z in zip(before, links, angles):
                p = mul(p, a)
                physical = mul(physical, a, inv(p), z, p, v)
                p = mul(p, v)
            check(physical == mul(*angles, p))

raw = {(a, b): rng.randint(-7, 9) for a, b in product(G, repeat=2)}
means1 = {v: F(sum(raw[u, v] for u in G), len(G)) for v in G}
means2 = {u: F(sum(raw[u, v] for v in G), len(G)) for u in G}
centered = {(u, v): raw[u, v] - means1[v] - means2[u] + F(sum(raw.values()), len(G)**2)
            for u, v in raw}


def diff(u, v, a, b):
    return (centered[u, v] - centered[mul(a, u), v] - centered[u, mul(b, v)] +
            centered[mul(a, u), mul(b, v)])


for u, v in raw:
    check(sum(diff(u, v, a, b) for a, b in raw) == 64 * centered[u, v])
    for a, b in product(circle, repeat=2):
        check(sum(diff(mul(z, u), v, a, b) for z in circle) == 0)
        check(sum(diff(u, mul(z, v), a, b) for z in circle) == 0)

# Multiplication of Gaussian rationals, for the contour Jacobian including endpoints.
def cmul(a, b):
    return a[0]*b[0] - a[1]*b[1], a[1]*b[0] + a[0]*b[1]


for j, l in product(range(-64, 65), range(-12, 13)):
    y, xi = F(j, 64), F(l, 32)
    z = y, xi * (1 - y*y)
    re, im = cmul(z, z)
    factor = 1 + xi*xi*(1 - y*y), -2*xi*y
    check((1 - re, -im) == cmul((1 - y*y, 0), factor))
    check(factor[0] >= 1)
    check(1 + 4 * y*y * xi*xi <= 1 + 4 * xi*xi)
    for frequency in (-8, -1, 1, 11):
        if frequency * xi > 0:
            check(-frequency * z[1] == -abs(frequency) * abs(xi) * (1 - y*y))

for count in range(16, 1024):
    power = F(4, count)
    check(0 < power <= F(1, 4))
    check(count * power * 4 == 16)
    check(F(count, 2) >= 8)
print(f"{passed} finite assertions passed")
