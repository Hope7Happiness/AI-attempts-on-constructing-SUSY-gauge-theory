#!/usr/bin/env python3
"""Exact full-six-mode checks for the coincident bilinear theorem.

The finite algebra is not a gauge simulation or a proof of continuum claims.
All 64 Fock states and all twelve canonical field positions are retained.
"""

from pathlib import Path
import hashlib
import json
import sys

import sympy as sym


HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]
ASSERTIONS = 0


def check(condition, label):
    global ASSERTIONS
    if not bool(condition):
        raise AssertionError(label)
    ASSERTIONS += 1


def git_blob(data):
    return hashlib.sha1(b"blob " + str(len(data)).encode() + b"\0" + data).hexdigest()


def source_bytes():
    manifest = json.loads((HERE / "optimal_coincident_bilinear_sources.json").read_text())
    checked = []
    for row in manifest["repository_sources"]:
        data = (ROOT / row["path"]).read_bytes()
        check(len(data) == row["bytes"], "immutable source byte count")
        check(hashlib.sha256(data).hexdigest() == row["sha256"], "immutable source SHA-256")
        check(git_blob(data) == row["git_blob"], "immutable source Git blob")
        checked.append({"path": row["path"], "git_blob": row["git_blob"]})
    return checked


def annihilator(index, count=6):
    entries = {}
    for state in range(1 << count):
        if state & (1 << index):
            sign = (-1) ** ((state & ((1 << index) - 1)).bit_count())
            entries[state ^ (1 << index), state] = sign
    return sym.SparseMatrix(1 << count, 1 << count, entries)


def whole_bilinear(left, right, annihilation):
    """Map the entire Grassmann product, with all contacts and signs."""
    count = len(annihilation)
    creation = [operator.H for operator in annihilation]
    answer = sym.SparseMatrix(annihilation[0].rows, annihilation[0].cols, {})
    for first, coefficient_first in enumerate(left):
        if coefficient_first == 0:
            continue
        for second, coefficient_second in enumerate(right):
            if coefficient_second == 0:
                continue
            if first < count and second < count:
                image = annihilation[first] * annihilation[second]
            elif first < count:
                image = annihilation[first] * creation[second - count]
            elif second < count:
                image = -annihilation[second] * creation[first - count]
            else:
                image = creation[first - count] * creation[second - count]
            answer += coefficient_first * coefficient_second * image
    return answer


def linear_image(row, annihilation):
    operators = annihilation + [operator.H for operator in annihilation]
    return sum((coefficient * operator for coefficient, operator in zip(row, operators)),
               sym.SparseMatrix(operators[0].rows, operators[0].cols, {}))


def complete_algebra():
    operators = [annihilator(index) for index in range(6)]
    identity = sym.eye(64)
    zero = sym.zeros(64)
    for first in range(6):
        for second in range(6):
            check(operators[first] * operators[second].H
                  + operators[second].H * operators[first]
                  == (1 if first == second else 0) * identity,
                  "all full-mode annihilation-creation anticommutators")
            check(operators[first] * operators[second]
                  + operators[second] * operators[first] == zero,
                  "all full-mode annihilation anticommutators")
            check(operators[first].H * operators[second].H
                  + operators[second].H * operators[first].H == zero,
                  "all full-mode creation anticommutators")
    rows = [[sym.Integer(first == second) for second in range(12)]
            for first in range(12)]
    linear = operators + [operator.H for operator in operators]
    for first in range(12):
        for second in range(12):
            product = linear[first] * linear[second]
            contact = product[63, 63]
            image = whole_bilinear(rows[first], rows[second], operators)
            check(image == product - contact * identity,
                  "every complete basis-row contact agrees with the filled-state identity")
            check(image == -whole_bilinear(rows[second], rows[first], operators),
                  "whole source map is alternating in every basis row")
    return operators


def equality_fixture(operators):
    # Keep rational unnormalized rows. Each has squared norm two.
    left = [sym.Integer(0)] * 12
    right = [sym.Integer(0)] * 12
    left[0], left[7] = sym.Integer(1), sym.Integer(1)
    right[1], right[6] = sym.Integer(1), sym.Integer(-1)
    image = whole_bilinear(left, right, operators)
    expected = (operators[0] * operators[1]
                - operators[0] * operators[0].H
                - operators[1] * operators[1].H
                + operators[0].H * operators[1].H)
    check(image == expected, "sharp fixture includes the positive creation-pair sign")
    coefficient_rows = sym.Matrix([left, right])
    check(coefficient_rows * coefficient_rows.H == 2 * sym.eye(2),
          "sharp fixture has full two-row Gram determinant four")
    complete_linear_product = linear_image(left, operators) * linear_image(right, operators)
    check(complete_linear_product[63, 63] == 1, "unnormalized sharp fixture has contact one")
    check(image == complete_linear_product - sym.eye(64), "contact is retained at equality")
    for spectator in range(2, 6):
        occupation = operators[spectator].H * operators[spectator]
        check(image * occupation == occupation * image,
              "each remaining full spectator occupation remains represented")
    spectral = sym.Symbol("spectral")
    polynomial = (image.H * image).charpoly(spectral).as_expr()
    expected_polynomial = (spectral - 1)**32 * (spectral**2 - 6*spectral + 1)**16
    check(sym.expand(polynomial - expected_polynomial) == 0,
          "all 64 exact squared singular values have the stated spectator multiplicities")
    check(sym.expand((1 + sym.sqrt(2))**2 - (3 + 2*sym.sqrt(2))) == 0,
          "exact largest singular value of the unnormalized full fixture")
    check((1 + sym.sqrt(2))/2 > 1, "a degree-two constant one is impossible")
    check((1 + sym.sqrt(2))/2 < 2, "the sharp degree-two constant improves the prior bound")
    return image


def nonzero_pairing_metric(operators, equality_image):
    """Nonzero pairing on the complete Fock space, with four spectators."""
    identity = sym.eye(64)
    zero = sym.zeros(64)
    middle = sym.zeros(64)
    middle_half = sym.zeros(64)
    density_half = sym.zeros(64)
    density_inverse_half = sym.zeros(64)
    for state in range(64):
        first_occupied = bool(state & 1)
        second_occupied = bool(state & 2)
        value = (sym.Rational(1, 2) if first_occupied else sym.Integer(1))
        value *= 2 if second_occupied else 1
        middle[state, state] = value
        middle_half[state, state] = sym.sqrt(value)
        if first_occupied != second_occupied:
            density_half[state, state] = sym.sqrt(value)
            density_inverse_half[state, state] = 1 / sym.sqrt(value)
    for spectator_bits in range(16):
        empty = spectator_bits << 2
        filled = empty | 3
        density_half[empty, empty] = sym.Rational(17, 10)
        density_half[empty, filled] = sym.Rational(3, 5)
        density_half[filled, empty] = sym.Rational(3, 5)
        density_half[filled, filled] = sym.Rational(4, 5)
        density_inverse_half[empty, empty] = sym.Rational(4, 5)
        density_inverse_half[empty, filled] = -sym.Rational(3, 5)
        density_inverse_half[filled, empty] = -sym.Rational(3, 5)
        density_inverse_half[filled, filled] = sym.Rational(17, 10)
    pairing = identity - sym.Rational(3, 2) * operators[0] * operators[1]
    density = pairing * middle * pairing.H
    check(density_half * density_half == density, "complete nonzero-pairing density square root")
    check(density_half * density_inverse_half == identity,
          "complete density inverse half without deleting any occupation")
    unitary = density_inverse_half * pairing * middle_half
    check(unitary * unitary.H == identity and unitary.H * unitary == identity,
          "exact polar factor is unitary on all 64 states")
    metric = [sym.Rational(1, 2), sym.Integer(2)] + [sym.Integer(1)]*4
    transformed = [density_inverse_half * operator * density_half for operator in operators]
    for first in range(6):
        check(transformed[first] == unitary * (sym.sqrt(metric[first])*operators[first]) * unitary.H,
              "exact full polar source identity")
        for second in range(6):
            check(transformed[first] * transformed[second].H
                  + transformed[second].H * transformed[first]
                  == (metric[first] if first == second else 0)*identity,
                  "all nontrivial-metric full source anticommutators")
            check(transformed[first] * transformed[second]
                  + transformed[second] * transformed[first] == zero,
                  "all nonzero-pairing annihilation anticommutators")
    left = [sym.Integer(0)] * 12
    right = [sym.Integer(0)] * 12
    left[0], left[7] = sym.sqrt(2), 1/sym.sqrt(2)
    right[1], right[6] = 1/sym.sqrt(2), -sym.sqrt(2)
    coefficient_rows = sym.Matrix([left, right])
    full_metric = sym.diag(*(metric + metric))
    check(coefficient_rows * full_metric * coefficient_rows.H == 2*sym.eye(2),
          "nonzero-pairing fixture uses the exact full metric Gram determinant")
    check(whole_bilinear(left, right, transformed) == unitary * equality_image * unitary.H,
          "sharp whole bilinear survives the full nonzero-pairing unitary with its contact")


def exact_constant_and_pressure():
    spectral = sym.Symbol("spectral")
    triangular = sym.Matrix([[sym.Rational(1, 2), 1], [0, sym.Rational(1, 2)]])
    characteristic = (triangular.H*triangular).charpoly(spectral).as_expr()
    check(characteristic == spectral**2 - sym.Rational(3, 2)*spectral + sym.Rational(1, 16),
          "exact extremal two-by-two squared-singular-value polynomial")
    check(sym.simplify(characteristic.subs(spectral, (3+2*sym.sqrt(2))/4)) == 0,
          "exact extremal squared norm")
    # Verify the stated convex decomposition throughout a finite rational grid.
    # The analytic proof uses the displayed identity for every real point.
    for denominator in range(1, 9):
        for numerator_left in range(denominator + 1):
            for numerator_right in range(denominator - numerator_left + 1):
                left = sym.Rational(numerator_left, denominator)
                right = sym.Rational(numerator_right, denominator)
                matrix = sym.Matrix([[sym.Rational(1, 2), left], [right, sym.Rational(1, 2)]])
                check(matrix == left*triangular + right*triangular.T
                      + (1-left-right)*sym.eye(2)/2,
                      "exact full-simplex matrix decomposition")
    check(sym.simplify(6*(1+sym.sqrt(2))/2 - 3*(1+sym.sqrt(2))) == 0,
          "complete nuclear-norm-six bond multiplier")
    check(sym.simplify(12*3*(1+sym.sqrt(2)) - 36*(1+sym.sqrt(2))) == 0,
          "three seams and three cut-and-reclose stages retain multiplier twelve")
    check(36*2592 == 93312, "original mass-window pressure coefficient")
    check(36*4 == 144, "original moving-coupling logarithmic coefficient")
    check(3*2*6 == 36, "unchanged full-hyperplane gauge coefficient")


def main():
    checked_sources = source_bytes()
    operators = complete_algebra()
    equality_image = equality_fixture(operators)
    nonzero_pairing_metric(operators, equality_image)
    exact_constant_and_pressure()
    result = {
        "passed": True,
        "input_main": "fc5e916a1e54ce8b706c9bd33968612c6573233f",
        "command": "python3 -I -B n1/research/joint60_followup_20261209/wilson/check_optimal_coincident_bilinear.py",
        "exact_assertions": ASSERTIONS,
        "complete_fock_dimension": 64,
        "canonical_mode_count": 6,
        "full_field_position_count": 12,
        "retained_spectator_mode_count": 4,
        "normalized_sharp_constant": "(1+sqrt(2))/2",
        "unnormalized_squared_singular_polynomial": "(x-1)^32*(x^2-6*x+1)^16",
        "nonzero_pairing": "A_12=3/2; M=diag(1/2,2,1,1,1,1)",
        "source_checks": checked_sources,
        "source_files_verified": len(checked_sources),
        "additional_original_transfer_source_counted_in_replay": False,
        "python_version": sys.version.split()[0],
        "sympy_version": sym.__version__,
        "scope": "Exact complete Fock source identities, sharp finite equality, nonzero pairing and pressure constants; no Haar integration, continuum claim or scoring assertion."
    }
    payload = json.dumps(result, indent=2, sort_keys=True) + "\n"
    (HERE / "optimal_coincident_bilinear_checks.json").write_text(payload)
    print(payload, end="")


if __name__ == "__main__":
    main()
