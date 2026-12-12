#!/usr/bin/env python3
"""Exact finite controls for inherited_lift_real_responses.md.

These algebraic matrices are not an interacting gauge configuration.
No numerical matrix inversion, Haar integration, or limit is performed.
"""
from __future__ import annotations

import hashlib
import json
from pathlib import Path

import sympy as sp


HERE = Path(__file__).resolve().parent
z, w, q = sp.symbols("z w q")
ORDER = 4
indices = [(a, b) for a in range(ORDER + 1) for b in range(ORDER + 1 - a)]
counts: dict[str, int] = {}


def check(condition, group):
    assert condition, group
    counts[group] = counts.get(group, 0) + 1


def equal(a, b):
    if isinstance(a, sp.MatrixBase):
        return all(sp.cancel(v) == 0 for v in a - b)
    return sp.cancel(a - b) == 0


def polynomial(expr):
    return {key: value for key, value in sp.Poly(sp.expand(expr), z, w).terms()
            if sum(key) <= ORDER}


def matrix_polynomial(matrix):
    answer = {key: sp.zeros(*matrix.shape) for key in indices}
    for i in range(matrix.rows):
        for j in range(matrix.cols):
            for key, value in polynomial(matrix[i, j]).items():
                answer[key][i, j] = value
    return answer


def product(left, right):
    sample = next(iter(left.values())) * next(iter(right.values()))
    zero = sp.zeros(*sample.shape) if isinstance(sample, sp.MatrixBase) else sp.Integer(0)
    answer = {key: zero.copy() if isinstance(zero, sp.MatrixBase) else zero for key in indices}
    for (a, b), av in left.items():
        for (c, d), bv in right.items():
            if a + b + c + d <= ORDER:
                answer[a + c, b + d] += av * bv
    return answer


def scalar_inverse(series):
    # Coefficient division, independent of the matrix Neumann calculation.
    answer = {(0, 0): 1 / series[(0, 0)]}
    for key in sorted(indices, key=lambda x: (sum(x), x)):
        if key == (0, 0):
            continue
        total = 0
        for (a, b), value in series.items():
            if (a, b) != (0, 0) and a <= key[0] and b <= key[1]:
                total += value * answer.get((key[0] - a, key[1] - b), 0)
        answer[key] = -total / series[(0, 0)]
    return answer


def add_scaled(target, source, factor):
    for key in indices:
        target[key] += factor * source.get(key, 0)


# Complete nonnormal matrix with genuinely noncommuting derivative vertices.
A0 = sp.Matrix([[3, 1, 0], [-1, 2, 1], [0, -1, 4]])
Az = sp.Matrix([[0, 1, 1], [2, 1, 0], [1, -1, 1]])
Aw = sp.Matrix([[1, -1, 0], [0, 0, 2], [1, 1, -1]])
Azw = sp.Matrix([[1, 0, 2], [0, -1, 0], [1, 0, 1]])
Azz = sp.Matrix([[0, 1, 0], [1, 0, -1], [0, -1, 1]])
A = A0 + z * Az + w * Aw + z * w * Azw + z**2 * Azz
check(A0 * A0.T != A0.T * A0, "nonnormal_and_noncommuting_controls")
check(Az * Aw != Aw * Az, "nonnormal_and_noncommuting_controls")
check(A0 + A0.T == sp.diag(6, 4, 8), "nonnormal_and_noncommuting_controls")

G0 = A0.inv()
matrix_input = matrix_polynomial(A)
positive = dict(matrix_input)
positive[0, 0] = sp.zeros(3)
base_inverse = {key: G0 if key == (0, 0) else sp.zeros(3) for key in indices}
identity = {key: sp.eye(3) if key == (0, 0) else sp.zeros(3) for key in indices}
inverse = {key: sp.zeros(3) for key in indices}
power = identity
for j in range(ORDER + 1):
    add_scaled(inverse, product(power, base_inverse), (-1)**j)
    power = product(power, product(base_inverse, positive))

# Independent reference: exact adjugate multiplied by scalar coefficient division.
adjugate = matrix_polynomial(A.adjugate())
determinant = polynomial(A.det())
inverse_reference = product(adjugate, scalar_inverse(determinant))
left_product = product(matrix_input, inverse)
right_product = product(inverse, matrix_input)
for key in indices:
    check(equal(inverse[key], inverse_reference[key]), "inverse_vs_adjugate_all_real_jets")
    check(equal(left_product[key], identity[key]), "two_sided_inverse_jets")
    check(equal(right_product[key], identity[key]), "two_sided_inverse_jets")

ordered_first = G0 * Az * G0 * Aw * G0
ordered_second = G0 * Aw * G0 * Az * G0
second_matrix = G0 * Azw * G0
mixed = ordered_first + ordered_second - second_matrix
check(equal(inverse[1, 1], mixed), "mixed_second_derivative")
check(equal(inverse[1, 0], -G0 * Az * G0), "mixed_second_derivative")
check(equal(2 * inverse[2, 0], 2 * G0 * Az * G0 * Az * G0 - 2 * G0 * Azz * G0), "mixed_second_derivative")
check(ordered_first != ordered_second, "missing_term_negative_controls")
check(second_matrix != sp.zeros(3), "missing_term_negative_controls")
check(not equal(inverse[1, 1], ordered_first + ordered_second), "missing_term_negative_controls")
check(not equal(inverse[1, 1], ordered_first - second_matrix), "missing_term_negative_controls")

# Full 24-coordinate Majorana fixture, with unitary skew charge form.
# Its two charge-paired 12-coordinate blocks retain the complete multiplicity.
A12 = sp.kronecker_product(A, sp.eye(4))
C = sp.BlockMatrix([[sp.zeros(12), sp.eye(12)], [-sp.eye(12), sp.zeros(12)]]).as_explicit()
L = sp.diag(A12, A12.T)
check(C.T == -C, "complete_charge_compatible_fixture")
check(C.T * C == sp.eye(24), "complete_charge_compatible_fixture")
check(L.T * C == C * L, "complete_charge_compatible_fixture")
check((C * L).T == -(C * L), "complete_charge_compatible_fixture")
check((-1)**(12 * 11 // 2) == 1, "complete_charge_compatible_fixture")
# Pf([[0,A12^T],[-A12,0]]) = det(A12) = det(A)^4.

matrix_log = {key: sp.zeros(3) for key in indices}
perturbation = product(base_inverse, positive)
power = identity
for j in range(1, ORDER + 1):
    power = product(power, perturbation)
    add_scaled(matrix_log, power, sp.Rational((-1)**(j + 1), j))

scalar_perturbation = {key: determinant.get(key, 0) / determinant[0, 0] for key in indices}
scalar_perturbation[0, 0] = 0
scalar_log = {key: sp.Integer(0) for key in indices}
scalar_power = {key: sp.Integer(key == (0, 0)) for key in indices}
for j in range(1, ORDER + 1):
    scalar_power = product(scalar_power, scalar_perturbation)
    add_scaled(scalar_log, scalar_power, sp.Rational((-1)**(j + 1), j))
for key in indices:
    check(equal(4 * sp.trace(matrix_log[key]), 4 * scalar_log[key]), "pfaffian_log_vs_full_determinant_jets")
check(equal(4 * scalar_log[1, 0], 4 * sp.trace(G0 * Az)), "pfaffian_first_and_second_response")
check(equal(4 * scalar_log[1, 1], 4 * sp.trace(G0 * Azw - G0 * Az * G0 * Aw)), "pfaffian_first_and_second_response")
check(not equal(4 * scalar_log[1, 1], -4 * sp.trace(G0 * Az * G0 * Aw)), "missing_term_negative_controls")

# Every integer coefficient of the three exact spatial generating functions.
numerator4 = 1 + 76*q + 230*q**2 + 76*q**3 + q**4
numerator8 = 1 + 6552*q + 331612*q**2 + 2485288*q**3 + 4675014*q**4 + 2485288*q**5 + 331612*q**6 + 6552*q**7 + q**8
derivative_numerator = 81*q + 764*q**2 + 918*q**3 + 156*q**4 + q**5
check(equal(q * sp.diff(numerator4 / (1-q)**5, q), derivative_numerator / (1-q)**6), "exact_spatial_generating_functions")
for degree, numerator in [(4, numerator4), (8, numerator8)]:
    for n in range(2 * degree + 4):
        coefficient = sum((-1)**j * sp.binomial(degree + 1, j) * (2*(n-j)+1)**degree
                          for j in range(min(n, degree + 1) + 1))
        check(coefficient == sp.expand(numerator).coeff(q, n), "exact_spatial_generating_functions")

# Exact constants and the geometric-root sum used in (17)--(20).
check(sp.Rational(3, 47029248) == sp.Rational(1, 15676416), "inverse_and_root_constants")
check(2 * 15676416 == 31352832, "inverse_and_root_constants")
check(sp.Rational(1, 1) / (1-sp.Rational(1,2)) == 2, "inverse_and_root_constants")
check(sp.Rational(1, 1) / (1-sp.Rational(1,2))**2 == 4, "inverse_and_root_constants")
check(sp.Rational(12,2) * 2 == 12, "inverse_and_root_constants")


def hashes(path):
    data = path.read_bytes()
    return {"path": path.name, "bytes": len(data),
            "sha256": hashlib.sha256(data).hexdigest(),
            "git_blob": hashlib.sha1(b"blob " + str(len(data)).encode() + b"\0" + data).hexdigest()}


receipt = {
    "schema_version": 1,
    "status": "passed",
    "exact_assertions": sum(counts.values()),
    "checks": counts,
    "input_main": "9190bc865d835b542d7673c72288c693a22b77cb",
    "additional_input": {"pull_request": 434, "commit": "717cb1e86cf19a9c4639850132b36b4a25331d2b",
                         "proof_blob": "cde935b80c4a3f406d45f17143532f1c40fe3999"},
    "jet_order": ORDER,
    "real_marks": ["z", "w"],
    "full_majorana_coordinates": 24,
    "command": "python -I -B n1/research/joint65_20261211/overlap/check_inherited_lift_real_responses.py",
    "files": [hashes(HERE / "inherited_lift_real_responses.md"), hashes(Path(__file__).resolve())],
    "scope": "Exact finite rational algebra only; no physical Haar integral, analytic uniformity, next-input closure, or score certification.",
}
(HERE / "inherited_lift_real_responses_checks.json").write_text(json.dumps(receipt, indent=2) + "\n")
print(json.dumps(receipt, indent=2))
