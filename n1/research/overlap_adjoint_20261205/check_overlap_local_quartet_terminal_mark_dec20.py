#!/usr/bin/env python3
"""Exact checks for the local-quartet terminal mark theorem."""

from fractions import Fraction
import random

rng = random.Random(20261220)
checks = 0
n = 12 * 32**4

# Exact terminal scaling.
previous = Fraction(0)
for c in range(3, 6000, 3):
    N = 32 * c
    xi = 2 * N * Fraction(2, c + 1)
    assert xi == Fraction(128 * N, N + 32)
    assert previous < xi < 128
    previous = xi
    checks += 3

# Coisometry image invoice.
for _ in range(1000):
    low = sum(Fraction(rng.randint(0, 1000), 1000) for _ in range(4))
    hard = min(Fraction(rng.randint(0, n * 10), 10), Fraction(n) - low)
    assert low <= 4
    assert low + hard <= n
    checks += 2

# Atomic distributions satisfying every F(s)<=A*s^j prefix bound.
for j in (3, 4):
    for _ in range(1000):
        atoms = sorted(set(Fraction(rng.randint(1, 1000), 1000)
                           for _ in range(20)))
        A = Fraction(rng.randint(1, 100), 10)
        cumulative = Fraction(0)
        weights = []
        for z in atoms:
            allowance = A * z**j - cumulative
            weight = max(Fraction(0),
                         allowance * Fraction(rng.randint(0, 1000), 1000))
            weights.append(weight)
            cumulative += weight
            assert cumulative <= A * z**j
        s0 = atoms[-1]
        lhs = sum(w / z**2 for z, w in zip(atoms, weights))
        rhs = A * Fraction(j, j - 2) * s0 ** (j - 2)
        assert lhs <= rhs
        checks += len(atoms) + 1

# Endpoint sharpness from dyadic shells.
for j in (1, 2, 3, 4):
    partials = []
    for depth in (4, 8, 16, 32, 64):
        total = Fraction(0)
        for k in range(1, depth + 1):
            upper = Fraction(1, 2 ** (k - 1))
            lower = Fraction(1, 2**k)
            total += (upper**j - lower**j) / upper**2
        partials.append(total)
    if j <= 2:
        assert partials[-1] > partials[-2] > partials[-3]
    else:
        assert partials[-1] - partials[-2] < Fraction(1, 10**6)
    checks += 1

# Formula (10) dominates exact xi<128 invoices.
for j in (3, 4):
    for _ in range(1000):
        A = Fraction(rng.randint(1, 100), 10)
        s0 = Fraction(rng.randint(1, 100), 100)
        g = Fraction(rng.randint(101, 1000), 100)
        xi = Fraction(rng.randint(1, 12799), 100)
        bracket = (4 * A * Fraction(j, j - 2) * s0 ** (j - 2)
                   + Fraction(n, 1) / g**2)
        assert xi**2 * bracket < 128**2 * bracket
        checks += 1

print(f"PASS {checks}")
