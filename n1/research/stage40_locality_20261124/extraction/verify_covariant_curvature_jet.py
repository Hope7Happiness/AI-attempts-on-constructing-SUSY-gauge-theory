#!/usr/bin/env python3
"""Exact ordered SU(2) loop jet and complete 21-channel curvature extraction.

Every intermediate matrix entry is a Gaussian integer. Linear and quadratic
coefficients have the fixed denominators 4 and 32, respectively. No floating
point arithmetic, spinor restriction, or replacement of ordered links by an
Abelian exponential is used.
"""

from fractions import Fraction
from itertools import combinations_with_replacement
import json
from pathlib import Path


def scalar_add(left, right):
    return left[0] + right[0], left[1] + right[1]


def scalar_multiply(left, right):
    return (left[0] * right[0] - left[1] * right[1],
            left[0] * right[1] + left[1] * right[0])


ZERO = ((0, 0), (0, 0), (0, 0), (0, 0))
IDENTITY = ((1, 0), (0, 0), (0, 0), (1, 0))
PAULI = (
    ((0, 0), (1, 0), (1, 0), (0, 0)),
    ((0, 0), (0, -1), (0, 1), (0, 0)),
    ((1, 0), (0, 0), (0, 0), (-1, 0)),
)
PLANES = ((0, 1), (0, 2), (0, 3), (1, 2), (1, 3), (2, 3))
COORDINATES = tuple((plane, color) for plane in PLANES for color in range(3))
QUADRATIC_KEYS = tuple(combinations_with_replacement(range(18), 2))


def matrix_add(left, right):
    return tuple(scalar_add(a, b) for a, b in zip(left, right))


def matrix_scale(matrix, coefficient):
    return tuple((coefficient * a, coefficient * b) for a, b in matrix)


def matrix_multiply(left, right):
    return tuple(scalar_add(scalar_multiply(left[2 * row], right[column]),
                            scalar_multiply(left[2 * row + 1], right[2 + column]))
                 for row in range(2) for column in range(2))


def trace(matrix):
    return scalar_add(matrix[0], matrix[3])


def link_generators(position, direction, orientation):
    """Return 4 times the linear matrix generator of the actual link word."""
    base = list(position)
    if orientation < 0:
        base[direction] -= 1
    generators = {}
    for coordinate, (plane, color) in enumerate(COORDINATES):
        if direction not in plane:
            continue
        other = plane[1] if direction == plane[0] else plane[0]
        antisymmetric_sign = 1 if direction == plane[0] else -1
        coefficient = -orientation * antisymmetric_sign * base[other]
        if coefficient:
            generators[coordinate] = tuple(
                scalar_multiply((0, coefficient), entry) for entry in PAULI[color]
            )
    return generators, tuple(base)


def ordered_loop_jet(word):
    position = [0, 0, 0, 0]
    vertices = [tuple(position)]
    linear = {coordinate: ZERO for coordinate in range(18)}
    quadratic = {key: ZERO for key in QUADRATIC_KEYS}
    areas = {plane: Fraction(0) for plane in PLANES}
    for direction, orientation in word:
        generators, base = link_generators(position, direction, orientation)
        for plane in PLANES:
            if direction in plane:
                other = plane[1] if direction == plane[0] else plane[0]
                sign = 1 if direction == plane[0] else -1
                areas[plane] -= Fraction(orientation * sign * base[other], 2)
        for first, second in QUADRATIC_KEYS:
            right_first = generators.get(first, ZERO)
            right_second = generators.get(second, ZERO)
            if first == second:
                same_link = matrix_multiply(right_first, right_first)
                ordered_cross = matrix_scale(matrix_multiply(linear[first], right_first), 2)
            else:
                same_link = matrix_add(matrix_multiply(right_first, right_second),
                                       matrix_multiply(right_second, right_first))
                ordered_cross = matrix_scale(matrix_add(
                    matrix_multiply(linear[first], right_second),
                    matrix_multiply(linear[second], right_first)), 2)
            quadratic[(first, second)] = matrix_add(
                quadratic[(first, second)], matrix_add(same_link, ordered_cross))
        for coordinate, matrix in generators.items():
            linear[coordinate] = matrix_add(linear[coordinate], matrix)
        position[direction] += orientation
        vertices.append(tuple(position))
    assert position == [0, 0, 0, 0], "The specified word must close on the infinite lattice."
    return vertices, areas, linear, quadratic


def main():
    # The eight-edge nonplanar polygon has nonzero signed area in every plane.
    word = tuple((direction, 1) for direction in range(4)) + tuple(
        (direction, -1) for direction in range(4))
    vertices, areas, linear, quadratic = ordered_loop_jet(word)
    assert tuple(areas[plane] for plane in PLANES) == (Fraction(1),) * 6
    coefficient_records = []
    noncommuting_matrix_differences = 0
    for first, second in QUADRATIC_KEYS:
        first_plane, first_color = COORDINATES[first]
        second_plane, second_color = COORDINATES[second]
        real_trace, imaginary_trace = trace(quadratic[(first, second)])
        assert imaginary_trace == 0
        # 1 - tr(U_loop)/2: the matrix quadratic denominator is 32.
        actual = -Fraction(real_trace, 64)
        if first_color != second_color:
            expected = Fraction(0)
        elif first == second:
            expected = areas[first_plane] ** 2 / 8
        else:
            expected = areas[first_plane] * areas[second_plane] / 4
        assert actual == expected, (first, second, actual, expected)
        coefficient_records.append({
            "first_plane": "".join(map(str, first_plane)), "first_color": first_color + 1,
            "second_plane": "".join(map(str, second_plane)), "second_color": second_color + 1,
            "exact_coefficient": str(actual),
        })
        if first == second:
            exponential_of_sum = matrix_multiply(linear[first], linear[first])
        else:
            exponential_of_sum = matrix_add(matrix_multiply(linear[first], linear[second]),
                                           matrix_multiply(linear[second], linear[first]))
        if quadratic[(first, second)] != exponential_of_sum:
            noncommuting_matrix_differences += 1
    assert noncommuting_matrix_differences > 0
    gauge_records = []
    for first_plane, second_plane in combinations_with_replacement(PLANES, 2):
        first = COORDINATES.index((first_plane, 0))
        second = COORDINATES.index((second_plane, 0))
        actual = -Fraction(trace(quadratic[(first, second)])[0], 32)
        expected = areas[first_plane] * areas[second_plane] / (
            4 if first_plane == second_plane else 2)
        assert actual == expected
        gauge_records.append({
            "first_plane": "".join(map(str, first_plane)),
            "second_plane": "".join(map(str, second_plane)),
            "coefficient_of_fundamental_trace": str(actual),
        })
    reversed_word = tuple((direction, -orientation) for direction, orientation in reversed(word))
    _, reversed_areas, _, reversed_quadratic = ordered_loop_jet(reversed_word)
    assert all(reversed_areas[plane] == -areas[plane] for plane in PLANES)
    assert all(trace(reversed_quadratic[key]) == trace(quadratic[key]) for key in QUADRATIC_KEYS)
    _, plaquette_areas, _, plaquette_quadratic = ordered_loop_jet(
        ((0, 1), (1, 1), (0, -1), (1, -1)))
    assert plaquette_areas[(0, 1)] == 1
    assert all(value == 0 for plane, value in plaquette_areas.items() if plane != (0, 1))
    first_curvature_coordinate = COORDINATES.index(((0, 1), 0))
    plaquette_gauge_coefficient = -Fraction(
        trace(plaquette_quadratic[(first_curvature_coordinate, first_curvature_coordinate)])[0], 32)
    assert plaquette_gauge_coefficient == Fraction(1, 4)
    assert 4 * plaquette_gauge_coefficient == 1
    certificate = {
        "input_commit": "87d00813a98f6242ccf32d16198f39d3de8b7e2f",
        "arithmetic": "Gaussian integers and fractions.Fraction only",
        "word": [[direction, orientation] for direction, orientation in word],
        "vertices": vertices,
        "signed_areas": {"".join(map(str, plane)): str(areas[plane]) for plane in PLANES},
        "complete_curvature_coordinate_count": 18,
        "quadratic_monomial_count": len(QUADRATIC_KEYS),
        "nonzero_quadratic_scalar_coefficients": sum(
            record["exact_coefficient"] != "0" for record in coefficient_records),
        "zero_quadratic_scalar_coefficients": sum(
            record["exact_coefficient"] == "0" for record in coefficient_records),
        "ordered_matrix_coefficients_differing_from_exponential_of_sum": noncommuting_matrix_differences,
        "all_21_gauge_coefficients": gauge_records,
        "all_171_quadratic_coefficients": coefficient_records,
        "reversed_word_trace_equality": True,
        "wilson_plaquette_fundamental_trace_coefficient": str(plaquette_gauge_coefficient),
        "wilson_prefactor_four_times_that_coefficient": str(4 * plaquette_gauge_coefficient),
        "scope": "Exact finite local-curvature jet and normalization check; no analytic locality or milestone completion.",
    }
    destination = Path(__file__).with_name("covariant_curvature_jet_certificate.json")
    destination.write_text(json.dumps(certificate, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({key: certificate[key] for key in (
        "quadratic_monomial_count", "nonzero_quadratic_scalar_coefficients",
        "zero_quadratic_scalar_coefficients",
        "ordered_matrix_coefficients_differing_from_exponential_of_sum",
        "reversed_word_trace_equality")}, sort_keys=True))


if __name__ == "__main__":
    main()
