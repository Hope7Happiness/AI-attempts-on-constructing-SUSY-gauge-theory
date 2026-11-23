"""Exact checks for two chiral mass insertions and a charge-one SU(2) background."""

from itertools import combinations
from pathlib import Path
from runpy import run_path

from sympy import I, Matrix, Rational, diag, expand, eye, integrate, kronecker_product
from sympy import oo, pi, simplify, sqrt, symbols, zeros
from sympy.physics.matrices import msigma


pfaffian_minors = run_path(str(Path(__file__).with_name("fermion_refinement.py")))["pfaffian_minors"]


def check_curvature_and_chirality():
    spin = run_path(str(Path(__file__).with_name("joint_bv.py")))
    gamma, _, adjoint, _ = spin["current_matrices"]()
    gamma5 = gamma[0] * gamma[1] * gamma[2] * gamma[3]
    plus = (eye(4) + gamma5) / 2
    generators = [-I * msigma(i) / 2 for i in (1, 2, 3)]
    for i in range(3):
        for j in range(3):
            assert (adjoint[i] * adjoint[j]).trace() == 4 * (generators[i] * generators[j]).trace()
    constant_dirac = sum((kronecker_product(t, g) for t, g in zip(adjoint, gamma)), zeros(12))
    assert constant_dirac.det() == 16

    # Components of a two-form in the order 12, 13, 14, 23, 24, 34.
    form = Matrix(symbols("f0:6", real=True))
    star = Matrix([form[5], -form[4], form[3], form[2], -form[1], form[0]])
    anti_self_dual = (form - star) / 2
    charge_density = form[0]*form[5] - form[1]*form[4] + form[2]*form[3]
    assert expand(form.dot(form)/2 - charge_density - anti_self_dual.dot(anti_self_dual)) == 0
    spin_curvature = sum((value * gamma[i] * gamma[j]
                          for (i, j), value in zip(combinations(range(4), 2), form + star)),
                         zeros(4))
    assert (spin_curvature * plus).applyfunc(expand) == zeros(4)

    # BPST in singular gauge on the fourth axis. z is squared radius.
    z, rho = symbols("z rho", positive=True)
    coefficient = 2*rho**2 / (z*(z + rho**2))
    spatial_curvature = -2*coefficient + z*coefficient**2
    radial_curvature = 2*coefficient + 2*z*coefficient.diff(z)
    assert simplify(spatial_curvature - radial_curvature) == 0
    assert simplify(radial_curvature + 4*rho**2/(z + rho**2)**2) == 0
    # Three spatial and three radial components have this magnitude.
    density = 3 * simplify(radial_curvature)**2
    assert integrate(pi**2 * z * density, (z, 0, oo)) == 8*pi**2
    radius = symbols("r", positive=True)
    tail = 8*pi**2*rho**4 * (3*radius**2 + rho**2) / (radius**2 + rho**2)**3
    assert simplify(integrate(pi**2 * z * density, (z, radius**2, oo)) - tail) == 0


def chiral_kinetic(negative, positive, pairs):
    """Quaternionic dimensions and the number of paired nonzero blocks."""
    assert 0 <= pairs <= min(negative, positive)
    pair_form = Matrix([[0, 1], [-1, 0]])
    charge = kronecker_product(diag(*([1]*negative + [-1]*positive)), pair_form)
    chiral_map = zeros(2*positive, 2*negative)
    for i in range(pairs):
        start = 2*(negative - pairs + i)
        chiral_map[2*i:2*i+2, start:start+2] = (i + 1)*eye(2)
    dirac = zeros(2*negative).row_join(-chiral_map.H).col_join(
        chiral_map.row_join(zeros(2*positive)))
    assert dirac.H == -dirac and (charge * dirac).T == -charge * dirac
    return charge, dirac


def full_pfaffian(matrix):
    # Use the same minor recursion as the general Majorana-source replay.
    return pfaffian_minors(matrix.applyfunc(expand))(tuple(range(matrix.rows)))


def check_sectors():
    source = symbols("s")
    cases = (
        (1, 1, 1, 0),       # invertible, index zero
        (2, 2, 1, None),    # unsaturated opposite chirality, index zero
        (3, 1, 1, 2),       # four negative zero modes
        (4, 2, 1, None),    # index four, plus an extra pair of each chirality
        (1, 3, 1, None),    # negative index
        (5, 1, 1, 4),       # eight negative zero modes
    )
    for negative, positive, pairs, degree in cases:
        charge, dirac = chiral_kinetic(negative, positive, pairs)
        left = diag(*([1]*(2*negative) + [0]*(2*positive)))
        amplitude = expand(full_pfaffian(charge * (dirac + source*left)))
        if degree is None:
            assert amplitude == 0
        else:
            assert amplitude == source**degree * amplitude.subs(source, 1)
            assert amplitude.subs(source, 1) != 0


def check_polarized_mass():
    charge, dirac = chiral_kinetic(3, 1, 1)
    s, t, m = symbols("s t m")
    # Three site rows mix the two kernel lines and the nonzero Weyl pair.
    unit, qi, qj = eye(2), diag(I, -I), Matrix([[0, 1], [-1, 0]])
    qk = qi*qj
    block = Matrix.vstack(Matrix.hstack(unit, qi, qj),
                          Matrix.hstack(unit, qj, qk),
                          Matrix.hstack(qk, qi, unit)) / 4
    assert qi*qj == -qj*qi
    f = diag(1, 1, 0, 0, 0, 0)
    h = diag(0, 0, 1, 1, 0, 0)

    def source_polynomial(first, second):
        perturbation = diag(block.H * (s*first + t*second) * block, zeros(2))
        return expand(full_pfaffian(charge * (dirac + perturbation)))

    mass_lift = expand(full_pfaffian(charge * (dirac + m*eye(8)))).coeff(m, 2)
    assert mass_lift != 0
    mixed = source_polynomial(f, h)
    first, second = (block[:, :4].H * weight * block[:, :4] for weight in (f, h))
    assert first*second != second*first
    polarized = (first.trace()*second.trace() - 2*(first*second).trace()) / 4
    assert mixed == mass_lift * polarized * s*t
    constant = source_polynomial(eye(6), eye(6)).coeff(s, 1).coeff(t, 1) / mass_lift
    assert (polarized, constant) == (Rational(1, 128), Rational(1, 16))
    assert 0 < polarized <= constant/2 <= 1

    # Each of the three measurement rows is quaternionic rank one. Two mass
    # insertions in a single row vanish. At nonzero displacement on Z/3 the
    # real part of the first character is -1/2; exchange symmetry kills its
    # imaginary part. Check this spatial argument against the full Pfaffian.
    third = eye(6) - f - h
    for row in (f, h, third):
        assert source_polynomial(row, row) == 0
    root = (-1 + I*sqrt(3)) / 2
    character = f + root*h + root.conjugate()*third
    fourier = source_polynomial(character.conjugate(), character).coeff(s, 1).coeff(t, 1)
    assert simplify(fourier / (mass_lift * constant)) == -Rational(1, 2)

    # An invertible chiral background exhibits the site contact subtraction.
    charge2, dirac2 = chiral_kinetic(1, 1, 1)
    left = diag(1, 1, 0, 0)
    site = 2*eye(4) - 4*(dirac2 + 2*eye(4)).inv()
    naive = left * site.inv() * charge2.inv() * left.T
    assert naive != zeros(4)
    assert naive - left * charge2.inv() * left.T / 2 == zeros(4)
    return polarized, constant


if __name__ == "__main__":
    check_curvature_and_chirality()
    check_sectors()
    mixed, constant = check_polarized_mass()
    print("The fundamental/adjoint trace ratio is 1:4. Self-dual spin curvature kills P_+.")
    print("The BPST action is 8*pi**2. The zero-momentum lifting determinant is 16.")
    print("All six chiral source polynomials passed, including an excess opposite pair.")
    print("Noncommuting Gram forms: mixed and constant-profile coefficients", mixed, constant)
    print("The normalized displacement coefficient of the three-site example is -1/2.")
    print("The Majorana site contact term cancels the same-chirality contraction.")
