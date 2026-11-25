"""Check the full-source mass-envelope identity on complete finite blocks.

The proof is in full_source_mass_envelope.md. These checks validate its
normalizations, source-degree weights, nonorthogonal source maps, and
kernel factors. They do not certify a cutoff-uniform gauge estimate.
"""

from __future__ import annotations

import itertools
import json
from pathlib import Path

import numpy as np
import sympy as sp


def pfaffian(matrix: np.ndarray) -> complex:
    value = np.array(matrix, dtype=complex, copy=True)
    answer = 1.0 + 0.0j
    for start in range(0, len(value), 2):
        pivot = start + 1 + int(np.argmax(np.abs(value[start, start + 1 :])))
        if abs(value[start, pivot]) < 1e-13:
            return 0.0j
        if pivot != start + 1:
            value[[pivot, start + 1]] = value[[start + 1, pivot]]
            value[:, [pivot, start + 1]] = value[:, [start + 1, pivot]]
            answer = -answer
        denominator = value[start, start + 1]
        answer *= denominator
        if start + 2 < len(value):
            first = value[start, start + 2 :].copy()
            second = value[start + 1, start + 2 :].copy()
            value[start + 2 :, start + 2 :] += (
                np.outer(second, first) - np.outer(first, second)
            ) / denominator
    return answer


def exact_pfaffian(matrix: sp.Matrix) -> sp.Expr:
    if matrix.rows == 0:
        return sp.Integer(1)
    answer = 0
    for column in range(1, matrix.cols):
        indices = [i for i in range(matrix.rows) if i not in (0, column)]
        answer += (-1) ** (column + 1) * matrix[0, column] * exact_pfaffian(
            matrix.extract(indices, indices)
        )
    return sp.expand(answer)


def quaternionic(rows: int, columns: int, rng: np.random.Generator) -> np.ndarray:
    value = np.zeros((2 * rows, 2 * columns), dtype=complex)
    for row in range(rows):
        for column in range(columns):
            first = (rng.normal() + 1j * rng.normal()) / 3
            second = (rng.normal() + 1j * rng.normal()) / 3
            value[2 * row : 2 * row + 2, 2 * column : 2 * column + 2] = [
                [first, second], [-second.conjugate(), first.conjugate()]
            ]
    return value


def exact_checks() -> list[dict[str, str]]:
    mass = sp.Symbol("t", positive=True)
    skew = sp.Matrix([[0, 1], [-1, 0]])
    charge = sp.diag(skew, -skew)
    mixing = sp.Matrix([[1 + sp.I, 2], [-2, 1 - sp.I]])
    source = sp.diag(mixing, 2 * sp.eye(2))
    cases = []
    for label, off_diagonal in [
        ("invertible quartet", 3 * sp.eye(2) / 2),
        ("balanced saturated quartet", sp.zeros(2)),
    ]:
        physical = sp.BlockMatrix(
            [[sp.zeros(2), off_diagonal], [-off_diagonal.H, sp.zeros(2)]]
        ).as_explicit()
        squared_norm = sp.Integer(0)
        for degree in (0, 2, 4):
            for indices in itertools.combinations(range(4), degree):
                rows = source.extract(list(indices), list(range(4)))
                border = sp.BlockMatrix(
                    [[charge * physical, rows.T], [-rows, sp.zeros(degree)]]
                ).as_explicit()
                coefficient = exact_pfaffian(border) / exact_pfaffian(charge)
                squared_norm += mass**degree * coefficient * sp.conjugate(coefficient)
        positive_weight = exact_pfaffian(
            charge * (physical + mass * source.H * source)
        ) / exact_pfaffian(charge)
        difference = sp.expand(squared_norm - positive_weight**2)
        assert difference == 0
        cases.append(
            {
                "case": label,
                "squared_norm": str(sp.factor(squared_norm)),
                "positive_weight": str(sp.factor(positive_weight)),
                "difference": str(difference),
            }
        )
    # A purely chiral four-dimensional kernel, representing nonzero index.
    charge = sp.diag(skew, skew)
    source = sp.diag(mixing, 2 * sp.eye(2))
    coefficient = sp.det(source) / exact_pfaffian(charge)
    positive_weight = exact_pfaffian(mass * charge * source.H * source) / exact_pfaffian(charge)
    difference = sp.expand(mass**4 * coefficient * sp.conjugate(coefficient) - positive_weight**2)
    assert difference == 0
    cases.append(
        {
            "case": "nonzero-index saturated quartet",
            "positive_weight": str(sp.factor(positive_weight)),
            "difference": str(difference),
        }
    )
    return cases


def numerical_checks() -> dict[str, object]:
    rng = np.random.default_rng(2026112403)
    skew = np.array([[0, 1], [-1, 0]])
    configurations = [
        (1, 1, 1, 1, False),
        (2, 2, 2, 2, False),
        (3, 1, 2, 1, False),
        (1, 3, 1, 2, False),
        (2, 0, 2, 0, False),
        (0, 2, 0, 2, False),
        (2, 2, 1, 1, True),
        (3, 1, 1, 1, False),
        (2, 0, 1, 0, False),
    ]
    cases = 0
    coefficients = 0
    max_scaled_error = 0.0
    singular_cases = 0
    vanished_source_cases = 0
    for positive, negative, out_positive, out_negative, make_kernel in configurations:
        for repetition in range(5):
            off_diagonal = quaternionic(positive, negative, rng)
            if make_kernel:
                off_diagonal[2:, :] = 0
            physical = np.block(
                [
                    [np.zeros((2 * positive, 2 * positive)), off_diagonal],
                    [-off_diagonal.conj().T, np.zeros((2 * negative, 2 * negative))],
                ]
            )
            charge = np.kron(np.diag([1] * positive + [-1] * negative), skew)
            source = np.zeros((2 * (out_positive + out_negative), len(physical)), dtype=complex)
            source[: 2 * out_positive, : 2 * positive] = quaternionic(out_positive, positive, rng)
            source[2 * out_positive :, 2 * positive :] = quaternionic(out_negative, negative, rng)
            assert np.linalg.norm((charge @ physical).T + charge @ physical) < 1e-12
            lifted_mass = charge @ source.conj().T @ source
            assert np.linalg.norm(lifted_mass.T + lifted_mass) < 1e-12
            monomials = []
            for degree in range(0, len(source) + 1, 2):
                for indices in itertools.combinations(range(len(source)), degree):
                    rows = source[list(indices)]
                    border = np.block(
                        [[charge @ physical, rows.T], [-rows, np.zeros((degree, degree))]]
                    )
                    monomials.append((degree, pfaffian(border) / pfaffian(charge)))
                    coefficients += 1
            for mass in (0.2, 0.7, 1.1):
                squared_norm = sum(mass**degree * abs(coefficient) ** 2 for degree, coefficient in monomials)
                positive_weight = pfaffian(charge @ (physical + mass * source.conj().T @ source)) / pfaffian(charge)
                scale = max(1.0, squared_norm, abs(positive_weight) ** 2)
                error = abs(squared_norm - positive_weight**2) / scale
                assert error < 1e-10, (positive, negative, mass, error)
                assert abs(positive_weight.imag) / max(1.0, abs(positive_weight)) < 1e-10
                assert positive_weight.real > -1e-10
                max_scaled_error = max(max_scaled_error, error)
                cases += 1
            if np.linalg.matrix_rank(physical, tol=1e-10) < len(physical):
                singular_cases += 1
            if max(abs(coefficient) for _, coefficient in monomials) < 1e-10:
                vanished_source_cases += 1
    return {
        "complete_block_mass_checks": cases,
        "all_monomial_coefficients_checked": coefficients,
        "singular_physical_blocks": singular_cases,
        "unsaturated_kernel_source_polynomials_zero": vanished_source_cases,
        "maximum_scaled_error": max_scaled_error,
        "tolerance": 1e-10,
    }


def normalization_countermodel() -> dict[str, str]:
    number = sp.Symbol("N", integer=True, positive=True)
    mass = sp.Symbol("t", positive=True)
    bad_weight = sp.exp(-2 * number) / 2
    good_weight = sp.exp(-2 * number) / 2
    partition = sp.simplify(bad_weight + good_weight)
    ratio = sp.simplify(
        (bad_weight * (1 + mass**2 * sp.exp(2 * number)) + good_weight * (1 + mass**2))
        / partition
    )
    assert sp.simplify(ratio - 1 - mass**2 * (sp.exp(2 * number) + 1) / 2) == 0
    return {
        "partition": str(partition),
        "bad_probability": str(sp.simplify(bad_weight / partition)),
        "probe_ratio": str(ratio),
        "scope": "Logical countermodel, not the native gauge regulator.",
    }


if __name__ == "__main__":
    report = {
        "status": "passed",
        "exact_checks": exact_checks(),
        "finite_block_checks": numerical_checks(),
        "normalization_countermodel": normalization_countermodel(),
        "scientific_scope": "Exact finite identities only; no uniform gauge-integral estimate.",
    }
    path = Path(__file__).with_name("full_source_mass_envelope_verification.json")
    path.write_text(json.dumps(report, indent=2) + "\n")
    print(json.dumps(report, indent=2))
