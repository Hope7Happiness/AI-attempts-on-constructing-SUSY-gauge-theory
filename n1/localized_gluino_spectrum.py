"""Exact path phases, plane projection, spin polarization and Gaussian tail."""

from collections import Counter
from itertools import permutations, product
from math import factorial
from pathlib import Path
from runpy import run_path

from sympy import I, Matrix, Rational, Symbol, conjugate, diff, exp, eye, integrate
from sympy import kronecker_product, ones, oo, pi, simplify, sqrt, symbols, zeros


def twice_area(base, displacement):
    return (base[0] * displacement[1] - base[1] * displacement[0]
            + base[2] * displacement[3] - base[3] * displacement[2])


def check_short_transport():
    start = (2, -1, 3, -2)
    for steps in ((1, -2, 2, 3), (0, -1, 3, 0), (-3, 3, -2, 1)):
        relative_area = Counter()
        for order in permutations(range(4)):
            place = list(start)
            total = 0
            for axis in order:
                run = [0] * 4
                run[axis] = steps[axis]
                total += twice_area(place, run)
                place[axis] += steps[axis]
            relative_area[total - twice_area(start, steps)] += 1
        expected = Counter()
        for first_sign, second_sign in product((-1, 1), repeat=2):
            expected[first_sign * steps[0] * steps[1] + second_sign * steps[2] * steps[3]] += 6
        assert relative_area == expected


def check_plane_projections():
    # Exact three-vertex plane matrices with nonzero triangular transport phase.
    shift = Matrix([[0, 1, 0], [0, 0, 1], [1, 0, 0]])
    plane_projector = ones(3) / 3
    matrices = []
    for phase in ((399 + 40 * I) / 401, (255 + 32 * I) / 257):
        assert simplify(phase * conjugate(phase)) == 1
        plane = (eye(3) + phase * shift + conjugate(phase) * shift.T) / 3
        selected = (1 + 2 * phase.as_real_imag()[0]) / 3
        assert plane * plane_projector == selected * plane_projector
        assert Rational(7, 8) < selected < Rational(9, 8)
        other = [(1 - phase.as_real_imag()[0] + sign * sqrt(3) * phase.as_real_imag()[1]) / 3
                 for sign in (-1, 1)]
        assert all(abs(value) < Rational(1, 8) for value in other)
        x = Symbol("x")
        eigen_polynomial = (x - selected) * (x - other[0]) * (x - other[1])
        assert simplify(plane.charpoly(x).as_expr() - eigen_polynomial) == 0
        matrices.append((plane, selected))
    projected = kronecker_product(plane_projector, plane_projector)
    tensor = kronecker_product(matrices[0][0], matrices[1][0])
    assert projected**2 == projected and projected.rank() == 1
    assert (tensor * projected - matrices[0][1] * matrices[1][1] * projected).applyfunc(simplify) == zeros(9)


def check_dirac_zero():
    library = run_path(str(Path(__file__).with_name("joint_bv.py")))
    gamma, _, color, _ = library["current_matrices"]()
    charged = Matrix([1, -I, 0])
    assert color[2] * charged == I * charged
    x = symbols("x1:5", real=True)
    derivatives = symbols("v1:5", real=True)
    gamma5 = gamma[0] * gamma[1] * gamma[2] * gamma[3]
    for orientation in (1, -1):
        polarized = Matrix.vstack(gamma[0] - I*gamma[1], gamma[2] - orientation*I*gamma[3]).nullspace()
        assert len(polarized) == 1
        spin = polarized[0]
        assert gamma5*spin == -orientation*spin
        magnetic = (-derivatives[1], derivatives[0], -orientation*derivatives[3], orientation*derivatives[2])
        second_plane = x[2] - orientation*I*x[3]
        polynomial = (x[0] - I*x[1])**3*second_plane**2 + 2*second_plane
        result = zeros(4, 1)
        for coordinate, potential_derivative, potential, vector in zip(x, derivatives, magnetic, gamma):
            result += (diff(polynomial, coordinate) + (I*potential - potential_derivative)*polynomial)*vector*spin
        assert result.applyfunc(lambda entry: entry.expand()) == zeros(4, 1)


def check_radial_tail():
    x = Symbol("X", nonnegative=True)
    for degree in (0, 2, 5, 11):
        # The derivative and the value at zero fix the normalized incomplete gamma integral.
        fraction = exp(-x) * sum(x**i / factorial(i) for i in range(degree + 2))
        assert fraction.subs(x, 0) == 1
        assert simplify(diff(fraction, x) + exp(-x) * x**(degree + 1) / factorial(degree + 1)) == 0
        monomials = [(i, j) for i in range(degree + 1) for j in range(degree + 1 - i)]
        assert len(monomials) == (degree + 1) * (degree + 2) // 2


def check_root_overlap():
    for target in product(range(9), repeat=4):
        point = [0] * 4
        area = 0
        for scale in (3, 1):
            for axis, coordinate in enumerate(target):
                displacement = [0] * 4
                displacement[axis] = (coordinate // scale % 3) * scale
                area += twice_area(point, displacement)
                point[axis] += displacement[axis]
        assert tuple(point) == target
        assert abs(area) <= target[0] * target[1] + target[2] * target[3]

    beta = Symbol("beta", positive=True)
    x = Symbol("x", nonnegative=True)
    gaussian = exp(-beta * x**2 / 4)
    normalization = integrate(gaussian, (x, 0, oo))
    mean = integrate(x * gaussian, (x, 0, oo)) / normalization
    mean_phase_bound = simplify(beta * mean**2)
    assert simplify(normalization**4 - pi**2 / beta**2) == 0
    assert mean_phase_bound == 4 / pi
    lower_fraction = 1 - Rational(3, 4) * mean_phase_bound
    assert simplify(lower_fraction - (1 - 3 / pi)) == 0
    test = Rational(7, 8)
    assert test - test**3 / 6 > Rational(3, 4)


if __name__ == "__main__":
    check_short_transport()
    check_plane_projections()
    check_dirac_zero()
    check_radial_tail()
    check_root_overlap()
    print("All 24 coordinate paths give six of each two-plane sign pair, including degenerate displacements.")
    print("Charged tensor projection has rank one; reversing the second plane reverses the Weyl chirality.")
    print("Exact zero residual for mixed antiholomorphic polynomial of degrees (3,2) and (0,1).")
    print("Gaussian tail derivative and multiplicities verified through the degree-11 case (78 complex monomials).")
    print("All 9^4 rooted paths satisfy the area bound; Gaussian mean bound 4/pi, lower real fraction 1-3/pi.")
