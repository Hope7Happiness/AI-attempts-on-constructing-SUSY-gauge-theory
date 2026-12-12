"""Exact finite checks for the complete scalar-mass history bound.

The fixtures retain all four spinor and all three adjoint-color coordinates.
They are finite matrix checks, not a replacement for the analytic Haar proof.
"""

from fractions import Fraction
from itertools import product
from math import comb
from pathlib import Path
import hashlib
import json

import sympy as s
from sympy.polys.domains import QQ_I
from sympy.polys.matrices import DomainMatrix


HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]
COUNT = 0


def check(statement, label):
    global COUNT
    COUNT += 1
    if not statement:
        raise AssertionError(label)


def git_blob(data):
    return hashlib.sha1(b"blob " + str(len(data)).encode() + b"\0" + data).hexdigest()


def pfaffian(matrix):
    """Independent numeric elimination over exact Gaussian rationals."""
    n = matrix.rows
    check(n == matrix.cols and n % 2 == 0, "complete even Pfaffian matrix")
    a = [[QQ_I.from_sympy(s.expand(matrix[i, j])) for j in range(n)]
         for i in range(n)]
    answer = QQ_I.one
    for k in range(0, n, 2):
        pivot = next((j for j in range(k + 1, n) if a[k][j]), None)
        if pivot is None:
            return s.S.Zero
        if pivot != k + 1:
            a[k + 1], a[pivot] = a[pivot], a[k + 1]
            for row in a:
                row[k + 1], row[pivot] = row[pivot], row[k + 1]
            answer = -answer
        pivot_value = a[k][k + 1]
        answer *= pivot_value
        for i in range(k + 2, n):
            for j in range(i + 1, n):
                a[i][j] -= (a[k][i] * a[k + 1][j] -
                            a[k][j] * a[k + 1][i]) / pivot_value
                a[j][i] = -a[i][j]
    return QQ_I.to_sympy(answer)


def adjoint(quaternion):
    w, x, y, z = map(s.Rational, quaternion)
    check(w*w + x*x + y*y + z*z == 1, "exact fundamental SU(2) quaternion")
    v = s.Matrix([x, y, z])
    cross = s.Matrix([[0, -z, y], [z, 0, -x], [-y, x, 0]])
    out = (w*w - x*x - y*y - z*z) * s.eye(3) + 2*v*v.T + 2*w*cross
    check(out.T*out == s.eye(3), "complete adjoint unitarity")
    check(out.det() == 1, "complete adjoint orientation")
    return out


def clifford():
    pauli = [s.Matrix([[0, 1], [1, 0]]),
             s.Matrix([[0, -s.I], [s.I, 0]]), s.diag(1, -1)]
    gamma = [s.diag(1, 1, -1, -1)]
    for p in pauli:
        gamma.append(s.BlockMatrix([[s.zeros(2), s.I*p],
                                    [-s.I*p, s.zeros(2)]]).as_explicit())
    epsilon = s.Matrix([[0, 1], [-1, 0]])
    charge = s.BlockMatrix([[s.zeros(2), epsilon],
                            [epsilon, s.zeros(2)]]).as_explicit()
    five = gamma[0]*gamma[1]*gamma[2]*gamma[3]
    for mu, nu in product(range(4), repeat=2):
        check(gamma[mu]*gamma[nu] + gamma[nu]*gamma[mu] ==
              2*(mu == nu)*s.eye(4), "all Clifford anticommutators")
    check(charge.T == -charge and charge.H*charge == s.eye(4),
          "full inherited charge form")
    check(five.H == five and five*five == s.eye(4), "gamma-five involution")
    for g in gamma:
        check(g.T*charge == -charge*g, "full spinor charge identity")
    return gamma, charge, five


GAMMA, CHARGE, FIVE = clifford()
ROTATIONS = [adjoint(q) for q in [
    (1, 0, 0, 0),
    (Fraction(3, 5), Fraction(4, 5), 0, 0),
    (Fraction(3, 5), 0, Fraction(4, 5), 0),
    (Fraction(5, 13), 0, 0, Fraction(12, 13)),
    (0, 0, 0, 1),
]]


def wilson(spatial, temporal):
    """One spatial site per time slice, full temporal gauge holonomy."""
    nt = len(temporal)
    check(len(spatial) == nt, "every complete spatial slice retained")
    shifts = [s.zeros(3*nt) for _ in range(4)]
    for t in range(nt):
        nxt = (t + 1) % nt
        seam = -1 if t == nt - 1 else 1
        shifts[0][3*t:3*t+3, 3*nxt:3*nxt+3] = seam*ROTATIONS[temporal[t]]
        for axis in range(1, 4):
            shifts[axis][3*t:3*t+3, 3*t:3*t+3] = ROTATIONS[spatial[t][axis-1]]
    for shift in shifts:
        check(shift.T*shift == s.eye(3*nt), "all actual seam shifts are unitary")
    d = 4*s.eye(12*nt)
    for g, shift in zip(GAMMA, shifts):
        d -= (s.kronecker_product(s.eye(4)-g, shift) +
              s.kronecker_product(s.eye(4)+g, shift.T))/2
    charge = s.kronecker_product(CHARGE, s.eye(3*nt))
    five = s.kronecker_product(FIVE, s.eye(3*nt))
    gram = sum(((s.eye(3*nt)-t).T*(s.eye(3*nt)-t)/2 for t in shifts),
               s.zeros(3*nt))
    check(d.T*charge == charge*d, "complete original C D skew form")
    check(d.H == five*d*five, "complete original gamma-five reality")
    check((d+d.H)/2 == s.kronecker_product(s.eye(4), gram),
          "exact full Wilson accretive Gram identity")
    check(d* d.H != d.H*d if spatial[0] != [0, 0, 0] else True,
          "noncommuting fixtures do not assume normality")
    return d, charge


def mass_matrix(masses):
    return s.kronecker_product(s.eye(4), s.diag(*[m for m in masses for _ in range(3)]))


def interpolate_polynomial(d, charge, nt):
    symbols = s.symbols("mass0:" + str(nt))
    grid = range(7)
    inverse = s.Matrix([[s.Integer(x)**j for j in grid] for x in grid]).inv()
    charge_pf = pfaffian(charge)
    values = {}
    for point in product(grid, repeat=nt):
        values[point] = s.cancel(pfaffian(charge*(d + mass_matrix(point)))/charge_pf)
        check(values[point].is_Rational, "real exact Pfaffian value at independent masses")
    coefficients = {}
    for degree in product(grid, repeat=nt):
        value = sum((s.prod(inverse[degree[i], point[i]] for i in range(nt))*values[point]
                     for point in product(grid, repeat=nt)), s.S.Zero)
        check(value.is_Rational and value >= 0, "every independent-site mass coefficient nonnegative")
        coefficients[degree] = value
    polynomial = s.Poly(sum((value*s.prod(symbols[i]**degree[i] for i in range(nt))
                            for degree, value in coefficients.items()), s.S.Zero), *symbols)
    check(coefficients[(6,)*nt] == 1, "complete 12-per-site source saturation has coefficient one")
    check(polynomial.total_degree() == 6*nt, "entire Majorana source degree retained")
    probes = [tuple(s.Rational((i+1)*2, 11) for i in range(nt)),
              tuple(-s.Rational(i+1, 12*nt) for i in range(nt)),
              tuple((s.Rational(2+i, 7) + s.I*s.Rational(1, 9+i)) for i in range(nt))]
    for point in probes:
        evaluated = s.expand(polynomial.as_expr().subs(dict(zip(symbols, point))))
        matrix = d + mass_matrix(point)
        direct = s.expand(pfaffian(charge*matrix)/charge_pf)
        check(evaluated == direct, "off-grid independent complete Pfaffian check")
        determinant = DomainMatrix.from_Matrix(matrix).convert_to(QQ_I).det()
        check(s.expand(evaluated**2-QQ_I.to_sympy(determinant)) == 0,
              "independent determinant verifies original normalized Pfaffian square")
    return symbols, polynomial, coefficients


def translated_coefficients(polynomial, symbols, masses):
    shifts = dict(zip(symbols, (symbols[i]+masses[i] for i in range(len(symbols)))))
    translated = s.Poly(s.expand(polynomial.as_expr().subs(shifts, simultaneous=True)), *symbols)
    return {degree: translated.coeff_monomial(s.prod(symbols[i]**degree[i]
                                                   for i in range(len(symbols))))
            for degree in product(range(7), repeat=len(symbols))}


def fixture(label, spatial, temporal, singular=False):
    d, charge = wilson(spatial, temporal)
    nt = len(temporal)
    symbols, polynomial, coefficients = interpolate_polynomial(d, charge, nt)
    if singular:
        check(coefficients[(0,)*nt] == 0, "actual thermal vacuum-zero field is retained")
        check(any(v > 0 and k != (6,)*nt for k, v in coefficients.items()),
              "non-top saturated coefficients survive vacuum zero")
    for masses in [tuple(-s.Rational(1, 12*nt) for _ in range(nt)),
                   tuple(s.Rational((-1)**i*(i+1), 17) for i in range(nt))]:
        raw = translated_coefficients(polynomial, symbols, masses)
        positive = translated_coefficients(polynomial, symbols, tuple(abs(x) for x in masses))
        for degree in raw:
            check(abs(raw[degree]) <= positive[degree], "every shifted coefficient is pointwise dominated")
        radii = tuple(s.Rational(i+1, 11) for i in range(nt))
        left = sum(s.prod(radii[i]**degree[i] for i in range(nt))*abs(value)
                   for degree, value in raw.items())
        right = polynomial.as_expr().subs(dict(zip(symbols, [abs(masses[i])+radii[i]
                                                            for i in range(nt)])))
        check(left <= right, "complete absolute mass-source sum is the positive-profile majorant")
    return {"label": label, "complete_dimension": d.rows,
            "independent_mass_count": nt,
            "coefficient_count": len(coefficients),
            "positive_coefficient_count": sum(1 for v in coefficients.values() if bool(v > 0)),
            "vacuum_coefficient": str(coefficients[(0,)*nt]),
            "top_coefficient": str(coefficients[(6,)*nt]),
            "polynomial_sha256": hashlib.sha256(str(polynomial.as_expr()).encode()).hexdigest()}


def rational_budgets():
    log_three_lower = s.Rational(1) + s.Rational(1, 12) + s.Rational(1, 80)
    check(log_three_lower == s.Rational(263, 240), "exact three-term log-three lower sum")
    check(s.Rational(12, 11) < log_three_lower, "exact strict exponential comparison with three")
    check(s.Rational(6, 11) < s.Rational(2, 3), "prior charged bound is strictly stronger")
    for volume in (1, 2, 3, 16, 36**4, (36*3**2)**4):
        delta = s.Rational(1, 12*volume)
        check(12*volume/(s.Integer(12*volume)-1) <= s.Rational(12, 11),
              "uniform signed-variation logarithmic budget")
        check(6*volume/(s.Integer(12*volume)-1) <= s.Rational(6, 11),
              "old static-charge logarithmic budget")
        check(0 < delta < 1, "the complete negative mass tube lies above the transfer pole")
    # Independent positive polynomials test all translation and majorant signs.
    x, y = s.symbols("x y")
    for a, b, c in product(range(3), repeat=3):
        p = (x+a)*(y+b)*((x+y)**2 + 2*c*(x+y)+c*c+1)
        coeff = s.Poly(p, x, y)
        check(all(v >= 0 for v in coeff.coeffs()), "real right-half-plane factor fixture")
        shifted = s.Poly(p.subs({x:x-s.Rational(1, 7), y:y-s.Rational(1, 11)}, simultaneous=True), x, y)
        bound = s.Poly(p.subs({x:x+s.Rational(1, 7), y:y+s.Rational(1, 11)}, simultaneous=True), x, y)
        for k in product(range(4), repeat=2):
            check(abs(shifted.coeff_monomial(x**k[0]*y**k[1])) <=
                  bound.coeff_monomial(x**k[0]*y**k[1]), "every independent algebraic translation coefficient")
    check(s.expand((s.Symbol("x")**2 - 2*s.Symbol("x") + 2).subs(s.Symbol("x"), 1+s.I)) == 0,
          "negative coefficient control violates right-half-plane nonvanishing")


def sources():
    manifest = json.loads((HERE/"local_mass_history_sources.json").read_text())
    checked = []
    for item in manifest["repository_sources"]:
        path = ROOT/item["path"]
        data = path.read_bytes()
        check(len(data) == item["bytes"], "immutable input byte count")
        check(hashlib.sha256(data).hexdigest() == item["sha256"], "immutable input SHA-256")
        check(git_blob(data) == item["git_blob"], "immutable input Git blob")
        checked.append({"path": item["path"], "git_blob": item["git_blob"]})
    return checked


def main():
    source_checks = sources()
    rational_budgets()
    fixtures = [
        fixture("noncommuting_one_site_full_spin_color", [[1, 2, 3]], [2]),
        fixture("noncommuting_two_slice_full_spin_color", [[1, 2, 0], [2, 0, 1]], [0, 3]),
        fixture("thermal_holonomy_zero_with_full_saturation", [[0, 0, 0], [0, 0, 0]], [0, 4], True),
    ]
    output = {"passed": True, "exact_assertions": COUNT,
              "input_main": "fc5e916a1e54ce8b706c9bd33968612c6573233f",
              "sympy_version": s.__version__, "fixtures": fixtures,
              "source_checks": source_checks,
              "scope": "Exact finite Pfaffians, independent determinants, complete scalar-source coefficients and rational budgets; no Haar simulation or continuum test."}
    destination = HERE/"local_mass_history_checks.json"
    destination.write_text(json.dumps(output, indent=2, sort_keys=True)+"\n")
    print(json.dumps(output, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
