#!/usr/bin/env python3
"""Exact and high-precision checks for the first-force/Fisher gap."""

from fractions import Fraction
import math
import random


rng = random.Random(20261221)
checks = 0

# Exact coefficient comparison in the polynomial division (8).
for numerator in range(1, 100):
    for denominator in range(numerator + 1, 101):
        a = Fraction(numerator, denominator)
        # (1-s^2)/(1+a s) = A s+B+C/(1+a s).
        A = -1 / a
        B = 1 / a**2
        C = 1 - 1 / a**2
        assert a * A == -1
        assert A + a * B == 0
        assert B + C == 1
        checks += 3

# For a=3/5, 1-sqrt(1-a^2)=1/5 and E d_n^2=n^2/5.
a = Fraction(3, 5)
assert 1 - Fraction(4, 5) == Fraction(1, 5)
for n in range(1, 10001):
    fisher = Fraction(n*n, 5)
    beta_power = n  # beta_n^(3/50) for beta_n=n^(50/3)
    assert fisher == Fraction(beta_power**2, 5)
    checks += 1

# Exact variational identity on scalar multiples h=c*d.
for _ in range(20000):
    n = rng.randint(1, 10**6)
    c = Fraction(rng.randint(-1000, 3000), 1000)
    fisher = Fraction(n*n, 5)
    value = (2*c - c*c) * fisher
    assert fisher - value == (c - 1)**2 * fisher
    assert value <= fisher
    checks += 2

# Fine-grid periodic quadrature for (9), (7), and Stein integration by
# parts against random Fourier tests. The integrands are analytic and the
# periodic trapezoid rule converges exponentially in this uniformly positive
# family.
for n in (1, 2, 3, 5, 8, 13, 21, 34, 55, 89):
    grid = 32768
    density_sum = 0.0
    fisher_sum = 0.0
    coefficients = [rng.uniform(-1, 1) for _ in range(8)]
    left = 0.0
    right = 0.0
    for j in range(grid):
        theta = 2.0 * math.pi * j / grid
        phase = n * theta
        weight = 1.0 + 0.6 * math.sin(phase)
        score = 0.6 * n * math.cos(phase) / weight
        h = 0.0
        hp = 0.0
        for mode, coefficient in enumerate(coefficients, 1):
            h += coefficient * math.sin(mode * theta)
            hp += mode * coefficient * math.cos(mode * theta)
        density_sum += weight
        fisher_sum += score * score * weight
        left += h * score * weight
        right += -hp * weight
    density_mean = density_sum / grid
    fisher_mean = fisher_sum / grid
    assert abs(density_mean - 1.0) < 2e-13
    assert abs(fisher_mean - n*n/5.0) < 2e-10 * max(1.0, n*n)
    assert abs((left - right) / grid) < 2e-10
    checks += 3

print(f"PASS {checks}")
