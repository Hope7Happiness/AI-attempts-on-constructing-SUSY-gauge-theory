#!/usr/bin/env python3
"""Checks for the exact flat infrared holonomy determinant."""

from fractions import Fraction
import math
import numpy as np
from functools import lru_cache


checks = 0

# Exact shell sums used in (6)--(7).
q = Fraction(1, 7)
sum_q = q / (1 - q)
sum_m2q = q * (1 + q) / (1 - q) ** 3
assert 24 * sum_m2q + 2 * sum_q == Fraction(59, 9)
assert Fraction(4 * 59 * 7, 9 * 6) == Fraction(826, 27)
assert Fraction(826, 27) < 31
checks += 3

# e^2>7 from the first five terms.
partial_e2 = sum(Fraction(2**n, math.factorial(n)) for n in range(5))
assert partial_e2 == 7
checks += 1


def temporal_product_direct(N, a, theta):
    product = 1.0
    for k in range(N):
        t = (2 * math.pi * k + theta) / N
        product *= a + math.sin(t / 2) ** 2
    return product


def temporal_product_closed(N, a, theta):
    lam = 2 * math.asinh(math.sqrt(a))
    return 2 ** (1 - 2 * N) * (math.cosh(N * lam) - math.cos(theta))


# Chebyshev product, including the resonant a=0 case.
for N in [4, 6, 8, 12, 16, 24, 32]:
    for a in [0.0, 0.01, 0.1, 0.5, 1.0, 2.0, 3.0]:
        for k in range(1, 64):
            theta = math.pi * k / 64
            direct = temporal_product_direct(N, a, theta)
            closed = temporal_product_closed(N, a, theta)
            assert abs(direct - closed) <= 2e-10 * max(abs(closed), 1e-300)
            checks += 1


def H_value(N, theta):
    total = 0.0
    half = N // 2
    representatives = range(-half + 1, half + 1)
    for n1 in representatives:
        for n2 in representatives:
            for n3 in representatives:
                if n1 == n2 == n3 == 0:
                    continue
                a = (math.sin(math.pi * n1 / N) ** 2
                     + math.sin(math.pi * n2 / N) ** 2
                     + math.sin(math.pi * n3 / N) ** 2)
                lam = 2 * math.asinh(math.sqrt(a))
                qn = math.exp(-N * lam)
                total += 2 * math.log(1 - 2 * qn * math.cos(theta) + qn * qn)
    return total


# Full finite-T^3 sums remain far inside the rigorous constant 31.
for N in [8, 12, 16, 24, 32]:
    for k in range(65):
        theta = math.pi * k / 64
        assert abs(H_value(N, theta)) < 31
        checks += 1


@lru_cache(maxsize=None)
def overlap_spatial_arrays(N):
    momenta = 2 * math.pi * np.arange(N) / N
    sine = np.sin(momenta)
    action = 1 - np.cos(momenta)
    spatial_A = (action[:, None, None] + action[None, :, None]
                 + action[None, None, :]).reshape(-1)
    spatial_S = (sine[:, None, None] ** 2 + sine[None, :, None] ** 2
                 + sine[None, None, :] ** 2).reshape(-1)
    return spatial_A, spatial_S


def overlap_remainder(N, theta):
    spatial_A, spatial_S = overlap_spatial_arrays(N)
    total = 0.0
    for sign in [1, -1]:
        p4 = (2 * math.pi * np.arange(N) + sign * theta) / N
        temporal_A = 1 - np.cos(p4)
        temporal_S = np.sin(p4) ** 2
        A = spatial_A[:, None] + temporal_A[None, :]
        L = A / 2
        w = A - 1
        h = np.sqrt(w * w + spatial_S[:, None] + temporal_S[None, :])
        v = (1 + w / h) / 2
        ratio = np.ones_like(v)
        mask = L > 1e-14
        ratio[mask] = v[mask] / L[mask]
        total += float(np.log(ratio).sum())
    return total


# Complete-grid diagnostics for the still-open overlap-symbol remainder.
expected = {
    8: (0.1410, 0.1411),
    12: (0.0690, 0.0691),
    16: (0.0361, 0.0363),
    24: (0.0146, 0.0148),
    32: (0.0079, 0.0080),
}
for N, interval in expected.items():
    values = [overlap_remainder(N, math.pi * k / 32) for k in range(33)]
    oscillation = max(values) - min(values)
    assert interval[0] < oscillation < interval[1]
    checks += 1

print(f"PASS {checks}")
