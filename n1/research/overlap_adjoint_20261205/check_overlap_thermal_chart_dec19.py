"""Finite algebra checks for overlap_thermal_chart_dec19.md."""

from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import comb, factorial

counts = Counter()


def check(group, condition):
    if not condition:
        raise AssertionError(group)
    counts[group] += 1


# The elementary-symmetric recurrence and the even-root comparison.
for p in range(2, 43):
    for positives in range(p + 1):
        x = 2 * positives - p
        prior, current = 1, x
        for j in range(1, p):
            prior, current = current, x * current - j * (p - j + 1) * prior
            k = j + 1
            coefficient = sum((-1)**i * comb(p - positives, i) *
                              comb(positives, k - i) for i in range(k + 1))
            check("recurrence", current == factorial(k) * coefficient)
            if k % 2 == 0:
                check("moment", x**k <= 2**k * current + (100 * k * p)**(k // 2))

# Quaternion group. The mean fundamental and mean adjoint matrices
# are zero exactly. This checks the algebra, not convergence to Haar.
group = [(i, sign) for i in range(4) for sign in (-1, 1)]


def multiply(q, r):
    i, a = q
    j, b = r
    sign = -1 if (i and i == j) or (i, j) in ((2, 1), (3, 2), (1, 3)) else 1
    return i ^ j, a * b * sign


def fundamental(q):
    return int(q[0] == 0) * q[1]


def adjoint(q):
    return 4 * fundamental(q)**2 - 1


for q, r in product(group, repeat=2):
    words = [multiply(multiply(q, s), r) for s in group]
    check("left_right", sorted(words) == sorted(group))
    check("center", sum(map(fundamental, words)) == sum(map(adjoint, words)) == 0)
    check("second", 4 * sum(fundamental(w)**2 for w in words) == len(group))

# The fundamental principal angle is resonant when I=0. Haar
# in the adjoint inverse gives c=-1/2 and mixed-sign margin 3/4.
for i, j, k in product(range(-4, 5), repeat=3):
    c0, ci, mixed = [(3 * F(u, 48) - 1) / 2 for u in (i, j, k)]
    check("angle", -F(5, 8) <= c0 <= -F(3, 8))
    check("relative", c0 * ci - mixed >= F(33, 64))
    check("gap", c0**2 < F(1, 2))
    if i == j == k == 0:
        check("flat", 2 * c0**2 - 1 == c0 and c0 * ci - mixed == F(3, 4))

for n in range(1, 60):
    x = F(n, 60)
    sine, cosine = 2 * x / (1 + x*x), (1 - x*x) / (1 + x*x)
    for y in (F(1, 4), F(3, 4), F(-4, 3)):
        s, c = 2 * y / (1 + y*y), (1 - y*y) / (1 + y*y)
        z = (x + y) / (1 - x*y)
        check("mixed", (1 - z*z) / (1 + z*z) == cosine*c - sine*s)
        check("relative_sign", ((cosine*c - sine*s) < cosine*c) == (s > 0))
    for variation in (F(1), F(-3, 4), F(0)):
        dc = -2 * sine * variation
        d_j = 2 * dc / 3
        check("inverse_derivative", -(3 * d_j / 2) / (2 * sine) == variation)

# Check long-side conflicts on transverse tori. Select positive
# first-coordinate links only. A nearest transverse unit displacement
# with longitudinal overlap is exactly the shared-face case.
for n in (4, 5, 8, 10):
    for length in range(1, n):
        selected = set(range(length))
        excluded = 0
        for off in product(range(n), repeat=4):
            near = sum(min(i, n - i) for i in off[1:]) <= 1
            share = near and not selected.isdisjoint({(off[0] + j) % n
                                                      for j in range(length)})
            predicted = near and min(off[0], n - off[0]) < length
            check("conflict", share == predicted)
            excluded += int(share)
        check("packing", excluded <= 7 * (2 * length - 1))

# Adjoint normalized chord squared, conjugate reversal and telescoping.
for seq in product(group, repeat=5):
    result = (0, 1)
    cost = 0
    for q in seq:
        result = multiply(result, q)
        cost += 3 - adjoint(q)
    check("chord", 3 - adjoint(result) <= len(seq) * cost)

# Counterexamples to pointwise substitutions in (5).
# Uniform independent origin returns the average, a pinned one need not.
for n in range(2, 32):
    array = [1] + [0] * (n - 1)
    check("pinned", F(sum(array), n) != array[0])
print(dict(counts))
print("passed", sum(counts.values()))
