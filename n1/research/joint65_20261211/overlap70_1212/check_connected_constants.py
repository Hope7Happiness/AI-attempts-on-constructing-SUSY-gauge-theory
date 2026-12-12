#!/usr/bin/env python3
"""Exact independent tree enumeration and strengthened connected constants."""
from fractions import Fraction
from itertools import product
from math import comb, factorial
import json

counts = {"prufer_trees": 0, "incidence_sums": 0, "formal_coefficients": 0, "rational_bounds": 0, "negative_controls": 0}
for n in range(2, 9):
    total = 0
    for word in product(range(n), repeat=n - 2):
        degrees = [1] * n
        for vertex in word:
            degrees[vertex] += 1
        weight = 1
        for degree in degrees:
            weight *= factorial(degree)
        total += weight
        counts["prufer_trees"] += 1
    assert total == factorial(n - 2) * comb(3*n - 3, n - 2)
    vertex_rooted = Fraction(n * total, factorial(n))
    edge_rooted = Fraction((n - 1) * total, factorial(n))
    exact = Fraction(2*n - 1, n*(n - 1)) * comb(3*n - 3, n - 2)
    assert vertex_rooted + edge_rooted == exact
    counts["incidence_sums"] += 2

order = 24
def multiply(left, right):
    out = [Fraction(0) for _ in range(order + 1)]
    for i, x in enumerate(left):
        for j, y in enumerate(right[:order + 1 - i]):
            out[i + j] += x*y
    return out
def inverse_unit(poly):
    assert poly[0] == 1
    out = [Fraction(0) for _ in range(order + 1)]
    out[0] = 1
    for n in range(1, order + 1):
        out[n] = -sum(poly[j]*out[n-j] for j in range(1, n + 1))
    return out
unit = [Fraction(1)] + [Fraction(0)] * order
planted = [Fraction(0)] * (order + 1)
# Iteration gains one exact formal coefficient each time.
for _ in range(order):
    inverse = inverse_unit([unit[i] - planted[i] for i in range(order + 1)])
    squared = multiply(inverse, inverse)
    planted = [Fraction(0)] + squared[:-1]
square = multiply(planted, planted)
full = [planted[i] - square[i]/2 for i in range(order + 1)]
for n in range(1, order + 1):
    assert planted[n] == Fraction(comb(3*n - 2, n - 1), n)
    expected = 1 if n == 1 else Fraction(2*n - 1, n*(n - 1))*comb(3*n - 3, n - 2)
    assert full[n] == expected
    counts["formal_coefficients"] += 2
derivative = inverse_unit([unit[i] - 3*planted[i] for i in range(order + 1)])
for n in range(order):
    assert (n + 1)*full[n + 1] == derivative[n]
    counts["formal_coefficients"] += 1

assert Fraction(1, 16) < Fraction(1, 12)*(1 - Fraction(1, 12))**2
assert Fraction(1, 3)*(1 - Fraction(1, 3))**2 == Fraction(4, 27)
assert (1 - Fraction(1, 6))/(1 - Fraction(1, 3))**2 == Fraction(15, 8)
assert (1 - Fraction(1, 24))/(1 - Fraction(1, 12))**2 == Fraction(138, 121)
assert 1/(1 - 3*Fraction(1, 12)) == Fraction(4, 3)
assert 2*Fraction(138, 121) == Fraction(276, 121)
counts["rational_bounds"] += 6
assert full[2] == Fraction(3, 2) and full[2] != 1
counts["negative_controls"] += 1
for n in range(2, 9):
    omitted_path = Fraction(n, n*(n-1))*comb(3*n-3, n-2)
    assert omitted_path < full[n]
    counts["negative_controls"] += 1
print(json.dumps({"status": "passed", "counts": counts}, sort_keys=True))

