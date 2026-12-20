#!/usr/bin/env python3
"""Deterministic checks for the one-loop holonomy reference."""

from fractions import Fraction
import math
import random


random.seed(20261220)
checks = 0

# Exact elementary constants used in the proof of (6).
assert Fraction(22, 7) ** 2 < 10
checks += 1

x = Fraction(5, 3)
partial = sum(x**n / math.factorial(n) for n in range(6))
term6 = x**6 / math.factorial(6)
exp_upper = partial + term6 / (1 - Fraction(5, 21))
assert exp_upper == Fraction(2964467, 559872)
assert exp_upper < 6
checks += 2

F_lower = 810000
F_upper = 4097**2
rigorous_mass = Fraction(F_lower, 96 * F_upper)
assert rigorous_mass > Fraction(1, 2000)
checks += 1

# Independent finite sine-product test for each charged color.
for N in [4, 8, 12, 32, 96]:
    for k in range(1, 64):
        theta = math.pi * k / 64
        product = 1.0
        for n in range(N):
            product *= math.sin((2 * math.pi * n + theta) / (2 * N)) ** 2
        target = 2 ** (2 - 2 * N) * math.sin(theta / 2) ** 2
        assert abs(product - target) <= 2e-12 * max(target, 1e-300)
        checks += 1


def g(theta):
    if theta == 0:
        return 32.0
    return math.sin(theta / 2) / math.tan(theta / 64)


def top_factor(theta, b):
    s = (b + 1) / (2 * b)
    return (math.sin(theta / 2) ** 2 + (g(theta) / s) ** 2) ** 2


def potential(theta, terms=1001):
    return (8 / math.pi**2) * sum(
        math.cos(n * theta) / n**4 for n in range(1, terms, 2)
    )


assert abs(potential(0.0, 4001) - math.pi**2 / 12) < 1e-11
assert abs(potential(math.pi, 4001) + math.pi**2 / 12) < 1e-11
checks += 2


# Pointwise bounds and the exact resonant limit on a dense deterministic grid.
for b in [3, 9, 27, 81, 243, 729, 2187]:
    s = (b + 1) / (2 * b)
    resonance_limit = (32 / s) ** 4
    assert abs(top_factor(0.0, b) - resonance_limit) < 1e-8 * resonance_limit
    checks += 1
    for k in range(4097):
        theta = math.pi * k / 4096
        gv = g(theta)
        F = top_factor(theta, b)
        assert 20 < gv <= 32 + 1e-12
        assert F_lower < F <= F_upper + 1e-6
        assert abs(potential(theta, 401)) <= math.pi**2 / 12 + 1e-10
        checks += 3

# Direct midpoint quadrature is a diagnostic, not the rigorous lower bound.
for b in [3, 9, 27, 81, 243, 729]:
    count = 32768
    step = math.pi / count
    total = 0.0
    safe = 0.0
    for k in range(count):
        theta = (k + 0.5) * step
        weight = (math.cos(theta / 2) ** 2 * top_factor(theta, b)
                  * math.exp(-potential(theta, 401)))
        total += weight
        if math.pi / 4 <= theta <= 3 * math.pi / 4:
            safe += weight
    probability = safe / total
    assert 0.564 < probability < 0.566
    checks += 1

# Exact finite-array test of the two-measure transfer lemma.  The invertible
# submeasure is bounded below and the complete measure, including an explicit
# singular remainder, is bounded above.
for _ in range(500):
    reference = [Fraction(random.randint(1, 100), 17) for _ in range(20)]
    safe = [random.choice([False, True]) for _ in reference]
    if not any(safe):
        safe[0] = True
    # R=log 2: inv >= ref/2 and all <= 2 ref.
    inv_multipliers = [Fraction(random.randint(50, 150), 100)
                       for _ in reference]
    singular_multipliers = [
        Fraction(random.randint(0, int(100 * (2 - m))), 100)
        for m in inv_multipliers
    ]
    invertible = [a * m for a, m in zip(reference, inv_multipliers)]
    complete = [a * (m + q) for a, m, q in
                zip(reference, inv_multipliers, singular_multipliers)]
    pref = sum(a for a, h in zip(reference, safe) if h) / sum(reference)
    pphys = sum(a for a, h in zip(invertible, safe) if h) / sum(complete)
    assert pphys >= Fraction(1, 4) * pref
    checks += 1

# Negative control: comparing only the normalized invertible sublaw does not
# pay arbitrary singular mass in the complete denominator.
reference = [Fraction(1), Fraction(1)]
invertible = [Fraction(1), Fraction(1)]
complete = [Fraction(1), Fraction(1001)]
conditional_safe = invertible[0] / sum(invertible)
full_safe = invertible[0] / sum(complete)
assert conditional_safe == Fraction(1, 2)
assert full_safe < Fraction(1, 4) * Fraction(1, 2)
checks += 2

# Certificate arithmetic: p=e^(-2R)/2000 and v<=p/2 leave p/2.
for denominator in [1, 2, 3, 5, 10, 100, 1000]:
    p = Fraction(1, 2000 * denominator)
    v = p / 2
    assert p - v == p / 2
    checks += 1

print(f"PASS {checks}")
