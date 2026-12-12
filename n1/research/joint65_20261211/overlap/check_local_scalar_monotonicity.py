#!/usr/bin/env python3
"""Exact finite checks for local_scalar_monotonicity.md.

The rational fixtures retain 12 coordinates at each of three sites.
They are algebraic controls, not admitted interacting gauge backgrounds.
All calculations use exact rational arithmetic; no Haar integral or
continuum/thermodynamic limit is computed by this checker.
"""
from __future__ import annotations

from itertools import combinations
import hashlib
import json
from pathlib import Path

import sympy as sp


HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]
counts: dict[str, int] = {}


def check(condition, group):
    assert bool(condition), group
    counts[group] = counts.get(group, 0) + 1


def equal(left, right):
    difference = left - right
    if isinstance(difference, sp.MatrixBase):
        return all(sp.cancel(entry) == 0 for entry in difference)
    return sp.cancel(difference) == 0


def pfaffian(matrix):
    """Full-matrix skew elimination, including orientation changes."""
    matrix = sp.MutableDenseMatrix(matrix)
    assert matrix.rows == matrix.cols and matrix.rows % 2 == 0
    assert matrix.T == -matrix
    result = sp.Integer(1)
    for k in range(0, matrix.rows, 2):
        pivot_column = next((j for j in range(k + 1, matrix.rows)
                             if matrix[k, j] != 0), None)
        if pivot_column is None:
            return sp.Integer(0)
        if pivot_column != k + 1:
            matrix.row_swap(k + 1, pivot_column)
            matrix.col_swap(k + 1, pivot_column)
            result = -result
        pivot = matrix[k, k + 1]
        result *= pivot
        for i in range(k + 2, matrix.rows):
            for j in range(i + 1, matrix.rows):
                matrix[i, j] = sp.cancel(matrix[i, j] - (
                    matrix[k, i] * matrix[k + 1, j]
                    - matrix[k, j] * matrix[k + 1, i]) / pivot)
                matrix[j, i] = -matrix[i, j]
    return sp.cancel(result)


def complete(site_matrix):
    """Full site-major 36-coordinate charge-compatible operator."""
    answer = sp.zeros(36)
    for i in range(3):
        for j in range(3):
            for pair in range(6):
                answer[12*i+2*pair, 12*j+2*pair] = site_matrix[i, j]
                answer[12*i+2*pair+1, 12*j+2*pair+1] = site_matrix[j, i]
    return answer


def local(profile):
    return sp.kronecker_product(sp.diag(*profile), sp.eye(12))


def positive_semidefinite(matrix, group):
    check(matrix == matrix.T, group)
    for size in range(1, matrix.rows + 1):
        for indices in combinations(range(matrix.rows), size):
            check(matrix.extract(indices, indices).det() >= 0, group)


def physical(site_matrix, mass):
    square_root = sp.diag(*(sp.sqrt(1-value) for value in mass))
    return sp.diag(*mass) + square_root * site_matrix * square_root


charge = sp.kronecker_product(sp.eye(18), sp.Matrix([[0, 1], [-1, 0]]))
check(charge.T == -charge, "full_charge_form")
check(charge.T * charge == sp.eye(36), "full_charge_form")
check(pfaffian(charge) == 1, "full_charge_form")

# Three-site rational rotations with and without massless zero modes.
first_rotation = sp.Matrix([[sp.Rational(3, 5), -sp.Rational(4, 5), 0],
                            [sp.Rational(4, 5), sp.Rational(3, 5), 0],
                            [0, 0, 1]])
second_rotation = sp.Matrix([[1, 0, 0],
                             [0, sp.Rational(5, 13), -sp.Rational(12, 13)],
                             [0, sp.Rational(12, 13), sp.Rational(5, 13)]])
singular_rotation = sp.Matrix([[-7, 4, 4], [4, -1, 8], [4, 8, -1]]) / 9
rotations = [first_rotation * second_rotation, singular_rotation]
site_operators = [(sp.eye(3) + rotation) / 2 for rotation in rotations]
profiles = [(sp.Rational(1, 5), sp.Rational(2, 7), sp.Rational(3, 8)),
            (sp.Integer(1), sp.Integer(3), sp.Integer(8)),
            (sp.Rational(1, 101), sp.Integer(7), sp.Rational(2, 3))]
increments = [(0, 0, 0), (1, 0, 0), (0, sp.Rational(1, 4), 0),
              (0, 0, 2), (sp.Rational(1, 3), 2, sp.Rational(3, 5))]

for rotation, operator in zip(rotations, site_operators):
    check(rotation.T * rotation == sp.eye(3), "half_overlap_circle")
    check(operator.T * operator == (operator+operator.T)/2,
          "half_overlap_circle")
    complement = sp.eye(3) - operator
    check(complement.T * complement == (complement+complement.T)/2,
          "half_overlap_circle")
    full_operator = complete(operator)
    full_rotation = complete(rotation)
    check(full_rotation.T * full_rotation == sp.eye(36), "complete_fixture")
    check(full_operator.T * charge == charge * full_operator, "complete_fixture")
    check((charge * full_operator).T == -charge * full_operator, "complete_fixture")
    check(pfaffian(charge * full_operator) == operator.det()**6,
          "full_pfaffian_vs_site_determinant")
    for profile in profiles:
        scalar = sp.diag(*profile)
        shifted = operator + scalar
        weight_inverse = (sp.eye(3) + scalar).inv()
        right = complement.T * (sp.eye(3)-weight_inverse) * complement
        left = (shifted+shifted.T)/2 - shifted.T * weight_inverse * shifted
        check(equal(left, right), "noncommuting_firm_identity")
        check(operator * scalar != scalar * operator, "noncommuting_control")
        inverse = shifted.inv()
        inverse_left = (inverse+inverse.T)/2 - weight_inverse
        inverse_right = inverse.T * right * inverse
        check(equal(inverse_left, inverse_right), "inverse_identity")
        positive_semidefinite(inverse_left, "exact_all_principal_minors")
        full_shifted = full_operator + local(profile)
        check(full_shifted.T * charge == charge * full_shifted,
              "local_charge_compatibility")
        check(pfaffian(charge * full_shifted) == shifted.det()**6,
              "full_pfaffian_vs_site_determinant")
        check(shifted.det()**6 > 0, "positive_orientation")
        for increment in increments:
            increment_matrix = sp.diag(*increment)
            product = sp.prod(((1+profile[i]+increment[i])/(1+profile[i]))**6
                              for i in range(3))
            check((shifted+increment_matrix).det()**6 >= shifted.det()**6*product,
                  "additive_product_lower_bound")
            # This is the complete twelve-coordinate trace divided by two.
            exact_derivative = 6 * sp.trace(inverse * increment_matrix)
            lower_derivative = 6 * sum(increment[i]/(1+profile[i]) for i in range(3))
            check(exact_derivative >= lower_derivative, "log_derivative_lower_bound")

# Failing controls ensure the varying mass is not commuted through D.
operator = site_operators[0]
scalar = sp.diag(1, 3, 8)
weight_inverse = (sp.eye(3)+scalar).inv()
correct_inverse_gap = ((operator+scalar).inv()+(operator.T+scalar).inv())/2-weight_inverse
wrong_inverse_gap = (operator+scalar).inv() * (sp.eye(3)-operator.T) * (
    sp.eye(3)-weight_inverse) * (sp.eye(3)-operator) * (operator.T+scalar).inv()
check(not equal(correct_inverse_gap, wrong_inverse_gap), "ordered_product_negative_control")

# The physical profiles have rational square roots, and vary independently.
additive_profile = (sp.Integer(0), sp.Integer(3), sp.Integer(8))
larger_additive_profile = (sp.Integer(3), sp.Integer(8), sp.Integer(15))
mass = tuple(value/(1+value) for value in additive_profile)
larger_mass = tuple(value/(1+value) for value in larger_additive_profile)
for operator in site_operators:
    root = sp.diag(*(1/sp.sqrt(1+value) for value in additive_profile))
    physical_operator = physical(operator, mass)
    check(equal(physical_operator, root * (operator+sp.diag(*additive_profile)) * root),
          "full_symmetric_physical_congruence")
    check(physical_operator != sp.diag(*mass)+(sp.eye(3)-sp.diag(*mass))*operator,
          "one_sided_mass_negative_control")
    full_physical = complete(physical_operator)
    full_root = local(tuple(root[i, i] for i in range(3)))
    check(full_physical == full_root * (complete(operator)+local(additive_profile)) * full_root,
          "full_symmetric_physical_congruence")
    pf = pfaffian(charge * full_physical)
    check(pf == physical_operator.det()**6, "full_physical_pfaffian")
    check(pf == sp.prod((1+value)**(-6) for value in additive_profile)
          * (operator+sp.diag(*additive_profile)).det()**6,
          "physical_berezin_factor")
    check(physical(operator, larger_mass).det()**6 >= pf >= 0,
          "physical_local_monotonicity")
    for constant_mass in [0, sp.Rational(1, 4), sp.Rational(3, 4), 1]:
        check(equal(physical(operator, (constant_mass,)*3),
                    constant_mass*sp.eye(3)+(1-constant_mass)*operator),
              "original_homogeneous_normalization")
    endpoint_mass = (sp.Integer(1), sp.Integer(0), sp.Rational(3, 4))
    previous_mass = (sp.Rational(3, 4), sp.Integer(0), sp.Rational(3, 4))
    check(physical(operator, endpoint_mass).det()**6
          >= physical(operator, previous_mass).det()**6 >= 0,
          "physical_vacuum_endpoints")
    check(physical(operator, (1, 1, 1)) == sp.eye(3), "physical_vacuum_endpoints")

# Exact singular regularization, without dividing by its zero vacuum.
epsilon = sp.symbols("epsilon", nonnegative=True)
operator = site_operators[1]
check(operator.det() == 0, "singular_vacuum")
regularized_pf = sp.expand((operator+epsilon*sp.eye(3)).det()**6)
check(regularized_pf.subs(epsilon, 0) == 0, "singular_vacuum")
check(all(coefficient >= 0 for coefficient in sp.Poly(regularized_pf, epsilon).all_coeffs()),
      "singular_regularization")
for increment in increments:
    increment_matrix = sp.diag(*increment)
    regularized_lhs = sp.expand((operator+epsilon*sp.eye(3)+increment_matrix).det()**6)
    regularized_rhs = regularized_pf * sp.prod(
        ((1+epsilon+increment[i])/(1+epsilon))**6 for i in range(3))
    check(sp.limit(regularized_lhs-regularized_rhs, epsilon, 0, dir="+") >= 0,
          "singular_limit_without_vacuum_division")

# Full raw source congruence: equality of Pfaffian and complete covariance
# determines every coefficient of the finite Gaussian source polynomial.
operator = site_operators[0]
profile = (sp.Integer(3), sp.Integer(8), sp.Integer(15))
mass = tuple(value/(1+value) for value in profile)
full_operator = complete(operator)
full_mass = local(mass)
full_additive = full_operator + local(profile)
full_physical = complete(physical(operator, mass))
source_scale = local(tuple(sp.sqrt(1+value) for value in profile))
additive_inverse = (charge * full_additive).inv(try_block_diag=True)
physical_inverse = (charge * full_physical).inv(try_block_diag=True)
check(equal(physical_inverse, source_scale * additive_inverse * source_scale),
      "complete_raw_source_covariance")
check(pfaffian(charge * full_physical) == sp.prod((1+value)**(-6) for value in profile)
      * pfaffian(charge * full_additive), "complete_raw_source_prefactor")
check(not equal(physical_inverse, additive_inverse), "omitted_source_scaling_control")

# Keep both full 36-coordinate fields in the exact doubled source identity.
doubled = sp.BlockMatrix([
    [charge*(full_operator+full_mass), charge*full_mass],
    [charge*full_mass, charge*(full_mass-sp.eye(36))]
]).as_explicit()
check(doubled.T == -doubled, "complete_doubled_source_law")
summed_source = sp.Matrix.hstack(sp.eye(36), sp.eye(36))
doubled_covariance = summed_source * doubled.inv(try_block_diag=True) * summed_source.T
contact = -charge.inv() * source_scale**2
rescaled_physical_covariance = source_scale * physical_inverse * source_scale
check(equal(doubled_covariance, contact+rescaled_physical_covariance),
      "complete_doubled_source_law")
check(pfaffian(doubled)/pfaffian(-charge) == pfaffian(charge*full_physical),
      "complete_doubled_source_law")
check(not equal(doubled_covariance, rescaled_physical_covariance),
      "omitted_pair_contact_control")

# At each site the full additive polynomial reaches degree six.  Its full
# three-site saturated coefficient is one in the original Pf(C)=1 orientation.
local_marks = sp.symbols("local_mark_0:3")
local_polynomial = sp.Poly(sp.expand((operator+sp.diag(*local_marks)).det()**6), *local_marks)
for mark in local_marks:
    check(local_polynomial.degree(mark) == 6, "complete_site_saturation")
check(local_polynomial.coeff_monomial(local_marks[0]**6*local_marks[1]**6*local_marks[2]**6) == 1,
      "complete_site_saturation")


def hashes(path):
    data = path.read_bytes()
    return {"path": str(path.relative_to(ROOT)), "bytes": len(data),
            "sha256": hashlib.sha256(data).hexdigest(),
            "git_blob": hashlib.sha1(b"blob "+str(len(data)).encode()+b"\0"+data).hexdigest()}


receipt = {
    "author": "ChatGPT GPT-6 Astra Pro /root/overlap_research under Li Botao",
    "input_main": "9190bc865d835b542d7673c72288c693a22b77cb",
    "command": "python -I -B n1/research/joint65_20261211/overlap/check_local_scalar_monotonicity.py",
    "arithmetic": "SymPy exact rational and polynomial arithmetic; no floating-point values",
    "files": [hashes(HERE/"local_scalar_monotonicity.md"), hashes(Path(__file__).resolve())],
    "inputs": [hashes(ROOT/"n1/research/overlap_adjoint_20261205/local_mass_spurion_full_sources.md"),
               hashes(ROOT/"n1/research/overlap_adjoint_20261205/spectral_mass.md")],
    "checks": counts,
    "total_assertions": sum(counts.values()),
    "status": "passed",
    "scope": "Finite complete 36-coordinate algebraic controls, and complete 72-coordinate doubled-source law. The analytic inequalities require the proof and separate review; no interacting gauge integral, physical-source upper bound, critical trajectory or score certification."
}
(HERE/"local_scalar_monotonicity_checks.json").write_text(json.dumps(receipt, indent=2)+"\n")
print(json.dumps(receipt, indent=2))
