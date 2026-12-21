#!/usr/bin/env python3
"""Finite exact/numerical checks for the terminal-band reduction."""

import math
import numpy as np


checks = 0
rng = np.random.default_rng(20261220)


def random_coisometry(rows, cols):
    z = rng.normal(size=(cols, rows)) + 1j * rng.normal(size=(cols, rows))
    q, _ = np.linalg.qr(z)
    return q.conj().T


# The K x > 1 branch has E_K=1 and a vanishing high contribution.
phase = np.array([0.2, -0.4, 0.7, -1.1])
d_case = (1 + np.exp(1j * phase)) / 2
x_case, K_case = 0.5, 3.0
assert K_case * x_case > 1
assert np.all(np.abs(d_case) < K_case * x_case)
checks += 2


# Use exact overlap-circle eigenvalues d=(1+exp(i phi))/2. Then
# d^{-1}-1 is anti-Hermitian and has square |d|^{-2}-1.
for cols in [8, 12, 20, 32]:
    rows = cols // 2
    Q = random_coisometry(rows, cols)
    assert np.max(np.abs(Q @ Q.conj().T - np.eye(rows))) < 2e-12
    for _ in range(64):
        phase = rng.uniform(-math.pi + 0.05, math.pi - 0.05, size=cols)
        d = (1 + np.exp(1j * phase)) / 2
        inverse_shift = 1 / d - 1
        assert np.max(np.abs(inverse_shift.real)) < 2e-12
        assert np.max(np.abs(np.abs(inverse_shift) ** 2
                             - (np.abs(d) ** -2 - 1))) < 2e-10

        x = rng.uniform(0.01, 0.2)
        K = rng.uniform(1.1, 8.0)
        low = (np.abs(d) < K * x)
        high = ~low
        Y_low = x * Q @ np.diag(inverse_shift * low) @ Q.conj().T
        Y_high = x * Q @ np.diag(inverse_shift * high) @ Q.conj().T
        assert np.linalg.norm(Y_high, 2) <= 1 / K + 2e-12

        M = np.linalg.norm(Y_low, "fro") ** 2
        J = x * x * np.trace(
            Q @ np.diag((np.abs(d) ** -2 - 1) * low) @ Q.conj().T
        ).real
        assert M <= J + 2e-10
        assert np.linalg.norm(Y_low + Y_high, 2) <= math.sqrt(J) + 1 / K + 2e-10
        checks += 5

# Markov event in a finite weighted ensemble: the analytic threshold must keep
# at least p/2 of the total law whenever E[1_H J] <= j.
for size in [16, 64, 256]:
    for _ in range(32):
        weights = rng.random(size)
        weights /= weights.sum()
        H = rng.random(size) < 0.7
        J = rng.exponential(scale=2.0, size=size)
        p = float(weights[H].sum())
        if p == 0:
            continue
        j = float((weights * H * J).sum())
        threshold = 2 * j / p
        kept = float(weights[H & (J <= threshold)].sum())
        assert kept >= p / 2 - 2e-14
        checks += 1

# Thermal resonance: exact terminal mode diverges at theta=0 and stays bounded
# on a fixed safe arc. The relevant fine singular value is below K x_b.
for b in [3, 9, 27, 81, 243]:
    x = 2 / (b + 1)
    sb = (b + 1) / (2 * b)
    N = 32 * b
    K = 2.0
    for theta in [math.pi / 4, math.pi / 2, 3 * math.pi / 4, math.pi]:
        fine = abs(math.sin(theta / (2 * N)))
        assert fine < K * x
        y = (1 / sb) / math.tan(theta / 64)
        assert y <= (1 / sb) / math.tan(math.pi / 256) + 1e-12
        checks += 2
    tiny = 2.0**-30
    y_tiny = (1 / sb) / math.tan(tiny / 64)
    assert y_tiny > 1e9
    checks += 1

print(f"PASS {checks}")
