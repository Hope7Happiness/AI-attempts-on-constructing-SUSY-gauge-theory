#!/usr/bin/env python3
"""Exact geometry and Schur controls, not a physical gauge integration."""
from collections import Counter
from fractions import Fraction as F
from hashlib import sha256
from itertools import product
from pathlib import Path
import json

HERE = Path(__file__).resolve().parent
COUNTS = Counter()


def check(condition, group):
    assert condition, group
    COUNTS[group] += 1


def shift(x, direction, amount=1):
    y = list(x)
    y[direction] += amount
    return tuple(y)


def coarse_link(x, direction):
    return F((-1) ** x[0]) if direction == 1 else F(0)


def trial_link(x, direction):
    if direction != 1:
        return F(0)
    cell, rem = divmod(x[0], 3)
    return F((-1) ** cell * (3 - 2 * rem), 9)


def path_angle(link, x, word):
    total = F(0)
    for direction, sign in word:
        if sign > 0:
            total += link(x, direction)
            x = shift(x, direction)
        else:
            x = shift(x, direction, -1)
            total -= link(x, direction)
    return total


def plaquette(link, x, mu, nu):
    return path_angle(link, x, [(mu, 1), (nu, 1), (mu, -1), (nu, -1)])


def clover_words(mu, nu):
    return [
        [(mu, 1), (nu, 1), (mu, -1), (nu, -1)],
        [(nu, 1), (mu, -1), (nu, -1), (mu, 1)],
        [(mu, -1), (nu, -1), (mu, 1), (nu, 1)],
        [(nu, -1), (mu, 1), (nu, 1), (mu, -1)],
    ]


# These are local words on the integer cover. Their periodic replication
# gives the declared coarse tori; no short-period fermionic theory is used.
planes = [(i, j) for i in range(4) for j in range(i + 1, 4)]
for x in product(range(2), range(3), range(3), range(3)):
    zeros = []
    for mu, nu in planes:
        angle = plaquette(coarse_link, x, mu, nu)
        expected = F(-2 * (-1) ** x[0]) if (mu, nu) == (0, 1) else F(0)
        check(angle == expected, "coarse_plaquette_angles")
        leaves = [path_angle(coarse_link, x, w) for w in clover_words(mu, nu)]
        coeff = Counter(leaves)
        coeff.subtract(Counter(-v for v in leaves))
        zero = all(v == 0 for v in coeff.values())
        check(zero, "all_clover_leaves_cancel")
        zeros.append(zero)
    for p in range(6):
        for q in range(p, 6):
            check(zeros[p] and zeros[q], "all_21_curvature_products_zero")
    fine_root = tuple(3 * v for v in x)
    for direction in range(4):
        hard = path_angle(trial_link, fine_root, [(direction, 1)] * 3)
        check(hard == coarse_link(x, direction), "original_hard_products")
    flux = sum(plaquette(trial_link, shift(shift(fine_root, 0, i), 1, j), 0, 1)
               for i in range(3) for j in range(3))
    check(flux == plaquette(coarse_link, x, 0, 1), "nine_face_flux_identity")

for x in product(range(6), range(3), range(3), range(3)):
    for mu, nu in planes:
        expected = F(-2 * (-1) ** (x[0] // 3), 9) if (mu, nu) == (0, 1) else F(0)
        check(plaquette(trial_link, x, mu, nu) == expected, "all_fine_trial_plaquettes")

check(F(8, 9) * F(1, 2) ** 2 == F(2, 9), "action_second_jet_constants")
check(F(648) * F(1, 18) ** 2 == 2, "action_second_jet_constants")
check(2 * F(2, 9) == F(4, 9), "action_second_jet_constants")
check(2 * F(2) == 4, "action_second_jet_constants")


def forest_edges(block, base=(0, 0, 0, 0)):
    result = set()
    for x in product(range(block), repeat=4):
        if x == (0, 0, 0, 0):
            continue
        direction = max(i for i in range(4) if x[i])
        start = list(x)
        start[direction] -= 1
        start = tuple(start[i] + base[i] for i in range(4))
        result.add((start, direction))
    return result


vertices = set(product(range(9), repeat=4))
all_edges = {(x, i) for x in vertices for i in range(4)}
first_forest = set()
first_solves = set()
for cell in product(range(3), repeat=4):
    base = tuple(3 * c for c in cell)
    first_forest |= forest_edges(3, base)
    for direction in range(4):
        first_solves.add((shift(base, direction, 2), direction))
second_forest = {(shift(tuple(3 * v for v in x), i, 2), i)
                 for x, i in forest_edges(3)}
terminal_solves = {(shift((0, 0, 0, 0), i, 8), i) for i in range(4)}
hierarchical_forest = first_forest | second_forest
first_free = all_edges - first_forest - first_solves
second_free = first_solves - second_forest - terminal_solves
expected_counts = {
    "sites": (len(vertices), 6561),
    "all_links": (len(all_edges), 26244),
    "first_orbits": (len(first_forest), 6480),
    "first_solved": (len(first_solves), 324),
    "second_orbits": (len(second_forest), 80),
    "combined_orbits": (len(hierarchical_forest), 6560),
    "first_free": (len(first_free), 19440),
    "second_free": (len(second_free), 240),
    "combined_free": (len(first_free | second_free), 19680),
    "terminal_hard_solves": (len(terminal_solves), 4),
}
for actual, expected in expected_counts.values():
    check(actual == expected, "exact_two_step_field_counts")
check(not first_forest & first_solves, "disjoint_coordinate_partition")
check(not first_free & second_free, "disjoint_coordinate_partition")
check(not hierarchical_forest & terminal_solves, "disjoint_coordinate_partition")
check(all_edges == hierarchical_forest | first_free | second_free | terminal_solves,
      "disjoint_coordinate_partition")

parent = {x: x for x in vertices}


def root(x):
    while parent[x] != x:
        parent[x] = parent[parent[x]]
        x = parent[x]
    return x


for x, direction in sorted(hierarchical_forest):
    y = shift(x, direction)
    check(y in vertices, "hierarchical_tree_internal_edges")
    a, b = root(x), root(y)
    check(a != b, "hierarchical_tree_acyclic")
    parent[a] = b
check(len({root(x) for x in vertices}) == 1, "hierarchical_tree_connected")

# Every canonical free-edge loop has the stated exact adjacent-swap count.
def edge_word(directions):
    x = (0, 0, 0, 0)
    result = []
    for direction in directions:
        result.append((x, direction, 1))
        x = shift(x, direction)
    return result


def inverse_word(word):
    return [(x, direction, -sign) for x, direction, sign in reversed(word)]


def append_reduced(stack, word):
    for edge in word:
        if stack and stack[-1][:2] == edge[:2] and stack[-1][2] == -edge[2]:
            stack.pop()
        else:
            stack.append(edge)
    return stack


max_internal = max_crossing = 0
positive_count = 0
for x in product(range(9), repeat=4):
    for direction in range(4):
        initial = [j for j in range(4) for _ in range(x[j])] + [direction]
        if x[direction] < 8:
            order = list(range(4))
            formula = sum(x[j] for j in range(direction + 1, 4))
            max_internal = max(max_internal, formula)
        else:
            order = [direction] + [j for j in range(4) if j != direction]
            formula = 9 * sum(x[j] for j in range(direction))
            formula += sum(x[j] for j in range(direction + 1, 4))
            max_crossing = max(max_crossing, formula)
        rank = {v: i for i, v in enumerate(order)}
        inversions = sum(rank[initial[i]] > rank[initial[j]]
                         for i in range(len(initial)) for j in range(i + 1, len(initial)))
        check(inversions == formula, "all_nine_cell_word_interchange_counts")
        check(len(initial) <= 33, "all_nine_cell_word_path_lengths")
        # Exact free-group identity, retaining the order of every link.
        current = initial[:]
        product_of_conjugated_faces = []
        swaps = 0
        for j in range(1, len(current)):
            k = j
            while k and rank[current[k - 1]] > rank[current[k]]:
                prefix = edge_word(current[:k - 1])
                base = tuple(current[:k - 1].count(i) for i in range(4))
                mu, nu = current[k - 1], current[k]
                face = [(base, mu, 1), (shift(base, mu), nu, 1),
                        (shift(base, nu), mu, -1), (base, nu, -1)]
                append_reduced(product_of_conjugated_faces,
                               prefix + face + inverse_word(prefix))
                current[k - 1], current[k] = current[k], current[k - 1]
                swaps += 1
                k -= 1
        boundary_ratio = append_reduced([], edge_word(initial) + inverse_word(edge_word(current)))
        check(product_of_conjugated_faces == boundary_ratio,
              "all_nine_cell_noncommutative_word_identities")
        check(swaps == formula, "all_nine_cell_actual_swap_sequences")
        positive_count += bool(formula)
check((max_internal, max_crossing, positive_count) == (24, 216, 19680),
      "nine_cell_word_maxima")

C9 = 20000 * 216 ** 2 * 33 ** 2 * 9 * 19680
J9 = 50 * 130 * 9 * 19680
check(C9 == 179983619481600000, "explicit_constants")
check(J9 == 1151280000, "explicit_constants")
check(max(sum(x) for x in vertices) == 32, "relative_reference_word_bounds")
check(2 * 32 + 1 == 65, "relative_reference_word_bounds")
check(2 * (2 * 32 + 1) == 130, "relative_reference_word_bounds")
check(F(65, 96 * C9) < F(1, 10), "relative_reference_word_bounds")
check(F(216, 120) == F(9, 5) < F(19, 10) < 2, "explicit_constants")
check(2 * (F(400, 39) + F(160000, 4563)) == F(413600, 4563) < 100,
      "explicit_constants")
check(3 * 27 * 26 > 2 * 120, "global_27_chart_not_certified")


def transpose(a):
    return [list(row) for row in zip(*a)]


def multiply(a, b):
    return [[sum(x * y for x, y in zip(row, col)) for col in zip(*b)] for row in a]


def subtract(a, b):
    return [[x - y for x, y in zip(ar, br)] for ar, br in zip(a, b)]


def identity(n, factor=F(1)):
    return [[factor if i == j else F(0) for j in range(n)] for i in range(n)]


def inverse(a):
    n = len(a)
    out = [row[:] + unit for row, unit in zip(a, identity(n))]
    for i in range(n):
        pivot = next(j for j in range(i, n) if out[j][i])
        out[i], out[pivot] = out[pivot], out[i]
        scale = out[i][i]
        out[i] = [v / scale for v in out[i]]
        for j in range(n):
            if i != j:
                factor = out[j][i]
                out[j] = [u - factor * v for u, v in zip(out[j], out[i])]
    return [row[n:] for row in out]


def determinant(a):
    a = [row[:] for row in a]
    out = F(1)
    for i in range(len(a)):
        pivot = next((j for j in range(i, len(a)) if a[j][i]), None)
        if pivot is None:
            return F(0)
        if pivot != i:
            a[i], a[pivot] = a[pivot], a[i]
            out *= -1
        scale = a[i][i]
        out *= scale
        for j in range(i + 1, len(a)):
            factor = a[j][i] / scale
            for k in range(i + 1, len(a)):
                a[j][k] -= factor * a[i][k]
    return out


def block(a, rows, cols):
    return [[a[i][j] for j in cols] for i in rows]


def positive_definite(a):
    return all(determinant([row[:n] for row in a[:n]]) > 0 for n in range(1, len(a) + 1))


def quadratic(a, x):
    return sum(x[i] * a[i][j] * x[j] for i in range(len(x)) for j in range(len(x)))


# These complete rational matrices test block elimination and retention of
# a nonlocal coarse entry. They are not physical gauge Hessian evaluations.
schur_cases = []
for n in range(4, 13):
    whole = [[F(5 if i == j else -1 if abs(i - j) == 1 else 0)
              for j in range(n)] for i in range(n)]
    fine = list(range(1, n - 1))
    coarse = [0, n - 1]
    vv, vb = block(whole, fine, fine), block(whole, fine, coarse)
    bv, bb = transpose(vb), block(whole, coarse, coarse)
    invvv = inverse(vv)
    inherited = subtract(bb, multiply(multiply(bv, invvv), vb))
    check(multiply(vv, invvv) == identity(n - 2), "rational_schur_inverse")
    check(determinant(whole) == determinant(vv) * determinant(inherited),
          "rational_hessian_determinant_matching")
    check(block(inverse(whole), coarse, coarse) == inverse(inherited),
          "rational_inherited_inverse_identity")
    check(positive_definite(subtract(inherited, identity(2, F(3)))),
          "rational_inherited_spectral_bounds")
    check(positive_definite(subtract(identity(2, F(7)), inherited)),
          "rational_inherited_spectral_bounds")
    check(inherited[0][1] == -F(1, determinant(vv)), "retained_nonlocal_entry")
    for z in ([F(1, 2), F(-2, 3)], [F(1), F(0)], [F(-3), F(4)]):
        y = [row[0] for row in multiply(multiply(invvv, vb), [[-v] for v in z])]
        full = [z[0]] + y + [z[1]]
        check(quadratic(whole, full) == quadratic(inherited, z), "exact_constrained_minimum")
        displacement = [F((-1) ** i, i + 1) for i in range(n - 2)]
        varied = [z[0]] + [u + v for u, v in zip(y, displacement)] + [z[1]]
        check(quadratic(whole, varied) - quadratic(inherited, z)
              == quadratic(vv, displacement), "exact_completed_square")
    schur_cases.append({"dimension": n, "nonlocal_entry": str(inherited[0][1])})

report = {
    "schema_version": 1,
    "status": "passed",
    "arithmetic": "exact integers and fractions only",
    "assertions": sum(COUNTS.values()),
    "groups": dict(sorted(COUNTS.items())),
    "field_counts": {k: v[0] for k, v in expected_counts.items()},
    "C9": C9,
    "J9": J9,
    "schur_fixtures": schur_cases,
    "scope": "Exact local group-word exponents, all 26244 noncommutative fine-edge word identities by free reduction and their interchange counts, actual two-level forest combinatorics, and complete rational Schur fixtures. No numerical physical gauge integral, Pfaffian replacement, analytic cluster convergence, or score verification.",
    "proof_sha256": sha256((HERE / "inherited_classical_reference.md").read_bytes()).hexdigest(),
    "checker_sha256": sha256(Path(__file__).read_bytes()).hexdigest(),
}
(HERE / "inherited_reference_checks.json").write_text(json.dumps(report, indent=2) + "\n")
print(json.dumps({"status": "passed", "assertions": report["assertions"], "groups": report["groups"]}))
