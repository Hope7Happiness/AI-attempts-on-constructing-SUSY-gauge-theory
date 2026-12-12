"""Compare raw bordered Pfaffians with the chiral contact and residue formula."""
from itertools import combinations
from math import factorial
from pathlib import Path
from runpy import run_path

import sympy as sp


def main():
    if not __debug__:
        raise RuntimeError("Run with assertions enabled.")
    algebra = run_path(str(Path(__file__).with_name("check_local_mass_full_output.py")))
    pfaffian, wedge = algebra["pfaffian"], algebra["multiply"]
    quadratic, exponential = algebra["quadratic"], algebra["exponential"]
    identity = sp.eye(4)
    j = sp.Matrix([[0, 1], [-1, 0]])
    charge = sp.diag(j, j, -j, -j)
    inverse_charge = charge.inv()
    skew = sp.zeros(4).row_join(identity).col_join((-identity).row_join(sp.zeros(4)))
    gapped = (sp.eye(8) + 3 * skew / 4).inv()
    zero_pos = sp.diag(1, 1, 1, 1, 0, 0, 0, 0)
    zero_both = sp.diag(1, 1, 0, 0, 1, 1, 0, 0)
    cases = [(gapped, sp.zeros(8)), (sp.eye(8)-zero_pos, zero_pos),
             (zero_pos, sp.eye(8)-zero_pos), (sp.eye(8)-zero_both, zero_both)]
    widths = [9, 81, 9, 81, 9, 81]
    plain = identity.col_join(sp.Matrix([[1, 1, 0, 1], [0, 1, -1, 1]]))
    force = sp.diag(3, 9) * sp.eye(8)[:2, :]
    checked = 0
    for operator, kernel in cases:
        assert operator.T * charge == charge * operator
        assert operator.T + operator == 2 * operator.T * operator
        assert operator * kernel == sp.zeros(8)
        for chirality in (0, 1):
            rows = plain.row_join(sp.zeros(6, 4)) if chirality == 0 else sp.zeros(6, 4).row_join(plain)
            mean = sp.diag(*[1 / sp.sqrt(b) for b in widths]) * rows
            pairing = rows * inverse_charge * rows.T
            noise = sp.zeros(6)
            contact = sp.zeros(6)
            for i, x in enumerate(widths):
                for k, y in enumerate(widths):
                    small, large = sorted((x, y))
                    common = sp.sqrt(sp.Rational(small, large)) / 2
                    noise[i, k] = pairing[i, k] * common * (1-sp.Rational(1, small))
                    contact[i, k] = pairing[i, k] * common * (1+sp.Rational(1, small))
            assert contact == mean * inverse_charge * mean.T + noise
            bare = force * operator
            source_rows = bare.col_join(mean)
            action = charge * operator
            joined = sp.diag(sp.zeros(2), noise).row_join(source_rows).col_join(
                (-source_rows.T).row_join(action))
            mixed = force * inverse_charge * mean.T
            force_self = force * operator * inverse_charge * force.T
            predicted_contact = force_self.row_join(mixed).col_join((-mixed.T).row_join(contact))
            residue_form = quadratic(sp.diag(sp.zeros(2), mean * kernel * inverse_charge * mean.T))
            rank = int(kernel.trace())
            residue = {0: pfaffian(charge * (operator + kernel)) / factorial(rank // 2)}
            for _ in range(rank // 2):
                residue = wedge(residue, residue_form)
            predicted = wedge(exponential(quadratic(predicted_contact)), residue)
            for degree in range(0, 9, 2):
                for selected in combinations(range(8), degree):
                    slots = list(selected) + list(range(8, 16))
                    value = pfaffian(joined.extract(slots, slots))
                    assert value == predicted.get(sum(1 << i for i in selected), 0)
                    checked += 1
    print(f"{checked} exact ordered Pfaffian comparisons passed across both chiralities,")
    print("two block widths, invertible fields, matched/opposite index, and paired kernels.")


if __name__ == "__main__":
    main()
