#!/usr/bin/env python3
"""Exact finite checks for the holonomy/variance certificate."""

from fractions import Fraction
import cmath
import math
import random


def matmul(a, b):
    return [[sum(a[i][k] * b[k][j] for k in range(len(b)))
             for j in range(len(b[0]))] for i in range(len(a))]


def adjoint(a):
    return [[a[j][i].conjugate() for j in range(len(a))]
            for i in range(len(a[0]))]


def hs2(a):
    return sum(abs(x) ** 2 for row in a for x in row)


checks = 0
random.seed(20261220)

# Woodbury scalar test: A=(1+alpha)(1-alpha/(d+alpha)).
for b in [3, 9, 27, 81, 243]:
    alpha = Fraction(2, b - 1)
    for d in [Fraction(1, 7), Fraction(2, 5), Fraction(3, 4), Fraction(1, 1)]:
        A = (1 + alpha) * (1 - alpha / (d + alpha))
        rhs = 1 + Fraction(2, b + 1) * (1 / d - 1)
        assert 1 / A == rhs
        checks += 1

# Anti-Hermitian spectral identity in two dimensions.
for b in [3, 9, 81]:
    sb = Fraction(b + 1, 2 * b)
    for theta_num in range(1, 64):
        theta = math.pi * theta_num / 64
        y = (1 / float(sb)) * (1 / math.tan(theta / 64))
        A = 1 / complex(1, y)
        assert abs(abs(A) - 1 / math.sqrt(1 + y * y)) < 1e-13
        checks += 1

# Reduced strength identity A(a)=(1+aY)^(-1) and mark bound.
for _ in range(2000):
    y = random.uniform(-100, 100)
    a = random.uniform(1e-5, 1)
    A = 1 / complex(1, y)
    Aa = A / (a + (1 - a) * A)
    direct = 1 / complex(1, a * y)
    assert abs(Aa - direct) < 2e-12
    mark = 1 - direct.real
    assert mark <= a * a * y * y + 1e-12
    checks += 2

# Conditional-variance Pythagoras on exact rational finite laws.
for trial in range(300):
    # Four equiprobable atoms; G separates pairs, F is trivial.
    vals = [Fraction(random.randint(-30, 30), 7) for _ in range(4)]
    global_mean = sum(vals) / 4
    pair_means = [(vals[0] + vals[1]) / 2, (vals[2] + vals[3]) / 2]
    total = sum((x - global_mean) ** 2 for x in vals) / 4
    within = ((vals[0] - pair_means[0]) ** 2 +
              (vals[1] - pair_means[0]) ** 2 +
              (vals[2] - pair_means[1]) ** 2 +
              (vals[3] - pair_means[1]) ** 2) / 4
    discarded = ((pair_means[0] - global_mean) ** 2 +
                 (pair_means[1] - global_mean) ** 2) / 2
    assert total == within + discarded
    checks += 1

# The event form of Chebyshev used in (4), tested exactly on finite laws.
for trial in range(400):
    vals = [Fraction(random.randint(-50, 50), 11) for _ in range(12)]
    keep = [random.choice([False, True]) for _ in vals]
    if not any(keep):
        keep[0] = True
    kept = [x for x, flag in zip(vals, keep) if flag]
    mean = sum(kept) / len(kept)
    variance_mass = sum((x - mean) ** 2 for x in kept) / len(vals)
    for t in [Fraction(1, 2), Fraction(1), Fraction(2), Fraction(4)]:
        good_mass = Fraction(sum(1 for x, flag in zip(vals, keep)
                                 if flag and abs(x - mean) < t), len(vals))
        keep_mass = Fraction(len(kept), len(vals))
        assert good_mass >= keep_mass - variance_mass / (t * t)
        checks += 1

# Matrix version with complex anti-Hermitian two-by-two diagonal entries.
for trial in range(300):
    ys = [[Fraction(random.randint(-20, 20), 5),
           Fraction(random.randint(-20, 20), 5)] for _ in range(4)]
    mats = [[[1j * float(y[0]), 0j], [0j, 1j * float(y[1])]] for y in ys]
    gm = [[sum(m[i][j] for m in mats) / 4 for j in range(2)] for i in range(2)]
    pm = []
    for q in [0, 2]:
        pm.append([[sum(mats[k][i][j] for k in [q, q + 1]) / 2
                    for j in range(2)] for i in range(2)])
    total = sum(hs2([[m[i][j] - gm[i][j] for j in range(2)]
                     for i in range(2)]) for m in mats) / 4
    within = sum(hs2([[mats[k][i][j] - pm[k // 2][i][j]
                       for j in range(2)] for i in range(2)])
                 for k in range(4)) / 4
    discarded = sum(hs2([[p[i][j] - gm[i][j] for j in range(2)]
                          for i in range(2)]) for p in pm) / 2
    assert abs(total - within - discarded) < 1e-12
    checks += 1

# Exact exponent translation: beta^(-3/50)*beta^(3/50)=1.
for beta in [1, 2, 4, 10, 100, 10_000, 10**12]:
    product = beta ** (-3 / 50) * beta ** (3 / 50)
    assert abs(product - 1) < 2e-15
    checks += 1

# Safe-arc bound is positive, cutoff independent, and below the exact
# resonant-mode value whenever only the universal 256/eta estimate is used.
for b in [3, 9, 27, 81, 243, 729]:
    sb = (b + 1) / (2 * b)
    for eta_num in range(1, 100):
        eta = math.pi * eta_num / 100
        universal = (1 / sb) / math.sqrt(1 + 65536 / eta**2)
        exact_mode = (1 / sb) / math.sqrt(1 + (1 / sb**2) /
                                                  math.tan(eta / 64)**2)
        assert universal > 0
        assert universal <= exact_mode + 1e-14
        checks += 2

print(f"PASS {checks}")
