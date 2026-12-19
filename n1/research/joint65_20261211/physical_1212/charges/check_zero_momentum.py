"""Exact finite diagnostics for zero_momentum.md. No continuum inference."""

from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import comb

counts = Counter()


def verify(section, condition):
    if not condition:
        raise AssertionError(section)
    counts[section] += 1


# Real graded matrix units E_ij on even, odd, odd, even basis vectors.
# A supercharge with one arrow and its transpose kill the first vacuum.
parity = (0, 1, 1, 0)
units = list(product(range(4), repeat=2))


def matrix_unit(i, j):
    return tuple(int(row == i and col == j) for row, col in units)


def multiply(a, b):
    return tuple(sum(a[4 * i + k] * b[4 * k + j] for k in range(4))
                 for i, j in units)


def transpose(a):
    return tuple(a[4 * j + i] for i, j in units)


def grade(ij):
    return parity[ij[0]] ^ parity[ij[1]]


def action(q, a, degree):
    return tuple(x - (-1) ** degree * y
                 for x, y in zip(multiply(q, a), multiply(a, q)))


def first_column_pair(a, b):
    return sum(x * y for x, y in zip(a[::4], b[::4]))


for arrow in ((3, 1), (3, 2), (1, 3), (2, 3)):
    q = matrix_unit(*arrow)
    partner = transpose(q)
    for ij in units:
        a = matrix_unit(*ij)
        da = action(q, a, grade(ij))
        verify("vacuum", da[0] == 0)
        verify("null_word", da[::4] == multiply(q, a)[::4])
        dual = action(partner, transpose(a), grade(ij))
        verify("adjoint", transpose(da) == tuple(-(-1) ** grade(ij) * v for v in dual))
        for kl in units:
            b = matrix_unit(*kl)
            db = action(partner, b, grade(kl))
            verify("pair", first_column_pair(b, da) == first_column_pair(db, a))
            ab = multiply(a, b)
            left = multiply(da, b)
            right = multiply(a, action(q, b, grade(kl)))
            verify("product", action(q, ab, grade(ij) ^ grade(kl)) ==
                   tuple(x + (-1) ** grade(ij) * y for x, y in zip(left, right)))

# Nonzero vacuum obstructions for the other arrow choices.
for arrow in ((0, 1), (0, 2), (1, 0), (2, 0)):
    q = matrix_unit(*arrow)
    verify("scalar_obstruction", action(transpose(q), q, 1)[0] == 1)
    verify("witness", any(action(q, matrix_unit(*ij), 1)[0]
                          for ij in units if grade(ij)))

# A positive Fourier density from an odd finite filter. For mean-zero
# filters verify the factorization k(p) = (2-2 cos p) |q(exp(ip))|^2.
def correlations(values):
    return [sum(x * y for x, y in zip(values, values[j:]))
            for j in range(len(values))]


for v in product(range(-2, 3), repeat=5):
    c = correlations(v)
    verify("zero_mode", c[0] + 2 * sum(c[1:]) == sum(v) ** 2)
    if sum(v):
        continue
    primitive = [sum(v[:j]) for j in range(1, len(v))]
    d = correlations(primitive) + [0, 0]
    for j, coefficient in enumerate(c):
        verify("gradient", coefficient == 2 * d[j] - d[abs(j - 1)] - d[j + 1])

# Rational spectral data with k(p)=|p|^2, or with k(p)=1. The high
# spectral packet costs p^2. Check the first-moment and tail inequalities.
for m in range(2, 45):
    p = F(1, m)
    for scalar in (0, 1):
        for mix in range(15):
            high = F(mix, 14) * p * p
            low = (1 if scalar else p * p) - high
            energy = (p, F(1))
            weight = (low, high)
            second = sum(e * e * w for e, w in zip(energy, weight))
            first = sum(e * w for e, w in zip(energy, weight))
            verify("conservation", second <= 2 * p * p)
            verify("energy_cs", first * first <= (low + high) * second)
            verify("tail", high <= second)
            verify("rate", first <= 2 * (p if scalar else p * p))

for j in range(1, 26):
    exponent = -8 ** (j - 1) + 3 * sum(8 ** i for i in range(j - 1))
    if j > 1:
        exponent += F(3, 2) * 8 ** (j - 2)
    verify("slots", exponent <= -1)
    verify("shell", F(5 - 2 * j, 2) + F(3, 2) == 4 - j)

# Vacuum phase-space coefficient from the two free windows.
integral = sum(F((-1)**k * comb(3, k), 4 + k) for k in range(4))
for copies in (1, 2):
    verify("thermal", F(copies, 4) * integral == F(copies, 560))

print(dict(counts))
print("passed", sum(counts.values()))
