#!/usr/bin/env python3
"""Full Grassmann diagnostics of normalized mass response and every contact.

The formal Pfaffian-series route and direct exterior-insertion route are
independent implementations. All 64 source subsets of six coordinates remain.
These auxiliary algebra examples do not integrate the physical Wilson law.
"""

from collections import Counter
from fractions import Fraction
from functools import lru_cache
from hashlib import sha1, sha256
from math import factorial
from pathlib import Path
import json


ROOT = Path(__file__).resolve().parent
ORDER = 6
COUNTS = Counter()


def check(condition, category):
    if not condition:
        raise AssertionError(category)
    COUNTS[category] += 1


def orientation(left, right):
    inversions = sum((right & ((1 << i) - 1)).bit_count()
                     for i in range(6) if left & (1 << i))
    return -1 if inversions % 2 else 1


def wedge(left, right):
    result = {}
    for i, a in left.items():
        for j, b in right.items():
            if i & j:
                continue
            key = i | j
            result[key] = result.get(key, 0) + orientation(i, j) * a * b
    return {key: value for key, value in result.items() if value}


def grassmann_exp(quadratic):
    result = {0: Fraction(1)}
    power = {0: Fraction(1)}
    for degree in range(1, 4):
        power = wedge(power, quadratic)
        for key, value in power.items():
            result[key] = result.get(key, 0) + value / factorial(degree)
    return {key: value for key, value in result.items() if value}


def polynomial_product(a, b):
    result = [Fraction(0)] * (ORDER + 1)
    for i in range(ORDER + 1):
        for j in range(ORDER + 1 - i):
            result[i + j] += a[i] * b[j]
    return tuple(result)


def coefficient_pfaffians(matrix):
    @lru_cache(None)
    def pfaffian(indices):
        if not indices:
            return (Fraction(1),) + (Fraction(0),) * ORDER
        if len(indices) % 2:
            return (Fraction(0),) * (ORDER + 1)
        result = [Fraction(0)] * (ORDER + 1)
        i = indices[0]
        for position in range(1, len(indices)):
            j = indices[position]
            entry = [Fraction(0)] * (ORDER + 1)
            entry[0] = -matrix[i][j]
            if i % 2 == 0 and j == i + 1:
                entry[1] = -1
            remainder = indices[1:position] + indices[position + 1:]
            term = polynomial_product(tuple(entry), pfaffian(remainder))
            sign = 1 if position % 2 else -1
            for degree, value in enumerate(term):
                result[degree] += sign * value
        return tuple(result)
    return pfaffian


def positive_compositions(total):
    if total == 0:
        yield ()
    else:
        for first in range(1, total + 1):
            for tail in positive_compositions(total - first):
                yield (first,) + tail


def normalized_derivative_compositions(order, source_moments, vacuum_moments):
    value = Fraction(0)
    for first in range(order + 1):
        for remaining in positive_compositions(order - first):
            coefficient = factorial(order)
            coefficient //= factorial(first)
            for entry in remaining:
                coefficient //= factorial(entry)
            sign = -1 if (order + len(remaining)) % 2 else 1
            term = sign * coefficient * source_moments[first]
            for entry in remaining:
                term *= vacuum_moments[entry]
            value += term
    return value


def formal_quotient(numerator, denominator):
    result = []
    for degree in range(ORDER + 1):
        remainder = numerator[degree]
        remainder -= sum(denominator[j] * result[degree - j]
                         for j in range(1, degree + 1))
        result.append(remainder / denominator[0])
    return result


def fixtures(seed):
    first = [[0] * 6 for _ in range(6)]
    for i in range(6):
        for j in range(i + 1, 6):
            value = ((seed * 5 + i * 3 + j * 7 + i * j) % 5) - 2
            if i % 2 == 0 and j == i + 1:
                value = 20 + (seed + i) % 7
            first[i][j], first[j][i] = value, -value
    second = [row[:] for row in first]
    second[0][1], second[1][0] = -first[0][1], first[0][1]
    return ((3, first), (1, second))


def check_complete_mass_series():
    sigma = {(1 << i) | (1 << (i + 1)): Fraction(1) for i in (0, 2, 4)}
    sigma_powers = [{0: Fraction(1)}]
    for degree in range(1, ORDER + 1):
        sigma_powers.append(wedge(sigma_powers[-1], sigma))
    for seed in range(8):
        histories = []
        for weight, matrix in fixtures(seed):
            pfaffian = coefficient_pfaffians(matrix)
            quadratic = {(1 << i) | (1 << j): Fraction(-matrix[i][j])
                         for i in range(6) for j in range(i + 1, 6)}
            exponential = grassmann_exp(quadratic)
            histories.append((weight, pfaffian, exponential))
        check(histories[0][1](tuple(range(6)))[0] *
              histories[1][1](tuple(range(6)))[0] < 0,
              'both_vacuum_pfaffian_signs_retained')
        numerators = []
        inserted = []
        for source in range(64):
            complement = tuple(i for i in range(6) if not source & (1 << i))
            complement_mask = 63 ^ source
            # The fixed orientation is minus the top exterior coefficient.
            numerator = [sum(-weight * orientation(source, complement_mask) *
                             pfaffian(complement)[degree]
                             for weight, pfaffian, _ in histories)
                         for degree in range(ORDER + 1)]
            moments = []
            for degree in range(ORDER + 1):
                full_insert = wedge({source: Fraction(1)}, sigma_powers[degree])
                moments.append(sum(-weight * wedge(full_insert, exponential).get(63, 0)
                                   for weight, _, exponential in histories))
                check(factorial(degree) * numerator[degree] ==
                      (-1) ** degree * moments[degree],
                      'full_source_scalar_contact_identity')
            numerators.append(numerator)
            inserted.append(moments)
        partition = numerators[0]
        check(partition[0] > 0, 'nonzero_oriented_partition')
        vacuum_moments = [value / partition[0] for value in inserted[0]]
        for source in range(64):
            series = formal_quotient(numerators[source], partition)
            source_moments = [value / partition[0] for value in inserted[source]]
            for degree in range(ORDER + 1):
                calculated = normalized_derivative_compositions(degree, source_moments, vacuum_moments)
                check(calculated == factorial(degree) * series[degree],
                      'all_normalized_ordered_composition_terms')
            if source.bit_count() % 2:
                check(all(value == 0 for value in series),
                      'odd_original_source_coefficients_retained')


def check_input_identities():
    manifest = json.loads((ROOT / 'wilson_current_mass_response_dec12_second_sources.json').read_text())
    for item in manifest['inputs']:
        data = (ROOT / item['path']).read_bytes()
        if 'git_blob' in item:
            actual = sha1(b'blob ' + str(len(data)).encode() + b'\0' + data).hexdigest()
            check(actual == item['git_blob'], 'immutable_input_blob')
        else:
            check(sha256(data).hexdigest() == item['sha256'], 'reviewed_two_sided_input_digest')


def main():
    check_input_identities()
    check_complete_mass_series()
    print(json.dumps({
        'status': 'passed',
        'checker': Path(__file__).name,
        'checker_sha256': sha256(Path(__file__).read_bytes()).hexdigest(),
        'proof_sha256': sha256((ROOT / 'wilson_current_mass_response_dec12_second.md').read_bytes()).hexdigest(),
        'source_manifest_sha256': sha256((ROOT / 'wilson_current_mass_response_dec12_second_sources.json').read_bytes()).hexdigest(),
        'assertions': dict(sorted(COUNTS.items())),
        'total_assertions': sum(COUNTS.values()),
        'source_subsets_per_fixture': 64,
        'full_grassmann_coordinates': 6,
        'signed_mixture_fixtures': 8,
        'derivative_orders_including_zero': list(range(ORDER + 1)),
        'scope': 'Exact complete finite exterior algebra and normalized derivative identities, not a physical Haar integral or analytic uniformity proof.',
    }, indent=2, sort_keys=True))


if __name__ == '__main__':
    main()
