#!/usr/bin/env python3
"""Deterministic checks for the terminal physical-score Hardy theorem."""

from fractions import Fraction
import random

import numpy as np

rng = random.Random(20261221)
checks = 0

# Exact Cayley/image identity:
# |q|^2=lambda^2/(1-lambda^2), u=q/x, so
# x^2(lambda^-2-1)=|u|^-2.
for _ in range(2000):
    lam = Fraction(rng.randint(1, 9999), 10000)
    x = Fraction(rng.randint(1, 9999), 10000)
    q2 = lam**2 / (1 - lam**2)
    u2 = q2 / x**2
    assert x**2 * (1 / lam**2 - 1) == 1 / u2
    checks += 1

# Divergence lower bound for rank-three and rank-four projections.
for rank in (3, 4):
    for _ in range(10000):
        u = np.array([rng.uniform(-5, 5) for _ in range(4)])
        r2 = float(u @ u)
        if r2 == 0:
            continue
        M = np.array([[rng.uniform(-1, 1) for _ in range(4)]
                      for _ in range(4)])
        Q, _ = np.linalg.qr(M)
        P = Q[:, :rank] @ Q[:, :rank].T
        for eps in (0.0, 1e-8, 1e-4, 0.1, 10.0):
            divergence = rank / (r2 + eps) - 2 * float(u @ P @ u) / (
                r2 + eps) ** 2
            assert divergence + 2e-12 >= (rank - 2) / (r2 + eps)
            checks += 1

# Rank two has no positive universal constant: take u in the projected plane.
for _ in range(1000):
    a = Fraction(rng.randint(1, 1000), 100)
    b = Fraction(rng.randint(1, 1000), 100)
    r2 = a*a + b*b
    divergence = Fraction(2, r2) - 2 * r2 / r2**2
    assert divergence == 0
    checks += 1

# Hard gap invoice: x^2(lambda^-2-1)<=delta^-2 when lambda>=delta*x.
for _ in range(5000):
    x = Fraction(rng.randint(1, 1000), 2000)
    delta = Fraction(rng.randint(1, 1000), 1000)
    lower = delta * x
    if lower >= 1:
        continue
    lam = lower + (1 - lower) * Fraction(rng.randint(0, 1000), 1000)
    if lam == 0:
        continue
    assert x**2 * (1 / lam**2 - 1) <= 1 / delta**2
    checks += 1

# Formula (13) is positive for every finite supplier and decreases in S.
for _ in range(5000):
    p = Fraction(rng.randint(1, 1000), 1000)
    K = Fraction(rng.randint(1001, 5000), 1000)
    delta = Fraction(rng.randint(1, 1000), 1000)
    S1 = Fraction(rng.randint(0, 10**5), 100)
    S2 = S1 + Fraction(rng.randint(1, 10**5), 100)
    n = 12 * 32**4
    d1 = 1 + (1 / K + float(2 * (S1 + n / delta**2) / p) ** 0.5) ** 2
    d2 = 1 + (1 / K + float(2 * (S2 + n / delta**2) / p) ** 0.5) ** 2
    assert 1 < d1 < d2
    checks += 1

print(f"PASS {checks}")
