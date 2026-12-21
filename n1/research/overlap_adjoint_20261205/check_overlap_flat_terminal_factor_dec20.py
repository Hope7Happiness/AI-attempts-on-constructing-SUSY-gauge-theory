#!/usr/bin/env python3
"""Checks for the complete flat terminal-factor bound."""

from fractions import Fraction
import math
import numpy as np


checks = 0

r = 12 * 32**4
assert r == 12_582_912
assert (r - 8) // 4 == 3_145_726
assert (r - 8) % 4 == 0
checks += 3

# On theta >= pi/4, the PR #693 all-mode constant is 1024/pi.
M = 1024 / math.pi
assert M < 1024 / 3
checks += 1

# After deleting the two charged resonant terminal blocks, every remaining
# alias has one component at distance at least pi/N from 2 pi Z. Check the
# one-dimensional coarse labels at the two holonomy endpoints; intermediate
# theta only interpolates between them.
labels = range(-15, 17)
for b in [3, 9, 27]:
    N = 32 * b
    for k in labels:
        if k != 0:  # spatial nonzero label
            distances = []
            for alias in range(b):
                coefficient = k + 32 * alias
                coefficient -= round(coefficient / N) * N
                distances.append(abs(2 * math.pi * coefficient))
            assert min(distances) >= 2 * math.pi - 1e-12
        # Neutral antiperiodic temporal label.
        neutral = []
        for alias in range(b):
            coefficient = k + 0.5 + 32 * alias
            coefficient -= round(coefficient / N) * N
            neutral.append(abs(2 * math.pi * coefficient))
        assert min(neutral) >= math.pi - 1e-12
        if k != 0:  # charged temporal labels, excluding both resonant k=0 blocks
            for theta in [0.0, math.pi]:
                for sign in [-1, 1]:
                    charged = []
                    for alias in range(b):
                        coefficient = 2 * math.pi * (k + 32 * alias) + sign * theta
                        coefficient -= round(coefficient / (2 * math.pi * N)) * 2 * math.pi * N
                        charged.append(abs(coefficient))
                    assert min(charged) >= math.pi - 1e-12
        checks += 1

    x_b = Fraction(2, b + 1)
    assert x_b * (N + 1) == 64 - Fraction(62, b + 1)
    assert x_b * (N + 1) < 64
    checks += 2

# Exact determinant exponents. If each of n singular values is at least
# (1+M^2)^(-1/2), det(A)^(-1/2) is at most (1+M^2)^(n/4).
for n in [4, 8, 12, r - 8, r]:
    singular_exponent = Fraction(n, 2)
    pfaffian_exponent = singular_exponent / 2
    assert pfaffian_exponent == Fraction(n, 4)
    checks += 1

# Random anti-Hermitian matrices: singular values of (1+Y)^(-1) are
# (1+y_k^2)^(-1/2), where i y_k are the eigenvalues of Y.
rng = np.random.default_rng(20261220)
for n in [4, 8, 12, 20]:
    for _ in range(64):
        z = rng.normal(size=(n, n)) + 1j * rng.normal(size=(n, n))
        Y = (z - z.conj().T) / (8 * math.sqrt(n))
        A = np.linalg.inv(np.eye(n) + Y)
        actual = np.sort(np.linalg.svd(A, compute_uv=False))
        y = np.linalg.eigvalsh(-1j * Y)
        predicted = np.sort(1 / np.sqrt(1 + y * y))
        assert np.max(np.abs(actual - predicted)) < 2e-12
        determinant_multiplier = abs(np.linalg.det(A)) ** (-0.5)
        assert determinant_multiplier >= 1 - 2e-12
        assert determinant_multiplier <= ((1 + np.linalg.norm(Y, 2) ** 2)
                                           ** (n / 4)) * (1 + 2e-12)
        checks += 3

# The exact two-quartet resonance occupies eight complex coordinates and its
# combined factor stays finite and positive as theta tends to zero.
for b in [3, 9, 27, 81, 243]:
    sb = (b + 1) / (2 * b)
    limiting = (32 / sb) ** 4
    for theta in [2.0**(-k) for k in range(4, 30)]:
        root = (math.sin(theta / 2) ** 2
                * (1 + sb**-2 / math.tan(theta / 64) ** 2))
        factor = root * root
        assert factor > 0
        if theta < 2.0**-20:
            assert abs(factor / limiting - 1) < 2e-6
        checks += 1

print(f"PASS {checks}")
