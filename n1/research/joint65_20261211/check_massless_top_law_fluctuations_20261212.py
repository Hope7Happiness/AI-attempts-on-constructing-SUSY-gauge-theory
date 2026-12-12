#!/usr/bin/env python3
"""Exact finite diagnostics for the full-top-law fluctuation proof.

This does not integrate a gauge probability, evaluate an overlap sign,
or certify a continuum or terminal-normalization theorem. Every Wilson
fixture keeps four spin and three color coordinates at all 6**4 sites.
Gaussian integers are pairs of Python integers; no floating point is used.
"""

from __future__ import annotations

import argparse
from fractions import Fraction
import hashlib
import itertools
import json
from pathlib import Path


CHECKS = 0
COUNTS: dict[str, int] = {}


def check(condition: bool, message: str, group: str) -> None:
    global CHECKS
    if not condition:
        raise AssertionError(message)
    CHECKS += 1
    COUNTS[group] = COUNTS.get(group, 0) + 1


def add(a, b):
    return (a[0] + b[0], a[1] + b[1])


def mul(a, b):
    return (a[0] * b[0] - a[1] * b[1], a[0] * b[1] + a[1] * b[0])


def conj(a):
    return (a[0], -a[1])


def abs2(a):
    return a[0] * a[0] + a[1] * a[1]


def matrix_multiply(a, b):
    return [[sum_pair(mul(a[i][k], b[k][j]) for k in range(len(b)))
             for j in range(len(b[0]))] for i in range(len(a))]


def sum_pair(values):
    answer = (0, 0)
    for value in values:
        answer = add(answer, value)
    return answer


def gamma_matrices():
    zero, one, imaginary = (0, 0), (1, 0), (0, 1)
    pauli = [
        [[zero, one], [one, zero]],
        [[zero, (0, -1)], [imaginary, zero]],
        [[one, zero], [zero, (-1, 0)]],
    ]
    matrices = []
    for sigma in pauli:
        gamma = [[zero for _ in range(4)] for _ in range(4)]
        for i in range(2):
            for j in range(2):
                gamma[i][j + 2] = mul((0, -1), sigma[i][j])
                gamma[i + 2][j] = mul(imaginary, sigma[i][j])
        matrices.append(gamma)
    matrices.append([[one if abs(i - j) == 2 else zero for j in range(4)]
                     for i in range(4)])
    identity = [[one if i == j else zero for j in range(4)] for i in range(4)]
    for i, gamma in enumerate(matrices):
        check(gamma == [[conj(gamma[j][k]) for j in range(4)] for k in range(4)],
              "Euclidean gamma is Hermitian", "full_spin_algebra")
        check(matrix_multiply(gamma, gamma) == identity,
              "Euclidean gamma square", "full_spin_algebra")
        for j in range(i):
            left = matrix_multiply(gamma, matrices[j])
            right = matrix_multiply(matrices[j], gamma)
            check(all(add(left[k][l], right[k][l]) == zero
                      for k in range(4) for l in range(4)),
                  "Distinct gammas anticommute", "full_spin_algebra")
    return matrices


def rotation_numerator(quaternion):
    a, x, y, z = quaternion
    v = (x, y, z)
    cross = ((0, -z, y), (z, 0, -x), (-y, x, 0))
    return [[(a * a - x * x - y * y - z * z if i == j else 0)
             + 2 * v[i] * v[j] + 2 * a * cross[i][j]
             for j in range(3)] for i in range(3)]


def determinant3(a):
    return (a[0][0] * (a[1][1] * a[2][2] - a[1][2] * a[2][1])
            - a[0][1] * (a[1][0] * a[2][2] - a[1][2] * a[2][0])
            + a[0][2] * (a[1][0] * a[2][1] - a[1][1] * a[2][0]))


def quaternion_dictionary(parameter):
    denominator = parameter * parameter + 1
    scalar, axis = parameter * parameter - 1, 2 * parameter
    quaternions = [(denominator, 0, 0, 0)]
    for direction in range(3):
        for sign in (-1, 1):
            value = [scalar, 0, 0, 0]
            value[direction + 1] = sign * axis
            quaternions.append(tuple(value))
    rotations = [rotation_numerator(q) for q in quaternions]
    for q, rotation in zip(quaternions, rotations):
        check(sum(t * t for t in q) == denominator * denominator,
              "Fundamental quaternion has unit norm", "full_color_algebra")
        check(all(sum(rotation[k][i] * rotation[k][j] for k in range(3))
                  == (denominator ** 4 if i == j else 0)
                  for i in range(3) for j in range(3)),
              "Adjoint transport is orthogonal", "full_color_algebra")
        check(determinant3(rotation) == denominator ** 6,
              "Adjoint transport has determinant one", "full_color_algebra")
    check(any(sum(rotations[1][i][k] * rotations[3][k][j] for k in range(3))
              != sum(rotations[3][i][k] * rotations[1][k][j] for k in range(3))
              for i in range(3) for j in range(3)),
          "The fixture contains noncommuting transports", "full_color_algebra")
    return denominator, quaternions, rotations


SITES = list(itertools.product(range(6), repeat=4))
SITE_INDEX = {site: number for number, site in enumerate(SITES)}
EDGES = []
for number, site in enumerate(SITES):
    for direction in range(4):
        endpoint = list(site)
        endpoint[direction] = (endpoint[direction] + 1) % 6
        seam = -1 if direction == 3 and site[3] == 5 else 1
        EDGES.append((number, SITE_INDEX[tuple(endpoint)], direction, seam))


def full_vector(seed):
    return [[((seed + 3 * site + 5 * component) % 19 - 9,
              (2 * seed + 7 * site + 3 * component) % 17 - 8)
             for component in range(12)] for site in range(len(SITES))]


def color_action(matrix, vector, transpose=False):
    return [
        (sum((matrix[k][color] if transpose else matrix[color][k])
             * vector[3 * spin + k][0] for k in range(3)),
         sum((matrix[k][color] if transpose else matrix[color][k])
             * vector[3 * spin + k][1] for k in range(3)))
        for spin in range(4) for color in range(3)
    ]


def wilson_difference(vector, quaternion_pairs, rotations, gammas):
    """Numerator of full Hermitian Wilson difference, denominator 2*qden**2."""
    answer = [[[0, 0] for _ in range(12)] for _ in SITES]
    visited = 0
    gamma_rows = [[next((j, gamma[i][j]) for j in range(4)
                       if gamma[i][j] != (0, 0)) for i in range(4)]
                  for gamma in gammas]
    for (x, y, direction, seam), (first, second) in zip(EDGES, quaternion_pairs):
        difference = [[rotations[first][i][j] - rotations[second][i][j]
                       for j in range(3)] for i in range(3)]
        forward = color_action(difference, vector[y])
        backward = color_action(difference, vector[x], transpose=True)
        for target, field, gamma_sign in ((x, forward, -1), (y, backward, 1)):
            for spin in range(4):
                other_spin, coefficient = gamma_rows[direction][spin]
                chirality = 1 if spin < 2 else -1
                for color in range(3):
                    component = spin * 3 + color
                    moved = mul(coefficient, field[other_spin * 3 + color])
                    value = add(field[component],
                                (gamma_sign * moved[0], gamma_sign * moved[1]))
                    answer[target][component][0] -= seam * chirality * value[0]
                    answer[target][component][1] -= seam * chirality * value[1]
            visited += 1
    check(visited == 2 * len(EDGES), "Every oriented edge appearance retained",
          "full_wilson_fixtures")
    return answer


def inner(left, right):
    return sum_pair(mul(conj(a), b) for ls, rs in zip(left, right)
                    for a, b in zip(ls, rs))


def check_hopping_fixture(name, parameter, seed, mode, gammas):
    denominator, quaternions, rotations = quaternion_dictionary(parameter)
    pairs = [((7 * x + 3 * direction + seed) % 7,
              (5 * y + direction + 2 * seed + 1) % 7)
             for x, y, direction, seam in EDGES]
    if mode == "one_temporal_edge":
        pairs = [(first, first) for first, second in pairs]
        target = next(i for i, edge in enumerate(EDGES)
                      if edge[2] == 3 and edge[3] == -1)
        first = pairs[target][0]
        pairs[target] = (first, (first + 3) % 7)
    elif mode == "center":
        original_count = len(quaternions)
        quaternions += [tuple(-value for value in q) for q in quaternions]
        rotations += [rotation_numerator(q) for q in quaternions[original_count:]]
        pairs = [(first, first + original_count) for first, second in pairs]
    vector = full_vector(seed)
    image = wilson_difference(vector, pairs, rotations, gammas)
    norms = [sum(abs2(component) for component in site) for site in vector]
    chord_numerators = [sum((a - b) ** 2 for a, b in
                            zip(quaternions[first], quaternions[second]))
                        for first, second in pairs]
    output_norm = sum(abs2(component) for site in image for component in site)
    incidence_sum = sum(chord * (norms[x] + norms[y])
                        for chord, (x, y, direction, seam)
                        in zip(chord_numerators, EDGES))
    check(output_norm <= 128 * denominator ** 2 * incidence_sum,
          name + ": exact factor32 incidence inequality", "full_wilson_fixtures")
    check(output_norm <= 256 * denominator ** 2 * max(norms)
          * sum(chord_numerators),
          name + ": exact factor64 total-edge inequality", "full_wilson_fixtures")
    check(len(image) * 12 == 15552,
          name + ": all fine spinor-color coordinates retained", "full_wilson_fixtures")
    if mode == "center":
        check(output_norm == 0 and all(chord > 0 for chord in chord_numerators),
              "Fundamental center changes preserve the full adjoint stencil",
              "full_wilson_fixtures")
    if mode == "one_temporal_edge":
        check(sum(chord > 0 for chord in chord_numerators) == 1,
              "Single marked wrapping link", "full_wilson_fixtures")
    if mode == "all" and parameter == 10000:
        other = full_vector(seed + 11)
        other_image = wilson_difference(other, pairs, rotations, gammas)
        check(inner(other, image) == inner(other_image, vector),
              "Full Hermitian Wilson difference with antiperiodic seam",
              "full_wilson_fixtures")
        check(Fraction(64, denominator) < Fraction(1, 960 ** 2),
              "Four-link chord bound lies in the original strict positivity ball",
              "full_wilson_fixtures")
    return {"name": name, "sites": len(SITES), "positive_edges": len(EDGES),
            "spinor_color_coordinates": 12 * len(SITES),
            "changed_edges": sum(chord > 0 for chord in chord_numerators),
            "arithmetic": "Gaussian integers"}


def check_terminal_profile():
    denominator, quaternions, rotations = quaternion_dictionary(2)
    roots = list(itertools.product(range(2), repeat=4))
    root_index = {root: i for i, root in enumerate(roots)}
    rows = [[(1 + (3 * root + 5 * component) % 11,
              1 + (7 * root + 2 * component) % 13)
             for component in range(12)] for root in range(16)]
    root_norms = [sum(abs2(value) for value in row) for row in rows]
    fine_profile = []
    numerator_total = 0
    for index, site in enumerate(SITES):
        root = root_index[tuple(coordinate // 3 for coordinate in site)]
        numerator = color_action(rotations[(index * 3 + 1) % 7], rows[root],
                                 transpose=True)
        norm = sum(abs2(value) for value in numerator)
        check(norm == denominator ** 4 * root_norms[root],
              "Every site's full unitary source-row profile", "terminal_row_profile")
        numerator_total += norm
        fine_profile.append(Fraction(root_norms[root], 3 ** 4))
    check(numerator_total == denominator ** 4 * 3 ** 4 * sum(root_norms),
          "Full coisometric block-row norm with b^-2 amplitude",
          "terminal_row_profile")
    check(max(fine_profile) <= Fraction(sum(root_norms), 3 ** 4),
          "Deterministic b^-4 terminal norm majorant", "terminal_row_profile")
    check(len(rows) * 12 == 192 and len(fine_profile) * 12 == 15552,
          "All terminal and fine source coordinates counted", "terminal_row_profile")
    for weight in (Fraction(1, 2), Fraction(2, 3), Fraction(3, 4)):
        axis_sum = 1 + 2 * weight ** 2 + 2 * weight ** 4 + weight ** 6
        infinite_sum = (1 + weight ** 2) / (1 - weight ** 2)
        for origin in ((0, 0, 0, 0), (2, 4, 1, 5), (5, 5, 5, 5)):
            powers = []
            for site in SITES:
                distance = sum(min(abs(a - b), 6 - abs(a - b))
                               for a, b in zip(origin, site))
                powers.append(weight ** (2 * distance))
            check(sum(powers) == axis_sum ** 4,
                  "Exact full periodic squared-weight sum", "squared_weight_envelope")
            check(sum(powers) <= infinite_sum ** 4,
                  "One sum of squared weights", "squared_weight_envelope")
            check(sum(power * profile for power, profile in zip(powers, fine_profile))
                  <= max(fine_profile) * infinite_sum ** 4,
                  "Nonuniform full terminal row with weighted site majorant",
                  "squared_weight_envelope")


def check_conditional_copy():
    outer = (Fraction(1, 7), Fraction(6, 7))
    conditionals = (
        ((Fraction(1, 4), Fraction(3, 4)), ((2, 5), (-3, 7))),
        ((Fraction(1, 6), Fraction(1, 3), Fraction(1, 2)),
         ((11, -4), (3, 2), (-5, -6))),
    )
    total_copy = Fraction(0)
    total_variance = Fraction(0)
    for marginal, (probabilities, values) in zip(outer, conditionals):
        mean = sum_pair((probability * value[0], probability * value[1])
                        for probability, value in zip(probabilities, values))
        variance = sum(probability * abs2((value[0] - mean[0], value[1] - mean[1]))
                       for probability, value in zip(probabilities, values))
        copy = sum(p * q * abs2((left[0] - right[0], left[1] - right[1]))
                   for p, left in zip(probabilities, values)
                   for q, right in zip(probabilities, values))
        check(copy == 2 * variance, "Complex conditional independent-copy identity",
              "conditional_probability")
        total_copy += marginal * copy
        total_variance += marginal * variance
    check(total_copy == 2 * total_variance,
          "Nonuniform marginal preserves conditional variance factor", "conditional_probability")
    concentrated_edges = (total_copy, Fraction(0))
    check(concentrated_edges[0] > sum(concentrated_edges) / 2,
          "Negative control: total-edge mean cannot be divided by origin count",
          "conditional_probability")


def check_constants():
    values = [
        (1536, 4 * 384),
        (24576, 16 * 1536),
        (1024, 32 * 2 * 16),
        (512, 1024 // 2),
        (512 * 24576 * 32 ** 4, 2 ** 20 * (12 * 32 ** 4)),
        (Fraction(49, 4) * 2 ** 20, 49 * 2 ** 18),
        (624, 4 * 156),
        (312, 2 * 156),
    ]
    for left, right in values:
        check(left == right, "Exact proof constant", "exact_constants")
    check(Fraction(156 * 48, 2 ** 20) < Fraction(1, 2),
          "Full weighted first-lift inverse stability margin", "exact_constants")
    for b in (3, 9, 27, 81):
        volume = (32 * b) ** 4
        check(Fraction(volume, b ** 4) == 32 ** 4,
              "Exact volume and terminal profile cancellation", "exact_constants")
    for mass in (Fraction(1), Fraction(1, 2), Fraction(2, 7), Fraction(1, 81)):
        check((1 + 128 / mass) ** 4 <= 129 ** 4 / mass ** 4,
              "Auxiliary positive-mass squared-weight simplification", "exact_constants")
        check(1 + (1 - mass) * (1 / mass + Fraction(5, 2) / mass)
              == (7 - 5 * mass) / (2 * mass),
              "All three fieldwise derivative terms", "exact_constants")


SOURCE_PINS = {
    "n1/research/joint65_20261211/overlap_saturation_dec12.md":
        "18644d0a58b77a88735fb0717ff143724e6e7bf5",
    "n1/research/overlap_adjoint_20261205/nonabelian_center_index.md":
        "2d17682fdcb527df320e3797973cdd1b4a13802c",
    "n1/research/overlap_adjoint_20261205/terminal_chiral_strength_and_index.md":
        "fd1a1bf6106bc8a4d4a3db9e99b877132464ee90",
    "n1/research/overlap_adjoint_20261205/terminal_normalization_equivalence.md":
        "ef6705e3d242dbf45e254e813260a56b1f1575b1",
    "n1/research/overlap_adjoint_20261205/terminal_spectral_probability.md":
        "30c9097aafdba4f849a8025f04bd95fdcdf19177",
    "n1/research/joint65_20261211/whole_coarse_haar_covariance_20261212.md":
        "811434d856895a272c14a55992e59a220797a380",
    "n1/research/joint65_20261211/terminal_covariance_and_mass_removal_20261212.md":
        "3629bd179ace0a678c883a0c2e643ac445e8e529",
    "n1/research/joint65_20261211/physical_weighted_inverse_20261212.md":
        "164de15800c31f1c065bb4628f9b44852ac9d063",
    "n1/research/overlap_adjoint_20261205/original_collar_one_link_connected.md":
        "8b2132f418a0b53295e7be366fee384d103eea1a",
}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--source-root", type=Path,
                        help="Read the exact pinned repository paths under this root")
    parser.add_argument("--output", type=Path, help="Write the JSON receipt here")
    args = parser.parse_args()
    gammas = gamma_matrices()
    fixtures = [
        check_hopping_fixture("small noncommuting full field", 10000, 2, "all", gammas),
        check_hopping_fixture("small temporal wrapping mark", 10000, 5,
                              "one_temporal_edge", gammas),
        check_hopping_fixture("unrestricted noncommuting algebra", 2, 7, "all", gammas),
        check_hopping_fixture("fundamental center control", 2, 3, "center", gammas),
    ]
    check_terminal_profile()
    check_conditional_copy()
    check_constants()
    verified_sources = {}
    if args.source_root is not None:
        for path, expected in SOURCE_PINS.items():
            content = (args.source_root / path).read_bytes()
            actual = hashlib.sha1(b"blob " + str(len(content)).encode("ascii")
                                  + b"\0" + content).hexdigest()
            check(actual == expected, "Byte-exact source pin: " + path, "source_pins")
            verified_sources[path] = actual
    script_bytes = Path(__file__).read_bytes()
    report = {
        "status": "passed",
        "scientific_input": "b9c82d1090e4070ee938f74c128929838f6ef85e",
        "assertions": CHECKS,
        "groups": COUNTS,
        "fixtures": fixtures,
        "source_pins": verified_sources,
        "checker_sha256": hashlib.sha256(script_bytes).hexdigest(),
        "scope": "Exact full-coordinate algebra and bookkeeping diagnostics; no Haar "
                 "integration, overlap spectral computation, or terminal normalization claim.",
    }
    rendered = json.dumps(report, indent=2, sort_keys=True) + "\n"
    if args.output is not None:
        args.output.write_text(rendered, encoding="utf-8")
    print(rendered, end="")


if __name__ == "__main__":
    main()
