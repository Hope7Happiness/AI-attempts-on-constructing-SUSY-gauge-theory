"""Exact finite checks for the frozen-row response and charged row selection."""
from itertools import combinations
from pathlib import Path
import runpy

import sympy as sp


helpers = runpy.run_path(str(Path(__file__).with_name("check_separation_and_surgery.py")))
pfaffian = helpers["pfaffian"]
quaternion = helpers["qt"]
rational = sp.Rational


def plane_rotation(size, i, j):
    matrix = sp.eye(size)
    matrix[i, i] = matrix[j, j] = rational(3, 5)
    matrix[i, j], matrix[j, i] = rational(4, 5), -rational(4, 5)
    return matrix


def paired_overlap(charged, slope):
    """One nonunit quartet, two more quaternionic lines per sign."""
    positive = (0, 0) if charged else (1, 1)
    fine = sp.diag(*positive, 0, 1, 1, 0)
    u = slope**2 / (1 + slope**2)
    v = slope / (1 + slope**2)
    fine[2, 2] = fine[5, 5] = u
    fine[2, 5], fine[5, 2] = v, -v
    assert fine + fine.T == 2*fine.T*fine
    return fine


def probe_endpoints():
    y = sp.symbols("y")
    t = rational(1, 6)
    partner = sp.Matrix([[0, 1], [-1, 0]])
    charge = sp.kronecker_product(sp.diag(1, 1, 1, -1, -1, -1), partner)
    in_rows = sp.eye(6)[[0, 1, 2, 3, 5], :]
    out_rows = in_rows * sp.diag(plane_rotation(3, 1, 2), plane_rotation(3, 0, 2))
    assert out_rows*out_rows.T == sp.eye(5)
    for charged in (False, True):
        fine = paired_overlap(charged, rational(2, 3))
        selected = 2 if charged else 0
        partial = out_rows[:selected, :]
        remaining = out_rows[selected:, :]
        frozen = fine + t*partial.T*partial
        moved_reference = fine + t*in_rows[:selected, :].T*in_rows[:selected, :]
        if charged:
            assert frozen != moved_reference and fine.det() == 0
        full = frozen + t*remaining.T*remaining
        woodbury = (sp.eye(remaining.rows) + t*remaining*frozen.inv()*remaining.T).inv()
        assert full.inv() == frozen.inv() - t*frozen.inv()*remaining.T*woodbury*remaining*frozen.inv()
        for slope in (sp.Integer(0), rational(1, 7)):
            change = paired_overlap(charged, slope) - fine
            inverse = (1-y)*frozen.inv() + y*full.inv()
            ratio = sp.Poly((sp.eye(6) + inverse*change).det(), y)
            assert ratio.eval(0) == (frozen+change).det()/frozen.det()
            assert ratio.eval(1) == (full+change).det()/full.det()
            # Both complex coordinates of each quaternionic line enter the charge Pfaffian.
            for value in (sp.Integer(0), rational(2, 5), sp.Integer(1)):
                top = sp.kronecker_product(inverse.subs(y, value), sp.eye(2))*charge.inv()
                bottom = charge*sp.kronecker_product(change, sp.eye(2))
                block = top.row_join(sp.eye(12)).col_join((-sp.eye(12)).row_join(bottom))
                assert block == -block.T
                assert abs(pfaffian(block)) == abs(ratio.eval(value))
            if slope == 0:
                assert ratio.eval(0) == 0 < ratio.eval(1)
    print("4 neutral/charged moving-row endpoints; 12 exact skew block Pfaffians")


def maximal_volume():
    one, i, j, k = quaternion(1), quaternion(i=1), quaternion(j=1), quaternion(k=1)
    rows = [one.row_join(i), j.row_join(2*one), (i+j).row_join(k), k.row_join(one-j)]
    tall = sp.Matrix.vstack(*rows)
    sets = list(combinations(range(4), 2))
    minors = [sp.Matrix.vstack(*(rows[a] for a in chosen)) for chosen in sets]
    volumes_squared = [sp.simplify(m.det()) for m in minors]
    index = max(range(len(sets)), key=volumes_squared.__getitem__)
    basis = minors[index]
    coordinates = (tall*basis.inv()).applyfunc(sp.simplify)
    for idx, row in enumerate(rows):
        if idx in sets[index]:
            continue
        for slot in range(2):
            entry = coordinates[2*idx:2*idx+2, 2*slot:2*slot+2]
            replacement = list(sets[index])
            replacement[slot] = idx
            rep = sp.Matrix.vstack(*(rows[a] for a in replacement))
            assert sp.simplify(rep.det()/basis.det() - entry.det()) == 0
            assert 0 <= entry.det() <= 1
    assert (5*sp.eye(4) - coordinates.H*coordinates).is_positive_definite
    print("6 quaternionic minors; all maximal-row replacement ratios and Gram bound")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run with assertions enabled.")
    probe_endpoints()
    maximal_volume()
