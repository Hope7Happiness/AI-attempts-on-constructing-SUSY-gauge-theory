"""Ordered current-row check with a nonlocal four-dimensional chiral kernel."""
from pathlib import Path
from runpy import run_path

import sympy as sp


def main():
    if not __debug__:
        raise RuntimeError("Run with assertions enabled.")
    pf = run_path(str(Path(__file__).with_name("check_local_mass_full_output.py")))["pfaffian"]
    identity = sp.eye(16)
    j = sp.Matrix([[0, 1], [-1, 0]])
    charge = sp.diag(*([j] * 4 + [-j] * 4))
    ci = charge.inv()
    kernel_rows = identity[:4, :]
    kernel_rows[2, :] = (3 * identity[2, :] + 4 * identity[6, :]) / 5
    kernel_rows[3, :] = (3 * identity[3, :] + 4 * identity[7, :]) / 5
    charged = kernel_rows.T * kernel_rows
    accidental = sp.diag(1, 1, *([0] * 6), 1, 1, *([0] * 6))
    results = {}
    skew = sp.zeros(8).row_join(sp.eye(8)).col_join((-sp.eye(8)).row_join(sp.zeros(8)))
    tests = [(u, tuple(range(d))) for u in (1, 3, 5, 7, 9, 11, 13, 15)
             for d in (1, 3, 5, 7)]
    for label, kernel in [("invertible", sp.zeros(16)), ("charged", charged),
                          ("accidental", accidental)]:
        complement = identity - kernel
        mixing = complement * skew * complement / 2
        operator = (identity + mixing).inv() * complement
        partial_inverse = (identity + mixing) * complement
        action = charge * operator
        assert kernel**2 == kernel and action.T == -action
        assert operator.T + operator == 2 * operator.T * operator
        assert operator * partial_inverse == complement == partial_inverse * operator
        nullity = int(kernel.trace())
        reduced = pf(charge * (operator + kernel))
        for u, ordinary in tests:
            indices = [u, *ordinary]
            rows = identity[indices, :]
            # External index 0 is uncentered. Wick-subtract only the ordinary rows.
            source_contact = sp.zeros(len(indices))
            source_contact[1:, 1:] = -rows[1:, :] * ci * rows[1:, :].T
            full = source_contact.row_join(rows).col_join((-rows.T).row_join(action))
            direct = (-1)**(len(indices)//2) * pf(full)

            def residue(slots):
                if len(slots) != nullity:
                    return 0
                active = identity[list(slots), :] if slots else sp.zeros(0, 16)
                return reduced * pf(-active * kernel * ci * active.T)

            answer = residue(indices) if u < 8 else 0
            contraction = -ci if u < 8 else -partial_inverse * ci
            for position, row in enumerate(ordinary):
                rest = ordinary[:position] + ordinary[position+1:]
                answer += (-1)**position * contraction[u, row] * residue(rest)
            assert direct == answer
            results[label, u, len(ordinary)] = direct
    assert results["charged", 7, 3] != 0  # Different site, visible via the kernel.
    assert results["charged", 7, 5] == 0  # No current-to-probe contact.
    assert results["charged", 5, 5] != 0  # Current can contract the fifth probe.
    assert results["charged", 13, 5] != 0  # The opposite row uses the complementary inverse.
    assert all(value == 0 for (_, u, degree), value in results.items()
               if u >= 8 and degree % 4 == 3)
    assert all(value == 0 for (label, _, degree), value in results.items()
               if label == "accidental" or (label == "invertible" and degree >= 3))
    print(f"{len(results)} ordered Wick/cofactor comparisons passed, including")
    print("both Weyl components, the complementary inverse, and the separated degree-five test.")


if __name__ == "__main__":
    main()
