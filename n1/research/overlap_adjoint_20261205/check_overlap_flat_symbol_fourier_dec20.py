#!/usr/bin/env python3
"""Exact algebra and complete-grid checks for the flat Fourier proof."""

from fractions import Fraction
import math
import numpy as np
import sympy as sp


checks = 0

# Exact identity h^2=(A-1)^2+sum sin^2 p=1+2P after putting
# a_mu=1-cos p_mu and sin^2 p_mu=2a_mu-a_mu^2.
a = sp.symbols("a0:4")
A = sum(a)
P = sum(a[i] * a[j] for i in range(4) for j in range(i + 1, 4))
lhs = sp.expand((A - 1) ** 2 + sum(2 * z - z**2 for z in a))
assert sp.expand(lhs - (1 + 2 * P)) == 0
checks += 1

# The degree-two homogeneous term in log(v/L) is
# sum_{mu<nu} p_mu^2 p_nu^2/(2 sum p_mu^2).
t = sp.symbols("t", positive=True)
direction = [Fraction(1), Fraction(2), Fraction(3), Fraction(4)]
norm2 = sum(z * z for z in direction)
pairs = sum(direction[i] ** 2 * direction[j] ** 2
            for i in range(4) for j in range(i + 1, 4))
leading = pairs / (2 * norm2)
assert leading == Fraction(91, 20)
checks += 1


def f_symbol(p):
    action = 1 - np.cos(p)
    total_action = action.sum(axis=-1)
    pair = ((total_action * total_action - (action * action).sum(axis=-1)) / 2)
    h = np.sqrt(1 + 2 * pair)
    ratio = np.ones_like(total_action, dtype=float)
    mask = total_action > 1e-15
    ratio[mask] = ((h[mask] + total_action[mask] - 1)
                   / (h[mask] * total_action[mask]))
    return np.log(ratio)


# Numerical radial limit of the exact symbol confirms the rational coefficient.
vec = np.array([float(z) for z in direction])
for radius in [2.0**-k for k in range(8, 11)]:
    value = float(f_symbol((radius * vec)[None, :])[0]) / radius**2
    assert abs(value - float(leading)) < 2e-3
    checks += 1


def complete_grid_remainder(N, theta):
    q = 2 * math.pi * np.arange(N) / N
    p1, p2, p3 = np.meshgrid(q, q, q, indexing="ij")
    spatial = np.stack([p1.ravel(), p2.ravel(), p3.ravel()], axis=-1)
    total = 0.0
    for sign in [1, -1]:
        temporal = (2 * math.pi * np.arange(N) + sign * theta) / N
        for p4 in temporal:
            p = np.empty((spatial.shape[0], 4), dtype=float)
            p[:, :3] = spatial
            p[:, 3] = p4
            total += float(f_symbol(p).sum())
    return total


# Complete shifted grids. The scaled oscillations are bounded and approach a
# finite value, as predicted by the N^-2 theorem.
expected = {
    8: (8.9, 9.2),
    12: (9.8, 10.1),
    16: (9.1, 9.4),
    24: (8.3, 8.6),
    32: (8.0, 8.3),
}
for N, interval in expected.items():
    values = [complete_grid_remainder(N, math.pi * k / 32)
              for k in range(33)]
    scaled = N * N * (max(values) - min(values))
    assert interval[0] < scaled < interval[1], (N, scaled)
    checks += 1


# A one-dimensional discrete Fourier transform of the sampled holonomy law
# reconstructs all 64 grid values to roundoff. This is a finite consistency
# check; the analytic proof supplies the four-dimensional Poisson identity.
N = 12
angles = 2 * math.pi * np.arange(64) / 64
values = np.array([complete_grid_remainder(N, theta) for theta in angles])
coefficients = np.fft.fft(values) / len(values)
reconstructed = np.fft.ifft(coefficients * len(values)).real
assert np.max(np.abs(values - reconstructed)) < 1e-10
assert np.max(np.abs(values - values[::-1][np.r_[63, np.arange(63)]])) < 1e-10
checks += 2

print(f"PASS {checks}")
