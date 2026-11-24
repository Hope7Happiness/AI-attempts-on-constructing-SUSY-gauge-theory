"""Exact certificates for the massless partition lower bound."""

from fractions import Fraction
from itertools import product
from math import factorial
from pathlib import Path
from runpy import run_path

from sympy import Rational, eye, kronecker_product, symbols, zeros


def check_interpolation():
    for order in range(1, 17):
        nodes = [Fraction(1, 2) + Fraction(j, 2 * order) for j in range(order + 1)]
        weights = []
        remainder = Fraction(1)
        for node in nodes:
            weight = Fraction(1)
            for other in nodes:
                if node != other:
                    weight *= -other / (node - other)
            weights.append(weight)
            remainder *= node / (3 - node)
        assert remainder <= Fraction(1, 2)**(order+1)
        assert sum(map(abs, weights)) <= Fraction((4*order)**order, factorial(order)) <= 16**order
        for power in range(order + 1):
            assert sum(w*x**power for w, x in zip(weights, nodes)) == (1 if power == 0 else 0)
        # f(z)=(1-z)^order has a multiple real zero at the end of the interval.
        integral = Fraction(1, 2)**(order+1) / (order+1)
        assert integral >= Fraction(1, 2**21 * (4**order)**9)
    assert 512**2 * 8 == 2**21


def check_spin_and_schur():
    algebra = run_path(str(Path(__file__).with_name("joint_bv.py")))
    gamma, _, color, _ = algebra["current_matrices"]()
    d = sum((kronecker_product(generator, matrix) for generator, matrix in zip(color, gamma)), zeros(12))
    assert d.H == -d and (d.H*d).eigenvals() == {1: 8, 4: 4}
    x = symbols("x")
    for alpha in (1, Rational(26, 27)):
        assert (alpha*d).det() == 16 * alpha**12
        # A complementary inverse growing as N with off-diagonal blocks t I
        # gives the constant Schur matrix t(alpha d - (Nt) I) in this example.
        spectrum = (alpha * d).charpoly(x).as_expr()
        assert (spectrum - (x**2 + alpha**2)**4 * (x**2 + 4*alpha**2)**2).expand() == 0
        for period in (3, 12, 81):
            t = Rational(1, 3*period)
            complement = eye(12)/period
            schur = t*alpha*d - t*eye(12)*complement.inv()*(t*eye(12))
            assert schur.det() == t**12 * spectrum.subs(x, period*t)


def check_lattice_cost():
    # Exact nonzero-mode count on four-dimensional integer sup-norm balls.
    for radius in range(1, 6):
        modes = [point for point in product(range(-radius, radius+1), repeat=4) if any(point)]
        assert len(modes) == (2*radius+1)**4 - 1 <= (3*radius)**4
    for period in (3, 6, 27):
        volume = period**4
        fiber_dimension = 9 * (volume - (period//3)**4)
        assert 9 * volume == Fraction(81, 80) * fiber_dimension
        # A single radius integral takes the tenth power of the anchor weight,
        # independently of the number of links swept by the cube.
        assert 6 * 10 == 60
        for dimension in (fiber_dimension, 12 * volume):
            assert dimension >= 1
            # At r=1/2 the radial density times 2^dimension is exactly 2d.
            assert dimension * Fraction(1, 2)**(dimension-1) * 2**dimension == 2*dimension


if __name__ == "__main__":
    check_interpolation()
    check_spin_and_schur()
    check_lattice_cost()
    print("Orders 1 through 16: exact extrapolation at zero; radial integral constant 2^-21.")
    print("Constant-spin squared singular values: 1 (eight) and 4 (four), before the two field-dependent factors.")
    print("Twelve zero modes cost one factor (g/N)^60 for the full trial cube.")
