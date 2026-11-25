"""Exact modular full-source Wilson quartic on the complete 3^4 torus.

Human operator: Li Botao. AI author: GPT-6 Astra Pro, quartic subagent.
This checks a finite Gaussian exchange coefficient, not full-law clustering.
All 972 fine and 12 retained Majorana coordinates occur. Exact color
factorization is used in linear solves, and all three color generators are
restored before the full 495 alternating coefficients are extracted.
"""
from __future__ import annotations

from collections import Counter
from itertools import combinations, permutations, product
from pathlib import Path
import hashlib
import json

import numpy as np
from sympy.ntheory.residue_ntheory import sqrt_mod
from sympy import isprime

HERE = Path(__file__).resolve().parent
SITES = list(product(range(3), repeat=4))
SITE_INDEX = {x: i for i, x in enumerate(SITES)}
EDGES = [(x, mu) for x in SITES for mu in range(4)]


def shifted(x, mu):
    y = list(x)
    y[mu] = (y[mu] + 1) % 3
    return tuple(y)


def root_path(r):
    x = [0, 0, 0, 0]
    out = []
    for mu in range(4):
        for _ in range(r[mu]):
            out.append((tuple(x), mu))
            x[mu] += 1
    return out


FOREST = set(e for r in SITES for e in root_path(r))
FREE = [e for e in EDGES if e not in FOREST]
FREE_INDEX = {e: i for i, e in enumerate(FREE)}
assert len(FOREST) == 80 and len(FREE) == 244


def solve_mod(matrix, right, prime):
    """Gauss-Jordan elimination over F_prime; no floating-point operations."""
    count = len(matrix)
    augmented = np.concatenate((matrix.copy() % prime, right.copy() % prime), axis=1)
    pivot_product = 1
    determinant_sign = 1
    for column in range(count):
        available = np.flatnonzero(augmented[column:, column])
        if not len(available):
            raise ArithmeticError(f"singular matrix modulo {prime} at {column}")
        pivot_row = column + int(available[0])
        if pivot_row != column:
            augmented[[column, pivot_row]] = augmented[[pivot_row, column]]
            determinant_sign *= -1
        pivot = int(augmented[column, column])
        pivot_product = pivot_product * pivot % prime
        augmented[column] = augmented[column] * pow(pivot, -1, prime) % prime
        multiplier = augmented[:, column].copy()
        multiplier[column] = 0
        augmented = (augmented - multiplier[:, None] * augmented[column]) % prime
    assert np.array_equal(augmented[:, :count], np.eye(count, dtype=np.int64))
    answer = augmented[:, count:]
    assert not np.any((matrix @ answer - right) % prime)
    return answer, determinant_sign * pivot_product % prime


def clifford(prime):
    imaginary = int(sqrt_mod(prime - 1, prime))
    assert imaginary * imaginary % prime == prime - 1
    pauli = [
        np.array([[0, 1], [1, 0]], dtype=np.int64),
        np.array([[0, -imaginary], [imaginary, 0]], dtype=np.int64) % prime,
        np.array([[1, 0], [0, -1]], dtype=np.int64) % prime,
    ]
    zero = np.zeros((2, 2), dtype=np.int64)
    gamma = [np.diag([1, 1, -1, -1]).astype(np.int64) % prime]
    for sigma in pauli:
        gamma.append(np.block([[zero, imaginary * sigma], [-imaginary * sigma, zero]]) % prime)
    epsilon = np.array([[0, 1], [-1, 0]], dtype=np.int64)
    charge = np.block([[zero, epsilon], [epsilon, zero]]) % prime
    identity = np.eye(4, dtype=np.int64)
    for mu in range(4):
        assert not np.any((gamma[mu].T @ charge + charge @ gamma[mu]) % prime)
        for nu in range(4):
            assert not np.any((gamma[mu] @ gamma[nu] + gamma[nu] @ gamma[mu]
                               - 2 * int(mu == nu) * identity) % prime)
    return gamma, charge, imaginary


def geometry():
    curl = []
    for x in SITES:
        for mu, nu in combinations(range(4), 2):
            row = np.zeros(244, dtype=np.int64)
            for edge, sign in [((x, mu), 1), ((shifted(x, mu), nu), 1),
                               ((shifted(x, nu), mu), -1), ((x, nu), -1)]:
                if edge in FREE_INDEX:
                    row[FREE_INDEX[edge]] += sign
            curl.append(row)
    curl = np.array(curl)
    block_numerator = np.zeros((4, 244), dtype=np.int64)
    # On the one-cell torus both connector words are identical and cancel.
    # Build all 81 actual length-three paths before removing forest coordinates.
    for mu in range(4):
        for r in SITES:
            x = r
            for _ in range(3):
                edge = (x, mu)
                if edge in FREE_INDEX:
                    block_numerator[mu, FREE_INDEX[edge]] += 1
                x = shifted(x, mu)
            assert x == r
    assert set(block_numerator[block_numerator != 0]) == {3}
    assert curl.shape == (486, 244)
    return curl, block_numerator


def run(prime, return_linear_data=False):
    assert isprime(prime) and prime % 4 == 1
    # Every dot product has at most 324 terms. This proves int64 cannot overflow.
    assert 324 * (prime - 1) ** 2 < np.iinfo(np.int64).max
    gamma, charge, imaginary = clifford(prime)
    identity = np.eye(4, dtype=np.int64)
    inverse_two = pow(2, -1, prime)
    physical = 4 * np.eye(324, dtype=np.int64)
    for x, mu in EDGES:
        y = shifted(x, mu)
        a = slice(4 * SITE_INDEX[x], 4 * SITE_INDEX[x] + 4)
        b = slice(4 * SITE_INDEX[y], 4 * SITE_INDEX[y] + 4)
        spin_sign = -1 if mu == 0 and x[mu] == 2 else 1
        physical[a, b] -= spin_sign * inverse_two * (identity - gamma[mu]) % prime
        physical[b, a] -= spin_sign * inverse_two * (identity + gamma[mu]) % prime
    physical %= prime
    average = np.tile(identity, (1, 81)) * pow(9, -1, prime) % prime
    assert not np.any((average @ average.T - identity) % prime)
    lifted = (physical + average.T @ average) % prime
    fine_charge = np.kron(np.eye(81, dtype=np.int64), charge)
    assert not np.any((lifted.T @ fine_charge - fine_charge @ lifted) % prime)
    inverse_rows, fermion_determinant = solve_mod(lifted, average.T, prime)
    left_transpose, fermion_determinant_again = solve_mod(lifted.T, average.T, prime)
    assert fermion_determinant == fermion_determinant_again
    left = left_transpose.T
    if return_linear_data:
        return {"inverse_rows": inverse_rows, "left": left,
                "physical": physical, "lifted": lifted,
                "average": average, "gamma": gamma, "charge": charge,
                "imaginary": imaginary}
    coarse = (3 * identity - 3 * average @ inverse_rows) % prime
    assert not np.any(((charge @ coarse).T + charge @ coarse) % prime)

    curl, block_numerator = geometry()
    gauge_hessian = (curl.T @ curl + pow(81 * 81, -1, prime)
                     * (block_numerator.T @ block_numerator)) % prime
    # Full adjoint generators J_A[b,c] = epsilon[A,c,b].
    generators = [np.zeros((3, 3), dtype=np.int64) for _ in range(3)]
    for ordering in permutations(range(3)):
        inversions = sum(ordering[i] > ordering[j] for i in range(3) for j in range(i + 1, 3))
        a, c, b = ordering
        generators[a][b, c] = -1 if inversions % 2 else 1
    pairs = list(combinations(range(12), 2))
    pair_index = {pair: i for i, pair in enumerate(pairs)}
    response = np.zeros((3, 244, 66), dtype=np.int64)
    for edge_number, (x, mu) in enumerate(FREE):
        y = shifted(x, mu)
        a = slice(4 * SITE_INDEX[x], 4 * SITE_INDEX[x] + 4)
        b = slice(4 * SITE_INDEX[y], 4 * SITE_INDEX[y] + 4)
        spin_sign = -1 if mu == 0 and x[mu] == 2 else 1
        term_forward = (left[:, a] @ ((identity - gamma[mu]) % prime)) % prime
        term_forward = term_forward @ inverse_rows[b] % prime
        term_backward = (left[:, b] @ ((identity + gamma[mu]) % prime)) % prime
        term_backward = term_backward @ inverse_rows[a] % prime
        derivative = (3 * spin_sign * inverse_two * (-term_forward + term_backward)) % prime
        spin_bilinear = charge @ derivative % prime
        assert not np.any((spin_bilinear - spin_bilinear.T) % prime)
        for color in range(3):
            complete = np.kron(spin_bilinear, generators[color]) % prime
            assert not np.any((complete.T + complete) % prime)
            response[color, edge_number] = [complete[a, b] for a, b in pairs]
    flattened = np.concatenate(list(response), axis=1)
    solved, gauge_determinant = solve_mod(gauge_hessian, flattened, prime)
    bilinear_covariance = np.zeros((66, 66), dtype=np.int64)
    for color in range(3):
        bilinear_covariance += response[color].T @ solved[:, color * 66:(color + 1) * 66] % prime
    bilinear_covariance %= prime
    assert not np.any((bilinear_covariance - bilinear_covariance.T) % prime)
    coefficients = []
    for a, b, c, d in combinations(range(12), 4):
        coefficient = (-bilinear_covariance[pair_index[a, b], pair_index[c, d]]
                       + bilinear_covariance[pair_index[a, c], pair_index[b, d]]
                       - bilinear_covariance[pair_index[a, d], pair_index[b, c]]) % prime
        coefficients.append({"coordinates": [a, b, c, d], "residue": int(coefficient)})
    encoded = json.dumps(coefficients, separators=(",", ":")).encode()
    nonzero = [x for x in coefficients if x["residue"]]
    return {
        "prime": prime,
        "imaginary_unit_residue": imaginary,
        "complete_fermion_determinant_residue": pow(fermion_determinant, 3, prime),
        "complete_gauge_determinant_residue": pow(gauge_determinant, 3, prime),
        "spin_fermion_linear_system_residual": 0,
        "scalar_gauge_linear_system_residual": 0,
        "charge_antisymmetry_residual": 0,
        "quartic_count": len(coefficients),
        "nonzero_quartic_count": len(nonzero),
        "first_nonzero": nonzero[0] if nonzero else None,
        "quartic_coefficients_sha256": hashlib.sha256(encoded).hexdigest(),
        "complete_quartic_coefficients": coefficients,
    }


def main():
    results = {
        "status": "passed",
        "human_operator": "Li Botao",
        "ai_author": "GPT-6 Astra Pro, quartic subagent",
        "input_proof_commit": "724a2c5c7779f23ca1ae4438220ff155008e53eb",
        "scope": "Full one-step Gaussian coefficient on the 3^4 torus, not a compact-law clustering certificate.",
        "parameters": {"bare_mass": "0", "gauge_kernel_kappa": "1", "block_side": 3,
                       "fine_periods": [3, 3, 3, 3], "temporal_fermion_boundary": "antiperiodic",
                       "spatial_fermion_boundary": "periodic", "coarse_background": "identity"},
        "coordinate_counts": {"fine_majorana": 972, "retained_majorana": 12,
                              "fine_gauge_before_forest_change": 972,
                              "nonforest_gauge": 732, "forest_haar": 240},
        "nonforest_edges_per_direction": dict(sorted(Counter(mu for _, mu in FREE).items())),
        "retained_coordinate_order": "3 * spinor_index + color_index; spinor 0..3, color 0..2",
        "sign_convention": "coefficient of -log[rho(chi)/rho(0)] at degree four divided by g^2",
        "checks": [run(65537), run(1000033)],
    }
    assert all(x["quartic_count"] == 495 for x in results["checks"])
    destination = HERE / "actual_gaussian_quartic_certificate.json"
    destination.write_text(json.dumps(results, indent=2) + "\n")
    print(json.dumps({"status": "passed", "certificate": str(destination),
                      "nonzero_counts": [x["nonzero_quartic_count"] for x in results["checks"]],
                      "first_nonzero": [x["first_nonzero"] for x in results["checks"]]}))


if __name__ == "__main__":
    main()
