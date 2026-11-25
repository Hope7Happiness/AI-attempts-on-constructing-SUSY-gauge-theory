"""Independent exact full-cell quartic calculation for the stage40 review.

Reviewer: GPT-6 Astra Pro, extraction agent. Human operator: Li Botao.
The fermion equations are solved on their exactly invariant uniform spatial
source family, with all spinors and colors restored. The gauge integration
uses the full 324-edge positive gauge-fixed quadratic form, not the original
244-by-244 elimination. The exact tree-current change retains every field.
All 495 final coefficients are compared with the rational certificate.
"""

from fractions import Fraction
from itertools import combinations, combinations_with_replacement, product
from math import comb, lcm
from pathlib import Path
import hashlib
import json

import numpy as np
import sympy as s


HERE = Path(__file__).resolve().parent
SITES = list(product(range(3), repeat=4))
SITE_INDEX = {point: number for number, point in enumerate(SITES)}
EDGES = [(point, direction) for point in SITES for direction in range(4)]
EDGE_INDEX = {edge: number for number, edge in enumerate(EDGES)}
SPIN_PAIRS = list(combinations_with_replacement(range(4), 2))
SPIN_PAIR_INDEX = {pair: number for number, pair in enumerate(SPIN_PAIRS)}


def shifted(point, direction):
    target = list(point)
    target[direction] = (target[direction] + 1) % 3
    return tuple(target)


def fraction(value):
    return Fraction(int(s.numer(value)), int(s.denom(value)))


def temporal_source_solve():
    temporal_shift = s.Matrix([[0, 1, 0], [0, 0, 1], [-1, 0, 0]])
    plus = s.eye(3) - temporal_shift.T + s.ones(3) / 3
    minus = s.eye(3) - temporal_shift + s.ones(3) / 3
    source = s.ones(3, 1) / 9
    right_plus = plus.inv() * source
    right_minus = minus.inv() * source
    left_plus = plus.T.inv() * source
    left_minus = minus.T.inv() * source
    assert plus * right_plus == minus * right_minus == source
    assert plus.T * left_plus == minus.T * left_minus == source
    return [[fraction(x) for x in vector]
            for vector in (right_plus, right_minus, left_plus, left_minus)]


def full_gauge_green():
    # The periodic scalar Laplacian on the complete 3^4 torus depends only
    # on Hamming distance from its source. The added constant matrix has
    # each entry 1/729, exactly B^T B on a single edge orientation.
    values = s.symbols("v0:5")
    equations = []
    for distance in range(5):
        equation = (8 - distance) * values[distance] + s.Rational(1, 81)
        if distance:
            equation -= distance * values[distance - 1]
        if distance < 4:
            equation -= 2 * (4 - distance) * values[distance + 1]
        equations.append(equation - int(distance == 0))
    equations.append(sum(comb(4, k) * 2 ** k * values[k] for k in range(5)) - 9)
    solved = s.solve(equations, values, dict=True)
    assert len(solved) == 1
    coefficients = [fraction(solved[0][value]) for value in values]
    green = np.array([[coefficients[sum(a != b for a, b in zip(x, y))]
                       for y in SITES] for x in SITES], dtype=object)
    denominator = lcm(*(value.denominator for value in coefficients))
    green_integer = np.array([[int(value * denominator) for value in row]
                              for row in green], dtype=object)
    laplacian = np.zeros((81, 81), dtype=object)
    for point in SITES:
        x = SITE_INDEX[point]
        laplacian[x, x] += 8
        for direction in range(4):
            positive = SITE_INDEX[shifted(point, direction)]
            negative_point = list(point)
            negative_point[direction] = (negative_point[direction] - 1) % 3
            negative = SITE_INDEX[tuple(negative_point)]
            laplacian[x, positive] -= 1
            laplacian[x, negative] -= 1
    matrix = 729 * laplacian + np.ones((81, 81), dtype=object)
    residual = matrix @ green_integer - 729 * denominator * np.eye(81, dtype=object)
    assert not np.any(residual)
    # Check the complete edge quadratic identity, including every wrapped
    # plaquette, the original path average and all gauge directions.
    curl = np.zeros((486, 324), dtype=int)
    divergence = np.zeros((81, 324), dtype=int)
    block_numerator = np.zeros((4, 324), dtype=int)
    row = 0
    for point in SITES:
        for direction in range(4):
            edge = EDGE_INDEX[point, direction]
            divergence[SITE_INDEX[point], edge] += 1
            divergence[SITE_INDEX[shifted(point, direction)], edge] -= 1
            current = point
            for _ in range(3):
                block_numerator[direction, EDGE_INDEX[current, direction]] += 1
                current = shifted(current, direction)
        for first, second in combinations(range(4), 2):
            for edge, sign in [((point, first), 1), ((shifted(point, first), second), 1),
                               ((shifted(point, second), first), -1), ((point, second), -1)]:
                curl[row, EDGE_INDEX[edge]] += sign
            row += 1
    assert set(block_numerator[block_numerator != 0]) == {3}
    quadratic = 6561 * (curl.T @ curl + divergence.T @ divergence) + block_numerator.T @ block_numerator
    wanted = np.zeros((324, 324), dtype=object)
    for direction in range(4):
        rows = [EDGE_INDEX[point, direction] for point in SITES]
        wanted[np.ix_(rows, rows)] = 9 * matrix
    assert not np.any(quadratic - wanted)
    return coefficients, green_integer, denominator


def gamma_parts():
    zero = np.zeros((2, 2), dtype=int)
    real_pauli = [np.array([[0, 1], [1, 0]]), zero, np.diag([1, -1])]
    imag_pauli = [zero, np.array([[0, -1], [1, 0]]), zero]
    real = [np.diag([1, 1, -1, -1])]
    imag = [np.zeros((4, 4), dtype=int)]
    for real_part, imag_part in zip(real_pauli, imag_pauli):
        real.append(np.block([[zero, -imag_part], [imag_part, zero]]))
        imag.append(np.block([[zero, real_part], [-real_part, zero]]))
    epsilon = np.array([[0, 1], [-1, 0]])
    charge = np.block([[zero, epsilon], [epsilon, zero]])
    return real, imag, charge


def current_coefficients(temporal):
    right_plus, right_minus, left_plus, left_minus = temporal
    gamma_real, gamma_imag, charge = gamma_parts()
    identity = np.eye(4, dtype=int)
    right = [np.diag([right_plus[t], right_plus[t], right_minus[t], right_minus[t]])
             for t in range(3)]
    left = [np.diag([left_plus[t], left_plus[t], left_minus[t], left_minus[t]])
            for t in range(3)]
    response = {}
    for time in range(3):
        for direction in range(4):
            other = (time + 1) % 3 if direction == 0 else time
            sign = -1 if direction == 0 and time == 2 else 1
            real = Fraction(3 * sign, 2) * charge @ (
                -left[time] @ (identity - gamma_real[direction]) @ right[other]
                + left[other] @ (identity + gamma_real[direction]) @ right[time])
            imag = Fraction(3 * sign, 2) * charge @ (
                left[time] @ gamma_imag[direction] @ right[other]
                + left[other] @ gamma_imag[direction] @ right[time])
            assert np.array_equal(real, real.T) and np.array_equal(imag, imag.T)
            response[time, direction] = [real[pair] for pair in SPIN_PAIRS] + [imag[pair] for pair in SPIN_PAIRS]

    parents = {}
    for point in SITES[1:]:
        direction = max(index for index, value in enumerate(point) if value)
        parent = list(point)
        parent[direction] -= 1
        parents[point] = (tuple(parent), direction)
    forest = set(parents.values())
    assert len(forest) == 80
    currents = np.full((324, 20), Fraction(0), dtype=object)
    divergence = np.full((81, 20), Fraction(0), dtype=object)
    for edge in EDGES:
        if edge in forest:
            continue
        point, direction = edge
        values = np.array(response[point[0], direction], dtype=object)
        currents[EDGE_INDEX[edge]] = values
        divergence[SITE_INDEX[point]] += values
        divergence[SITE_INDEX[shifted(point, direction)]] -= values
    for point in sorted(parents, key=sum, reverse=True):
        parent_edge = parents[point]
        parent, direction = parent_edge
        value = divergence[SITE_INDEX[point]].copy()
        currents[EDGE_INDEX[parent_edge]] = value
        divergence[SITE_INDEX[point]] -= value
        divergence[SITE_INDEX[parent]] += value
    assert not np.any(divergence)
    # A separate complete 81-site incidence contraction checks every current.
    divergence_again = np.full((81, 20), Fraction(0), dtype=object)
    for edge, value in zip(EDGES, currents):
        point, direction = edge
        divergence_again[SITE_INDEX[point]] += value
        divergence_again[SITE_INDEX[shifted(point, direction)]] -= value
    assert not np.any(divergence_again)
    denominator = lcm(*(value.denominator for value in currents.flat))
    integer_currents = np.array([[int(value * denominator) for value in row]
                                for row in currents], dtype=object)
    return integer_currents, denominator


def complete_quartic(currents, current_denominator, green, green_denominator):
    all_covariance = np.zeros((20, 20), dtype=object)
    for direction in range(4):
        selected = currents[[EDGE_INDEX[point, direction] for point in SITES]]
        all_covariance += selected.T @ green @ selected
    denominator = current_denominator ** 2 * green_denominator
    real = all_covariance[:10, :10] - all_covariance[10:, 10:]
    imag = all_covariance[:10, 10:] + all_covariance[10:, :10]

    def covariance(a, b, c, d):
        sa, ca = divmod(a, 3)
        sb, cb = divmod(b, 3)
        sc, cc = divmod(c, 3)
        sd, cd = divmod(d, 3)
        color = int(ca == cc and cb == cd) - int(ca == cd and cb == cc)
        first = SPIN_PAIR_INDEX[tuple(sorted((sa, sb)))]
        second = SPIN_PAIR_INDEX[tuple(sorted((sc, sd)))]
        return (Fraction(color * real[first, second], denominator),
                Fraction(color * imag[first, second], denominator))

    result = []
    for a, b, c, d in combinations(range(12), 4):
        first = covariance(a, b, c, d)
        second = covariance(a, c, b, d)
        third = covariance(a, d, b, c)
        value = tuple(-first[k] + second[k] - third[k] for k in range(2))
        result.append({"coordinates": [a, b, c, d],
                       "real": str(value[0]), "imaginary": str(value[1])})
    return result


def main():
    temporal = temporal_source_solve()
    green_values, green, green_denominator = full_gauge_green()
    currents, current_denominator = current_coefficients(temporal)
    coefficients = complete_quartic(currents, current_denominator, green, green_denominator)
    original = json.loads((HERE / "rational_quartic_certificate.json").read_text())
    assert coefficients == original["complete_quartic_coefficients"]
    nonzero = [value for value in coefficients if value["real"] != "0" or value["imaginary"] != "0"]
    result = {
        "status": "passed",
        "human_operator": "Li Botao",
        "ai_reviewer": "GPT-6 Astra Pro, extraction agent",
        "method": "Independent exact temporal source equations and full 324-edge gauge-fixed integration; no 244-by-244 gauge solve or modular reconstruction used.",
        "temporal_right_plus_right_minus_left_plus_left_minus": [[str(value) for value in row] for row in temporal],
        "scalar_gauge_green_by_hamming_distance_0_to_4": [str(value) for value in green_values],
        "complete_scalar_inverse_integer_residual": 0,
        "complete_324_edge_gauge_hodge_identity_residual": 0,
        "all_twenty_real_imaginary_spin_currents_divergence_residual": 0,
        "fine_majorana_coordinates": 972,
        "full_gauge_coordinates_before_exact_orbit_change": 972,
        "retained_majorana_coordinates": 12,
        "matched_complete_quartic_coefficients": len(coefficients),
        "nonzero_quartic_coefficients": len(nonzero),
        "first_nonzero": nonzero[0],
        "coefficient_sha256": hashlib.sha256(json.dumps(coefficients, separators=(",", ":")).encode()).hexdigest(),
        "excluded_claim": "This finite verification does not prove volume-uniform compact clustering or close C07.",
    }
    path = HERE / "independent_quartic_certificate.json"
    path.write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
