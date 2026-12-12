#!/usr/bin/env python3
"""Exact finite controls for the stated Wilson valence and conditional algebra.

These are rational matrix/exterior/conditional-probability checks, not a
simulation of the original Haar integral or a proof of an analytic limit.
"""
from fractions import Fraction
from itertools import combinations
from pathlib import Path
import argparse
import hashlib
import json
import math

import sympy as sp

COUNTS = {}


def check(group, value):
    assert value, group
    COUNTS[group] = COUNTS.get(group, 0) + 1


class ExactComplex:
    __slots__ = ('real', 'imag')

    def __init__(self, real=0, imag=0):
        self.real, self.imag = Fraction(real), Fraction(imag)

    @staticmethod
    def convert(value):
        return value if isinstance(value, ExactComplex) else ExactComplex(value)

    def __add__(self, other):
        other = self.convert(other)
        return ExactComplex(self.real + other.real, self.imag + other.imag)

    __radd__ = __add__

    def __neg__(self):
        return ExactComplex(-self.real, -self.imag)

    def __sub__(self, other):
        return self + (-self.convert(other))

    def __rsub__(self, other):
        return self.convert(other) - self

    def __mul__(self, other):
        other = self.convert(other)
        return ExactComplex(self.real * other.real - self.imag * other.imag,
                            self.real * other.imag + self.imag * other.real)

    __rmul__ = __mul__

    def __truediv__(self, other):
        other = self.convert(other)
        denominator = other.square_norm()
        assert denominator
        return self * ExactComplex(other.real / denominator, -other.imag / denominator)

    def __eq__(self, other):
        other = self.convert(other)
        return self.real == other.real and self.imag == other.imag

    def square_norm(self):
        return self.real * self.real + self.imag * self.imag

    def absolute_upper(self):
        return abs(self.real) + abs(self.imag)


def clean(poly):
    return {mask: ExactComplex.convert(value) for mask, value in poly.items() if value != 0}


def add(left, right):
    out = dict(left)
    for mask, value in right.items():
        out[mask] = out.get(mask, ExactComplex()) + value
    return clean(out)


def scale(poly, scalar):
    return clean({mask: value * scalar for mask, value in poly.items()})


def subtract(left, right):
    return add(left, scale(right, -1))


def multiply(left, right):
    out = {}
    for a, av in left.items():
        for b, bv in right.items():
            if a & b:
                continue
            crossings = sum((b & ((1 << i) - 1)).bit_count()
                            for i in range(6) if a & (1 << i))
            mask = a | b
            out[mask] = out.get(mask, ExactComplex()) + av * bv * (-1 if crossings % 2 else 1)
    return clean(out)


ONE = {0: ExactComplex(1)}


def exponential(nilpotent):
    result, power = dict(ONE), dict(ONE)
    for order in range(1, 7):
        power = multiply(power, nilpotent)
        result = add(result, scale(power, Fraction(1, math.factorial(order))))
    return result


def logarithm(poly):
    nilpotent = subtract(poly, ONE)
    result, power = {}, dict(ONE)
    for order in range(1, 7):
        power = multiply(power, nilpotent)
        result = add(result, scale(power, Fraction((-1) ** (order + 1), order)))
    return result


def norm_upper(poly):
    # The rational complex upper bound dominates the usual modulus, so a
    # successful inequality below also certifies the theorem's norm there.
    return sum((value.absolute_upper() * Fraction(1, 48) ** mask.bit_count()
                for mask, value in poly.items()), Fraction())


def pfaffian_pairings(matrix, indices):
    # Independent recursive matching evaluation, rather than exterior exponentiation.
    if not indices:
        return Fraction(1)
    first = indices[0]
    return sum(((-1) ** (j + 1) * matrix[first][indices[j]]
                * pfaffian_pairings(matrix, indices[1:j] + indices[j + 1:])
                for j in range(1, len(indices))), Fraction())


def matrix_checks():
    identity = sp.eye(2)
    charge = sp.BlockMatrix([[sp.zeros(2), identity], [-identity, sp.zeros(2)]]).as_explicit()
    for offdiag in [0, 1, 2]:
        upper = sp.Matrix([[1, offdiag], [0, 2]])
        matrix = sp.diag(upper, upper.T)
        check('charge_identity', matrix.T * charge == charge * matrix)
        for mass in [sp.Rational(1, 3), sp.Rational(1, 2), sp.Rational(1), sp.Rational(3)]:
            difference = (matrix + mass * sp.eye(4)).T * (matrix + mass * sp.eye(4)) - matrix.T * matrix
            check('accretive_energy_identity', difference == mass * (matrix + matrix.T) + mass ** 2 * sp.eye(4))
            for size in range(1, 5):
                for selected in combinations(range(4), size):
                    check('exact_positive_principal_minors', difference.extract(selected, selected).det() > 0)
            valence = matrix * (matrix + mass * sp.eye(4)).inv()
            for other in [sp.Rational(1, 4), sp.Rational(2)]:
                other_valence = matrix * (matrix + other * sp.eye(4)).inv()
                covariance = valence * (charge * matrix).inv() * other_valence.T
                expected = matrix * (matrix + mass * sp.eye(4)).inv() * (matrix + other * sp.eye(4)).inv() * charge.inv()
                check('mixed_mass_full_covariance', covariance == expected)
    singular = sp.diag(0, 2, 0, 2)
    marked = singular * (singular + sp.Rational(1, 3) * sp.eye(4)).inv()
    for vector in singular.nullspace():
        check('all_valence_rows_annihilate_kernel', marked * vector == sp.zeros(4, 1))


def physical_contact_checks():
    for fine_power in range(1, 6):
        spacing = Fraction(1, 36 * 3 ** fine_power)
        for first in range(fine_power + 1):
            for second in range(first, fine_power + 1):
                b, c = 3 ** first, 3 ** second
                noise = Fraction(b - 1, 2 * b)
                squared_original = spacing * b * spacing * c * noise ** 2 * Fraction(b, c)
                check('mixed_width_physical_noise_identity', squared_original == (spacing * b * noise) ** 2)
                check('physical_noise_uniform_bound', spacing * b * noise <= Fraction(1, 72))
                check('physical_mean_cancellation', (spacing * b / b) * (spacing * c / c) / spacing ** 2 == 1)


def conditional_average(values, probabilities, level, tilt=None):
    width = 3 ** level
    if tilt is None:
        tilt = [ExactComplex(1) for _ in values]
    out = []
    for start in range(0, len(values), width):
        denominator = sum((probabilities[k] * tilt[k] for k in range(start, start + width)), ExactComplex())
        numerator = {}
        for k in range(start, start + width):
            numerator = add(numerator, scale(values[k], probabilities[k] * tilt[k]))
        average = scale(numerator, ExactComplex(1) / denominator)
        out.extend([average] * width)
    return out


def expectation(numbers, probabilities):
    return sum((probability * value for probability, value in zip(probabilities, numbers)), Fraction())


def source_tower_checks():
    probabilities = [Fraction(k + 1, 378) for k in range(27)]
    source = []
    for sample in range(27):
        covariance = [[Fraction() for _ in range(6)] for _ in range(6)]
        quadratic = {}
        for i in range(6):
            for j in range(i + 1, 6):
                covariance[i][j] = Fraction((sample + 3 * i + 5 * j) % 7 - 3, 10)
                covariance[j][i] = -covariance[i][j]
                # Negative Wilson exponent and left source order.
                quadratic[(1 << i) | (1 << j)] = ExactComplex(-covariance[i][j])
        polynomial = exponential(quadratic)
        for size in [0, 2, 4, 6]:
            for indices in combinations(range(6), size):
                mask = sum(1 << i for i in indices)
                expected = (-1) ** (size // 2) * pfaffian_pairings(covariance, indices)
                check('independent_full_pfaffian_coefficients', polynomial.get(mask, ExactComplex()) == expected)
        check('complete_logarithm_recovers_quadratic', logarithm(polynomial) == clean(quadratic))
        source.append(polynomial)
    # K=1, S=6/48=1/8, exp(1/128)-1 <= 1/127 by the positive series.
    u = Fraction(1, 127)
    real_levels = [conditional_average(source, probabilities, level) for level in range(4)]
    for level, values in enumerate(real_levels):
        for start in range(0, 27, 3 ** level):
            check('whole_polynomial_source_radius', norm_upper(subtract(values[start], ONE)) <= u)
        if level < 3:
            check('actual_conditional_tower', conditional_average(values, probabilities, level + 1) == real_levels[level + 1])
    for mask in range(1, 64):
        if mask.bit_count() % 2:
            continue
        total = sum((expectation([(left.get(mask, ExactComplex()) - right.get(mask, ExactComplex())).square_norm()
                                  for left, right in zip(real_levels[level], real_levels[level + 1])], probabilities)
                     for level in range(3)), Fraction())
        endpoint = expectation([p.get(mask, ExactComplex()).square_norm() for p in real_levels[0]], probabilities)
        endpoint -= expectation([p.get(mask, ExactComplex()).square_norm() for p in real_levels[-1]], probabilities)
        check('exact_coefficient_variance_telescoping', total == endpoint)
    for complex_tilt in [False, True]:
        tilt = [ExactComplex(1, Fraction(sample - 13, 52)) if complex_tilt else ExactComplex(1)
                for sample in range(27)]
        levels = [conditional_average(source, probabilities, level, tilt) for level in range(4)]
        logs = [[logarithm(poly) for poly in values] for values in levels]
        source_variation = Fraction()
        log_variation = Fraction()
        drift_sum = Fraction()
        for level in range(3):
            centered = conditional_average([subtract(x, y) for x, y in zip(levels[level], levels[level + 1])],
                                           probabilities, level + 1, tilt)
            check('conditional_linear_term_vanishes', all(not value for value in centered))
            source_variation += expectation([norm_upper(subtract(x, y)) ** 2
                                             for x, y in zip(levels[level], levels[level + 1])], probabilities)
            log_variation += expectation([norm_upper(subtract(x, y)) ** 2
                                          for x, y in zip(logs[level], logs[level + 1])], probabilities)
            conditional_log = conditional_average(logs[level], probabilities, level + 1, tilt)
            drift = [subtract(x, y) for x, y in zip(conditional_log, logs[level + 1])]
            drift_sum += expectation([norm_upper(value) for value in drift], probabilities)
            increments_two = [{mask: value for mask, value in subtract(x, y).items() if mask.bit_count() == 2}
                              for x, y in zip(levels[level], levels[level + 1])]
            fourth = conditional_average([scale(multiply(value, value), Fraction(-1, 2)) for value in increments_two],
                                         probabilities, level + 1, tilt)
            for start in range(0, 27, 3 ** (level + 1)):
                check('exact_connected_quartic_drift',
                      {mask: value for mask, value in drift[start].items() if mask.bit_count() == 4} == fourth[start])
        if complex_tilt:
            check('complex_source_increment_bound', source_variation <= 36 * u ** 2)
            check('complex_connected_increment_bound', log_variation <= 36 * u ** 2 / (1 - 3 * u) ** 2)
            check('complex_absolute_conditional_drift_bound', drift_sum <= 54 * u ** 2 / (1 - 3 * u) ** 2)
        else:
            check('real_source_increment_bound', source_variation <= u ** 2)
            check('real_connected_increment_bound', log_variation <= u ** 2 / (1 - u) ** 2)
            check('real_absolute_conditional_drift_bound', drift_sum <= u ** 2 / (2 * (1 - u) ** 2))
    check('source_radius_rational_budget', Fraction(1, 128) / (1 - Fraction(1, 128)) == u)
    check('complex_tube_source_budget', 3 * u < 1)
    check('complex_drift_constant', Fraction(3 * 6 ** 2, 2) == 54)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--source-root', type=Path)
    args = parser.parse_args()
    matrix_checks()
    physical_contact_checks()
    source_tower_checks()
    source_hashes = {}
    if args.source_root is not None:
        manifest = json.loads(Path(__file__).with_name('wilson_valence_tower_sources_dec09.json').read_text())
        for entry in manifest['immutable_sources']:
            raw = (args.source_root / entry['cache_file']).read_bytes()
            actual = hashlib.sha1(b'blob ' + str(len(raw)).encode() + b'\0' + raw).hexdigest()
            check('immutable_source_audit', actual == entry['git_blob'])
            source_hashes[entry['cache_file']] = actual
    print(json.dumps({'passed': True, 'counts': COUNTS, 'total_assertions': sum(COUNTS.values()),
                      'source_hashes': source_hashes,
                      'scope': 'Exact finite nonnormal charge-compatible matrices, full six-source Pfaffian and logarithm coefficients, physical mixed-width factors, a positive 27-point ternary conditional tower and a rational complex tilt. No interacting Haar integral or analytic limit is executed.'}, indent=2, sort_keys=True))


if __name__ == '__main__':
    main()
