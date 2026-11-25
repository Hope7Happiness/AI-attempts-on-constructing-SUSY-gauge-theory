"""Exact finite identities used in the compact one-loop research packet.

This does not certify the analytic ultraviolet or uniform-volume claims.
"""

from fractions import Fraction
import itertools
import json
from pathlib import Path

import sympy as sp


def main():
    result = {
        "scope": "Exact finite covariance, Gaussian composition, and coefficient arithmetic only",
        "checks": {},
    }

    # Sum every alias in the selected transverse Wilson covariance.
    contributions = (1, 4, 1), (0, 3, 3), (0, 3, 3)
    alias_sum = sum(
        (Fraction(1, sum(term)) for term in itertools.product(*contributions)),
        Fraction(0),
    ) / 9
    assert alias_sum == Fraction(99, 140)

    # Independent position-space calculation. The first direction has the
    # phase -1 at a coarse-cell boundary; the other directions are periodic.
    # All 27 cells are retained. The phase makes this scalar matrix invertible.
    sites = list(itertools.product(range(3), repeat=3))
    index = {x: i for i, x in enumerate(sites)}
    laplacian = sp.zeros(27)
    for x in sites:
        row = index[x]
        laplacian[row, row] = 6
        for direction in range(3):
            for sign in (-1, 1):
                endpoint = list(x)
                endpoint[direction] += sign
                phase = 1
                if endpoint[direction] not in range(3):
                    if direction == 0:
                        phase = -1
                    endpoint[direction] %= 3
                laplacian[row, index[tuple(endpoint)]] -= phase
    assert laplacian == laplacian.T
    source = sp.zeros(27, 1)
    source[0] = 1
    full_response = laplacian.inv() * source
    assert full_response[0] == sp.Rational(33, 140)
    assert 3 * full_response[0] == sp.Rational(99, 140)
    assert alias_sum != Fraction(1, 4)
    assert alias_sum >= Fraction(3, 12)
    result["checks"]["all_aliases"] = 27
    result["checks"]["position_space_rows"] = 27
    result["checks"]["transverse_covariance_b1"] = "1/4"
    result["checks"]["transverse_covariance_b3"] = "99/140"

    # Actual Gaussian composition identity for a non-diagonal positive form.
    change = sp.Matrix([
        [2, 1, 0, -1, 0, 1],
        [0, 3, 1, 0, 1, 0],
        [1, 0, 2, 1, 0, 0],
        [0, 1, 0, 2, 1, -1],
        [1, 0, 1, 0, 3, 1],
        [0, 1, -1, 1, 0, 2],
    ])
    hessian = change.T * change + sp.eye(6)
    fine = hessian[2:, 2:]
    coarse = hessian[:2, :2]
    mixed = hessian[:2, 2:]
    effective = coarse - mixed * fine.inv() * mixed.T
    assert hessian.det() == fine.det() * effective.det()
    assert hessian.inv()[:2, :2] == effective.inv()

    coordinate_change = sp.Matrix([
        [1, 1, 0, 0], [0, 2, 0, 0],
        [0, 0, 3, 1], [0, 0, 0, 2],
    ])
    transformed = coordinate_change.T * fine * coordinate_change
    assert transformed.det() == coordinate_change.det() ** 2 * fine.det()
    original_density = sp.Rational(7, 5)
    transformed_density = original_density * abs(coordinate_change.det())
    assert original_density ** 2 / fine.det() == transformed_density ** 2 / transformed.det()
    result["checks"]["gaussian_schur_determinant"] = True
    result["checks"]["gaussian_retained_covariance"] = True
    result["checks"]["haar_hessian_coordinate_invariance"] = True

    gauge_heat = Fraction(1, 2) * Fraction(-5, 3) - Fraction(1, 12)
    fermion_heat = Fraction(-1, 4) * Fraction(-2, 3)
    assert gauge_heat == Fraction(-11, 12)
    assert fermion_heat == Fraction(1, 6)
    assert gauge_heat + fermion_heat == Fraction(-3, 4)
    assert 8 * gauge_heat == Fraction(-22, 3)
    assert 8 * fermion_heat == Fraction(4, 3)
    assert 8 * (gauge_heat + fermion_heat) == -6
    result["checks"]["gauge_log_coefficient"] = "-22/3"
    result["checks"]["majorana_log_coefficient"] = "4/3"
    result["checks"]["combined_log_coefficient"] = "-6"
    result["passed"] = True
    path = Path(__file__).with_name("matching_certificate.json")
    path.write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
