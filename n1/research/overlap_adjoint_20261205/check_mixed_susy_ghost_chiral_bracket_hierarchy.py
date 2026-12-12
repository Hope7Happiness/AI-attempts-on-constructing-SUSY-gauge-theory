"""Check the mixed-row identity and the fixed-row variation by raw Pfaffians."""
from itertools import combinations, product
from math import comb
from pathlib import Path
from runpy import run_path

import sympy as sp


def main():
    if not __debug__:
        raise RuntimeError("Run with assertions enabled.")
    pf = run_path(str(Path(__file__).with_name("check_local_mass_full_output.py")))["pfaffian"]
    j = sp.Matrix([[0, 1], [-1, 0]])
    charge = sp.diag(*([j]*3 + [-j]*3))
    ci = charge.inv()
    eye = sp.eye(12)
    skew = sp.zeros(6).row_join(sp.eye(6)).col_join((-sp.eye(6)).row_join(sp.zeros(6)))
    basis = eye[:4, :]
    basis[2, :] = (3*eye[2, :] + 4*eye[4, :])/5
    basis[3, :] = (3*eye[3, :] + 4*eye[5, :])/5
    charged = basis.T * basis
    accidental = sp.diag(1, 1, 0, 0, 0, 0, 1, 1, 0, 0, 0, 0)
    # An even chirality-preserving map; the actual Wilson-link bracket signs
    # have their separate exact test in check_mixed_ghost_translation.py.
    linear = sp.diag(*range(1, 13))
    linear[0, 2], linear[3, 5] = 2, -1
    comparisons = 0
    detected = set()
    for label, kernel in [("vacuum", sp.zeros(12)), ("charged", charged),
                          ("accidental", accidental)]:
        complement = eye - kernel
        mixing = complement * skew * complement / 2
        operator = (eye + mixing).inv() * complement
        part_inverse = (eye + mixing) * complement
        assert operator * part_inverse == complement == part_inverse * operator
        action = charge * operator
        reduced = pf(charge * (operator + kernel))
        q = int(kernel.trace())

        def integral(rows):
            if len(rows) != q:
                return 0
            matrix = sp.Matrix.vstack(*rows) if rows else sp.zeros(0, 12)
            return reduced * pf(-matrix * kernel * ci * matrix.T)

        def direct(source, counterterm):
            border = counterterm.row_join(source).col_join((-source.T).row_join(action))
            return (-1)**(source.rows//2) * pf(border)

        for d in (0, 2, 4, 6):
            ordinary = [eye[i, :] for i in range(d)]
            rows = eye[:d, :]
            contacts = -rows * ci * rows.T
            for uidx, vidx in product(range(6, 12), range(6)):
                u, v = eye[uidx, :], eye[vidx, :]
                predicted = (-u * part_inverse * ci * v.T)[0] * integral(ordinary)
                for jpos, fj in enumerate(ordinary):
                    rest = ordinary[:jpos] + ordinary[jpos+1:]
                    same = integral([v, *rest])
                    for kpos, fk in enumerate(rest):
                        same += ((-1)**kpos * (-v * ci * fk.T)[0]
                                 * integral(rest[:kpos] + rest[kpos+1:]))
                    predicted += (-1)**(jpos+1) * (-u * part_inverse * ci * fj.T)[0] * same
                measured = direct(u.col_join(v).col_join(rows), sp.diag(sp.zeros(2), contacts))
                assert measured == predicted
                if measured:
                    assert label != "accidental" and q == 4*(d//4)
                    detected.add((label, d))
                comparisons += 1

            predicted = 0
            for i, fi in enumerate(ordinary):
                replaced = ordinary.copy()
                replaced[i] = fi * linear
                predicted += integral(replaced)
            for i, jpos in combinations(range(d), 2):
                keep = [row for n, row in enumerate(ordinary) if n not in (i, jpos)]
                change = ordinary[i] * (linear*ci + ci*linear.T) * ordinary[jpos].T
                predicted -= (-1)**(jpos-i-1) * change[0] * integral(keep)
            # With the subtraction fixed, this raw word is a polynomial of
            # degree at most d in the linear parameter. Differentiate it exactly.
            baseline = direct(rows, contacts)
            measured = 0
            for sample in range(1, d+1):
                value = direct(rows*(eye + sample*linear), contacts)
                measured += sp.Rational((-1)**(sample-1)*comb(d, sample), sample)*(value-baseline)
            assert measured == predicted
            comparisons += 1
    assert detected == {("vacuum", 0), ("vacuum", 2), ("charged", 4), ("charged", 6)}
    print(f"{comparisons} exact two-row and mixed-bracket derivative comparisons passed.")
    print("Detected kernel sectors in the two-row fixtures:", sorted(detected))


if __name__ == "__main__":
    main()
