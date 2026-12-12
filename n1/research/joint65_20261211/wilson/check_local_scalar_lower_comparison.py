"""Exact full-field checks for the local scalar-source lower comparison.

Imports the pinned original Wilson fixture implementation unchanged.
No Haar sampling, floating-point eigenvalue test, or continuum test occurs.
"""
from pathlib import Path
from itertools import product
import hashlib
import importlib.util
import json

import sympy as s
from sympy.polys.domains import QQ_I
from sympy.polys.matrices import DomainMatrix

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]
COUNT = 0


def check(value, label):
    global COUNT
    COUNT += 1
    if not value:
        raise AssertionError(label)


def blob(data):
    return hashlib.sha1(b"blob " + str(len(data)).encode() + b"\0" + data).hexdigest()


def exact_inverse(matrix):
    return DomainMatrix.from_Matrix(matrix).convert_to(QQ_I).inv().to_Matrix()


def positive_semidefinite(matrix):
    """Exact Hermitian Schur elimination, including zero pivots."""
    if matrix != matrix.H:
        return False
    n = matrix.rows
    values = [[QQ_I.from_sympy(matrix[i, j]) for j in range(n)]
              for i in range(n)]
    for k in range(n):
        pivot = QQ_I.to_sympy(values[k][k])
        if pivot.is_real is not True or pivot < 0:
            return False
        if pivot == 0:
            if any(values[k][j] != QQ_I.zero for j in range(k + 1, n)):
                return False
            continue
        for i in range(k + 1, n):
            for j in range(i, n):
                values[i][j] -= values[i][k] * values[k][j] / values[k][k]
                values[j][i] = QQ_I.from_sympy(s.conjugate(
                    QQ_I.to_sympy(values[i][j])))
    return True


def load_sources():
    manifest = json.loads((HERE / "local_scalar_lower_sources.json").read_text())
    observed = []
    for entry in manifest["repository_sources"]:
        data = (ROOT / entry["path"]).read_bytes()
        check(len(data) == entry["bytes"], "exact original source byte count")
        check(blob(data) == entry["git_blob"], "exact original source Git blob")
        check(hashlib.sha256(data).hexdigest() == entry["sha256"],
              "exact original source SHA-256")
        observed.append({"path": entry["path"], "git_blob": entry["git_blob"]})
    path = ROOT / manifest["fixture"]
    spec = importlib.util.spec_from_file_location("original_scalar_mass_fixture", path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module, observed


def full_fixture(original, label, spatial, temporal, singular=False):
    matrix, charge = original.wilson(spatial, temporal)
    nt = len(temporal)
    identity = s.eye(matrix.rows)
    hopping = 4 * identity - matrix
    check(positive_semidefinite(16 * identity - hopping.H * hopping),
          "full sum of four spin-shifts has norm at most four")
    symbols, polynomial, coefficients = original.interpolate_polynomial(
        matrix, charge, nt)
    charge_pf = original.pfaffian(charge)
    check(coefficients[(6,) * nt] == 1, "all original local saturation retained")
    check(coefficients[(0,) * nt] == 0 if singular
          else coefficients[(0,) * nt] > 0,
          "declared original vacuum singularity")
    profiles = [
        tuple(s.Rational(i + 1, 13 + 2 * i) for i in range(nt)),
        tuple(s.Rational(3 + i, 7 + 10 * i) for i in range(nt)),
    ]
    if not singular:
        profiles.append((s.S.Zero,) * nt)
    radius_profiles = [
        tuple(s.Rational(1 + i, 11) for i in range(nt)),
        tuple(s.Rational(3 + 2 * i, 5) for i in range(nt)),
    ]
    inverse_forms = 0
    ratio_checks = 0
    for masses in profiles:
        diagonal = original.mass_matrix(masses)
        full = matrix + diagonal
        weight = 8 * identity + diagonal
        contraction_numerator = 2 * hopping - diagonal
        check(positive_semidefinite(
            weight - contraction_numerator.H * weight.inv()
            * contraction_numerator),
            "noncommuting local profile weighted contraction")
        inverse = exact_inverse(full)
        inverse_real = (inverse + inverse.H) / 2
        check(positive_semidefinite(inverse_real - weight.inv()),
              "new complete Hermitian inverse lower bound")
        auxiliary = inverse - weight.inv()
        five = s.kronecker_product(original.FIVE, s.eye(3 * nt))
        check(auxiliary.T * charge == charge * auxiliary,
              "reciprocal accretive matrix retains complete charge form")
        check(auxiliary.H == five * auxiliary * five,
              "reciprocal accretive matrix retains gamma-five Hermiticity")
        inverse_forms += 1
        value = polynomial.as_expr().subs(dict(zip(symbols, masses)))
        check(value > 0, "original positive-profile Pfaffian orientation")
        check(s.expand(original.pfaffian(charge * full) / charge_pf - value) == 0,
              "complete Pfaffian value independent of inverse proof")
        translated = original.translated_coefficients(polynomial, symbols, masses)
        for degree, coefficient in translated.items():
            check(coefficient >= value * s.prod(
                s.binomial(6, degree[y]) * (8 + masses[y]) ** (-degree[y])
                for y in range(nt)),
                "every scalar coefficient has the proved lower comparison")
        for y in range(nt):
            trace = sum(inverse[spin * 3 * nt + 3 * y + color,
                                spin * 3 * nt + 3 * y + color]
                        for spin in range(4) for color in range(3))
            derivative = s.diff(polynomial.as_expr(), symbols[y]).subs(
                dict(zip(symbols, masses))) / value
            check(s.expand(derivative - s.re(trace) / 2) == 0,
                  "full twelve-coordinate derivative with exact half factor")
            check(derivative >= 6 / (8 + masses[y]),
                  "site-local response lower bound")
        for radii in radius_profiles:
            shifted = polynomial.as_expr().subs(dict(zip(
                symbols, [masses[i] + radii[i] for i in range(nt)])))
            lower = value * s.prod((1 + radii[i] / (8 + masses[i])) ** 6
                                   for i in range(nt))
            check(shifted >= lower, "full nonuniform scalar-source lower ratio")
            reciprocal = original.mass_matrix([1 / r for r in radii])
            reciprocal_ratio = (s.prod(r ** 6 for r in radii)
                                * original.pfaffian(charge * (inverse + reciprocal))
                                / charge_pf)
            check(s.cancel(reciprocal_ratio - shifted / value) == 0,
                  "exact complete reciprocal Pfaffian identity and sign")
            ratio_checks += 1
        for marked in [(0,), tuple(range(nt))]:
            saturated = polynomial.as_expr()
            for y in marked:
                saturated = s.Poly(saturated, symbols[y]).coeff_monomial(
                    symbols[y] ** 6)
            saturated = s.expand(saturated.subs(dict(zip(symbols, masses))))
            check(saturated >= value * s.prod((8 + masses[y]) ** -6
                                             for y in marked),
                  "top-degree saturated coefficient lower bound")
    if singular:
        check(coefficients[(6,) * nt] == 1 and coefficients[(0,) * nt] == 0,
              "vacuum zero never discards full saturation")
        negative = matrix - identity / 12
        negative_inverse = exact_inverse(negative)
        check(not positive_semidefinite(
            (negative_inverse + negative_inverse.H) / 2
            - identity / (8 - s.Rational(1, 12))),
            "negative bare mass is a real excluded-assumption control")
    return {"label": label, "complete_dimension": matrix.rows,
            "independent_mass_count": nt,
            "complete_coefficient_count": len(coefficients),
            "inverse_form_checks": inverse_forms,
            "finite_ratio_checks": ratio_checks,
            "vacuum_zero": singular,
            "full_saturation_coefficient": str(coefficients[(6,) * nt]),
            "polynomial_sha256": hashlib.sha256(
                str(polynomial.as_expr()).encode()).hexdigest()}


def rational_scopes():
    for mass, radius, sites in product(
            [s.S.Zero, s.Rational(1, 2592), s.Rational(2, 3)],
            [s.S.Zero, s.Rational(1, 11), s.Rational(7, 3)], [1, 2, 5]):
        lower = (1 + radius / (8 + mass)) ** (6 * sites)
        upper = (1 + radius / (1 + mass)) ** (6 * sites)
        check(1 <= lower <= upper, "ordered integrated ratio interval")
        width_ratio = ((1 + mass + radius) * (8 + mass) /
                       ((1 + mass) * (8 + mass + radius))) ** (6 * sites)
        check(s.cancel(upper / lower - width_ratio) == 0,
              "exact coupling primitive logarithmic width")
        saturation_lower = (8 + mass) ** (-6 * sites)
        saturation_upper = (1 + mass) ** (-6 * sites)
        check(saturation_lower <= saturation_upper,
              "saturated normalization interval")
    # Differentiate the scalar logarithmic lower inequality symbolically.
    u = s.symbols("u", nonnegative=True)
    check(s.simplify(s.diff(s.log(1 + u) - u / (1 + u), u)
                     - u / (1 + u) ** 2) == 0,
          "exact finite physical-source logarithmic lower estimate")
    for a, maximum, value in product(
            [s.Rational(1, 3), s.Rational(1, 9)],
            [s.Rational(1), s.Rational(2)], [s.S.Zero, s.Rational(1, 2)]):
        check(a * value / (8 + a * value) >=
              a * value / (8 + a * maximum),
              "physical source finite-spacing monotonic denominator")


def main():
    original, source_checks = load_sources()
    rational_scopes()
    fixtures = [
        full_fixture(original, "noncommuting_two_slice_nonuniform_mass",
                     [[1, 2, 0], [2, 0, 1]], [0, 3]),
        full_fixture(original, "free_thermal_two_slice_full_spin_color",
                     [[0, 0, 0], [0, 0, 0]], [0, 0]),
        full_fixture(original, "thermal_zero_mode_with_source_saturation",
                     [[0, 0, 0], [0, 0, 0]], [0, 4], True),
    ]
    result = {"passed": True, "new_exact_assertions": COUNT,
              "inherited_exact_fixture_assertions": original.COUNT,
              "input_main": "9190bc865d835b542d7673c72288c693a22b77cb",
              "sympy_version": s.__version__, "fixtures": fixtures,
              "source_checks": source_checks,
              "scope": "Exact rational full Wilson matrices, complete local scalar Pfaffians, nonuniform inverse forms and saturation. No Haar simulation, source hierarchy limit or score certification."}
    destination = HERE / "local_scalar_lower_checks.json"
    destination.write_text(json.dumps(result, indent=2, sort_keys=True) + "\n")
    print(json.dumps(result, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()

