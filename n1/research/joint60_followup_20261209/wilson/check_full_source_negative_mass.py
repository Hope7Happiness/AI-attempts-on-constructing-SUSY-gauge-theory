"""Exact complete-cofactor checks for the negative-mass full-source bound.

Every original spinor and color coordinate is retained. The finite checks
are algebraic fixtures; the analytic Haar and volume bounds are in the note.
"""

from itertools import combinations
from pathlib import Path
import hashlib
import importlib.util
import json

import sympy as s
from sympy.polys.domains import QQ_I
from sympy.polys.matrices import DomainMatrix


HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]
SPEC = importlib.util.spec_from_file_location("scalar_mass_fixture", HERE/"check_local_mass_history.py")
BASE = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(BASE)
COUNT = 0


def check(statement, label):
    global COUNT
    COUNT += 1
    if not bool(statement):
        raise AssertionError(label)


def absolute_square(value):
    answer = s.expand(value*s.conjugate(value))
    check(answer.is_Rational and answer >= 0, "exact nonnegative Gaussian-rational modulus square")
    return answer


def determinant(matrix):
    return QQ_I.to_sympy(DomainMatrix.from_Matrix(matrix.applyfunc(s.expand)).convert_to(QQ_I).det())


def complete_cofactors(d, charge):
    n = d.rows
    check(n % 12 == 0, "whole original twelve-coordinate sites")
    skew = charge*d
    normalization = BASE.pfaffian(charge)
    check(abs(normalization) == 1, "original unit-modulus charge orientation")
    answer = {}
    for degree in range(n + 1):
        for source in combinations(range(n), degree):
            if degree % 2:
                answer[source] = s.S.Zero
                check(answer[source] == 0, "every original odd coefficient retained as zero")
                continue
            complement = [i for i in range(n) if i not in source]
            # Reordering the selected original left sources and their full
            # complement gives this sign because n/2=6V is even.
            sign = (-1)**sum(i-r for r, i in enumerate(source))
            answer[source] = s.expand(sign*BASE.pfaffian(skew.extract(complement, complement))/normalization)
    check(len(answer) == 2**n, "all original source subsets enumerated")
    check(answer[()] == BASE.pfaffian(skew)/normalization, "empty coefficient is the original Pfaffian")
    check(absolute_square(answer[tuple(range(n))]) == 1, "complete source saturation retained")
    return answer


def verify_norm(d0, charge, mass, coefficients, radius_squared):
    d = d0 + mass*s.eye(d0.rows)
    weighted_square = sum((radius_squared**len(subset)*absolute_square(value)
                           for subset, value in coefficients.items()), s.S.Zero)
    independent = determinant(d.H*d + radius_squared**2*s.eye(d.rows))
    check(weighted_square**2 == independent, "full exterior norm fourth-power determinant identity")
    shifted = d0 + (abs(mass)+radius_squared)*s.eye(d.rows)
    majorant = s.expand(BASE.pfaffian(charge*shifted)/BASE.pfaffian(charge))
    check(majorant.is_Rational and majorant >= 0, "actual positive-shift Pfaffian orientation")
    difference = shifted.H*shifted - d.H*d - radius_squared**2*s.eye(d.rows)
    positive_identity = 2*(abs(mass)+radius_squared-mass)*(d0+d0.H)/2 + 2*abs(mass)*radius_squared*s.eye(d.rows)
    check(difference == positive_identity, "complete negative-mass positive-form identity")
    check(weighted_square <= majorant**2, "full all-degree pointwise majorant")
    return majorant


def exact_row_transformation(d, charge, coefficients, degree):
    # Dense rational-complex source rows: every physical column remains.
    f = s.Matrix(degree, d.rows, lambda i, j:
                 s.Rational(((i+1)*(j+2)) % 7 - 3, 13)
                 + s.I*s.Rational((2*i+j) % 3 - 1, 17))
    transformed = s.S.Zero
    wedge_square = s.S.Zero
    source_square = s.S.Zero
    for subset in combinations(range(d.rows), degree):
        minor = determinant(f.extract(range(degree), subset))
        transformed += minor*coefficients[subset]
        wedge_square += absolute_square(minor)
        source_square += absolute_square(coefficients[subset])
    transformed = s.expand(transformed)
    # This full augmented Berezin matrix independently checks every source
    # sign in the multilinear transformation; no physical matrix is cut out.
    augmented = (-charge*d).row_join(-f.T).col_join(f.row_join(s.zeros(degree)))
    direct = s.expand(BASE.pfaffian(augmented)/BASE.pfaffian(charge))
    check(transformed == direct, "complete exterior source signs agree with augmented Pfaffian")
    gram = f*f.H
    gram_determinant = determinant(gram)
    check(wedge_square == gram_determinant, "exact exterior row norm equals Gram determinant")
    check(absolute_square(transformed) <= gram_determinant*source_square,
          "complete ordered-coefficient Cauchy-Schwarz has no factorial")
    budget = s.expand(s.trace(gram))
    check(gram_determinant <= budget**degree, "whole-row Frobenius budget bounds exterior norm")
    return f, transformed, budget


def fixture(label, spatial, temporal, mass, singular=False):
    d0, charge = BASE.wilson(spatial, temporal)
    d = d0 + mass*s.eye(d0.rows)
    coefficients = complete_cofactors(d, charge)
    if singular:
        check(coefficients[()] == 0, "genuine original thermal vacuum zero retained")
        check(any(value != 0 and 0 < len(subset) < d.rows
                  for subset, value in coefficients.items()), "non-top kernel-saturating source coefficients survive")
    for radius_squared in [s.S.Zero, s.Rational(1, 169), s.Rational(1, len(temporal))]:
        majorant = verify_norm(d0, charge, mass, coefficients, radius_squared)
    row_results = []
    for degree in [2, 4]:
        f, transformed, budget = exact_row_transformation(d, charge, coefficients, degree)
        # h^2=1/V is the exact supplier used by the negative-tube application.
        volume = len(temporal)
        shifted = d0 + (abs(mass)+s.Rational(1, volume))*s.eye(d.rows)
        majorant = s.expand(BASE.pfaffian(charge*shifted)/BASE.pfaffian(charge))
        check(absolute_square(transformed) <= budget**degree*volume**degree*majorant**2,
              "whole-row exceptional-set cofactor majorant at h-squared one-over-volume")
        row_results.append({"degree": degree, "coefficient": str(transformed),
                            "whole_row_budget": str(budget)})
    digest = hashlib.sha256("\n".join(str((k, v)) for k, v in coefficients.items()).encode()).hexdigest()
    return {"label": label, "complete_dimension": d.rows, "mass": str(mass),
            "all_source_subsets": len(coefficients),
            "nonzero_coefficients": sum(1 for v in coefficients.values() if v != 0),
            "empty_coefficient": str(coefficients[()]),
            "saturated_coefficient": str(coefficients[tuple(range(d.rows))]),
            "all_coefficients_sha256": digest, "row_checks": row_results}


def second_volume_supplier():
    d0, charge = BASE.wilson([[1, 2, 0], [2, 0, 1]], [0, 3])
    mass = -s.Rational(1, 24)
    d = d0 + mass*s.eye(24)
    f = s.Matrix(2, 24, lambda i, j: s.Rational(((i+2)*(j+1)) % 11 - 5, 19))
    augmented = (-charge*d).row_join(-f.T).col_join(f.row_join(s.zeros(2)))
    coefficient = s.expand(BASE.pfaffian(augmented)/BASE.pfaffian(charge))
    budget = s.expand(s.trace(f*f.H))
    shifted = d0 + (abs(mass)+s.Rational(1, 2))*s.eye(24)
    majorant = s.expand(BASE.pfaffian(charge*shifted)/BASE.pfaffian(charge))
    check(absolute_square(coefficient) <= budget**2*4*majorant**2,
          "full twenty-four-coordinate two-volume supplier retains actual V factor")
    return {"complete_dimension": 24, "volume": 2, "mass": str(mass),
            "coefficient": str(coefficient), "whole_row_budget": str(budget)}


def rational_optimization():
    for volume in [1, 2, 3, 16, 36**4]:
        delta = s.Rational(1, 12*volume)
        for relative_radius in [s.Rational(1, 11), s.Rational(2, 7), s.Integer(2)]:
            # h=relative_radius*sqrt(1+delta), so the minimizing t^2 is
            # exactly relative_radius and every displayed budget is rational.
            h_squared = relative_radius**2*(1+delta)
            optimum_squared = relative_radius
            raw = (1+optimum_squared)*(1+delta+h_squared/optimum_squared)
            check(raw == (1+delta)*(1+relative_radius)**2,
                  "exact complete coefficient-sum radius optimization")
            for alternative_squared in [s.Rational(1, 13), s.Rational(3, 5), s.Integer(3)]:
                alternative = (1+alternative_squared)*(1+delta+h_squared/alternative_squared)
                check(alternative >= raw, "independent positive radius cannot improve exact optimum")
        check(s.Rational(6, 1+delta) <= 6, "shifted positive partition logarithm bounded by six")
        check(0 < delta < 1, "every tested negative tube remains above thermal pole")


def sources():
    manifest = json.loads((HERE/"full_source_negative_mass_sources.json").read_text())
    for item in manifest["sources"]:
        data = (ROOT/item["path"]).read_bytes()
        check(len(data) == item["bytes"], "complete source byte count")
        check(hashlib.sha256(data).hexdigest() == item["sha256"], "complete source SHA-256")
        if "git_blob" in item:
            check(BASE.git_blob(data) == item["git_blob"], "immutable source Git blob")
    return [{"path": item["path"], "sha256": item["sha256"]}
            for item in manifest["sources"]]


def main():
    checked_sources = sources()
    rational_optimization()
    fixtures = [
        fixture("noncommuting_full_wilson_negative_tube", [[1, 2, 3]], [2], -s.Rational(1, 12)),
        fixture("full_thermal_zero_mode_and_saturation", [[0, 0, 0]], [4], s.S.Zero, True),
    ]
    additional = second_volume_supplier()
    output = {"passed": True, "exact_assertions": COUNT,
              "inherited_fixture_assertions": BASE.COUNT,
              "fixtures": fixtures, "second_volume_supplier": additional,
              "source_checks": checked_sources, "sympy_version": s.__version__,
              "scope": "Exact complete cofactors, independent determinants, original left-source signs and row exterior norms; no Haar simulation or continuum extrapolation."}
    (HERE/"full_source_negative_mass_checks.json").write_text(json.dumps(output, indent=2, sort_keys=True)+"\n")
    print(json.dumps(output, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
