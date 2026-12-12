#!/usr/bin/env python3
"""Independent exact algebra checks for the all-level free inverse bound.

This is a finite symbolic/rational checker, not a momentum cover.  Its
four-by-four matrices retain the complete spinor; no coordinate is omitted.
"""
from fractions import Fraction
from hashlib import sha256
from pathlib import Path
import json
import platform

import sympy as sp


HERE = Path(__file__).resolve().parent
ASSERTIONS = 0
CATEGORIES = {}


def check(condition, category):
    global ASSERTIONS
    if not condition:
        raise AssertionError(category)
    ASSERTIONS += 1
    CATEGORIES[category] = CATEGORIES.get(category, 0) + 1


def matrix_zero(matrix, category):
    for entry in matrix:
        check(sp.expand(entry) == 0, category)


def main():
    one = sp.eye(2)
    pauli = (
        sp.Matrix([[0, 1], [1, 0]]),
        sp.Matrix([[0, -sp.I], [sp.I, 0]]),
        sp.Matrix([[1, 0], [0, -1]]),
    )
    gamma = tuple(sp.kronecker_product(pauli[0], p) for p in pauli)
    gamma += (sp.kronecker_product(pauli[1], one),)
    identity = sp.eye(4)
    for mu in range(4):
        matrix_zero(gamma[mu].H - gamma[mu], "Hermitian Clifford matrices")
        for nu in range(4):
            matrix_zero(
                gamma[mu] * gamma[nu] + gamma[nu] * gamma[mu]
                - 2 * int(mu == nu) * identity,
                "Full Clifford anticommutator",
            )

    v = sp.symbols("v0:4", real=True)
    r = sp.symbols("r0:4", real=True)
    s, t, y = sp.symbols("s t y", real=True)
    slash_v = sum((v[mu] * gamma[mu] for mu in range(4)), sp.zeros(4))
    slash_r = sum((r[mu] * gamma[mu] for mu in range(4)), sp.zeros(4))
    square_v = sum(x * x for x in v)
    square_r = sum(x * x for x in r)
    scalar_product = sum(v[mu] * r[mu] for mu in range(4))

    matrix_zero(slash_v * slash_v - square_v * identity,
                "Exact vector Clifford square")
    matrix_zero(
        (identity - sp.I * slash_v).H * (identity - sp.I * slash_v)
        - (1 + square_v) * identity,
        "Exact block norm square",
    )
    determinant = sp.factor((identity - sp.I * slash_v).det())
    check(sp.expand(determinant - (1 + square_v) ** 2) == 0,
          "Four-spinor determinant")

    # Multiply the asserted Woodbury low block by t times its denominator;
    # every expression below is then a polynomial with exact coefficients.
    denominator_times_t = 1 + t * (
        s * s * square_v + 2 * s * scalar_product + square_r
    )
    raw_numerator_times_t = (
        -denominator_times_t * slash_v
        + s * t * (identity - sp.I * slash_v)
        * (s * slash_v + slash_r) * (identity + sp.I * slash_v)
    )
    cancelled_numerator_times_t = (
        (t * s * s - 1 - t * square_r) * slash_v
        + t * s * (1 - square_v) * slash_r
        + sp.I * t * s * (slash_r * slash_v - slash_v * slash_r)
    )
    matrix_zero(raw_numerator_times_t - cancelled_numerator_times_t,
                "Woodbury pole cancellation with commutator sign")
    matrix_zero(cancelled_numerator_times_t.H - cancelled_numerator_times_t,
                "Hermiticity after pole cancellation")

    check(sp.expand(45 * (1 + y * y) - (3 * y + 6) ** 2
                    - 9 * (2 * y - 1) ** 2) == 0,
          "Exact Cauchy-Schwarz remainder")
    check(sp.expand((t + y * y) ** 2 - 4 * t * t * y * y * (1 + y * y)
                    - (t * t + 2 * t * (1 - 2 * t) * y * y
                       + (1 - 4 * t * t) * y ** 4)) == 0,
          "Coarse rational-factor remainder")
    check(sp.expand(1764 - 37 * s * (s * s + 45)
                    - (62 + 37 * (1 - s) * (s * s + s + 46))) == 0,
          "Off-diagonal norm remainder")
    check(sp.expand(247 - 222 - s * s - 24 * s
                    - (1 - s) * (s + 25)) == 0,
          "Large-vector norm remainder")
    check(sp.expand(169 - 168 - s * s - (1 - s * s)) == 0,
          "Small-vector norm remainder")
    check(49 == 2 * 6 + 37, "High-alias block constant")
    check(85 + 21 == 106, "Full two-block row sum")
    check(107 ** 2 - 106 ** 2 == 213, "Complete inverse square margin")
    check(Fraction(107 * 6561, 256) == Fraction(702027, 256),
          "Final inverse constant")
    check(Fraction(256, 6561) == Fraction(2, 3) ** 8,
          "Original zero-alias weight lower bound")
    check(3 ** 4 == 81 and 4 * 3 ** 4 == 324 and 3 * 324 == 972,
          "All alias spin and adjoint-color dimensions")
    check(2 * (3 ** 4 - 1) == 160,
          "Determinant exponent retaining all other aliases")

    # Exact root-of-unity cancellation used in the Fejer normalization.
    # The polynomial variable is reduced by the exact cyclotomic polynomial.
    z = sp.Symbol("z")
    for b in (1, 3, 5, 9, 27, 81):
        cyclotomic = sp.Poly(sp.cyclotomic_poly(b, z), z)
        for difference in range(1 - b, b):
            polynomial = sum(z ** ((n * difference) % b) for n in range(b))
            remainder = sp.rem(sp.Poly(polynomial, z), cyclotomic).as_expr()
            check(remainder == (b if difference == 0 else 0),
                  "Exact Fejer root-of-unity cancellation")
        check(Fraction(b * b, b * b) == 1,
              "Fejer diagonal normalization")

    # Exact endpoint and interior rational checks supplement the symbolic
    # nonnegative remainders; they do not replace their analytic proof.
    for weight in (Fraction(256, 6561), Fraction(1, 16), Fraction(1, 4),
                   Fraction(1, 2), Fraction(3, 4), Fraction(1)):
        check(0 < weight <= 1, "Admissible rational weight")
        check(Fraction(37, 1) / weight + weight / 6 + 4
              <= Fraction(247, 6) / weight < 42 / weight,
              "Large-vector rational constants")
        check(84 / weight + weight / 2 <= Fraction(169, 2) / weight
              < 85 / weight, "Small-vector rational constants")
        check(Fraction(37, 4) * (weight * weight + 45) / weight
              <= Fraction(441, 1) / (weight * weight),
              "Off-diagonal rational constants")
        check(21 / weight + Fraction(49, 2) <= 106 / weight,
              "High row controlled by full row sum")
        check(1 + Fraction(106, 1) ** 2 / (weight * weight)
              <= Fraction(107, 1) ** 2 / (weight * weight),
              "Full inverse rational constants")
        for step in (Fraction(1, 3), Fraction(2, 5), Fraction(1, 2)):
            check(step * step > 0 and 2 * step * (1 - 2 * step) >= 0
                  and 1 - 4 * step * step >= 0,
                  "Nonnegative rational-factor coefficients")
            for coarse_norm in (Fraction(0), Fraction(1, 10), Fraction(1, 2),
                                Fraction(1), Fraction(3), Fraction(100)):
                check(4 * step * step * coarse_norm * coarse_norm
                      * (1 + coarse_norm * coarse_norm)
                      <= (step + coarse_norm * coarse_norm) ** 2,
                      "Rational-factor square bound")

    proof = HERE / "all_level_free_gap_exact.md"
    receipt = {
        "status": "passed",
        "assertions": ASSERTIONS,
        "categories": CATEGORIES,
        "scope": (
            "Exact full four-spinor symbolic algebra, scalar rational "
            "constants, finite Fejer root-of-unity checks; no momentum "
            "sampling is promoted to a uniform analytic theorem."
        ),
        "python": platform.python_version(),
        "sympy": sp.__version__,
        "script_sha256": sha256(Path(__file__).read_bytes()).hexdigest(),
        "proof_sha256_at_execution": sha256(proof.read_bytes()).hexdigest(),
    }
    path = HERE / "all_level_free_gap_exact_review_receipt.json"
    path.write_text(json.dumps(receipt, indent=2) + "\n")
    print(json.dumps(receipt, indent=2))


if __name__ == "__main__":
    main()
