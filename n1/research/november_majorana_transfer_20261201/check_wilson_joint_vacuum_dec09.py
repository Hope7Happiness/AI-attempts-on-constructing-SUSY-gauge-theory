#!/usr/bin/env python3
"""Exact finite diagnostics for the joint vacuum-sector argument.

Complete rational path sums, conditional reflected matrices, normalization
errors, and finite translation averages. No Wilson integral or analytic
limit is computed by this script.
"""
from fractions import Fraction as Q
from itertools import product
from pathlib import Path
import argparse
import hashlib
import json

COUNTS = {}


def check(group, condition):
    assert condition, group
    COUNTS[group] = COUNTS.get(group, 0) + 1


def history(mask, future):
    value = 1
    for time in range(3):
        if mask & (1 << time):
            value *= future[time]
    return value


def transition(change, left, right):
    return change if left != right else 1 - change


def reflected_matrix(change):
    """Independent complete seven-time path sum, including the time-zero site."""
    result = [[Q() for _ in range(8)] for _ in range(8)]
    total = Q()
    for path in product([-1, 1], repeat=7):
        weight = Q(1, 2)
        for left, right in zip(path, path[1:]):
            weight *= transition(change, left, right)
        total += weight
        negative = [history(mask, [path[2], path[1], path[0]]) for mask in range(8)]
        positive = [history(mask, path[4:]) for mask in range(8)]
        for left in range(8):
            for right in range(8):
                result[left][right] += weight * negative[left] * positive[right]
    check('full_path_probability', total == 1)
    return result


def future_readings(change):
    result = []
    for origin in [-1, 1]:
        row = [Q() for _ in range(8)]
        for future in product([-1, 1], repeat=3):
            path = (origin,) + future
            weight = Q(1)
            for left, right in zip(path, path[1:]):
                weight *= transition(change, left, right)
            for mask in range(8):
                row[mask] += weight * history(mask, future)
        result.append(row)
    return result


def reflected_checks():
    weights = [Q(1, 9), Q(4, 9), Q(4, 9)]
    changes = [Q(1, 4), Q(1, 3), Q(1, 5)]
    matrices = []
    for change in changes:
        matrix = reflected_matrix(change)
        readings = future_readings(change)
        for left in range(8):
            for right in range(8):
                gram = sum((row[left] * row[right] / 2 for row in readings), Q())
                check('complete_reflected_history_factorization', matrix[left][right] == gram)
        # All eight history basis functions and genuinely complex coefficients.
        for shift in range(4):
            real = [Q((index + shift) % 5 - 2, index + 1) for index in range(8)]
            imag = [Q((2 * index + shift) % 7 - 3, index + 2) for index in range(8)]
            form_real = sum((matrix[i][j] * (real[i] * real[j] + imag[i] * imag[j])
                             for i in range(8) for j in range(8)), Q())
            form_imag = sum((matrix[i][j] * (real[i] * imag[j] - imag[i] * real[j])
                             for i in range(8) for j in range(8)), Q())
            check('full_complex_history_positive_form', form_imag == 0 and form_real >= 0)
        matrices.append(matrix)
    mixture = [[sum((weight * matrix[i][j] for weight, matrix in zip(weights, matrices)), Q())
                for j in range(8)] for i in range(8)]
    for selected in range(3):
        invariant_weight = [Q(int(index == selected), 1) / weights[selected] for index in range(3)]
        for i in range(8):
            for j in range(8):
                conditional = sum((weights[k] * invariant_weight[k] * matrices[k][i][j]
                                   for k in range(3)), Q())
                check('invariant_weight_selects_whole_reflected_matrix',
                      conditional == matrices[selected][i][j])
    for i in range(8):
        for j in range(8):
            check('original_mixture_disintegration',
                  mixture[i][j] == sum((weights[k] * matrices[k][i][j] for k in range(3)), Q()))
    return weights


def normalization_checks(weights):
    atoms = [(sector, spin) for sector in range(3) for spin in [-1, 1]]
    probabilities = [weights[sector] / 2 for sector, _ in atoms]
    roots = [Q(3), Q(3, 2), Q(3, 2)]
    observables = [
        [Q(1) for _ in atoms],
        [Q(spin) for _, spin in atoms],
        [Q(sector - 1) for sector, _ in atoms],
        [Q((sector + 1) * spin) for sector, spin in atoms],
        [Q((2 * sector + spin) % 5 - 2) for sector, spin in atoms],
    ]
    for selected in range(3):
        root = [roots[selected] if sector == selected else Q() for sector, _ in atoms]
        invariant = [value * value for value in root]
        check('normalized_invariant_weight', sum((p * h for p, h in zip(probabilities, invariant)), Q()) == 1)
        for n in [0, 1, 2, 4, 8]:
            epsilon = Q(1, 2 ** (n + 4))
            remote = [value + epsilon * spin for value, (_, spin) in zip(root, atoms)]
            squares = [value * value for value in remote]
            error_square = sum((p * (g - r) ** 2 for p, g, r in zip(probabilities, remote, root)), Q())
            check('remote_root_error', error_square == epsilon ** 2)
            delta = sum((p * abs(g - h) for p, g, h in zip(probabilities, squares, invariant)), Q())
            denominator = sum((p * value for p, value in zip(probabilities, squares)), Q())
            check('squared_weight_absolute_error', delta <= (2 + epsilon) * epsilon <= 3 * epsilon)
            check('strict_scalar_normalization', denominator >= 1 - 3 * epsilon > 0)
            for observable in observables:
                actual = sum((p * g * f for p, g, f in zip(probabilities, squares, observable)), Q()) / denominator
                target = sum((p * h * f for p, h, f in zip(probabilities, invariant, observable)), Q())
                maximum = max(map(abs, observable))
                check('complete_normalized_boundary_error',
                      abs(actual - target) <= 6 * maximum * epsilon / (1 - 3 * epsilon))


def translation_checks():
    # Static spatial phase orbit: time-ergodic point masses need not
    # be spatially invariant, although the joint orbit law is invariant.
    static_values = [Q(1), Q(), Q(-1), Q()]
    for shift in range(4):
        translated = [static_values[(phase + shift) % 4] for phase in range(4)]
        check('joint_phase_law_stationary', sorted(translated) == sorted(static_values))
    for phase in range(4):
        check('time_only_component_fails_spatial_invariance',
              any(static_values[(phase + shift) % 4] != static_values[phase] for shift in range(4)))
    for phase in range(4):
        check('joint_orbit_average', sum((static_values[(phase + shift) % 4] for shift in range(4)), Q()) == 0)
    # Exact normalized symmetric differences of four-dimensional boxes.
    displacements = [
        [Q(), Q(), Q(), Q()],
        [Q(1, 4), Q(1, 3), Q(1, 5), Q(1, 7)],
        [Q(1), Q(1, 2), Q(2, 3), Q(3, 4)],
        [Q(-1, 2), Q(1, 3), Q(-1, 4), Q(1, 5)],
    ]
    for temporal, radius in [(Q(2), Q(1)), (Q(3), Q(2)), (Q(9), Q(3))]:
        sides = [temporal, 2 * radius, 2 * radius, 2 * radius]
        for shift in displacements:
            overlap = Q(1)
            for displacement, side in zip(shift, sides):
                overlap *= 1 - abs(displacement) / side
            symmetric_difference = 2 * (1 - overlap)
            union_bound = 2 * sum((abs(displacement) / side for displacement, side in zip(shift, sides)), Q())
            check('exact_four_dimensional_box_boundary', 0 <= symmetric_difference <= union_bound)
    # A complete two-state reversible transfer has one invariant state.
    # Its centered average is evaluated exactly, including every time.
    for change in [Q(1, 4), Q(1, 3), Q(1, 5)]:
        eigenvalue = 1 - 2 * change
        check('positive_reversible_transfer', 0 < eigenvalue < 1)
        for length in [1, 2, 3, 9, 27]:
            averaged = sum((eigenvalue ** step for step in range(length)), Q()) / length
            exact = (1 - eigenvalue ** length) / (length * (1 - eigenvalue))
            check('exact_centered_translation_average', averaged == exact)
            check('explicit_average_decay_bound', 0 <= averaged <= 1 / (length * (1 - eigenvalue)))


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--source-root', type=Path)
    args = parser.parse_args()
    weights = reflected_checks()
    normalization_checks(weights)
    translation_checks()
    sources = {}
    if args.source_root is not None:
        manifest = json.loads(Path(__file__).with_name('wilson_joint_vacuum_sources_dec09.json').read_text())
        for entry in manifest['immutable_sources']:
            raw = (args.source_root / entry['cache_file']).read_bytes()
            actual = hashlib.sha1(b'blob ' + str(len(raw)).encode() + b'\0' + raw).hexdigest()
            check('immutable_source_audit', actual == entry['git_blob'])
            sources[entry['cache_file']] = actual
    print(json.dumps(dict(passed=True, counts=COUNTS, total_assertions=sum(COUNTS.values()),
                          source_hashes=sources,
                          scope='Complete rational finite reflected histories and conditional sectors; finite normalization and translation diagnostics only. The original Wilson gauge integral, ergodic disintegration and continuum limits are analytic, not executed by this checker.'),
                     indent=2, sort_keys=True))


if __name__ == '__main__':
    main()

