#!/usr/bin/env python3
"""Exact finite checks for the Dec08 Wilson boundary-operator supplier.

The finite matrices test transfer/order, contraction and commutator identities.
They are not a truncation of the physical Wilson--Majorana integral and do not
evaluate that integral or prove the analytic limits in the accompanying note.
"""

from __future__ import annotations

import argparse
from collections import Counter
import hashlib
from itertools import combinations, product
import json
from pathlib import Path

import sympy as sp


COUNTS: Counter[str] = Counter()


def check(condition: bool, group: str, description: str) -> None:
    if not condition:
        raise AssertionError(f"{group}: {description}")
    COUNTS[group] += 1


def scalar_equal(left: sp.Expr, right: sp.Expr, group: str, description: str) -> None:
    check(sp.cancel(sp.expand_complex(left - right)) == 0, group, description)


def matrix_equal(left: sp.Matrix, right: sp.Matrix, group: str, description: str) -> None:
    check(left.shape == right.shape, group, f"{description}: shape")
    for row in range(left.rows):
        for col in range(left.cols):
            scalar_equal(left[row, col], right[row, col], group,
                         f"{description}: entry {row},{col}")


def positive_by_principal_minors(matrix: sp.Matrix, group: str, description: str) -> None:
    matrix_equal(matrix, matrix.conjugate().T, group, f"{description}: Hermitian")
    for degree in range(1, matrix.rows + 1):
        for indices in combinations(range(matrix.rows), degree):
            minor = sp.cancel(sp.expand_complex(matrix.extract(indices, indices).det()))
            check(minor.is_Rational and minor >= 0, group,
                  f"{description}: principal minor {indices}")


def thermal_path_sum(transfer: sp.Matrix, period: int,
                     marks: dict[int, sp.Matrix]) -> sp.Expr:
    total = sp.Integer(0)
    for path in product(range(transfer.rows), repeat=period):
        term = sp.Integer(1)
        for t in range(period):
            term *= transfer[path[t], path[(t + 1) % period]]
            if not term:
                break
        if term:
            for t, mark in marks.items():
                term *= mark[path[t], path[t]]
            total += term
    return total


def half_history(transfer: sp.Matrix, half_period: int,
                 history: list[tuple[int, sp.Matrix]]) -> sp.Matrix:
    result = sp.eye(transfer.rows)
    previous = 0
    for time, mark in history:
        result = result * transfer ** (time - previous) * mark
        previous = time
    return result * transfer ** (half_period - previous)


def transfer_checks() -> None:
    fixtures = [
        sp.Matrix([[sp.Rational(3, 4), sp.Rational(1, 4)],
                   [sp.Rational(1, 4), sp.Rational(3, 4)]]),
        sp.Matrix([[sp.Rational(4, 5), sp.Rational(1, 10), 0],
                   [sp.Rational(1, 10), sp.Rational(3, 5), sp.Rational(1, 20)],
                   [0, sp.Rational(1, 20), sp.Rational(2, 5)]])
    ]
    for fixture, transfer in enumerate(fixtures):
        size = transfer.rows
        positive_by_principal_minors(transfer, "transfer_positivity", str(fixture))
        first = sp.diag(*[sp.Rational((-1) ** j, j + 1) for j in range(size)])
        second = sp.diag(*[sp.Rational(j - 1, j + 2) for j in range(size)])
        boundary = sp.diag(*[sp.Rational((-1) ** j, j + 1) for j in range(size)])
        check(transfer * first != first * transfer, "noncommuting_controls", str(fixture))
        half_period = 3
        period = 2 * half_period
        histories = [[], [(1, first)], [(2, second)], [(1, first), (2, second)]]
        halves = [half_history(transfer, half_period, history) for history in histories]
        normalization = sp.trace(transfer ** period)
        scalar_equal(thermal_path_sum(transfer, period, {}), normalization,
                     "thermal_path_identity", f"{fixture}: normalization")
        check(normalization > 0, "thermal_path_identity", f"{fixture}: normalization positive")
        for left, left_history in enumerate(histories):
            for right, right_history in enumerate(histories):
                marks: dict[int, sp.Matrix] = {}
                for t, mark in left_history:
                    marks[period - t] = mark.conjugate()
                for t, mark in right_history:
                    marks[t] = marks.get(t, sp.eye(size)) * mark
                expected = sp.trace(halves[left].conjugate().T * halves[right])
                scalar_equal(thermal_path_sum(transfer, period, marks), expected,
                             "thermal_path_identity", f"{fixture}: pair {left},{right}")
                marked = dict(marks)
                marked[0] = boundary.conjugate().T * boundary
                expected_marked = sp.trace(halves[left].conjugate().T *
                                           boundary.conjugate().T * boundary * halves[right])
                scalar_equal(thermal_path_sum(transfer, period, marked), expected_marked,
                             "boundary_path_identity", f"{fixture}: pair {left},{right}")
        # A redundant history supplies a genuine null vector, which must stay null.
        halves.append(halves[0] - 2 * halves[1] + 3 * halves[2])
        gram = sp.Matrix([[sp.trace(left.conjugate().T * right) / normalization
                           for right in halves] for left in halves])
        marked_gram = sp.Matrix([[sp.trace(left.conjugate().T * boundary.conjugate().T *
                                          boundary * right) / normalization
                                  for right in halves] for left in halves])
        positive_by_principal_minors(gram, "history_gram", str(fixture))
        positive_by_principal_minors(gram - marked_gram, "boundary_contraction", str(fixture))
        null = sp.Matrix([-1, 2, -3, 0, 1])
        matrix_equal(gram * null, sp.zeros(len(halves), 1), "null_descent", f"{fixture}: source")
        matrix_equal(marked_gram * null, sp.zeros(len(halves), 1),
                     "null_descent", f"{fixture}: boundary")
        # This verifies the full two-cut boundary product, not a scalar bound only.
        for index, half in enumerate(halves):
            matrix_equal(first * (second * half), (first * second) * half,
                         "boundary_product", f"{fixture}: history {index}")


def coincidence_checks() -> dict[str, str]:
    transfer = sp.Matrix([[sp.Rational(3, 4), sp.Rational(1, 4)],
                          [sp.Rational(1, 4), sp.Rational(3, 4)]])
    mark = sp.diag(1, -1)
    unit = sp.ones(2, 1)
    matrix_equal(mark ** 2, sp.eye(2), "coincident_label", "microscopic square")
    scalar_equal(transfer.det(), sp.Rational(1, 2), "coincident_label", "two eigenvalues product")
    matrix_equal(transfer * unit, unit, "coincident_label", "stationary vector")
    for distance in range(17):
        covariance = (unit.T * mark * transfer ** distance * mark * unit)[0] / 2
        scalar_equal(covariance, sp.Rational(1, 2) ** distance,
                     "coincident_covariance", f"distance {distance}")
    for cells in range(1, 33):
        direct = (cells + 2 * sum((cells - r) * sp.Rational(1, 2) ** r
                                 for r in range(1, cells))) / sp.Integer(cells) ** 2
        closed = (3 * cells - 4 + sp.Rational(2) ** (2 - cells)) / sp.Integer(cells) ** 2
        scalar_equal(direct, closed, "cell_variance", f"closed sum at {cells}")
        check(0 <= direct <= sp.Rational(3, cells), "cell_variance", f"bound at {cells}")
    for weights in [[1, -1, 1], [1, 0, -2, 3],
                    [sp.Rational(1, 3), sp.Rational(-2, 5), sp.Rational(3, 7), sp.Rational(-4, 9)]]:
        variance = sum(sp.conjugate(weights[k]) * weights[l] * sp.Rational(1, 2) ** abs(k-l)
                       for k in range(len(weights)) for l in range(len(weights)))
        bound = 3 * sum(abs(w) ** 2 for w in weights)
        check(0 <= variance <= bound, "signed_cell_bound", str(weights))
    return {
        "transfer_eigenvalues": "1, 1/2",
        "covariance": "2^(-|k-l|)",
        "unit_interval_variance_at_a_equal_1_over_n": "(3*n-4+2^(2-n))/n^2",
        "variance_upper_bound": "3*a*||f||_2^2",
        "limiting_trace_square": "0",
        "separate_microscopic_square_label": "1"
    }


def energy_checks() -> None:
    # h(t)=t^6 exp(-t)/6! for t>=0. Its derivatives through order five
    # have the required integrable boundary behavior. Their Fourier values
    # are rational over Q(i) at rational energies, so no float is used.
    power = 6
    energies = [sp.Rational(0), sp.Rational(2, 3), sp.Rational(5, 4)]
    hamiltonian = sp.diag(*energies)
    mark = sp.Matrix([[sp.Rational(1, 4), sp.Rational(1, 5), sp.Rational(-1, 7)],
                      [sp.Rational(1, 5), sp.Rational(-1, 3), sp.Rational(1, 6)],
                      [sp.Rational(-1, 7), sp.Rational(1, 6), sp.Rational(2, 5)]])
    positive_by_principal_minors(sp.eye(3) + mark, "initial_operator_bound", "plus")
    positive_by_principal_minors(sp.eye(3) - mark, "initial_operator_bound", "minus")
    derivative_matrices = []
    for order in range(6):
        matrix = sp.zeros(3)
        for row in range(3):
            for col in range(3):
                difference = energies[row] - energies[col]
                direct = sum(sp.binomial(order, j) * (-1) ** (order-j) /
                             (1-sp.I*difference) ** (power-j+1) for j in range(order+1))
                expected = (-sp.I*difference) ** order / (1-sp.I*difference) ** (power+1)
                scalar_equal(direct, expected, "fourier_integration_by_parts",
                             f"order {order}: {row},{col}")
                matrix[row, col] = sp.cancel(sp.expand_complex(mark[row, col] * direct))
        derivative_matrices.append(matrix)
        matrix_equal(matrix, matrix.conjugate().T, "smeared_adjoint", f"order {order}")
        # ||h^(order)||_1 <= 2^order from its exact signed gamma-density sum.
        positive_by_principal_minors(4 ** order * sp.eye(3) - matrix.conjugate().T * matrix,
                                     "derivative_operator_bound", f"order {order}")
    current = derivative_matrices[0]
    for order in range(6):
        matrix_equal(current, sp.I ** order * derivative_matrices[order],
                     "nested_commutator", f"order {order}")
        right = sp.zeros(3)
        for q in range(order+1):
            right += sp.binomial(order, q) * sp.I ** q * derivative_matrices[q] * hamiltonian ** (order-q)
        matrix_equal(hamiltonian ** order * derivative_matrices[0], right,
                     "energy_graph_identity", f"order {order}")
        current = hamiltonian * current - current * hamiltonian
    wrong = hamiltonian * derivative_matrices[0] - derivative_matrices[0] * hamiltonian + \
        sp.I * derivative_matrices[1]
    check(any(sp.simplify(entry) != 0 for entry in wrong),
          "commutator_sign_control", "opposite sign is rejected")


def audit_sources(source_root: Path | None) -> list[dict[str, str]]:
    if source_root is None:
        return []
    manifest = json.loads(Path(__file__).with_name("wilson_boundary_operators_dec08_sources.json").read_text())
    receipt = []
    for source in manifest["sources"]:
        path = source_root / source["cache_name"]
        data = path.read_bytes()
        actual = hashlib.sha1(b"blob " + str(len(data)).encode() + b"\0" + data).hexdigest()
        check(actual == source["git_blob"], "immutable_source_audit", source["path"])
        receipt.append({"path": source["path"], "commit": source["commit"], "git_blob": actual})
    return receipt


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--source-root", type=Path)
    args = parser.parse_args()
    sources = audit_sources(args.source_root)
    transfer_checks()
    counterexample = coincidence_checks()
    energy_checks()
    print(json.dumps({
        "status": "passed",
        "arithmetic": "exact integers and rationals over Q(i), SymPy " + sp.__version__,
        "named_exact_assertions": dict(sorted(COUNTS.items())),
        "total_exact_assertions": sum(COUNTS.values()),
        "source_audit": sources,
        "positive_transfer_coincidence_counterexample": counterexample,
        "scope": "Finite algebra and source identity only; no interacting Haar integral or numerical continuum proof."
    }, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
