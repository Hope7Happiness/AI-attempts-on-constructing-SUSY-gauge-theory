#!/usr/bin/env python3
"""Exact checks for the full-density terminal curvature identity."""

from fractions import Fraction
import random


rng = random.Random(20261221)
checks = 0


def gaussian_moment(power):
    if power % 2:
        return Fraction(0)
    value = 1
    for odd in range(1, power, 2):
        value *= odd
    return Fraction(value)


def derivative(poly):
    return [Fraction(i) * poly[i] for i in range(1, len(poly))]


def add(left, right):
    out = [Fraction(0)] * max(len(left), len(right))
    for i, value in enumerate(left):
        out[i] += value
    for i, value in enumerate(right):
        out[i] += value
    while len(out) > 1 and out[-1] == 0:
        out.pop()
    return out


def scale(poly, factor):
    return [factor * value for value in poly]


def multiply(left, right):
    out = [Fraction(0)] * (len(left) + len(right) - 1)
    for i, a in enumerate(left):
        for j, b in enumerate(right):
            out[i + j] += a * b
    return out


def expected(poly):
    return sum((value * gaussian_moment(i)
                for i, value in enumerate(poly)), Fraction(0))


# For standard Gaussian rho, X=d/dx, d_X=-x, and (4) is
# E(2f'-xf)^2 = E[f^2+2(f')^2-2ff''].
for degree in range(101):
    f = [Fraction(0)] * degree + [Fraction(1)]
    fp = derivative(f)
    fpp = derivative(fp)
    xf = [Fraction(0)] + f
    lhs_poly = multiply(add(scale(fp, 2), scale(xf, -1)),
                        add(scale(fp, 2), scale(xf, -1)))
    rhs_poly = add(multiply(f, f), scale(multiply(fp, fp), 2))
    rhs_poly = add(rhs_poly, scale(multiply(f, fpp), -2))
    assert expected(lhs_poly) == expected(rhs_poly)
    checks += 1

for _ in range(5000):
    degree = rng.randint(0, 12)
    f = [Fraction(rng.randint(-20, 20), rng.randint(1, 20))
         for _ in range(degree + 1)]
    fp = derivative(f)
    fpp = derivative(fp)
    xf = [Fraction(0)] + f
    score = add(scale(fp, 2), scale(xf, -1))
    lhs = expected(multiply(score, score))
    rhs = expected(add(add(multiply(f, f),
                           scale(multiply(fp, fp), 2)),
                       scale(multiply(f, fpp), -2)))
    assert lhs == rhs
    assert lhs >= 0
    checks += 2

# Nonconstant one-dimensional fields test the acceleration cancellation:
# X=a(x)d/dx, d_X=a'-xa, K_X=(a')^2+a^2, Hess f(X,X)=a^2f''.
for _ in range(5000):
    f = [Fraction(rng.randint(-9, 9), rng.randint(1, 9))
         for _ in range(rng.randint(1, 8))]
    field = [Fraction(rng.randint(-9, 9), rng.randint(1, 9))
             for _ in range(rng.randint(1, 8))]
    fp = derivative(f)
    fpp = derivative(fp)
    field_prime = derivative(field)
    x_field = [Fraction(0)] + field
    divergence = add(field_prime, scale(x_field, -1))
    score = add(scale(multiply(field, fp), 2), multiply(f, divergence))
    lhs = expected(multiply(score, score))
    curvature = add(multiply(field_prime, field_prime),
                    multiply(field, field))
    rhs = expected(add(
        add(multiply(multiply(f, f), curvature),
            scale(multiply(multiply(field, field), multiply(fp, fp)), 2)),
        scale(multiply(multiply(multiply(f, field), field), fpp), -2)))
    assert lhs == rhs
    checks += 1


def inverse_2(matrix):
    a, b = matrix[0]
    c, d = matrix[1]
    det = a*d - b*c
    if det == 0:
        raise ZeroDivisionError
    return [[d/det, -b/det], [-c/det, a/det]]


def matrix_product(left, right):
    return [[sum((left[i][k] * right[k][j] for k in range(2)),
                 Fraction(0)) for j in range(2)] for i in range(2)]


def trace(matrix):
    return matrix[0][0] + matrix[1][1]


# Exact two-by-two verification of
# (log det L)''=Tr(L^-1 L''-L^-1 L' L^-1 L').
for _ in range(10000):
    while True:
        base = [[Fraction(rng.randint(-9, 9)) for _ in range(2)]
                for _ in range(2)]
        det0 = base[0][0]*base[1][1] - base[0][1]*base[1][0]
        if det0 != 0:
            break
    first = [[Fraction(rng.randint(-9, 9)) for _ in range(2)]
             for _ in range(2)]
    second = [[Fraction(rng.randint(-9, 9)) for _ in range(2)]
              for _ in range(2)]
    det1 = (first[0][0]*base[1][1] + base[0][0]*first[1][1]
            - first[0][1]*base[1][0] - base[0][1]*first[1][0])
    det2 = (second[0][0]*base[1][1]
            + 2*first[0][0]*first[1][1]
            + base[0][0]*second[1][1]
            - second[0][1]*base[1][0]
            - 2*first[0][1]*first[1][0]
            - base[0][1]*second[1][0])
    determinant_side = det2/det0 - (det1/det0)**2
    inv = inverse_2(base)
    trace_side = trace(matrix_product(inv, second))
    trace_side -= trace(matrix_product(matrix_product(matrix_product(
        inv, first), inv), first))
    assert determinant_side == trace_side
    checks += 1


# PR #702 threshold remains positive and decreases with the curvature budget.
for _ in range(5000):
    probability = Fraction(rng.randint(1, 1000), 1000)
    band = Fraction(rng.randint(1001, 5000), 1000)
    gap = Fraction(rng.randint(1, 1000), 1000)
    first_budget = Fraction(rng.randint(0, 10**6), 100)
    second_budget = first_budget + Fraction(rng.randint(1, 10**6), 100)
    dimension = 12 * 32**4
    first_denominator = 1 + (
        1 / band + float(2 * (first_budget + dimension / gap**2)
                         / probability) ** 0.5) ** 2
    second_denominator = 1 + (
        1 / band + float(2 * (second_budget + dimension / gap**2)
                         / probability) ** 0.5) ** 2
    assert 1 < first_denominator < second_denominator
    checks += 1

print(f"PASS {checks}")
