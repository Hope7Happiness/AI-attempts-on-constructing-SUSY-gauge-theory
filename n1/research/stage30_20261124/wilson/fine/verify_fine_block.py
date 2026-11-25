#!/usr/bin/env python3
"""Exact finite certificates for the complete Wilson fine-block identities.

Checks a full 3^4 cell with noncommuting adjoint transports, every
forest telescoping identity and the coisometry, all source coefficients
in independent finite Gaussian examples including a physical zero,
Majorana spin signs, and the rational analytic-gap constants.
The analytic all-volume and all-order norm proofs remain in the notes.
"""

from collections import Counter
from functools import lru_cache
from itertools import combinations, permutations, product
import json

import numpy as np
import sympy as s


def pfaffian(matrix):
    assert matrix == -matrix.T

    @lru_cache(None)
    def visit(indices):
        if not indices:
            return s.Integer(1)
        first = indices[0]
        result = 0
        for position in range(1, len(indices)):
            other = indices[position]
            remainder = indices[1:position] + indices[position + 1:]
            result += (-1) ** (position + 1) * matrix[first, other] * visit(remainder)
        return s.simplify(result)

    return visit(tuple(range(matrix.rows)))


pauli = [
    s.Matrix([[0, 1], [1, 0]]),
    s.Matrix([[0, -s.I], [s.I, 0]]),
    s.diag(1, -1),
]
epsilon = s.Matrix([[0, 1], [-1, 0]])
zero2 = s.zeros(2)
gamma = [s.diag(1, 1, -1, -1)]
gamma += [
    zero2.row_join(s.I * p).col_join((-s.I * p).row_join(zero2))
    for p in pauli
]
charge = zero2.row_join(epsilon).col_join(epsilon.row_join(zero2))
assert charge.T == -charge
assert charge.det() == 1
for i, first in enumerate(gamma):
    assert first.H == first
    assert first.T * charge == -charge * first
    for j, second in enumerate(gamma):
        assert first * second + second * first == (2 if i == j else 0) * s.eye(4)
gamma5 = gamma[0] * gamma[1] * gamma[2] * gamma[3]
assert gamma5.T * charge == charge * gamma5

# Integral orthogonal adjoint matrices with determinant one.
rotations = []
for perm in permutations(range(3)):
    for signs in product((-1, 1), repeat=3):
        matrix = np.zeros((3, 3), dtype=np.int64)
        for row in range(3):
            matrix[row, perm[row]] = signs[row]
        if round(np.linalg.det(matrix)) == 1:
            rotations.append(matrix)
assert len(rotations) == 24
assert any(
    not np.array_equal(a @ b, b @ a)
    for a in rotations for b in rotations
)

cell = tuple(product(range(3), repeat=4))
site_index = {x: i for i, x in enumerate(cell)}
edge_transport = {
    (x, axis): rotations[(7 * site_index[x] + 5 * axis + 1) % 24]
    for x in cell for axis in range(4)
}
root = (0, 0, 0, 0)
path_counts = Counter()
raw_average = np.zeros((3, 3 * 81), dtype=np.int64)
max_depth = 0
for target in cell:
    position = root
    transport = np.eye(3, dtype=np.int64)
    coefficients = {}
    depth = 0
    for axis in range(4):
        for _ in range(target[axis]):
            end = list(position)
            end[axis] += 1
            end = tuple(end)
            edge = (position, axis)
            path_counts[edge] += 1
            next_transport = transport @ edge_transport[edge]
            coefficients[position] = coefficients.get(
                position, np.zeros((3, 3), dtype=np.int64)
            ) - transport
            coefficients[end] = coefficients.get(
                end, np.zeros((3, 3), dtype=np.int64)
            ) + next_transport
            position, transport = end, next_transport
            depth += 1
    max_depth = max(max_depth, depth)
    expected = {}
    expected[root] = -np.eye(3, dtype=np.int64)
    expected[target] = expected.get(
        target, np.zeros((3, 3), dtype=np.int64)
    ) + transport
    for x in coefficients.keys() | expected.keys():
        assert np.array_equal(
            coefficients.get(x, np.zeros((3, 3), dtype=np.int64)),
            expected.get(x, np.zeros((3, 3), dtype=np.int64)),
        )
    raw_average[:, 3 * site_index[target]:3 * site_index[target] + 3] = transport

assert max_depth == 8
assert max(path_counts.values()) <= 81
assert np.array_equal(raw_average @ raw_average.T, 81 * np.eye(3, dtype=np.int64))
raw_cell_form = raw_average.T @ raw_average
assert np.array_equal(raw_cell_form @ raw_cell_form, 81 * raw_cell_form)

# Independent exact finite Gaussian examples; the physical matrix can
# have a kernel, while the complete fine lifted matrix stays invertible.
cf = s.diag(epsilon, epsilon)
cc = epsilon
average = (s.Rational(3, 5) * s.eye(2)).row_join(
    s.Rational(4, 5) * s.eye(2)
)
assert average * average.T == s.eye(2)
assert average * cf.inv() * average.T == cc.inv()
rows = s.Matrix([
    [1, 2, 0, 1],
    [0, 1, 3, -1],
    [2, -1, 1, 0],
    [1, 0, -1, 2],
])
source_checks = 0
singular_source_checks = 0
physical_vacua = []
for mass in [s.Integer(1), s.Integer(0), -s.Rational(1, 10)]:
    physical = s.diag(mass, mass, 2, 2)
    lifted = physical + average.T * average
    assert all(lifted[:k, :k].det() > 0 for k in range(1, 5))
    inverse = lifted.inv()
    output = 3 * s.eye(2) - 3 * average * inverse * average.T
    fine_pf = pfaffian(cf * lifted)
    assert fine_pf > 0
    assert fine_pf**2 == lifted.det()
    physical_vacua.append(str(pfaffian(cf * physical)))
    for count in (0, 2, 4):
        for labels in combinations(range(4), count):
            tests = rows[list(labels), :] if labels else s.zeros(0, 4)
            direct = (cf * physical).row_join(tests.T).col_join(
                (-tests).row_join(s.zeros(count))
            )
            mixed = s.sqrt(3) * cc * average * inverse * cf.inv() * tests.T
            border = (cc * output).row_join(mixed).col_join(
                (-s.sqrt(3) * tests * inverse * average.T).row_join(
                    tests * inverse * cf.inv() * tests.T
                )
            )
            answer = s.simplify(fine_pf * pfaffian(border) / pfaffian(3 * cc))
            expected = pfaffian(direct)
            assert s.simplify(answer - expected) == 0
            source_checks += 1
            if mass == 0 and count > 0 and expected != 0:
                singular_source_checks += 1
    if mass == 0:
        assert output == s.zeros(2)
assert singular_source_checks > 0

M = s.Integer(2592)
radius = 1 / (1024 * M)
rate = 1 / (512 * M)
assert s.Rational(1, 1296) - s.Rational(1, 2592) == 1 / M
assert 8 * 81 == 648
assert s.Rational(1296, 10367) < s.Rational(1, 6)
perturbation = 8 * 2 * radius / (1 - 2 * radius)
perturbation += 32 * radius / (1 - 32 * radius)
assert perturbation <= 96 * radius == 3 / (32 * M)
weighted_change = 16 * rate / (1 - rate)
weighted_change += 16 * rate / (1 - 8 * rate)
assert weighted_change <= 64 * rate
assert 2 * M * 64 * rate == s.Rational(1, 4)
assert 12 * 82 / 2 == 492
assert s.Rational(144, 1152) == s.Rational(1, 8)

print(json.dumps({
    "status": "passed",
    "scope": "Exact finite identities only; analytic uniform estimates require the proof notes.",
    "full_cell_sites": 81,
    "adjoint_transport_group_size": 24,
    "noncommuting_transports": True,
    "forest_telescoping_identities": 81,
    "maximum_path_length": max_depth,
    "maximum_path_incidence": max(path_counts.values()),
    "coisometry_raw_gram": "81 times the 3-dimensional identity",
    "full_source_schur_checks": source_checks,
    "nonzero_saturated_coefficients_at_physical_zero": singular_source_checks,
    "physical_vacuum_pfaffians": physical_vacua,
    "fine_gap": "1/2592",
    "complex_chart_radius": str(radius),
    "locality_rate": str(rate),
    "analytic_neumann_bound": "1/8",
    "physical_retained_inverse_used": False,
}, indent=2))
