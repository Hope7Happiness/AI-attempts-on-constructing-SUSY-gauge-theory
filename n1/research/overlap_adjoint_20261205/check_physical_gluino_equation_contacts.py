"""Exact finite tests of the ordered force/field source and interval sums."""
from itertools import combinations
from pathlib import Path
from runpy import run_path

import sympy as sp


def check_sources():
    previous = run_path(str(Path(__file__).with_name("check_local_mass_full_output.py")))
    pfaffian = previous["pfaffian"]
    exponential = previous["exponential"]
    quadratic = previous["quadratic"]
    multiply = previous["multiply"]
    charge = sp.Matrix([[0, -1, 0, 0], [1, 0, 0, 0],
                        [0, 0, 0, 1], [0, 0, -1, 0]])
    identity = sp.eye(4)
    fine_charge = sp.diag(charge, charge)
    rows = (3 * identity).row_join(4 * identity) / 5
    gamma4 = sp.zeros(2).row_join(sp.eye(2)).col_join(sp.eye(2).row_join(sp.zeros(2)))
    skew = sp.zeros(4).row_join(gamma4).col_join((-gamma4).row_join(sp.zeros(4)))
    full = (sp.eye(8) + skew / 2).inv()
    singular = sp.diag(sp.zeros(4), identity)
    blind_rows = sp.zeros(4).row_join(identity)
    for operator, projection in ((full, rows), (singular, rows), (singular, blind_rows)):
        assert operator.T * fine_charge == fine_charge * operator
        assert operator.T + operator == 2 * operator.T * operator
        assert projection * projection.T == identity
        force_rows = 3 * projection * operator
        field_rows = projection / 3  # b=9
        coefficient = force_rows.col_join(field_rows)
        noise = sp.diag(sp.zeros(4), sp.Rational(4, 9) * charge.inv())
        integral = noise.row_join(coefficient).col_join(
            (-coefficient.T).row_join(fine_charge * operator))
        direct = {}
        for degree in range(0, 9, 2):
            for selected in combinations(range(8), degree):
                slots = list(selected) + list(range(8, 16))
                value = pfaffian(integral.extract(slots, slots))
                if value:
                    direct[sum(1 << i for i in selected)] = value

        ordinary = {mask: value for mask, value in direct.items() if not mask & 15}
        mixed = sp.zeros(4).row_join(charge.inv()).col_join(
            charge.inv().row_join(sp.zeros(4)))
        contact = sp.diag(9 * projection * operator * fine_charge.inv() * projection.T,
                          sp.zeros(4))
        assert direct == multiply(exponential(quadratic(contact + mixed)), ordinary)
        subtracted = multiply(exponential(quadratic(-contact)), direct)
        assert subtracted == multiply(exponential(quadratic(mixed)), ordinary)
        for force_mask in range(16):
            force = [i for i in range(4) if force_mask & (1 << i)]
            for field_mask in range(16):
                field = [i for i in range(4) if field_mask & (1 << i)]
                value = subtracted.get(force_mask | (field_mask << 4), 0)
                if len(force) > len(field):
                    assert value == 0
                if len(force) == len(field):
                    sign = (-1) ** (len(force) * (len(force) - 1) // 2)
                    det = charge.inv().extract(force, field).det()
                    assert value == sign * det * pfaffian(fine_charge * operator)
        if operator == singular:
            assert 0 not in ordinary
            assert bool(ordinary) == (projection == rows)
    print("All ordered source coefficients passed on three exact Majorana matrices, "
          "including a detected and an undetected four-dimensional kernel.")


def check_interval_sums():
    decay = sp.Rational(1, 2)
    for width in (3, 9, 27):
        for shift in range(1, 7):
            total = sum(decay ** abs(x - shift * width - y)
                        for x in range(width) for y in range(width))
            closed = (decay ** ((shift - 1) * width + 1)
                      * ((1 - decay ** width) / (1 - decay)) ** 2)
            assert total == closed
    print("All 18 displaced-interval sums passed.")


def check_link_derivatives():
    pauli = (sp.Matrix([[0, 1], [1, 0]]), sp.Matrix([[0, -sp.I], [sp.I, 0]]),
             sp.diag(1, -1))
    generators = [-sp.I * matrix / 2 for matrix in pauli]
    links = [sp.Rational(3, 5) * sp.eye(2) + sp.Rational(8, 5) * generator
             for generator in generators]
    total = links[0] * links[1] * links[2]
    trace = total.trace()
    for position in range(3):
        prefix, suffix = sp.eye(2), sp.eye(2)
        for link in links[:position]:
            prefix = prefix * link
        for link in links[position:]:
            suffix = suffix * link
        first = [(prefix * generator * suffix).trace() for generator in generators]
        second = sum((prefix * generator**2 * suffix).trace() for generator in generators)
        assert sp.simplify(second + 3 * trace / 4) == 0
        quadratic = 2 * sum(value**2 for value in first) + 2 * trace * second
        assert sp.simplify(quadratic + 2 * (trace**2 - 1)) == 0
    print("The three constituent Casimirs agreed on both fundamental and adjoint characters.")


if __name__ == "__main__":
    check_sources()
    check_interval_sums()
    check_link_derivatives()
