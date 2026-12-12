#!/usr/bin/env python3
"""Exact finite checks; no gauge integration or continuum certification."""
import hashlib
import itertools
import json
from pathlib import Path
import sympy as s

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]
COUNTS = {}

def check(label, statement):
    if not bool(statement):
        raise AssertionError(label)
    COUNTS[label] = COUNTS.get(label, 0) + 1

def zero(matrix):
    return all(s.simplify(x) == 0 for x in matrix)

def pfaffian(matrix):
    """Skew Gaussian elimination, independently of the Schur formula."""
    a = s.MutableDenseMatrix(matrix)
    n = a.rows
    if n % 2:
        return s.S.Zero
    answer = s.S.One
    for k in range(0, n, 2):
        pivot = next((j for j in range(k + 1, n) if a[k, j] != 0), None)
        if pivot is None:
            return s.S.Zero
        if pivot != k + 1:
            a.row_swap(pivot, k + 1)
            a.col_swap(pivot, k + 1)
            answer = -answer
        value = a[k, k + 1]
        answer *= value
        for i in range(k + 2, n):
            for j in range(i + 1, n):
                a[i, j] = s.cancel(a[i, j] +
                    (a[k + 1, i] * a[k, j] - a[k, i] * a[k + 1, j]) / value)
                a[j, i] = -a[i, j]
    return s.simplify(answer)

def sub(matrix, indices):
    return matrix.extract(indices, indices)

def mixed_minor_expansion(a, b, c):
    """Group matchings by mixed slots, keeping the complete determinant sign."""
    n, q = a.rows, c.rows
    total = s.S.Zero
    for k in range(0, min(n, q) + 1, 2):
        for left in itertools.combinations(range(n), k):
            left_rest = tuple(i for i in range(n) if i not in left)
            for right in itertools.combinations(range(q), k):
                right_rest = tuple(j for j in range(q) if j not in right)
                permutation = list(left_rest) + list(left)
                permutation += [n + j for j in right] + [n + j for j in right_rest]
                inversions = sum(permutation[i] > permutation[j]
                    for i in range(n + q) for j in range(i + 1, n + q))
                sign = (-1) ** (inversions + k * (k - 1) // 2)
                total += (sign * pfaffian(sub(a, left_rest))
                    * b.extract(left, right).det() * pfaffian(sub(c, right_rest)))
    return s.simplify(total)

def make_fixture(kind, parameter, mass):
    spin_charge = s.Matrix([[0, -1, 0, 0], [1, 0, 0, 0],
                            [0, 0, 0, 1], [0, 0, -1, 0]])
    gamma = s.Matrix([[0, 0, 1, 0], [0, 0, 0, 1],
                      [1, 0, 0, 0], [0, 1, 0, 0]])
    charge12 = s.kronecker_product(spin_charge, s.eye(3))
    rotation1 = s.Matrix([[s.Rational(3, 5), -s.Rational(4, 5), 0],
                          [s.Rational(4, 5), s.Rational(3, 5), 0], [0, 0, 1]])
    rotation2 = s.Matrix([[s.Rational(5, 13), 0, s.Rational(12, 13)],
                          [0, 1, 0], [-s.Rational(12, 13), 0, s.Rational(5, 13)]])
    transport = s.kronecker_product(gamma, rotation1)
    q = s.Matrix.hstack(s.Rational(3, 5) * s.eye(12),
                       s.Rational(4, 5) * s.kronecker_product(s.eye(4), rotation2))
    if kind == "regular":
        d = s.BlockMatrix([[s.eye(12), parameter * transport],
                           [-parameter * transport.T, s.eye(12)]]).as_explicit()
        d /= 1 + parameter ** 2
    else:
        d = s.diag(s.zeros(12), s.eye(12))
    dm = mass * s.eye(24) + (1 - mass) * d
    l = dm + q.T * q
    g = l.inv()
    cf = s.diag(charge12, charge12)
    # Double complete sites to retain the even orientation of both spaces.
    return (s.diag(d, d), s.diag(dm, dm), s.diag(l, l), s.diag(g, g),
            s.diag(q, q), s.diag(cf, cf), s.diag(charge12, charge12))

def run_fixture(kind, parameter, mass):
    d, dm, l, g, q, cf, cc = make_fixture(kind, parameter, mass)
    nf, nc = d.rows, q.rows
    check("full_fine_dimension", nf == 48)
    check("full_retained_dimension", nc == 24)
    check("complete_coisometry", zero(q * q.T - s.eye(nc)))
    check("charge_compatibility", zero(q * cf.inv() * q.T - cc.inv()))
    check("massless_circle_identity", zero(d + d.T - 2 * d.T * d))
    check("full_fine_skewness", zero((cf * dm).T + cf * dm))
    check("lifted_skewness", zero((cf * l).T + cf * l))
    check("lifted_inverse", zero(g * l - s.eye(nf)))
    check("left_real_inverse_identity", zero(g.T * (l + l.T) * g - g - g.T))
    check("right_real_inverse_identity", zero(g * (l + l.T) * g.T - g - g.T))
    schur = s.eye(nc) - q * g * q.T
    if mass:
        check("coarse_inverse_identity", zero(schur.inv() - s.eye(nc) - q * dm.inv() * q.T))
    if not mass:
        check("coarse_circle_identity", zero(schur + schur.T - 4 * schur.T * schur))
    h = g * cf.inv()
    bare_full = s.diag(3 * cc, s.zeros(nf))
    cross_full = s.Matrix.vstack(-s.sqrt(3) * cc * q, s.eye(nf))
    joint = bare_full + cross_full * h * cross_full.T
    expected = s.BlockMatrix([
        [3 * cc * schur, -s.sqrt(3) * cc * q * h],
        [s.sqrt(3) * (cc * q * h).T, h],
    ]).as_explicit()
    check("complete_joint_gaussian", zero(joint - expected))
    check("complete_joint_skewness", zero(joint + joint.T))
    fullpf = pfaffian(cf * l)
    check("fine_positive_lifted_pfaffian", fullpf > 0)
    rows = s.zeros(8, nc + nf)
    labels = [0, 4, 8, 15, nc + 1, nc + 13, nc + 30, nc + 44]
    for i, label in enumerate(labels):
        rows[i, label] = 1
        rows[i, (label + 7) % (nc + nf)] = s.Rational(i + 1, 13)
    pulled = rows * joint * rows.T
    bare = rows * bare_full * rows.T
    mixing = rows * cross_full
    for degree in range(0, 9, 2):
        choices = list(itertools.combinations(range(8), degree))
        for indices in choices:
            coefficient = pfaffian(sub(pulled, indices))
            check("complete_selected_even_coefficients",
                  s.simplify(coefficient ** 2 - sub(pulled, indices).det()) == 0)
        for indices in choices[:2]:
            selected_mix = mixing.extract(indices, range(nf))
            bordered = s.BlockMatrix([[sub(bare, indices), selected_mix],
                                     [-selected_mix.T, cf * l]]).as_explicit()
            check("direct_complete_bordered_source",
                  s.simplify(pfaffian(bordered) - fullpf * pfaffian(sub(pulled, indices))) == 0)
    if kind == "singular" and mass == 0:
        check("physical_vacuum_zero", pfaffian(cf * d) == 0)
        zero_coordinates = list(range(12)) + list(range(24, 36))
        selected = list(range(nc)) + [nc + i for i in zero_coordinates]
        saturated = s.Rational(1, 3) ** (nc // 2) * fullpf * pfaffian(sub(joint, selected))
        check("complete_singular_saturation_survives", s.simplify(saturated) == 1)
        check("all_original_kernel_slots_retained", len(zero_coordinates) == 24)
    if mass == 1:
        check("unit_mass_lifted_scalar", fullpf == 2 ** (nc // 2))
        check("unit_mass_full_kernel_integral",
              s.simplify(s.Rational(1, 3) ** (nc // 2) * fullpf * pfaffian(joint[:nc, :nc])) == 1)

def main():
    manifest = json.loads((HERE / "source_manifest.json").read_text())
    for item in manifest["sources"]:
        path = ROOT / item["path"]
        data = path.read_bytes()
        actual = hashlib.sha1(b"blob " + str(len(data)).encode() + b"\0" + data).hexdigest()
        check("immutable_source_blob", actual == item["git_blob"])
    check("159_majorant_first_diagonal", s.Rational(315, 2) > 0)
    check("159_majorant_second_diagonal", s.Integer(3) > 0)
    check("159_majorant_determinant", s.Rational(315, 2) * 3 - 468 == s.Rational(9, 2))
    check("159_majorant_opposite_determinant", s.Rational(321, 2) * 315 - 468 == s.Rational(100179, 2))
    check("mixed_extraction_ratio", s.Rational(468) / (s.Rational(3, 2) * 156) == 2)
    for n in [2, 4, 6]:
        for q in [2, 4]:
            a = s.zeros(n)
            c = s.zeros(q)
            for i in range(n):
                for j in range(i + 1, n):
                    a[i, j] = s.Rational(i + 2 * j + 1, 7)
                    a[j, i] = -a[i, j]
            for i in range(q):
                for j in range(i + 1, q):
                    c[i, j] = s.Rational(2 * i - j + 1, 11)
                    c[j, i] = -c[i, j]
            b = s.Matrix(n, q, lambda i, j: s.Rational(1, i + j + 2))
            if n >= 4 and q == 4:
                check("nonzero_four_mixed_minor", b.extract(range(4), range(4)).det() != 0)
            complete = s.BlockMatrix([[a, b], [-b.T, c]]).as_explicit()
            check("mixed_determinant_grouping", mixed_minor_expansion(a, b, c) == pfaffian(complete))
    for kind, parameter, mass in [("regular", s.Integer(1), s.Integer(0)),
                                  ("regular", s.Integer(2), s.Rational(1, 3)),
                                  ("singular", s.Integer(0), s.Integer(0)),
                                  ("regular", s.Integer(1), s.Integer(1))]:
        run_fixture(kind, parameter, mass)
    # Finite scalar sign control; no claim of evaluating the gauge integral.
    x = s.symbols("x", real=True)
    density = (1 - x * x) ** 4
    velocity = 1 + x + x * x
    for power in range(8):
        test = x ** power
        direct = s.integrate(-test * s.diff(density * velocity, x), (x, -1, 1))
        weak = s.integrate(s.diff(test, x) * density * velocity, (x, -1, 1))
        check("undivided_weak_response_sign", direct == weak)
    print(json.dumps({"input_main": manifest["input_main"],
        "method": "exact rational/algebraic finite matrices; complete fine matrices",
        "checks": COUNTS, "assertions": sum(COUNTS.values()),
        "physical_gauge_integral_evaluated": False,
        "physical_normalization_ratio_bounded": False, "score_change": 0},
        indent=2, sort_keys=True))

if __name__ == "__main__":
    main()
