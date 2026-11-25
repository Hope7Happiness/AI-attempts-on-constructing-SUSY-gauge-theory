#!/usr/bin/env python3
"""Exact exterior-algebra checks; the uniform estimates have separate proofs."""
from fractions import Fraction as R
from pathlib import Path
import json
import sympy as sp


def rational(x):
    x = sp.Rational(x)
    return R(int(x.p), int(x.q))


def sign_product(left, right):
    if left & right:
        return 0
    inversions = 0
    bits = right
    while bits:
        bit = bits & -bits
        index = bit.bit_length() - 1
        inversions += (left >> (index + 1)).bit_count()
        bits -= bit
    return -1 if inversions % 2 else 1


def add(left, right, factor=R(1)):
    out = dict(left)
    for mask, value in right.items():
        out[mask] = out.get(mask, R(0)) + factor * value
        if not out[mask]:
            del out[mask]
    return out


def multiply(left, right):
    out = {}
    for a, av in left.items():
        for b, bv in right.items():
            sign = sign_product(a, b)
            if sign:
                key = a | b
                out[key] = out.get(key, R(0)) + sign * av * bv
    return {key: value for key, value in out.items() if value}


def derivative(poly, index):
    bit = 1 << index
    return {mask ^ bit: value * (-1 if (mask & (bit - 1)).bit_count() % 2 else 1)
            for mask, value in poly.items() if mask & bit}


def exponential_of_two_form(two_form):
    out = {0: R(1)}
    for mask, value in sorted(two_form.items()):
        assert mask.bit_count() == 2
        out = add(out, multiply(out, {mask: value}))
    return out


def matrix_two_form(matrix, offset=0, factor=R(-1)):
    assert matrix.T == -matrix
    return {(1 << (i + offset)) | (1 << (j + offset)): factor * rational(matrix[i, j])
            for i in range(matrix.rows) for j in range(i + 1, matrix.cols)
            if matrix[i, j]}


def integrate_first(poly, count, pfaffian_charge=R(1)):
    saturated = (1 << count) - 1
    orientation = R((-1)**(count // 2), 1) / pfaffian_charge
    return {mask >> count: orientation * value
            for mask, value in poly.items() if mask & saturated == saturated}


def integrate_indices(poly, indices):
    # Reorder the chosen variables to the left, retaining their ordered sign.
    chosen = tuple(indices)
    old_count = max([mask.bit_length() for mask in poly] + [max(chosen) + 1])
    rest = tuple(i for i in range(old_count) if i not in chosen)
    order = chosen + rest
    new_index = {old: new for new, old in enumerate(order)}
    reordered = {}
    for mask, value in poly.items():
        new_mask = 0
        sign = 1
        for old in range(old_count):
            if mask & (1 << old):
                bit = 1 << new_index[old]
                sign *= sign_product(new_mask, bit)
                new_mask |= bit
        reordered[new_mask] = sign * value
    return integrate_first(reordered, len(chosen))


def pfaffian(matrix):
    if matrix.rows == 0:
        return sp.Integer(1)
    return sum((-1)**(j + 1) * matrix[0, j]
               * pfaffian(matrix.extract([i for i in range(matrix.rows) if i not in (0, j)],
                                          [i for i in range(matrix.rows) if i not in (0, j)]))
               for j in range(1, matrix.rows))


def kernel_two_form(charge, source_indices, target_indices, covariance):
    forms = []
    for source, target in zip(source_indices, target_indices):
        forms.append({1 << target: R(1), 1 << source: R(-1)})
    out = {}
    for i in range(charge.rows):
        for j in range(i + 1, charge.cols):
            if charge[i, j]:
                out = add(out, multiply(forms[i], forms[j]),
                          -rational(charge[i, j]) / covariance)
    return out


def axial(poly, chirality, charge_inverse, contact):
    out = {}
    for i, sign in enumerate(chirality):
        current = multiply({1 << i: R(sign)}, poly)
        for j in range(len(chirality)):
            if charge_inverse[i, j]:
                current = add(current, derivative(poly, j),
                              contact * sign * rational(charge_inverse[i, j]))
        out = add(out, derivative(current, i))
    return out


def main():
    pair = sp.Matrix([[0, 1], [-1, 0]])
    charge = sp.diag(pair, pair)
    fine_charge = sp.diag(charge, charge)
    q = sp.Matrix.hstack(sp.eye(4) * sp.Rational(3, 5), sp.eye(4) * sp.Rational(4, 5))
    assert q * q.T == sp.eye(4)
    assert q * fine_charge.inv() * q.T == charge.inv()
    rows = sp.zeros(4, 8)
    for i, denominator in enumerate([2, 3, -5, 7]):
        rows[i, i] = 1
        rows[i, i + 4] = sp.Rational(1, denominator)
    source_checks = 0
    physical_checks = 0
    cases = []
    for bare in [sp.Rational(1, 7), sp.Integer(0), -sp.Rational(1, 31)]:
        physical = sp.diag(sp.eye(4) * bare, sp.eye(4))
        lifted = physical + q.T * q
        inverse = lifted.inv()
        assert fine_charge * lifted == -(fine_charge * lifted).T
        coarse = sp.eye(4) - q * inverse * q.T
        # y=sqrt(3)chi removes irrational coefficients. Its Berezin Jacobian
        # cancels exactly the physical factor 3^(-6Vc); the physical kernel
        # remains precision 3C, not precision C in the physical chi variable.
        forms = []
        for i in range(4):
            form = {1 << (8 + i): R(1)}
            for j in range(8):
                if q[i, j]:
                    form[1 << j] = -rational(q[i, j])
            forms.append(form)
        kernel = {}
        for i in range(4):
            for j in range(i + 1, 4):
                if charge[i, j]:
                    kernel = add(kernel, multiply(forms[i], forms[j]), -rational(charge[i, j]))
        action = matrix_two_form(fine_charge * physical)
        source = {}
        for j in range(4):
            for i in range(8):
                if rows[j, i]:
                    source[(1 << i) | (1 << (12 + j))] = -rational(rows[j, i])
        full = exponential_of_two_form(add(add(action, kernel), source))
        integrated = integrate_first(full, 8)

        expected_form = matrix_two_form(charge * coarse)
        mixed = rows * inverse * q.T
        for i in range(4):
            for j in range(4):
                if mixed[j, i]:
                    expected_form = add(expected_form,
                                        {(1 << i) | (1 << (4 + j)): -rational(mixed[j, i])})
        residual = rows * inverse * fine_charge.inv() * rows.T
        expected_form = add(expected_form, matrix_two_form(residual, 4))
        fine_factor = rational(pfaffian(fine_charge * lifted))
        expected = {mask: fine_factor * value for mask, value
                    in exponential_of_two_form(expected_form).items()}
        for mask in range(1 << 8):
            assert integrated.get(mask, 0) == expected.get(mask, 0), (bare, mask)
            source_checks += 1

        transported_physical = integrate_first(integrated, 4)
        direct_source = {}
        for j in range(4):
            for i in range(8):
                if rows[j, i]:
                    direct_source[(1 << i) | (1 << (8 + j))] = -rational(rows[j, i])
        direct_physical = integrate_first(exponential_of_two_form(add(action, direct_source)), 8)
        for mask in range(1 << 4):
            assert transported_physical.get(mask, 0) == direct_physical.get(mask, 0)
            physical_checks += 1
        if bare == 0:
            assert direct_physical.get(0, 0) == 0
            assert direct_physical.get(15, 0) != 0
        cases.append({"physical_scalar_block": str(bare),
                      "fine_pfaffian": str(fine_factor),
                      "physical_vacuum_coefficient": str(direct_physical.get(0, 0)),
                      "physical_four_source_coefficient": str(direct_physical.get(15, 0))})

    kernel = exponential_of_two_form(kernel_two_form(charge, range(4), range(4, 8), R(1)))
    chirality = [1, 1, -1, -1]
    axial_checks = 0
    for mask in range(16):
        fine = {mask: R(1)}
        transported = integrate_first(multiply(kernel, fine), 4)
        left = axial(transported, chirality, charge.inv(), R(1))
        right = integrate_first(multiply(kernel, axial(fine, chirality, charge.inv(), R(0))), 4)
        assert left == right, mask
        axial_checks += 1

    first = exponential_of_two_form(kernel_two_form(charge, range(4), range(4, 8), R(1)))
    second = {mask: 9 * value for mask, value in exponential_of_two_form(
        kernel_two_form(charge, range(4, 8), range(8, 12), R(3))).items()}
    composed = integrate_indices(multiply(first, second), range(4, 8))
    expected = {mask: 16 * value for mask, value in exponential_of_two_form(
        kernel_two_form(charge, range(4), range(4, 8), R(4))).items()}
    for mask in range(1 << 8):
        assert composed.get(mask, 0) == expected.get(mask, 0), mask

    contact = R(0)
    for step in range(1, 9):
        contact = R(1, 3) + contact / 3
        assert contact == (1 - R(1, 3**step)) / 2
    assert R(4, 3) < R(36, 25)
    assert R(1, 2) < R(9, 16)
    assert R(6, 5) + R(3, 4) == R(39, 20) < 2
    result = {
        "status": "passed", "arithmetic": "exact rational exterior algebra",
        "complete_coarse_source_coefficients_checked": source_checks,
        "physical_source_coefficients_checked": physical_checks,
        "axial_intertwining_basis_polynomials_checked": axial_checks,
        "two_step_kernel_coefficients_checked": 256,
        "contact_recursion_steps_checked": 8,
        "norm_radius_inequality_checked_exactly": True,
        "physical_coarse_rescaling": "y=sqrt(3)chi; full Berezin Jacobian retained",
        "cases": cases,
        "scope": "Finite Gaussian, source-sign, kernel-saturation and axial-composition identities; no analytic locality or continuum estimate is certified by this program.",
    }
    Path(__file__).with_name("exact_blocking_verification.json").write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
