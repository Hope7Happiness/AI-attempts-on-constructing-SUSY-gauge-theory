#!/usr/bin/env python3
"""Exact finite identities used by the local source-bound proof.

This checks graph counts, tensor-Legendre evaluation, and rational constants.
It does not numerically certify the conditional-density or integrability theorem.
"""
from fractions import Fraction
from itertools import product
import json
from pathlib import Path


def add(left, right):
    result = [Fraction(0)] * max(len(left), len(right))
    for i, value in enumerate(left):
        result[i] += value
    for i, value in enumerate(right):
        result[i] += value
    return result


def scaled(poly, factor):
    return [factor * value for value in poly]


def legendre_polynomials(maximum):
    rows = [[Fraction(1)], [Fraction(0), Fraction(1)]]
    for degree in range(1, maximum):
        rows.append(scaled(add(
            scaled([Fraction(0)] + rows[degree], Fraction(2 * degree + 1)),
            scaled(rows[degree - 1], Fraction(-degree))), Fraction(1, degree + 1)))
    return rows[:maximum + 1]


def integral_on_unit_interval_symmetric(poly, extra_power=0):
    return sum((Fraction(2, degree + extra_power + 1) * value
                for degree, value in enumerate(poly)
                if (degree + extra_power) % 2 == 0), Fraction(0))


rows = legendre_polynomials(48)
kernel = [Fraction(0)]
for degree, poly in enumerate(rows):
    kernel = add(kernel, scaled(poly, Fraction(2 * degree + 1, 2) * poly[0]))
reproduction = []
for degree in range(49):
    actual = integral_on_unit_interval_symmetric(kernel, degree)
    expected = Fraction(int(degree == 0))
    assert actual == expected, (degree, actual, expected)
    reproduction.append(str(actual))
assert sum(2 * degree + 1 for degree in range(49)) == 49 ** 2

cube_checks = []
for side in (2, 3, 4):
    vertices = list(product(range(side), repeat=4))
    edges = []
    tree = []
    root_distances = {tuple([0] * 4): 0}
    for vertex in vertices:
        for axis in range(4):
            if vertex[axis] + 1 < side:
                target = list(vertex)
                target[axis] += 1
                edges.append((vertex, tuple(target)))
        if any(vertex):
            axis = next(index for index, value in enumerate(vertex) if value)
            parent = list(vertex)
            parent[axis] -= 1
            tree.append((tuple(parent), vertex))
            root_distances[vertex] = sum(vertex)
    assert len(tree) == len(vertices) - 1
    assert all(edge in edges for edge in tree)
    chord_count = len(edges) - len(tree)
    exponent = side ** 3 * (3 * side - 4)
    assert len(vertices) == side ** 4
    assert len(edges) == 4 * (side - 1) * side ** 3
    assert max(root_distances.values()) == 4 * (side - 1)
    assert chord_count == exponent + 1
    assert Fraction(64) * Fraction(9, 16) ** (exponent + 1) <= 1
    assert Fraction(1, 1024 * side ** 6) <= Fraction(1, 32 * (side - 1) * side ** 4)
    cube_checks.append({
        "side": side,
        "vertices": len(vertices),
        "internal_edges": len(edges),
        "tree_edges": len(tree),
        "independent_chords": chord_count,
        "haar_tail_exponent": exponent,
        "largest_tree_path": max(root_distances.values()),
        "inverse_tail_threshold": str(Fraction(1, 1024 * side ** 6)),
    })
assert 64 * 9 ** 8 < 16 ** 8
assert 1024 * 3 ** 6 == 746496

result = {
    "scope": "Finite exact identities only; analytic statements are proved in conditional_density_and_full_sources.md.",
    "arithmetic": "Python fractions.Fraction and integer arithmetic",
    "legendre_degree": 48,
    "reproduced_monomials": 49,
    "evaluation_results": reproduction,
    "one_dimensional_kernel_absolute_bound": "49^2/2 on [-1,1]",
    "tensor_kernel_absolute_bound": "49^6/(8 r^3)",
    "cube_checks": cube_checks,
    "twelve_output_source_degrees": [0, 2, 4, 6, 8, 10, 12],
    "three_cube_inverse_moments_used": [1, 2, 3, 4, 5, 6],
    "all_checks_passed": True,
}
output = Path(__file__).with_name("local_source_bounds_certificate.json")
output.write_text(json.dumps(result, indent=2) + "\n")
print(json.dumps({"all_checks_passed": True, "certificate": str(output),
                  "reproduced_monomials": 49, "cube_checks": len(cube_checks)}))
