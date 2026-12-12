"""Exact quaternionic minor, finite-rank source and chiral sampling replays."""
from itertools import combinations
from math import comb, prod
from pathlib import Path
import runpy

import sympy as sp


fixtures = runpy.run_path(str(Path(__file__).with_name("check_separated_soft_hierarchy.py")))
quaternion = fixtures["quaternion"]
reflection = fixtures["reflection"]


def volume(columns):
    # Each quaternionic Gram eigenvalue occurs twice in the complex realization.
    return sp.root(sp.simplify((columns.H * columns).det()), 4)


def check_matched_minors():
    one, ii = quaternion(1), quaternion(i=1)
    jj, kk = quaternion(j=1), quaternion(k=1)
    row = sp.Matrix.hstack
    left = sp.Matrix.vstack(row(one, ii, jj), row(kk, one, ii)) / 4
    right = sp.Matrix.vstack(row(jj, one, ii), row(ii, kk, one)) / 4
    strengths = [sp.Rational(1, 3), 2, sp.Rational(7, 5)]
    poles = sp.diag(*(v for v in strengths for _ in range(2)))
    assert (sp.eye(4) - left * left.H).is_positive_definite
    assert (sp.eye(4) - right * right.H).is_positive_definite
    result = left * poles * right.H
    for m in (1, 2):
        linear, squared, total = 0, 0, 0
        for chosen in combinations(range(3), m):
            cols = [2*i + h for i in chosen for h in range(2)]
            weight = volume(left[:, cols]) * volume(right[:, cols])
            amp = prod(strengths[i] for i in chosen)
            linear += weight * amp
            squared += weight * amp**2
            total += weight
        actual = (sp.trace(result * result.H)/2 if m == 1 else volume(result)**2)
        assert 0 < sp.simplify(actual) <= linear**2 <= sp.simplify(total*squared)
        if m == 1:
            assert sp.simplify(actual) <= squared
        assert sp.simplify(total) <= comb(2, m)
    # The complementary Schur block is singular even though the full map is invertible.
    change = sp.diag(sp.zeros(2), 3*ii)
    previous = sp.Matrix.vstack(row(sp.zeros(2), jj), row(kk, one))
    assert volume(previous + change) == volume(previous) > 0
    assert ii*jj != jj*ii


def check_convex_tails():
    one, ii, jj = quaternion(1), quaternion(i=1), quaternion(j=1)
    row = sp.Matrix.hstack
    left = sp.Matrix.vstack(row(one, one, 2*one, 2*one), row(ii, -ii, jj, -jj))/4
    right = sp.Matrix.vstack(row(2*one, 2*one, one, one), row(ii, -ii, 2*jj, -2*jj))/4
    gains = [sp.Rational(1, 2)]*2 + [sp.Rational(5, 3)]*2
    scaled = [v/2 for v in gains]
    square = left*sp.diag(*(v for v in scaled for _ in range(2)))*right.H
    diagonal = (square[0, 0], square[2, 2])
    assert square == sp.diag(diagonal[0], diagonal[0], diagonal[1], diagonal[1])
    squared_singular = [1/(1+v**2) for v in gains]
    p = prod(squared_singular)
    pos = lambda z: max(z, 0)
    for m in (1, 2):
        fine_sets = list(combinations(range(4), m))
        physical_sets = list(combinations(range(2), m))
        weights = sp.zeros(len(physical_sets), len(fine_sets))
        capacities = []
        for idx, fine_set in enumerate(fine_sets):
            cols = [2*i+h for i in fine_set for h in range(2)]
            capacities.append(volume(left[:, cols])*volume(right[:, cols]))
            for alpha, chosen in enumerate(physical_sets):
                rows = [2*i+h for i in chosen for h in range(2)]
                weights[alpha, idx] = volume(left[rows, cols])*volume(right[rows, cols])
            assert sum(weights[:, idx]) <= capacities[idx]
        assert all(sum(weights[i, :]) <= 1 for i in range(weights.rows))
        for threshold in (0, sp.Rational(1, 200), sp.Rational(1, 30), 1):
            actual = sum(pos(prod(diagonal[i]**2 for i in chosen)-threshold)
                         for chosen in physical_sets)
            envelope, cofactor = 0, 0
            for chosen, c in zip(fine_sets, capacities):
                selected = [squared_singular[i] for i in chosen]
                hard = prod(u for i, u in enumerate(squared_singular) if i not in chosen)
                envelope += c*pos(prod(scaled[i]**2 for i in chosen)-threshold)
                cofactor += c*hard*pos(prod(1-u for u in selected)/4**m-threshold*prod(selected))
            assert 0 <= actual <= envelope and p*envelope == cofactor


def physical_fixture(positive_zeros, negative_zeros, miss=False):
    # Real quaternionic entries. Equal fine chiral dimensions are padded with unit modes.
    root_u = [sp.Rational(3, 5), sp.Rational(5, 13), sp.Rational(8, 17)]
    root_rest = [sp.Rational(4, 5), sp.Rational(12, 13), sp.Rational(15, 17)]
    size = 5
    projected = [reflection([1, 2, 3, 4, 1])[:3, :], reflection([2, 1, 3, 1, 2])[:3, :]]
    if miss:
        projected[0] = sp.eye(size)[1:4, :]
    kinetic, responses, images, residual = [], [], [], []
    x = sp.Rational(1, 5)
    gram = 1
    for count, q in zip((positive_zeros, negative_zeros), projected):
        h = sp.diag(*([0]*count + [a*a for a in root_u] + [1]*(size-count-3)))
        root = sp.diag(*([1]*count + root_rest + [0]*(size-count-3)))
        kinetic.append(h)
        responses.append((h + x**2*root*q.T*q*root).det())
        kernel = q[:, :count]
        g = (kernel.T * kernel).det()
        gram *= g
        if g:
            perpendicular = sp.eye(q.rows) - kernel*(kernel.T*kernel).inv()*kernel.T
            residual.append(perpendicular*q[:, count:count+3])
        images.append(g)
    cross = sp.zeros(size)
    for i, (a, b) in enumerate(zip(root_u, root_rest)):
        cross[positive_zeros+i, negative_zeros+i] = a*b
    fine = sp.BlockMatrix([[kinetic[0], cross], [-cross.T, kinetic[1]]]).as_explicit()
    full_rows = sp.diag(*projected)

    def centered(selected, s):
        rows = full_rows[list(selected), :]
        t = s/(1-s)
        return (1-s)**len(selected) * (fine + t*rows.T*rows).det()

    physical = centered(range(full_rows.rows), x)
    assert physical >= 0 and physical**2 <= gram*prod(responses)
    if miss:
        assert gram == physical == responses[0] == 0
        return

    positive_product = prod(a*a for a in root_u)
    gains = sp.diag(*(b/a for a, b in zip(root_u, root_rest)))
    for count, g, mat, expected in zip((positive_zeros, negative_zeros), images, residual, responses):
        assert expected == positive_product*x**(2*count)*g*(
            sp.eye(mat.rows) + x**2*mat*gains**2*mat.T).det()
    reduced = residual[0]*gains*residual[1].T
    variable = sp.Symbol("z")
    paired = sp.Poly((sp.eye(3) + variable*reduced*reduced.T).det(), variable)
    # The Pfaffian on real quaternionic entries equals the determinant on scalar entries.
    assert physical == positive_product * gram * x**(positive_zeros + negative_zeros) * paired.eval(x*x)
    assert min(paired.all_coeffs()) >= 0

    q = (positive_zeros-negative_zeros)//2
    if q == 0:
        choices = [(1, 1), (2, 2)]
    else:
        choices = [(1+q, 1-q), (2+q, 2-q)]
    for nplus, nminus in choices:
        subsets = [i + tuple(3+h for h in j)
                   for i in combinations(range(3), nplus) for j in combinations(range(3), nminus)]
        j = (nplus+nminus)//2
        nodes = [x*sp.Rational(l+1, j+1) for l in range(j+1)]
        values = []
        for s in nodes:
            actual = sum(centered(subset, s) for subset in subsets)/len(subsets)
            expected = 0
            for m in range(paired.degree()+1):
                h, l = positive_zeros + m, negative_zeros + m
                if h <= nplus and l <= nminus:
                    weight = sp.Rational(comb(nplus, h)*comb(nminus, l), comb(3, h)*comb(3, l))
                    expected += weight * s**(h+l) * paired.nth(m)
            assert actual == positive_product*gram*expected
            values.append(actual)
        top = sum(value/prod(s*s-t*t for t in nodes if t != s) for s, value in zip(nodes, values))
        m = nplus-positive_zeros
        expected_top = positive_product*gram*paired.nth(m) if m >= 0 else 0
        assert top*len(subsets) == expected_top


if __name__ == "__main__":
    check_matched_minors()
    check_convex_tails()
    for ranks in [(0, 0), (2, 0), (0, 2), (1, 1), (2, 2)]:
        physical_fixture(*ranks)
    physical_fixture(2, 0, miss=True)
    print("Matched quaternionic minors, sharp first-degree bound, chiral responses, "
          "exact projections, charge selection and leading-degree interpolation passed.")
