"""Exact checks for the Wilson equation-contact distribution supplier.

The analytic cutoff/volume limit is proved in the adjacent note. This
program checks finite source identities and signs only. It uses an
independent exterior-algebra expansion and the existing complete Wilson
spin-color assembler. It performs no gauge integration.
"""
from __future__ import annotations

from fractions import Fraction
from importlib.util import module_from_spec, spec_from_file_location
from itertools import combinations
import json
from math import factorial
from pathlib import Path

import sympy as s


def add(left, right):
    out = dict(left)
    for mask, value in right.items():
        out[mask] = out.get(mask, 0) + value
        if not out[mask]:
            del out[mask]
    return out


def multiply(left, right):
    out = {}
    for a, av in left.items():
        for b, bv in right.items():
            if a & b:
                continue
            inversions = sum((b & ((1 << i)-1)).bit_count()
                             for i in range(a.bit_length()) if (a >> i) & 1)
            mask = a | b
            out[mask] = out.get(mask, 0) + (-1)**inversions * av * bv
            if not out[mask]:
                del out[mask]
    return out


def exponential(quadratic, variables):
    out = {0: Fraction(1)}
    power = {0: Fraction(1)}
    for degree in range(1, variables//2+1):
        power = multiply(power, quadratic)
        out = add(out, {mask: value / factorial(degree)
                        for mask, value in power.items()})
    return out


def rational(x):
    return Fraction(int(s.numer(x)), int(s.denom(x)))


def quadratic_form(matrix, offset=0):
    """Coefficient polynomial for one half z^T matrix z, matrix skew."""
    assert matrix == -matrix.T
    return {(1 << (offset+i)) | (1 << (offset+j)): rational(matrix[i, j])
            for i in range(matrix.rows) for j in range(i+1, matrix.cols)
            if matrix[i, j]}


def direct_integral(matrix, rows):
    """Expand the full negative-action integral, with tags before fields."""
    tags, fields = rows.rows, matrix.rows
    exponent = quadratic_form(-matrix, tags)
    for i in range(tags):
        for j in range(fields):
            if rows[i, j]:
                mask = (1 << i) | (1 << (tags+j))
                exponent[mask] = exponent.get(mask, 0) + rational(rows[i, j])
    whole = exponential(exponent, tags+fields)
    field_mask = ((1 << fields)-1) << tags
    return {mask ^ field_mask: value for mask, value in whole.items()
            if mask & field_mask == field_mask}


def contact_polynomial(equation_rows, ordinary_rows, charge, operator):
    mixed = equation_rows * charge.inv() * ordinary_rows.T
    ee = equation_rows * operator * charge.inv() * equation_rows.T
    k, ell = mixed.shape
    correction = exponential(quadratic_form(ee), k+ell)
    exponent = {}
    for i in range(k):
        for j in range(ell):
            if mixed[i, j]:
                exponent[(1 << i) | (1 << (k+j))] = -rational(mixed[i, j])
    return correction, exponential(exponent, k+ell), mixed


def direct_exterior_fixtures():
    records = []
    for fields, kind in ((4, "invertible"), (4, "rank_two"),
                         (4, "zero"), (6, "invertible")):
        charge = s.diag(*([s.Matrix([[0, 1], [-1, 0]])]*(fields//2)))
        matrix = s.zeros(fields)
        for i in range(fields):
            for j in range(i+1, fields):
                matrix[i, j] = (i+1)*(j+2) + (-1)**(i+j)
                matrix[j, i] = -matrix[i, j]
        if kind == "rank_two":
            matrix = s.zeros(fields)
            matrix[0, 1], matrix[1, 0] = 3, -3
        if kind == "zero":
            matrix = s.zeros(fields)
        operator = charge.inv()*matrix
        for k, ell in ((1, 1), (2, 2), (3, 3), (3, 1), (1, 3)):
            eq = s.Matrix(k, fields, lambda i,j: ((i+2)*(j+3)+i*j) % 7 - 3)
            ordinary = s.Matrix(ell, fields,
                                lambda i,j: ((i+4)*(j+1)+i+j*j) % 11 - 5)
            rows = (eq*operator).col_join(ordinary)
            raw = direct_integral(matrix, rows)
            correction, mixed_exponential, mixed = contact_polynomial(
                eq, ordinary, charge, operator)
            ordinary_only = direct_integral(matrix, ordinary)
            ordinary_shifted = {mask << k: value for mask, value in ordinary_only.items()}
            actual = multiply(correction, raw)
            expected = multiply(mixed_exponential, ordinary_shifted)
            assert actual == expected
            top = (1 << (k+ell))-1
            vacuum = direct_integral(matrix, s.zeros(0, fields)).get(0, 0)
            if k == ell:
                assert actual.get(top, 0) == ((-1)**(k*(k+1)//2)
                                              * rational(mixed.det()) * vacuum)
                assert ((-1)**(k*(2*k-1))) == (-1)**k
            if k > ell:
                assert actual.get(top, 0) == 0
            records.append({"field_dimension": fields, "matrix_kind": kind,
                            "equation_rows": k, "ordinary_rows": ell,
                            "all_tag_coefficients": True,
                            "nonzero_coefficients_after_subtraction": len(actual)})
    # A singular matrix with an explicitly nonzero ordinary saturation.
    charge = s.diag(s.Matrix([[0, 1], [-1, 0]]), s.Matrix([[0, 1], [-1, 0]]))
    matrix = s.zeros(4)
    matrix[0, 1], matrix[1, 0] = 3, -3
    eq = s.Matrix([[1, 0, 0, 0]])
    ordinary = s.Matrix([[0, 1, 0, 0], [0, 0, 1, 0], [0, 0, 0, 1]])
    operator = charge.inv()*matrix
    raw = direct_integral(matrix, (eq*operator).col_join(ordinary))
    correction, mixed_exponential, _ = contact_polynomial(eq, ordinary, charge, operator)
    out = multiply(correction, raw)
    assert direct_integral(matrix, s.zeros(0, 4)).get(0, 0) == 0
    assert out.get(15, 0) != 0
    # Reversing the mixed contact sign is rejected by this singular fixture.
    wrong_mixed = {mask: ((-1)**(mask.bit_count()//2))*value
                   for mask, value in mixed_exponential.items()}
    ordinary_shifted = {mask << 1: value for mask, value in
                        direct_integral(matrix, ordinary).items()}
    assert out != multiply(wrong_mixed, ordinary_shifted)
    return records, {"rank": 2, "vacuum": "0",
                     "one_equation_three_ordinary_coefficient": str(out[15]),
                     "wrong_mixed_sign_rejected": True}


def load_wilson_helper():
    path = Path(__file__).with_name("verify_majorana_saturation.py")
    spec = spec_from_file_location("original_wilson_saturation", path)
    module = module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def complete_wilson_fixtures():
    old = load_wilson_helper()
    rotations = [old.rotation(1, 1, 0, 0), old.rotation(1, 0, 1, 0),
                 old.rotation(1, 0, 0, 1)]
    assert rotations[0]*rotations[1] != rotations[1]*rotations[0]
    records = []
    negative_controls = 0
    for case in ("noncommuting_zero_mass", "noncommuting_positive_mass", "singular"):
        if case == "singular":
            matrix, charge = old.wilson([[s.eye(3)]*3 for _ in range(2)],
                [s.eye(3), old.rotation(0, 1, 0, 0)], [s.S.Zero]*2)
        else:
            mass = s.S.Zero if case.endswith("zero_mass") else s.Rational(1,2592)
            matrix, charge = old.wilson([rotations, list(reversed(rotations))],
                [rotations[0], rotations[1]], [mass]*2)
        operator = charge.inv()*matrix
        equation = s.Matrix(3, 24, lambda i,j: ((i+2)*(j+3)+i*j) % 7-3)
        ordinary = s.Matrix(3, 24, lambda i,j: ((i+4)*(j+1)+i+j*j) % 11-5)
        rows = (equation*operator).col_join(ordinary)
        charge_pf = old.pfaffian(charge)
        raw = {}
        for degree in range(0, 7, 2):
            for subset in combinations(range(6), degree):
                selected = rows.extract(subset, range(24))
                border = matrix.row_join(selected.T).col_join(
                    (-selected).row_join(s.zeros(degree)))
                value = (-1)**(degree//2)*old.pfaffian(border)/charge_pf
                if value:
                    raw[sum(1 << i for i in subset)] = s.cancel(value)
        ee = equation*operator*charge.inv()*equation.T
        # Source tags only; all 24 physical fields were integrated in each border.
        assert ee == -ee.T
        ee_polynomial = {(1 << i) | (1 << j): ee[i,j]
                         for i in range(3) for j in range(i+1,3) if ee[i,j]}
        correction = exponential(ee_polynomial, 6)
        out = multiply(correction, raw)
        mixed = equation*charge.inv()*ordinary.T
        vacuum = old.oriented(matrix, charge)
        assert s.cancel(out.get(63, 0) - (-1)**6*mixed.det()*vacuum) == 0
        # Every tag subword with more equations than ordinary fields vanishes.
        vanishing = 0
        for mask in range(64):
            if (mask & 7).bit_count() > (mask >> 3).bit_count():
                assert s.cancel(out.get(mask, 0)) == 0
                vanishing += 1
        if case != "singular":
            assert vacuum > 0
            # Forgetting the full operator-valued subtraction is detected.
            assert any(s.cancel(raw.get(mask, 0)-out.get(mask, 0)) != 0
                       for mask in range(64))
            negative_controls += 1
        else:
            assert vacuum == 0
            assert old.saturated(matrix, charge, {1}) == 1
        records.append({"case":case, "complete_majorana_dimension":24,
                        "source_coefficients_evaluated":32,
                        "excess_equation_coefficients_zero":vanishing,
                        "balanced_six_tag_identity":True,
                        "vacuum_sign": "zero" if vacuum == 0 else "positive"})
    return records, negative_controls


def main():
    exterior, singular = direct_exterior_fixtures()
    wilson, rejected = complete_wilson_fixtures()
    print(json.dumps({
        "scope":"Exact finite identities only; no gauge integral or continuum theorem computed.",
        "sympy_version":s.__version__,
        "direct_exterior_fixtures":exterior,
        "singular_saturated_source":singular,
        "complete_wilson_fixtures":wilson,
        "omitted_contact_controls_rejected":rejected,
        "physical_pair_scaling":"a^(3/2) a^(5/2) = a^4",
        "source_balanced_sign":"(-1)^(k(k+1)/2)",
        "physical_word_balanced_sign":"(-1)^(k(k-1)/2)",
        "passed":True,
    }, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
