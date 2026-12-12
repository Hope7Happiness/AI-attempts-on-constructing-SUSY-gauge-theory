"""Exact checker for one-mass projected scalar insertions and hard contractions."""

from collections import defaultdict
from itertools import combinations
from pathlib import Path
import sys

import sympy as sp

sys.path.insert(0, str(Path(__file__).resolve().parent))
from check_positive_mass_reconstruction import (
    direct_zero, fixture, full_pf, multiply_forms, principal_pfaffians, wedge_sign,
)


def insertions(case, squared_cutoff, expected_rank, width=3, mass=sp.Rational(1, 4)):
    fine, charge, q, terminal_charge, _ = case
    dimension = fine.rows
    squared = fine.T * fine
    assert squared.is_diagonal()
    soft = sp.diag(*(int(bool(x <= squared_cutoff)) for x in squared.diagonal()))
    hard = sp.eye(dimension) - soft
    assert soft.trace() == expected_rank
    assert (soft*fine - fine*soft).is_zero_matrix

    ordinary = fine + mass*(sp.eye(dimension)-fine)
    hybrid = fine + mass*soft*(sp.eye(dimension)-fine)
    vacuum = full_pf(charge*ordinary) / full_pf(charge)
    hard_weight = full_pf(charge*hybrid) / full_pf(charge*ordinary)
    assert 0 < hard_weight < 1
    hard_change = q * (hybrid.inv() - ordinary.inv()) * q.T / width
    assert hard_change != sp.zeros(q.rows)
    assert hard_change == q * hard * (hybrid.inv() - ordinary.inv()) * q.T / width
    corrected = principal_pfaffians(hard_change * terminal_charge.inv())
    hard_contacts = [corrected(mask) for mask in range(1 << q.rows)]

    bare = sp.Rational(width - 1, 2*width)
    ordinary_bordered = (charge*ordinary).row_join(-q.T).col_join(
        q.row_join(width*bare*terminal_charge.inv()))
    ordinary_moment = principal_pfaffians(ordinary_bordered)
    scalar = charge*soft*(sp.eye(dimension)-fine)
    scalar_moment = principal_pfaffians(scalar)
    labels = [i for i in range(dimension) if soft[i, i]]
    terms = []
    for degree in range(0, len(labels) + 1, 2):
        for subset in combinations(labels, degree):
            mask = sum(1 << i for i in subset)
            coefficient = scalar_moment(mask)
            if coefficient:
                terms.append((mask, coefficient, degree // 2))

    orientation = full_pf(charge)
    signed = []
    used_orders = set()
    for word in range(1 << q.rows):
        full = (1 << dimension) - 1 + (word << dimension)
        by_order = defaultdict(int)
        for mask, coefficient, order in terms:
            complementary = full ^ mask
            by_order[order] += wedge_sign(mask, complementary) * coefficient * ordinary_moment(complementary)
        used_orders.update(j for j, moment in by_order.items() if moment)
        signed.append(sum((-mass)**j * moment for j, moment in by_order.items()) /
                      (vacuum * orientation * width**(word.bit_count() // 2)))
    assert max(used_orders) == expected_rank // 2
    direct = direct_zero(case, width)
    changed = [vacuum * hard_weight * value for value in multiply_forms(hard_contacts, signed)]
    assert changed == direct
    assert not any(changed) or changed != [vacuum * hard_weight * value for value in signed]
    return len(direct)


def main():
    if not __debug__:
        raise RuntimeError("Run with assertions enabled.")
    vector = sp.Matrix([1, 2, 2, 1])
    rows = (sp.eye(4) - 2*vector*vector.T / vector.dot(vector))[:2, :]
    partial = sp.Matrix([[sp.Rational(3, 5), 0, sp.Rational(4, 5), 0], [0, 1, 0, 0]])
    tests = [
        (fixture((), rows, False), sp.Rational(1, 3), 8),
        (fixture((3,), rows, True), sp.Rational(1, 4), 4),
        (fixture((2, 3), partial, False), sp.Rational(1, 4), 8),
    ]
    count = sum(insertions(*test) for test in tests)
    print(f"Verified {count} exact ordered source slots, hard contacts and projected insertion degrees.")


if __name__ == "__main__":
    main()
