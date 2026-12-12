#!/usr/bin/env python3
"""Exact 81-path curl geometry and Wilson conditional inverse controls.

The geometric rows act on the entire symbolic fine one-form. These checks
do not integrate a physical gauge measure or certify the analytic gas.
"""
from collections import Counter, defaultdict
from fractions import Fraction
from itertools import combinations, product
from pathlib import Path
import hashlib
import json

checks = []


def check(name, condition):
    assert condition, name
    checks.append(name)


def shift(position, direction, distance=1):
    result = list(position)
    result[direction] += distance
    return tuple(result)


def accumulate(target, source, coefficient=1):
    for edge, value in source.items():
        target[edge] += coefficient * value


def reduced(values):
    return {edge: value for edge, value in values.items() if value}


def root_path(origin, offset):
    row = defaultdict(Fraction)
    position = origin
    for direction, distance in enumerate(offset):
        for _ in range(distance):
            row[position, direction] += 1
            position = shift(position, direction)
    return row


def averaged_path(origin, direction):
    row = defaultdict(Fraction)
    for offset in product(range(3), repeat=4):
        accumulate(row, root_path(origin, offset), Fraction(1, 81))
        position = tuple(x + r for x, r in zip(origin, offset))
        for _ in range(3):
            row[position, direction] += Fraction(1, 81)
            position = shift(position, direction)
        accumulate(row, root_path(shift(origin, direction, 3), offset), -Fraction(1, 81))
    return reduced(row)


def fine_curl(position, first, second):
    return {(position, first): 1,
            (shift(position, first), second): 1,
            (shift(position, second), first): -1,
            (position, second): -1}


for origin in [(0, 0, 0, 0), (3, 6, 9, 12)]:
    for first, second in combinations(range(4), 2):
        label = repr((origin, first, second))
        actual = defaultdict(Fraction)
        accumulate(actual, averaged_path(origin, first))
        accumulate(actual, averaged_path(shift(origin, first, 3), second))
        accumulate(actual, averaged_path(shift(origin, second, 3), first), -1)
        accumulate(actual, averaged_path(origin, second), -1)
        faces = defaultdict(Fraction)
        for offset in product(range(3), repeat=4):
            start = tuple(x + r for x, r in zip(origin, offset))
            for i, j in product(range(3), repeat=2):
                faces[shift(shift(start, first, i), second, j)] += Fraction(1, 81)
        expanded = defaultdict(Fraction)
        for face, coefficient in faces.items():
            accumulate(expanded, fine_curl(face, first, second), coefficient)
        check('all root connectors cancel ' + label, reduced(actual) == reduced(expanded))
        check('full face count ' + label, len(faces) == 225)
        check('averaged full surface ' + label, sum(faces.values()) == 9)
        check('exact squared curl row ' + label,
              sum(value * value for value in faces.values()) == Fraction(361, 729))
        divergence = defaultdict(Fraction)
        for (position, direction), coefficient in reduced(actual).items():
            divergence[position] -= coefficient
            divergence[shift(position, direction)] += coefficient
        check('closed original fine row ' + label, not reduced(divergence))

check('surface multiplicity formula', Fraction(9 * (1 + 4 + 9 + 4 + 1) ** 2, 81 ** 2) == Fraction(361, 729))
check('combined curl and mismatch norm', Fraction(361, 729) + 4 == Fraction(3277, 729))
check('soft classical reciprocal', 1 / Fraction(3277, 729) == Fraction(729, 3277))
check('full source one-link generator norm', Fraction(4, 4) == 1)
check('fine-to-coarse two-mark price', 81 * 2 * 2 == 324)
check('stationary scalar rooted budget', Fraction(3, 2) * 81 * 4 / 127 == Fraction(486, 127))
check('coupling window', Fraction(729, 3277 * 324) == Fraction(9, 13108))
check('inverse first error', Fraction(162 * 3, 2) == 243)
check('inverse second error', Fraction(162 * 9, 4) == Fraction(729, 2))

for curvature, coefficient, coupling in product(
        [Fraction(729, 3277), Fraction(1, 2), Fraction(3, 4), Fraction(1)],
        [Fraction(1, 64), Fraction(1), Fraction(64)],
        [Fraction(1, 32), Fraction(1, 64), Fraction(1, 128), Fraction(1, 256)]):
    label = repr((curvature, coefficient, coupling))
    check('admitted rational control ' + label,
          coupling ** 4 <= Fraction(9, 13108) / coefficient)
    check('strict complete slope ' + label,
          -2 * curvature / coupling ** 3 + 324 * coefficient * coupling
          <= -Fraction(729, 3277) / coupling ** 3)
    for sign in [Fraction(-1), -Fraction(1, 2), Fraction(0), Fraction(1, 2), Fraction(1)]:
        error = sign * 162 * coefficient * coupling ** 2
        difference = curvature / coupling ** 2 + error
        suffix = label + ':' + str(sign)
        check('positive target difference ' + suffix, difference > 0)
        check('actual curvature interval ' + suffix,
              curvature / (2 * difference) <= coupling ** 2 <= 3 * curvature / (2 * difference))
        check('universal inverse interval ' + suffix,
              Fraction(729, 6554) / difference <= coupling ** 2 <= Fraction(3, 2) / difference)
        check('inverse stiffness error ' + suffix,
              abs(1 / coupling ** 2 - difference / curvature) <= 243 * coefficient / difference)
        check('bare coupling error ' + suffix,
              abs(coupling ** 2 - curvature / difference) <= Fraction(729, 2) * coefficient / difference ** 3)

here = Path(__file__).resolve().parent
receipt = {
    'scope': 'Finite exact full-path geometric identities and rational inverse inequalities only; no physical compact integration.',
    'passed': True,
    'exact_assertions': len(checks),
    'geometry_cases': 12,
    'classical_interval': ['729/3277', '1'],
    'coarse_derivative_price': '324/rho^2',
    'groups': dict(Counter(name.split(' (', 1)[0] for name in checks)),
    'proof_sha256': hashlib.sha256((here / 'conditional_terminal_inverse.md').read_bytes()).hexdigest(),
    'checker_sha256': hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
}
(here / 'terminal_calibration_checks.json').write_text(json.dumps(receipt, indent=2) + '\n')
print(json.dumps({'passed': True, 'exact_assertions': len(checks)}))
