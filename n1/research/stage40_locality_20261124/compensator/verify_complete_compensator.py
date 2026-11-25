#!/usr/bin/env python3
"""Exact full-source Majorana controls for the strong-compensator identity.

Every one of the 4096 source subsets of a complete twelve-coordinate
single-site field is checked. These are finite algebra controls, not a
calculation of the physical interacting lattice measure.
"""

from fractions import Fraction
from functools import lru_cache
from hashlib import sha256
from pathlib import Path
import json


def kron(left, right):
    return tuple(tuple(left[i // len(right)][j // len(right)]
                       * right[i % len(right)][j % len(right)]
                       for j in range(len(left) * len(right)))
                 for i in range(len(left) * len(right)))


def add(left, right, sign=1):
    return tuple(tuple(a + sign * b for a, b in zip(row_a, row_b))
                 for row_a, row_b in zip(left, right))


def scale(matrix, value):
    return tuple(tuple(value * entry for entry in row) for row in matrix)


def pfaffian_minors(matrix):
    """All principal Pfaffians, by exact recursive alternating expansion."""
    assert all(matrix[i][j] == -matrix[j][i]
               for i in range(len(matrix)) for j in range(len(matrix)))

    @lru_cache(None)
    def pf(mask):
        if not mask:
            return 1
        if mask.bit_count() % 2:
            return 0
        first_bit = mask & -mask
        first = first_bit.bit_length() - 1
        remaining = mask ^ first_bit
        scan = remaining
        position = 0
        total = 0
        while scan:
            bit = scan & -scan
            index = bit.bit_length() - 1
            total += (-1 if position % 2 else 1) * matrix[first][index] * pf(remaining ^ bit)
            position += 1
            scan ^= bit
        return total

    return pf


def product_sign(left, right):
    assert not left & right
    inversions = 0
    scan = left
    while scan:
        bit = scan & -scan
        inversions += (right & (bit - 1)).bit_count()
        scan ^= bit
    return -1 if inversions % 2 else 1


def det3(matrix):
    return (matrix[0][0] * (matrix[1][1] * matrix[2][2] - matrix[1][2] * matrix[2][1])
            - matrix[0][1] * (matrix[1][0] * matrix[2][2] - matrix[1][2] * matrix[2][0])
            + matrix[0][2] * (matrix[1][0] * matrix[2][1] - matrix[1][1] * matrix[2][0]))


def run_case(name, color_matrix, charge_spin, identity_color):
    charge = kron(charge_spin, identity_color)
    physical = kron(charge_spin, color_matrix)
    compensator = scale(charge, 3)
    corrected = add(physical, compensator)
    assert add(corrected, compensator, -1) == physical
    corrected_color = add(color_matrix, scale(identity_color, 3))
    positive_minors = [corrected_color[0][0],
                       corrected_color[0][0] * corrected_color[1][1]
                       - corrected_color[0][1] * corrected_color[1][0],
                       det3(corrected_color)]
    assert all(value > 0 for value in positive_minors)
    n = len(charge)
    full = (1 << n) - 1
    orientation = pfaffian_minors(charge)(full)
    assert orientation in (-1, 1)
    actual_pf = pfaffian_minors(scale(physical, -1))
    reference_pf = pfaffian_minors(scale(corrected, -1))
    compensator_pf = pfaffian_minors(compensator)
    direct = []
    compensated = []
    convolution_terms = 0
    for source in range(full + 1):
        degree = source.bit_count()
        remainder = full ^ source
        if degree % 2:
            direct.append(0)
            compensated.append(0)
            continue
        source_sign = (-1 if (degree * (degree - 1) // 2) % 2 else 1)
        source_sign *= product_sign(remainder, source) * orientation
        direct.append(source_sign * actual_pf(remainder))
        total = 0
        subset = remainder
        while True:
            if not subset.bit_count() % 2:
                other = remainder ^ subset
                total += (product_sign(subset, other) * compensator_pf(subset)
                          * reference_pf(other))
                convolution_terms += 1
            if not subset:
                break
            subset = (subset - 1) & remainder
        compensated.append(source_sign * total)
    assert direct == compensated
    assert direct[0] == det3(color_matrix) ** 2
    assert reference_pf(full) * orientation == det3(corrected_color) ** 2
    nonzero = sum(value != 0 for value in direct)
    by_degree = {str(degree): sum(value != 0 for mask, value in enumerate(direct)
                                 if mask.bit_count() == degree)
                 for degree in range(n + 1)}
    if name == "singular_physical_operator":
        assert direct[0] == 0
        assert direct[full] != 0
        assert min(mask.bit_count() for mask, value in enumerate(direct) if value) == 4
    return {
        "name": name,
        "full_majorana_coordinates": n,
        "physical_color_matrix": color_matrix,
        "reference_shift": 3,
        "corrected_color_sylvester_minors": positive_minors,
        "charge_pfaffian_orientation": orientation,
        "physical_normalized_scalar": direct[0],
        "reference_normalized_scalar": reference_pf(full) * orientation,
        "source_subsets_checked": len(direct),
        "pfaffian_convolution_terms": convolution_terms,
        "nonzero_source_coefficients": nonzero,
        "zero_source_coefficients": len(direct) - nonzero,
        "nonzero_by_source_degree": by_degree,
        "coefficient_order": "integer mask 0..4095, bit i denotes ordered source coordinate i",
        "all_source_coefficients": direct,
        "all_direct_vs_compensated_differences": [a - b for a, b in zip(direct, compensated)],
    }


def main():
    charge_spin = ((0, 1, 0, 0), (-1, 0, 0, 0),
                   (0, 0, 0, 1), (0, 0, -1, 0))
    identity_color = ((1, 0, 0), (0, 1, 0), (0, 0, 1))
    cases = [
        ("positive_physical_operator", ((2, 1, 0), (1, 2, 1), (0, 1, 1))),
        ("singular_physical_operator", ((1, 1, 0), (1, 1, 0), (0, 0, 2))),
        ("indefinite_physical_operator", ((-1, 0, 0), (0, 2, 1), (0, 1, 2))),
    ]
    result = [run_case(name, matrix, charge_spin, identity_color)
              for name, matrix in cases]
    joint = Fraction(3, 8) ** 6
    product = Fraction(5, 8) ** 12
    difference = joint - product
    assert difference == Fraction(-53037649, 68719476736)
    certificate = {
        "status": "PASS",
        "scope": "Complete exact finite-source algebra; no lattice-volume or continuum claim",
        "script_sha256": sha256(Path(__file__).read_bytes()).hexdigest(),
        "source_convention": "eta on the left; canonical source order; Berezin orientation divided by Pf(C)",
        "cases": result,
        "two_site_nonfactorization": {
            "full_majorana_coordinates": 24,
            "reference_site_matrix": [[3, 1], [1, 3]],
            "matrix_action": "tensor product with the complete twelve-dimensional spinor-color identity",
            "compensator_at_each_site": 1,
            "joint_compensator_expectation": str(joint),
            "product_of_separate_expectations": str(product),
            "exact_difference": str(difference),
            "factorization": False,
        },
    }
    destination = Path(__file__).with_name("complete_compensator_certificate.json")
    destination.write_text(json.dumps(certificate, separators=(",", ":")) + "\n")
    print(json.dumps({"status": "PASS", "cases": [
        {key: case[key] for key in ("name", "source_subsets_checked", "nonzero_source_coefficients",
                                   "physical_normalized_scalar", "reference_normalized_scalar")}
        for case in result], "source_subsets_checked": sum(case["source_subsets_checked"] for case in result),
        "two_site_nonfactorization_difference": str(difference)}, indent=2))


if __name__ == "__main__":
    main()
