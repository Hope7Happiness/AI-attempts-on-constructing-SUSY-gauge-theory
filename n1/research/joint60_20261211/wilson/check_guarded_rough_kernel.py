#!/usr/bin/env python3
"""Exact finite controls for the coarse restoration and C3 guard.

These controls do not certify the full compact integration theorem.
"""
import hashlib
import json
from fractions import Fraction
from pathlib import Path

checks = []


def check(name, condition):
    assert condition, name
    checks.append(name)


def trim(values):
    values = list(values)
    while len(values) > 1 and values[-1] == 0:
        values.pop()
    return values


def multiply(left, right):
    values = [0] * (len(left) + len(right) - 1)
    for i, a in enumerate(left):
        for j, b in enumerate(right):
            values[i + j] += a * b
    return trim(values)


def derivative(values):
    return trim([i * values[i] for i in range(1, len(values))] or [0])


def evaluate(values, value):
    result = 0
    for coefficient in reversed(values):
        result = result * value + coefficient
    return result


def scale(value, values):
    return trim([value * coefficient for coefficient in values])


guard = [1, 0, 0, 0, -35, 84, -70, 20]
check('left guard value', evaluate(guard, 0) == 1)
check('right guard value', evaluate(guard, 1) == 0)
current = guard
for order in range(1, 4):
    current = derivative(current)
    check('left derivative ' + str(order), evaluate(current, 0) == 0)
    check('right derivative ' + str(order), evaluate(current, 1) == 0)

first = scale(-140, multiply([0, 0, 0, 1], [1, -3, 3, -1]))
second = scale(-420, multiply(multiply([0, 0, 1], [1, -2, 1]), [1, -2]))
third = scale(-840, multiply(multiply([0, 1], [1, -1]), [1, -5, 5]))
check('first factorization', derivative(guard) == first)
check('second factorization', derivative(first) == second)
check('third factorization', derivative(second) == third)
check('first derivative bound', Fraction(140, 64) == Fraction(35, 16))
check('second derivative bound', Fraction(420, 16) == Fraction(105, 4))
check('third derivative bound', Fraction(840, 4) == 210)
check('third factor quadratic minimum', evaluate([1, -5, 5], Fraction(1, 2)) == -Fraction(1, 4))
check('first-budget multiplier', Fraction(35, 16) / Fraction(3, 2) == Fraction(35, 24))
check('budget multiplier below two', Fraction(35, 24) < 2)
check('conservative row gap', Fraction(52515, 210060) == Fraction(1, 4))
check('all original kernel variables in a guard', 1 + 8 * 81 * 3 == 1945)
check('all three tangent coordinates', 3 * 1945 == 5835)

old_guard = [1, 0, -3, 2]
check('old cubic is not C2 at left extension', evaluate(derivative(derivative(old_guard)), 0) == -6)
check('old cubic is not C2 at right extension', evaluate(derivative(derivative(old_guard)), 1) == 6)

check('frozen-denominator coefficient bound squared', Fraction(8, 7) ** 3 < 4)
check('Cauchy substitution ratio', (4 * Fraction(1, 8)) / (1 - 4 * Fraction(1, 8)) == 1)
check('logarithm at smallest allowed stiffness', Fraction(4, 64) == Fraction(1, 16))
check('exponential geometric majorant', 1 / (1 - Fraction(1, 16)) == Fraction(16, 15))
check('complete restoration coefficient product', Fraction(8, 7) ** 3 * Fraction(16, 15) == Fraction(8192, 5145))
check('complete restoration below two', Fraction(8192, 5145) < 2)
check('second independent disk-composition budget', Fraction(3, 64) / (1 - Fraction(1, 2)) == Fraction(6, 64))

here = Path(__file__).resolve().parent
proof = here / 'guarded_rough_kernel_coefficients.md'
receipt = {
    'scope': 'Exact polynomial identities and scalar rational constants; no physical compact integration or full-gas certification.',
    'exact_assertions': len(checks),
    'checks': checks,
    'proof_sha256': hashlib.sha256(proof.read_bytes()).hexdigest(),
    'checker_sha256': hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
    'passed': True,
}
(here / 'guarded_rough_kernel_checks.json').write_text(json.dumps(receipt, indent=2) + '\n')
print(json.dumps({'passed': True, 'exact_assertions': len(checks)}))
