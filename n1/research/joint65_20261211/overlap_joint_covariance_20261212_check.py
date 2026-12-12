#!/usr/bin/env python3
"""Exact checks for the full signed hard-fiber curl and Haar-frame quartic.

Finite geometry, rational exterior algebra and group moments only.  This
does not numerically prove the analytic Laplace limit or a finite-beta gap.
"""
from collections import Counter
from fractions import Fraction
from itertools import combinations, permutations, product
import hashlib
import json
from pathlib import Path


def is_free(edge):
    position, direction = edge
    local = tuple(x % 3 for x in position)
    tree = local[direction] < 2 and not any(local[direction + 1:])
    solved = local[direction] == 2 and not any(
        local[axis] for axis in range(4) if axis != direction)
    return not (tree or solved)


def filling(local, direction):
    """Adjacent swaps give initial tree-path-plus-edge minus fixed path."""
    word = [axis for axis in range(4) for _ in range(local[axis])]
    word.append(direction)
    target = (sorted(word) if local[direction] < 2 else
              [direction] * 3 + [axis for axis in range(4)
                                 if axis != direction
                                 for _ in range(local[axis])])
    result = Counter()
    for index, axis in enumerate(target):
        found = word.index(axis, index)
        while found > index:
            left, right = word[found - 1:found + 1]
            base = tuple(word[:found - 1].count(j) for j in range(4))
            result[(base, min(left, right), max(left, right))] += (
                1 if left < right else -1)
            word[found - 1], word[found] = word[found], word[found - 1]
            found -= 1
    assert word == target
    return {face: value for face, value in result.items() if value}


def face_boundary(face, period=None):
    base, first, second = face
    along_first, along_second = list(base), list(base)
    along_first[first] += 1
    along_second[second] += 1
    reduce = (lambda p: tuple(x % period for x in p)) if period else tuple
    return [( (reduce(base), first), 1),
            ( (reduce(along_first), second), 1),
            ( (reduce(along_second), first), -1),
            ( (reduce(base), second), -1)]


rows = {}
columns = Counter()
weighted_columns = Counter()
row_lengths = Counter()
for local in product(range(3), repeat=4):
    for direction in range(4):
        row = filling(local, direction)
        assert bool(row) == is_free((local, direction))
        if not row:
            continue
        assert set(row.values()) <= {-1, 1}
        length = sum(abs(value) for value in row.values())
        predicted = (sum(local[direction + 1:]) if local[direction] < 2
                     else sum(local[direction + 1:]) +
                     3 * sum(local[:direction]))
        assert length == predicted
        row_lengths[length] += 1
        rows[(local, direction)] = row
        boundary = Counter()
        for face, value in row.items():
            assert all(0 <= x < 3 for x in face[0])
            columns[face] += abs(value)
            weighted_columns[face] += length * abs(value)
            for edge, sign in face_boundary(face):
                if is_free(edge):
                    boundary[edge] += value * sign
        boundary = {edge: value for edge, value in boundary.items() if value}
        assert boundary == {(local, direction): 1}

assert len(rows) == 240
assert sum(columns.values()) == 972
assert max(row_lengths) == 18
assert max(columns.values()) == 36
assert max(weighted_columns.values()) == 192
assert sum(weighted_columns.values()) == 6480
orientation_table = []
for first, second in combinations(range(4), 2):
    faces = [(local, first, second) for local in product(range(3), repeat=4)]
    orientation_table.append({
        "directions": [first + 1, second + 1],
        "incidences": sum(columns[face] for face in faces),
        "maximum_column": max(columns[face] for face in faces),
        "maximum_weighted_column": max(weighted_columns[face] for face in faces),
        "weighted_sum": sum(weighted_columns[face] for face in faces)})
assert [r["maximum_weighted_column"] for r in orientation_table] == [180,168,192,84,84,36]
assert [r["weighted_sum"] for r in orientation_table] == [864,1026,1188,1026,1188,1188]

# This checks wrapping separately; the unwrapped 240-row identity above is
# already a finite symbolic certificate for every translated coarse cell.
periodic_identities = {}
for period in (6, 9):
    count = 0
    for root in product(range(0, period, 3), repeat=4):
        for (local, direction), row in rows.items():
            edge = (tuple(root[j] + local[j] for j in range(4)), direction)
            boundary = Counter()
            for (base, first, second), value in row.items():
                face = (tuple(root[j] + base[j] for j in range(4)), first, second)
                for candidate, sign in face_boundary(face, period):
                    if is_free(candidate):
                        boundary[candidate] += value * sign
            boundary = {e: v for e, v in boundary.items() if v}
            assert boundary == {edge: 1}
            count += 1
    assert count == 240 * (period // 3) ** 4
    periodic_identities[str(period)] = count

# Exact Gaussian inverse bound: lambda >= 1/192 and ||curl||^2 <= 24.
# These are consequences of the certified filling and four edges per face.
assert Fraction(1, 192) > 0
assert 1-Fraction(1,192*24) == Fraction(4607,4608)
assert Fraction(1,24)/(1-Fraction(4607,4608)) == 192
assert 2*4608 == 9216 and 2*9216 == 18432
assert Fraction(192 * 3072 * 156**4) == 349317894242304


def permutation_sign(values):
    return (-1) ** sum(values[i] > values[j] for i in range(len(values))
                      for j in range(i + 1, len(values)))


rotations = []
for perm in permutations(range(3)):
    for signs in product((-1, 1), repeat=3):
        if permutation_sign(perm) * signs[0] * signs[1] * signs[2] != 1:
            continue
        rotations.append([[signs[i] if j == perm[i] else 0
                           for j in range(3)] for i in range(3)])
assert len(rotations) == 24
moment_checks = 0
for a, b in product(range(3), repeat=2):
    assert sum(rotation[a][b] for rotation in rotations) == 0
    moment_checks += 1
    for c, d in product(range(3), repeat=2):
        average = Fraction(sum(rotation[a][b] * rotation[c][d]
                               for rotation in rotations), 24)
        assert average == Fraction(int(a == c and b == d), 3)
        moment_checks += 1


def multiply(left, right):
    result = {}
    for first, x in left.items():
        for second, y in right.items():
            if first & second:
                continue
            swaps = sum((second & ((1 << j) - 1)).bit_count()
                        for j in range(4) if first & (1 << j))
            word = first | second
            result[word] = result.get(word, Fraction()) + (-1)**swaps * x*y
    return {word: value for word, value in result.items() if value}


def add(left, right, factor=Fraction(1)):
    result = dict(left)
    for word, value in right.items():
        result[word] = result.get(word, Fraction()) + factor*value
    return {word: value for word, value in result.items() if value}


def exponential(quadratic):
    square = multiply(quadratic, quadratic)
    return add(add({0: Fraction(1)}, quadratic), square, Fraction(1,2))


def logarithm(polynomial):
    assert polynomial[0] == 1
    nilpotent = {word: value for word, value in polynomial.items() if word}
    return add(nilpotent, multiply(nilpotent, nilpotent), Fraction(-1,2))


quartic_checks = 0
for a, b in product(range(3), repeat=2):
    average = {}
    for rotation in rotations:
        entry = rotation[a][b]
        # Four ordered original fine tags: (x,s,a),(x,t,a),(y,s,b),(y,t,b),
        # where the complete charge form has (C^{-1})_{st}=1.
        quadratic = {0b0011: Fraction(161,162),
                     0b1100: Fraction(161,162),
                     0b1001: Fraction(-entry,162),
                     0b0110: Fraction(entry,162)}
        average = add(average, exponential(quadratic), Fraction(1,24))
    connected = logarithm(average)
    assert connected[0b1111] == Fraction(-1,78732)
    assert connected[0b0011] == connected[0b1100] == Fraction(161,162)
    assert connected.get(0b0101,0) == connected.get(0b1010,0) == 0
    assert connected.get(0b1001,0) == connected.get(0b0110,0) == 0
    quartic_checks += 1

# The complete 81-site cell identity is tensor identity on all 12 spin/color
# coordinates.  It gives G_1=(1+Q^T Q)^{-1}=1-Q^T Q/2 and shows why final
# integration over all retained variables returns the original D_1^{-1}=1.
q_entry = Fraction(1,9)
assert 81*q_entry*q_entry == 1
assert Fraction(1,81) - Fraction(1,162) - Fraction(81,81*162) == 0
assert Fraction(-1,162) + Fraction(1,18)*2*Fraction(1,18) == 0
assert 1 - Fraction(1,162) == Fraction(161,162)

root = Path(__file__).resolve().parents[3]
input_paths = {
    "n1/research/overlap_adjoint_20261205/uv20_exact_blocking.md":
        "f1c9be16f985bef85869c7c86f04981537aa3ca4",
    "n1/research/overlap_adjoint_20261205/flat_fiber_influence_obstruction.md":
        "0fa8579833701dcbbdb8ba13a247ac3c8dc225ba",
    "n1/research/overlap_adjoint_20261205/original_collar_one_link_connected.md":
        "8b2132f418a0b53295e7be366fee384d103eea1a",
    "n1/research/overlap_adjoint_20261205/charge_fiber_connected_sources.md":
        "f5a4cf0392eca196e9766f798e3dcbb265ecbb0c",
}
inputs = []
for name in input_paths:
    data = (root/name).read_bytes()
    digest = hashlib.sha1(b"blob "+str(len(data)).encode()+b"\0"+data).hexdigest()
    assert digest == input_paths[name], "Pinned source changed: " + name
    inputs.append({"path": name, "git_blob": digest})
print(json.dumps({
    "status":"PASS", "arithmetic":"exact integers and rational numbers",
    "input_main":"bd90f3b276f005664e51824c187ce37bf34cb9d9",
    "inputs":inputs,
    "symbolic_cell_identities":len(rows),
    "periodic_boundary_identities":periodic_identities,
    "filling_incidences":sum(columns.values()),
    "maximum_row_length":max(row_lengths),
    "maximum_column_incidence":max(columns.values()),
    "maximum_weighted_column":max(weighted_columns.values()),
    "orientation_table":orientation_table,
    "haar_first_second_moment_checks":moment_checks,
    "full_ordered_quartic_checks":quartic_checks,
    "connected_frame_quartic":"-1/78732",
    "excluded_claims":["finite-beta joint spectral gap",
                       "cutoff-uniform Laplace error",
                       "interacting physical trajectory",
                       "physical massless vacuum normalization",
                       "C14-C18 completion or score increase"]
},indent=2))
