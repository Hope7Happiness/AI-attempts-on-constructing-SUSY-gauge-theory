#!/usr/bin/env python3
"""Independent exact algebra checks for the time-moment followup.

The complete rational matrix fixtures test interpolation consequences;
they are not evaluations of the physical Wilson integral.
"""
from fractions import Fraction as Q
from itertools import product
import json
import math

counts = {}


def check(group, assertion):
    if not assertion:
        raise AssertionError(group)
    counts[group] = counts.get(group, 0) + 1


for seed in range(18):
    a = (1 + seed % 2, 2 + seed % 3, 4 + seed % 5)
    x = [[Q((seed * 7 + i * 3 - j * 5) % 13 - 6, 7)
          for j in range(3)] for i in range(3)]
    y = [[Q((seed * 11 - i * 7 + j * 2) % 17 - 8, 9)
          for j in range(3)] for i in range(3)]
    for n in range(2, 8):
        z = sum(v ** n for v in a)
        rho = [Q(v ** n, z) for v in a]
        xx = sum(rho[i] * x[i][j] ** 2 for i, j in product(range(3), repeat=2))
        xtx = sum(rho[j] * x[i][j] ** 2 for i, j in product(range(3), repeat=2))
        yy = sum(rho[i] * y[i][j] ** 2 for i, j in product(range(3), repeat=2))
        yty = sum(rho[j] * y[i][j] ** 2 for i, j in product(range(3), repeat=2))
        for r in range(n + 1):
            w = [[Q(a[i] ** (n-r) * a[j] ** r, z)
                  for j in range(3)] for i in range(3)]
            tr = sum(w[i][j] * x[i][j] * y[j][i]
                     for i, j in product(range(3), repeat=2))
            vx = sum(w[i][j] * x[i][j] ** 2
                     for i, j in product(range(3), repeat=2))
            vy = sum(w[i][j] * y[j][i] ** 2
                     for i, j in product(range(3), repeat=2))
            upper_x = Q(n-r, n) * xx + Q(r, n) * xtx
            upper_y = Q(n-r, n) * yty + Q(r, n) * yy
            check('noncommuting_full_trace', tr ** 2 <= vx * vy)
            check('adjoint_orientation', vx <= upper_x)
            check('adjoint_orientation', vy <= upper_y)
            check('full_endpoint_product', tr ** 2 <= upper_x * upper_y)
            check('uniform_endpoint_envelope', tr ** 2 <= max(xx, xtx) * max(yy, yty))

# The positive atanh series is a strict rational lower bound on log(2).
# Verifying against this lower bound is stronger than the stated log bound.
log2_lower = 2 * sum((Q(1, 3) ** (2*r + 1)) / (2*r + 1) for r in range(24))
for n in (32, 33, 64, 96, 127, 256):
    for power in range(1, 7):
        beta = 2 ** power
        endpoint = sum(min(Q(beta), Q(n, d)) for d in range(1, n + 1)) / n
        check('logarithmic_endpoint', endpoint <= 1 + power * log2_lower)
        for q in (2, 3, 4):
            endpoint = sum(min(Q(beta ** q), Q(n, d) ** q)
                           for d in range(1, n + 1)) / n
            integral = Q(q * beta ** (q-1) - 1, q - 1)
            check('higher_exact_endpoint', endpoint <= integral)

for n in (8, 11, 16):
    for k in (2, 3):
        bad = 0
        separated_sum = Q(0)
        q = 2
        beta = 4
        for times in product(range(n), repeat=k):
            collision = any(min((times[i]-times[j]) % n, (times[j]-times[i]) % n) <= 2
                            for i in range(k) for j in range(i + 1, k))
            if collision:
                bad += 1
                continue
            ordered = sorted(times)
            gaps = [(ordered[(i+1) % k] - ordered[i]) % n for i in range(k)]
            check('cyclic_full_gap_sum', sum(gaps) == n and min(gaps) >= 3)
            separated_sum += math.prod(min(Q(beta ** q), Q(n, d) ** q) for d in gaps)
        check('all_contact_tuples', bad <= 5 * math.comb(k, 2) * n ** (k-1))
        if k == 2:
            check('two_current_contact_exact', bad == 5 * n)
        one_sum = sum(min(Q(beta ** q), Q(n, d) ** q) for d in range(1, n + 1)) / n
        check('complete_cyclic_relaxation', separated_sum / n ** k
              <= math.factorial(k) * k ** q * one_sum ** (k-1))

check('physical_source_log_multiplier', Q(6, 11) * Q(8, 7) * Q(7, 6) == Q(8, 11))
check('physical_source_log_multiplier', 256 * Q(8, 11) == Q(2048, 11))
print(json.dumps({'passed': True, 'assertions': sum(counts.values()), 'groups': counts}, indent=2))
