#!/usr/bin/env python3
"""Exact complete-exterior-algebra checks for the Dec 7 Legendre theorem.

Finite fixtures are not SU(2) lattice simulations or analytic uniformity tests.
All arithmetic is rational complex; every exterior coefficient is retained.
"""
from fractions import Fraction as F
import json
import sympy as sp


ZERO = (F(0), F(0))
ONE = (F(1), F(0))
IMAG = (F(0), F(1))


def addq(a, b):
    return (a[0] + b[0], a[1] + b[1])


def mulq(a, b):
    return (a[0] * b[0] - a[1] * b[1], a[0] * b[1] + a[1] * b[0])


def negq(a):
    return (-a[0], -a[1])


def invq(a):
    norm = a[0] * a[0] + a[1] * a[1]
    assert norm
    return (a[0] / norm, -a[1] / norm)


def q(value):
    if isinstance(value, tuple):
        return value
    re, im = sp.expand(value).as_real_imag()
    return (F(int(sp.numer(re)), int(sp.denom(re))),
            F(int(sp.numer(im)), int(sp.denom(im))))


def scalar(value):
    value = q(value)
    return {} if value == ZERO else {0: value}


def basis(i):
    return {1 << i: ONE}


def add(*polys):
    out = {}
    for poly in polys:
        for mask, value in poly.items():
            new = addq(out.get(mask, ZERO), value)
            if new == ZERO:
                out.pop(mask, None)
            else:
                out[mask] = new
    return out


def scale(poly, value):
    value = q(value)
    if value == ZERO:
        return {}
    return {mask: mulq(coef, value) for mask, coef in poly.items()}


def sign_product(left, right):
    parity = 0
    while left:
        bit = left & -left
        parity ^= (right & (bit - 1)).bit_count() & 1
        left -= bit
    return -1 if parity else 1


def multiply(left, right):
    out = {}
    for lm, lv in left.items():
        for rm, rv in right.items():
            if lm & rm:
                continue
            value = mulq(lv, rv)
            if sign_product(lm, rm) < 0:
                value = negq(value)
            mask = lm | rm
            new = addq(out.get(mask, ZERO), value)
            if new == ZERO:
                out.pop(mask, None)
            else:
                out[mask] = new
    return out


def derivative(poly, i):
    out = {}
    bit = 1 << i
    for mask, value in poly.items():
        if mask & bit:
            out[mask ^ bit] = negq(value) if (mask & (bit - 1)).bit_count() % 2 else value
    return out


def substitute(poly, images):
    out = {}
    for mask, value in poly.items():
        word = scalar(value)
        for i, image in enumerate(images):
            if mask & (1 << i):
                word = multiply(word, image)
                if not word:
                    break
        out = add(out, word)
    return out


def exp_nilpotent(poly, n):
    assert not poly.get(0)
    out, power = scalar(1), scalar(1)
    factor = F(1)
    for k in range(1, n + 1):
        power = multiply(power, poly)
        if not power:
            break
        factor /= k
        out = add(out, scale(power, factor))
    return out


def log_unit(poly, n):
    assert poly.get(0) == ONE
    nilpotent = add(poly, scalar(-1))
    out, power = {}, scalar(1)
    for k in range(1, n + 1):
        power = multiply(power, nilpotent)
        if not power:
            break
        out = add(out, scale(power, F((-1) ** (k + 1), k)))
    return out


def bilinear(left, matrix, right):
    out = {}
    for i in range(len(left)):
        for j in range(len(right)):
            if matrix[i, j]:
                out = add(out, scale(multiply(left[i], right[j]), matrix[i, j]))
    return out


def matrix_apply(matrix, vector):
    return [add(*(scale(vector[j], matrix[i, j]) for j in range(matrix.cols)))
            for i in range(matrix.rows)]


def pfaffian(matrix):
    n = matrix.rows
    assert n % 2 == 0
    if n == 0:
        return sp.Integer(1)
    total = sp.Integer(0)
    for j in range(1, n):
        keep = [k for k in range(1, n) if k != j]
        total += (-1) ** (j + 1) * matrix[0, j] * pfaffian(matrix.extract(keep, keep))
    return sp.expand(total)


def full_source(matrix):
    n = matrix.rows
    assert matrix.T == -matrix
    out = {}
    for mask in range(1 << n):
        degree = mask.bit_count()
        if degree % 2:
            continue
        remain = [i for i in range(n) if not mask & (1 << i)]
        complement = ((1 << n) - 1) ^ mask
        sign = (-1) ** (degree * (degree - 1) // 2) * sign_product(mask, complement)
        coef = q(sign * pfaffian(matrix.extract(remain, remain)))
        if coef != ZERO:
            out[mask] = coef
    return out


def zero_matrix(matrix):
    return all(sp.simplify(x) == 0 for x in matrix)


def describe(value):
    return [str(value[0]), str(value[1])]


def verify_fixture(chiral_dimension, b, include_charged):
    n = 2 * chiral_dimension
    j = sp.Matrix([[0, 1], [-1, 0]])
    charge = sp.diag(*([j] * (n // 2)))
    chir = sp.diag(*([1] * chiral_dimension + [-1] * chiral_dimension))
    ident = sp.eye(n)
    swap = sp.zeros(n)
    for i in range(chiral_dimension):
        swap[i, i + chiral_dimension] = 1
        swap[i + chiral_dimension, i] = 1
    full = {}
    covariance_numerator = sp.zeros(n)
    weights = [sp.Rational(2, 5), sp.Rational(3, 5)] if not include_charged else [sp.Rational(2, 5), sp.Rational(2, 5)]
    for u, weight in zip([sp.Rational(1, 2), sp.Rational(3, 2)], weights):
        fine_covariance = ident + sp.I * u * swap
        overlap = fine_covariance.inv()
        assert zero_matrix(overlap + overlap.adjoint() - 2 * overlap.adjoint() * overlap)
        assert zero_matrix(overlap.adjoint() - chir * overlap * chir)
        assert zero_matrix(overlap.T * charge - charge * overlap)
        polynomial = full_source(charge * overlap)
        assert polynomial[0] == q(pfaffian(charge * overlap))
        direct_gaussian = scale(exp_nilpotent(scale(bilinear([basis(i) for i in range(n)], fine_covariance * charge.inv(), [basis(i) for i in range(n)]), sp.Rational(1, 2)), n), polynomial[0])
        assert direct_gaussian == polynomial
        full = add(full, scale(polynomial, weight))
        covariance_numerator += weight * pfaffian(charge * overlap) * fine_covariance
    charged_four = ZERO
    if include_charged:
        assert chiral_dimension == 4
        overlap = sp.diag(*([0] * 4 + [1] * 4))
        singular = full_source(charge * overlap)
        assert singular.get(0, ZERO) == ZERO
        assert all(mask.bit_count() >= 4 for mask in singular)
        assert singular.get(15) == ONE
        charged_four = mulq(q(sp.Rational(1, 5)), singular[15])
        full = add(full, scale(singular, sp.Rational(1, 5)))
    body = full[0]
    assert body[1] == 0 and body[0] > 0
    assert int(sp.sqrt(b)) ** 2 == b
    dilation = [scale(basis(i), sp.Rational(1, int(sp.sqrt(b)))) for i in range(n)]
    blocked = substitute(full, dilation)
    c = sp.Rational(b - 1, 2 * b)
    s = sp.Rational(b + 1, 2 * b)
    variables = [basis(i) for i in range(n)]
    noise = exp_nilpotent(scale(bilinear(variables, charge.inv(), variables), c / 2), n)
    blocked = multiply(noise, blocked)
    normalized = scale(blocked, invq(body))
    connected = log_unit(normalized, n)
    source_hessian = sp.zeros(n)
    for i in range(n):
        for k in range(n):
            value = derivative(derivative(connected, i), k).get(0, ZERO)
            source_hessian[i, k] = sp.Rational(value[0].numerator, value[0].denominator) + sp.I * sp.Rational(value[1].numerator, value[1].denominator)
    expected_covariance = c * ident + covariance_numerator / (sp.Rational(body[0].numerator, body[0].denominator) * b)
    assert zero_matrix(source_hessian - expected_covariance * charge.inv())
    assert zero_matrix(expected_covariance + expected_covariance.adjoint() - 2 * s * ident)
    assert zero_matrix(expected_covariance.adjoint() - chir * expected_covariance * chir)
    amputated = s * expected_covariance.inv()
    assert zero_matrix(amputated + amputated.adjoint() - 2 * amputated.adjoint() * amputated)
    assert zero_matrix(amputated.adjoint() - chir * amputated * chir)
    rotation = sp.I * chir
    rotated_sources = matrix_apply(rotation.T, variables)
    assert substitute(connected, rotated_sources) == add(connected, scale(bilinear(variables, charge.inv(), variables), -s))
    means = [derivative(connected, i) for i in range(n)]
    inverse_linear = source_hessian.inv()
    nonlinear = [add(means[i], scale(matrix_apply(source_hessian, variables)[i], -1)) for i in range(n)]
    inverse_map = matrix_apply(inverse_linear, variables)
    for _ in range(n // 2):
        residual = [add(variables[i], scale(substitute(nonlinear[i], inverse_map), -1)) for i in range(n)]
        inverse_map = matrix_apply(inverse_linear, residual)
    assert [substitute(mean, inverse_map) for mean in means] == variables
    assert [substitute(inverse, means) for inverse in inverse_map] == variables
    gamma = add(substitute(connected, inverse_map), scale(bilinear(inverse_map, ident, variables), -1))
    assert [derivative(gamma, i) for i in range(n)] == inverse_map
    gamma_quadratic = {mask: value for mask, value in gamma.items() if mask.bit_count() == 2}
    assert gamma_quadratic == scale(bilinear(variables, charge * expected_covariance.inv(), variables), sp.Rational(1, 2))
    transformed_mean = matrix_apply(rotation.inv(), [add(variables[i], scale(matrix_apply(charge.inv(), inverse_map)[i], -2 * s)) for i in range(n)])
    assert substitute(gamma, transformed_mean) == add(gamma, scale(bilinear(inverse_map, charge.inv(), inverse_map), s))
    twice = [substitute(item, transformed_mean) for item in transformed_mean]
    assert twice == [scale(item, -1) for item in variables]
    fourth = [substitute(item, twice) for item in twice]
    assert fourth == variables
    quartics = {mask: value for mask, value in connected.items() if mask.bit_count() == 4 and value != ZERO}
    assert quartics
    if include_charged:
        # The purely positive-chirality quartic is exactly the saturated summand.
        expected = mulq(charged_four, invq(body))
        expected = mulq(expected, q(sp.Rational(1, b ** 2)))
        assert connected.get(15) == expected
        assert gamma.get(15, ZERO) != ZERO
    return {"coordinates": n, "block_width": b,
            "charged_summand": include_charged,
            "source_coefficients": len(blocked),
            "connected_coefficients": len(connected),
            "legendre_coefficients": len(gamma),
            "connected_first_four_sources_quartic": describe(connected.get(15, ZERO)),
            "legendre_first_four_sources_quartic": describe(gamma.get(15, ZERO)),
            "all_identities": "passed"}


def main():
    fixtures = [verify_fixture(2, 1, False),
                verify_fixture(2, 9, False),
                verify_fixture(4, 1, True),
                verify_fixture(4, 9, True)]
    print(json.dumps({"arithmetic": "exact rational complex", "fixtures": fixtures,
                      "scope": "Complete finite exterior identities; no lattice-uniform bound is certified by these fixtures."}, indent=2))


if __name__ == "__main__":
    main()
