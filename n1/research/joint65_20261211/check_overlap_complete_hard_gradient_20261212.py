#!/usr/bin/env python3
"""Exact finite controls; no Haar integration or joint-gap certification."""
import hashlib
import importlib.util
import itertools
import json
import sys
from collections import Counter
from fractions import Fraction as F
from pathlib import Path

import sympy as s

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
PINNED_INPUTS = {
    'original_collar_one_link_connected.md': '8b2132f418a0b53295e7be366fee384d103eea1a',
    'charge_fiber_connected_sources.md': 'f5a4cf0392eca196e9766f798e3dcbb265ecbb0c',
    'all_source_first_lift_envelope_check.py': '544ed6d9f78a37e6d56772f15bcbb805ded9e26a',
    'all_source_first_lift_envelope.md': '00c51c9ee871d9667cdcf42cfedfa35d1a6a4d99',
    'uv20_exact_blocking.md': 'f1c9be16f985bef85869c7c86f04981537aa3ca4',
}
for filename, expected in PINNED_INPUTS.items():
    data = (ROOT / 'n1/research/overlap_adjoint_20261205' / filename).read_bytes()
    actual = hashlib.sha1(b'blob ' + str(len(data)).encode() + b'\0' + data).hexdigest()
    assert actual == expected, 'Pinned input changed: ' + filename
INPUT = ROOT / 'n1/research/overlap_adjoint_20261205/all_source_first_lift_envelope_check.py'
spec = importlib.util.spec_from_file_location('pinned_hard_gradient_exterior', INPUT)
g = importlib.util.module_from_spec(spec)
sys.modules[spec.name] = g
spec.loader.exec_module(g)
counts = Counter()
counts['pinned source blobs'] = len(PINNED_INPUTS)


def check(group, condition):
    assert bool(condition), group
    counts[group] += 1


def transpose(a):
    return [list(row) for row in zip(*a)]


def product(a, b):
    return [[sum((a[i][k] * b[k][j] for k in range(len(b))), F(0))
             for j in range(len(b[0]))] for i in range(len(a))]


def scaled(a, t):
    return [[x * t for x in row] for row in a]


def summed(a, b):
    return [[x + y for x, y in zip(ar, br)] for ar, br in zip(a, b)]


def eye(n):
    return [[F(i == j) for j in range(n)] for i in range(n)]


def kron(a, b):
    return [[x * y for x in ar for y in br] for ar in a for br in b]


def inverse(a):
    n = len(a)
    rows = [list(row) + er for row, er in zip(a, eye(n))]
    for j in range(n):
        i = next(i for i in range(j, n) if rows[i][j])
        rows[i], rows[j] = rows[j], rows[i]
        v = rows[j][j]
        rows[j] = [x / v for x in rows[j]]
        for i in range(n):
            if i != j:
                v = rows[i][j]
                rows[i] = [x - v * y for x, y in zip(rows[i], rows[j])]
    return [row[n:] for row in rows]


# Full 24-coordinate physical hopping marks, every color tangent, both seams.
gamma = s.diag(1, 1, -1, -1)
chir = s.zeros(4)
for j in range(2):
    chir[j, j + 2] = chir[j + 2, j] = 1
color_marks = [s.Matrix([[0, 0, 0], [0, 0, -2], [0, 2, 0]]),
               s.Matrix([[0, 0, 2], [0, 0, 0], [-2, 0, 0]]),
               s.Matrix([[0, -2, 0], [2, 0, 0], [0, 0, 0]])]
for tangent in color_marks:
    left = -s.kronecker_product(chir * (s.eye(4) - gamma) / 2, tangent)
    right = -s.kronecker_product(chir * (s.eye(4) + gamma) / 2, tangent.T)
    mark = s.zeros(12).row_join(left).col_join(right.row_join(s.zeros(12)))
    for seam in (1, -1):
        marked = seam * mark
        check('full hopping marks', marked.shape == (24, 24))
        check('full hopping marks', marked.T == marked)
        check('full hopping marks', (marked.T * marked).eigenvals() == {s.Integer(0): 16, s.Integer(4): 8})
        check('full hopping marks', marked.rank() == 8)
    broken = mark.copy()
    broken[12:24, 0:12] = s.zeros(12)
    check('negative controls', broken != broken.T)


# Incidence counts preserve each original color/spin coordinate. The
# unrestricted sum is exactly 24; selecting hard links only decreases it.
for period in (3, 4, 6):
    sites = list(itertools.product(range(period), repeat=4))
    endpoint_count = Counter()
    for x in sites:
        for axis in range(4):
            y = tuple((q + (j == axis)) % period for j, q in enumerate(x))
            endpoint_count[x] += 3
            endpoint_count[y] += 3
    for x in sites:
        check('endpoint incidence', endpoint_count[x] == 24)
    vector_square = {x: F(1 + sum((j + 1) * q for j, q in enumerate(x)), 17)**2 for x in sites}
    check('common endpoint energy', sum(endpoint_count[x] * vector_square[x] for x in sites) == 24 * sum(vector_square.values()))
    check('negative controls', sum(endpoint_count[x] * vector_square[x] for x in sites) > sum(vector_square.values()))


# Exact full 8-fine/4-retained Gaussian matrix fixtures. They test algebra,
# not an original physical gauge distribution. No fixture source is dropped.
charge4 = kron(eye(2), [[F(0), F(1)], [F(-1), F(0)]])
charge8 = kron(eye(2), charge4)
q = kron([[F(3, 5), F(4, 5)]], eye(4))
check('complete source maps', product(q, transpose(q)) == eye(4))
row_left = scaled(product(charge8, transpose(q)), g.SQRT3)
row_map = [a + b for a, b in zip(row_left, eye(8))]


def full_source(inverse_matrix, derivative=False):
    retained = product(product(q, inverse_matrix), transpose(q))
    if derivative:
        retained = scaled(retained, -1)
    else:
        retained = summed(eye(4), scaled(retained, -1))
    retained = scaled(product(charge4, retained), 3)
    mixed = scaled(product(inverse_matrix, transpose(q)), g.SQRT3)
    contact = product(inverse_matrix, scaled(charge8, -1))
    out = [a + b for a, b in zip(retained, scaled(transpose(mixed), -1))] + [a + b for a, b in zip(mixed, contact)]
    return [[g.Qsqrt3.coerce(value) for value in row] for row in out]


fixture_matrices = []
for numerator in (1, 2, 3):
    l = kron([[F(3, 4), F(numerator, 32)], [F(numerator, 32), F(5, 6)]], eye(4))
    dl = kron([[F(2, 5), F(-1, 7)], [F(-1, 7), F(3, 8)]], eye(4))
    inv = inverse(l)
    dinv = scaled(product(product(inv, dl), inv), -1)
    check('marked inverse', product(l, inv) == eye(8))
    check('marked inverse', summed(product(l, dinv), product(dl, inv)) == [[F(0)] * 8 for _ in range(8)])
    check('charge symmetry', product(transpose(inv), charge8) == product(charge8, inv))
    complete = full_source(inv)
    derivative = full_source(dinv, True)
    congruence = product(product(transpose(row_map), product(dinv, scaled(charge8, -1))), row_map)
    for i in range(12):
        for j in range(12):
            check('every derivative source entry', derivative[i][j] == g.Qsqrt3.coerce(congruence[i][j]))
            check('complete skew symmetry', complete[i][j] == -complete[j][i])
    check('negative controls', any(derivative[i][j] for i in range(4) for j in range(4, 12)))
    fixture_matrices.append(complete)


def quadratic(matrix):
    return {(1 << i) | (1 << j): g.Qsqrt3.coerce(matrix[i][j])
            for i in range(len(matrix)) for j in range(i + 1, len(matrix)) if matrix[i][j]}


def exterior_log(polynomial, n):
    u = g.add(polynomial, {0: -g.ONE})
    power, total = {0: g.ONE}, {}
    for degree in range(1, n + 1):
        power = g.wedge(power, u)
        total = g.add(total, g.scale(power, F((-1)**(degree + 1), degree)))
    return total


a0, a1 = (quadratic(v) for v in fixture_matrices[:2])
mean = g.add(g.scale(a0, F(2, 3)), g.scale(a1, F(1, 3)))
mixture = g.add(g.scale(g.exterior_exp(a0, 12), F(2, 3)),
                g.scale(g.exterior_exp(a1, 12), F(1, 3)))
centered = g.add(g.scale(g.exterior_exp(g.add(a0, g.scale(mean, -1)), 12), F(2, 3)),
                 g.scale(g.exterior_exp(g.add(a1, g.scale(mean, -1)), 12), F(1, 3)))
connected = exterior_log(centered, 12)
direct = g.add(exterior_log(mixture, 12), g.scale(mean, -1))
for mask in range(1 << 12):
    check('every connected source coefficient', connected.get(mask, g.ZERO) == direct.get(mask, g.ZERO))
check('higher source degrees retained', any(mask.bit_count() >= 6 and v for mask, v in connected.items()))
check('saturated source retained', bool(mixture.get((1 << 12) - 1, g.ZERO)))
check('negative controls', connected != {mask: v for mask, v in connected.items() if mask.bit_count() <= 4})
check('constant history', exterior_log(g.exterior_exp(a0, 12), 12) == a0)


for claim in [4**2 * 24 / F(2) == 192,
              192 * 2**4 == 3072,
              F(3072, 4) == 768,
              192 * 156**4 == 113710252032,
              3072 * 156**4 == 1819364032512,
              F(6, 11) * F(1, 4)**2 == F(3, 88),
              1 / (1 - F(3, 88)) == F(88, 85),
              F(88, 85) * F(6, 11) * 768 == F(36864, 85)]:
    check('exact constants', claim)

proof = HERE / 'overlap_complete_hard_gradient_20261212.md'
output = {
    'status': 'PASS',
    'assertions': sum(counts.values()),
    'groups': dict(counts),
    'arithmetic': 'Exact rationals, Q(sqrt(3)), and exact symbolic integer matrices; no floating-point tests.',
    'proof_sha256': hashlib.sha256(proof.read_bytes()).hexdigest(),
    'checker_sha256': hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
    'inherited_exterior_git_blob': hashlib.sha1(b'blob ' + str(len(INPUT.read_bytes())).encode() + b'\0' + INPUT.read_bytes()).hexdigest(),
    'input_commit': 'bd90f3b276f005664e51824c187ce37bf34cb9d9',
    'pinned_inputs': PINNED_INPUTS,
    'scope': 'Complete marked hopping stencils, all-link incidence, every finite source-congruence entry and every twelve-tag centered-log coefficient. Does not prove the analytic uniformity, integrate Haar measure or establish a joint spectral gap.'
}
print(json.dumps(output, indent=2))
