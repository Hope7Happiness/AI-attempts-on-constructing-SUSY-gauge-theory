#!/usr/bin/env python3
"""Exact finite checks for the full weighted-inverse refinement.

These are new Python checks, not a replay of the issue author's unavailable
JavaScript. They retain every coordinate of each stated finite fixture.
The interacting physical estimate and its limiting uniformity are analytic.
"""

import argparse
from collections import Counter
from fractions import Fraction
from itertools import combinations, product
import json
from math import factorial, prod
from pathlib import Path


class Checks:
    def __init__(self):
        self.counts = Counter()

    def test(self, condition, section, detail):
        if not condition:
            raise AssertionError(f"{section}: {detail}")
        self.counts[section] += 1


def periodic_distance(x, y, periods):
    return sum(min(abs(a - b), n - abs(a - b))
               for a, b, n in zip(x, y, periods))


def geometric_checks(checks):
    for length in range(2, 26):
        for denominator in range(2, 11):
            for numerator in range(1, denominator):
                q = Fraction(numerator, denominator)
                actual = sum(q ** (2 * min(x, length - x))
                             for x in range(length))
                ceiling = 1 + 2 * q * q / (1 - q * q)
                checks.test(actual <= ceiling, "periodic_squared_weights",
                            (length, numerator, denominator))
    for numerator in range(1, 9):
        for denominator in range(numerator, 17):
            alpha = Fraction(numerator, denominator)
            q = 1 / (1 + alpha)
            checks.test(q * q <= 1 / (1 + 2 * alpha),
                        "geometric_constant", (alpha, "linear comparison"))
            checks.test(1 + 2 * q * q / (1 - q * q) <= 1 + 1 / alpha,
                        "geometric_constant", (alpha, "row ceiling"))
    for periods in ((2, 2, 2, 2), (2, 3, 2, 3), (3, 3, 3, 3), (2, 3, 4, 5)):
        sites = list(product(*(range(n) for n in periods)))
        for q in (Fraction(1, 2), Fraction(2, 3), Fraction(4, 5)):
            for origin in (sites[0], sites[len(sites) // 2], sites[-1]):
                actual = sum(q ** (2 * periodic_distance(x, origin, periods))
                             for x in sites)
                factorized = prod(sum(q ** (2 * min(x, n - x)) for x in range(n))
                                  for n in periods)
                checks.test(actual == factorized, "four_dimensional_row_sum",
                            (periods, q, origin, "factorization"))
                checks.test(actual <= (1 + 2 * q * q / (1 - q * q)) ** 4,
                            "four_dimensional_row_sum",
                            (periods, q, origin, "infinite-grid ceiling"))


def complete_orthogonal_action(vector):
    """Two rational orthogonal layers mix all input coordinates."""
    result = list(vector)
    cosine, sine = Fraction(3, 5), Fraction(4, 5)
    for start in (0, 1):
        previous = list(result)
        for first in range(start, len(result) + start, 2):
            first %= len(result)
            second = (first + 1) % len(result)
            result[first] = cosine * previous[first] - sine * previous[second]
            result[second] = sine * previous[first] + cosine * previous[second]
        result = result[13:] + result[:13]
    return result


def weighted_block_checks(checks):
    # Four periodic directions; every site carries all twelve row positions.
    periods = (2, 3, 2, 3)
    sites = list(product(*(range(n) for n in periods)))
    components_per_site = 12
    dimensions = components_per_site * len(sites)
    for fixture in range(1, 13):
        q = (Fraction(1, 2), Fraction(2, 3), Fraction(4, 5))[fixture % 3]
        origin_index = (7 * fixture) % len(sites)
        origin = sites[origin_index]
        weights = [q ** periodic_distance(site, origin, periods)
                   for site in sites for _ in range(components_per_site)]
        vector = [Fraction(((i + 3) * (fixture + 5)) % 31 - 15, 17)
                  for i in range(dimensions)]
        weighted_input = [weight * value for weight, value in zip(weights, vector)]
        weighted_output = complete_orthogonal_action(weighted_input)
        output = [value / weight for value, weight in zip(weighted_output, weights)]
        envelope = sum(value * value for value in weighted_input)
        checks.test(all(weight > 0 for weight in weights), "full_weighted_block",
                    (fixture, "invertible weights"))
        checks.test(sum(value * value for value in weighted_output) == envelope,
                    "full_weighted_block", (fixture, "complete orthogonal norm"))
        first = components_per_site * origin_index
        actual = sum(value * value for value in output[first:first + components_per_site])
        checks.test(all(weights[i] == 1 for i in range(first, first + components_per_site)),
                    "full_weighted_block", (fixture, "entire origin block weight"))
        checks.test(actual <= envelope, "full_weighted_block",
                    (fixture, "squared pointwise envelope"))
    checks.test(dimensions == 432 and len(weights) == dimensions and len(output) == dimensions,
                "full_weighted_block", "Every complete input and output coordinate retained")


def algebraic_constants(checks):
    identities = (
        (8 * 4 * 8, 256),
        (256 * 16, 4096),
        (4096 // 2, 2048),
        (Fraction(2048 * 49, 4), 25088),
        (2048 * 3072, 6291456),
        (25088 * 3072, 77070336),
        (Fraction(2 * 2048, 2 * 4), 512),
        (Fraction(6, 11) * Fraction(88, 85), Fraction(48, 85)),
        (Fraction(2048, 2 * 4) * Fraction(48, 85), Fraction(12288, 85)),
        (Fraction(2048, 2 * 4) * Fraction(8, 11), Fraction(2048, 11)),
        (Fraction(6, 11) * Fraction(8, 7) * Fraction(7, 6), Fraction(8, 11)),
        (Fraction(1, 2 * 4) * Fraction(48, 85), Fraction(6, 85)),
        (Fraction(1, 2 * 4) * Fraction(8, 11), Fraction(1, 11)),
    )
    for index, (left, right) in enumerate(identities):
        checks.test(left == right, "exact_constants", index)
    for denominator in range(1, 41):
        for numerator in range(1, denominator + 1):
            mass = Fraction(numerator, denominator)
            alpha = mass / 128
            checks.test(1 + 32 * alpha <= Fraction(5, 4),
                        "mass_derivative_constants", (mass, "conjugated one-minus-D"))
            checks.test(Fraction(2) * 2 * Fraction(5, 4) * 2 == 10,
                        "mass_derivative_constants", (mass, "right derivative"))
            checks.test(1 + (1 - mass) * (1 / mass + Fraction(5, 2) / mass)
                        == (7 - 5 * mass) / (2 * mass),
                        "mass_derivative_constants", (mass, "all three differentiated terms"))
            checks.test((7 - 5 * mass) / (2 * mass) <= Fraction(7, 2) / mass,
                        "mass_derivative_constants", (mass, "derivative ceiling"))
            checks.test((1 + 128 / mass) ** 4 <= 129 ** 4 / mass ** 4,
                        "mass_derivative_constants", (mass, "single squared-weight sum"))
    for power in range(1, 8):
        # These choices make every displayed threshold exactly rational.
        beta = 2 ** (80 * power)
        block = 3 ** (20 * power)
        inverse_mass = Fraction(1, 2 ** (5 * power))
        derivative_mass = Fraction(1, 2 ** (4 * power))
        terminal_inverse_mass = Fraction(1, 3 ** (5 * power) * 2 ** (5 * power))
        terminal_derivative_mass = Fraction(1, 3 ** (4 * power) * 2 ** (4 * power))
        root_beta = 2 ** (40 * power)
        checks.test(beta * inverse_mass ** 8 == root_beta,
                    "mass_windows", (power, "fine inverse"))
        checks.test(beta * derivative_mass ** 10 == root_beta,
                    "mass_windows", (power, "fine derivative"))
        checks.test(block ** 2 * beta * terminal_inverse_mass ** 8 == root_beta,
                    "mass_windows", (power, "terminal inverse"))
        checks.test(block ** 2 * beta * terminal_derivative_mass ** 10 == root_beta,
                    "mass_windows", (power, "terminal derivative"))
        checks.test(block * terminal_inverse_mass
                    == Fraction(3 ** (15 * power), 2 ** (5 * power)),
                    "mass_windows", (power, "inverse terminal mass"))
        checks.test(block * terminal_derivative_mass
                    == Fraction(3 ** (16 * power), 2 ** (4 * power)),
                    "mass_windows", (power, "derivative terminal mass"))


EXTERIOR_SIZE = 64


def exterior_zero():
    return [Fraction(0) for _ in range(EXTERIOR_SIZE)]


def exterior_sum(*terms):
    return [sum(term[i] for term in terms) for i in range(EXTERIOR_SIZE)]


def exterior_scale(scalar, value):
    return [scalar * coefficient for coefficient in value]


def exterior_multiply(left, right):
    result = exterior_zero()
    for first, a in enumerate(left):
        if not a:
            continue
        for second, b in enumerate(right):
            if not b or first & second:
                continue
            inversions = sum((second & ((1 << i) - 1)).bit_count()
                             for i in range(6) if first & (1 << i))
            result[first | second] += (-1 if inversions % 2 else 1) * a * b
    return result


def exterior_power(value, exponent):
    result = exterior_zero()
    result[0] = 1
    for _ in range(exponent):
        result = exterior_multiply(result, value)
    return result


def exterior_exp(value):
    return exterior_sum(*(exterior_scale(Fraction(1, factorial(k)), exterior_power(value, k))
                          for k in range(7)))


def exterior_log(value):
    if value[0] != 1:
        raise ValueError("The finite logarithm requires scalar coefficient one")
    centered = list(value)
    centered[0] = 0
    return exterior_sum(*(exterior_scale(Fraction((-1) ** (k + 1), k),
                                         exterior_power(centered, k))
                          for k in range(1, 7)))


def quadratic(fixture, copy):
    result = exterior_zero()
    for i, j in combinations(range(6), 2):
        numerator = ((fixture + 2) * (i + 1) + (copy + 3) * (j + 4)
                     + i * j * (copy + 1)) % 23 - 11
        if numerator == 0:
            numerator = (-1) ** (i + j + copy)
        result[(1 << i) | (1 << j)] = Fraction(numerator, 97 + 2 * fixture)
    return result


def exterior_checks(checks):
    for fixture in range(1, 33):
        a, b, c = (quadratic(fixture, copy) for copy in range(3))
        difference = exterior_sum(a, exterior_scale(-1, b))
        total = exterior_sum(a, b)
        squares = exterior_sum(exterior_power(a, 2), exterior_power(b, 2))
        centered_square = exterior_sum(exterior_scale(2, squares),
                                      exterior_scale(-1, exterior_power(total, 2)))
        cubes = exterior_sum(exterior_power(a, 3), exterior_power(b, 3))
        centered_cube = exterior_sum(exterior_scale(2, cubes),
                                    exterior_scale(-3, exterior_multiply(total, squares)),
                                    exterior_power(total, 3))
        difference_square = exterior_power(difference, 2)
        for mask in range(EXTERIOR_SIZE):
            checks.test(centered_square[mask] == difference_square[mask],
                        "complete_two_copy_exterior", (fixture, mask, "square"))
            checks.test(centered_cube[mask] == 0,
                        "complete_two_copy_exterior", (fixture, mask, "equal-copy third moment"))
        probabilities = (Fraction(1, 6), Fraction(1, 3), Fraction(1, 2))
        values = (a, b, c)
        mean = exterior_sum(*(exterior_scale(p, value) for p, value in zip(probabilities, values)))
        centered = [exterior_sum(value, exterior_scale(-1, mean)) for value in values]
        averaged_exponential = exterior_sum(*(exterior_scale(p, exterior_exp(value))
                                                for p, value in zip(probabilities, values)))
        log_value = exterior_log(averaged_exponential)
        centered_exp = exterior_sum(*(exterior_scale(p, exterior_exp(value))
                                      for p, value in zip(probabilities, centered)))
        factorized = exterior_multiply(exterior_exp(mean), centered_exp)
        centered_formula = exterior_sum(mean, *(exterior_scale(p / factorial(k),
                                                               exterior_power(value, k))
                                               for p, value in zip(probabilities, centered)
                                               for k in (2, 3)))
        for mask in range(EXTERIOR_SIZE):
            checks.test(averaged_exponential[mask] == factorized[mask],
                        "complete_three_copy_exterior", (fixture, mask, "conditional factorization"))
            checks.test(log_value[mask] == centered_formula[mask],
                        "complete_three_copy_exterior", (fixture, mask, "all logarithm degrees"))
        for i, j, k, ell in combinations(range(6), 4):
            covariance_sum = Fraction(0)
            for first, second, sign in (((i, j), (k, ell), 1),
                                        ((i, k), (j, ell), -1),
                                        ((i, ell), (j, k), 1)):
                first_mask = (1 << first[0]) | (1 << first[1])
                second_mask = (1 << second[0]) | (1 << second[1])
                covariance_sum += sign * (sum(p * value[first_mask] * value[second_mask]
                                              for p, value in zip(probabilities, values))
                                          - mean[first_mask] * mean[second_mask])
            mask = (1 << i) | (1 << j) | (1 << k) | (1 << ell)
            checks.test(log_value[mask] == covariance_sum,
                        "all_three_quartic_pairings", (fixture, i, j, k, ell))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    checks = Checks()
    geometric_checks(checks)
    weighted_block_checks(checks)
    algebraic_constants(checks)
    exterior_checks(checks)
    result = {
        "result": "PASS",
        "assertions": sum(checks.counts.values()),
        "sections": dict(sorted(checks.counts.items())),
        "arithmetic": "Python Fraction and integers only; no floating point",
        "full_weighted_fixture": {
            "periods": [2, 3, 2, 3],
            "complete_row_positions_per_site": 12,
            "sites": 36,
            "total_coordinates": 432,
            "fixtures": 12,
            "scope": "Complete invertible-weight operator identity; not a physical Haar integration"
        },
        "exterior_fixture": {
            "generators": 6,
            "coefficients_retained": 64,
            "fixtures": 32,
            "copies": "Both two equal copies and three unequal probability weights"
        },
        "original_comment_checks": {
            "author_claim": 15250,
            "language": "JavaScript BigInt",
            "status": "Author-reported, not replayed; original executable unavailable"
        },
        "limitations": [
            "Finite exact checks do not establish physical Haar moments or continuum uniformity.",
            "The inverse and derivative estimates use the analytic input at strictly positive mass.",
            "A fieldwise derivative is not a derivative of the probability law.",
            "No massless hierarchy, coarse/frame mean control or score change is claimed."
        ]
    }
    encoded = json.dumps(result, indent=2, sort_keys=True) + "\n"
    if args.output:
        args.output.write_text(encoded, encoding="utf-8")
    print(encoded, end="")


if __name__ == "__main__":
    main()
