"""Exact checks for the color directions, independent plaquettes, and moving loops."""

from fractions import Fraction
from itertools import product
from pathlib import Path
from runpy import run_path

from sympy import I, Matrix, Rational, diag, diff, eye, factor, integrate
from sympy import kronecker_product, simplify, sqrt, symbols, zeros


def check_column_coordinates():
    existing = run_path(str(Path(__file__).with_name("sector_normalization.py")))
    side = 6
    tree, _, steps = existing["coordinate_order"]((side,) * 4)
    independent = {plaquette for plaquette, _ in steps}
    vertical_tree = set(tree)
    for box_side in (4, side):
        for length in (1, 2, 3):
            used = set()
            for anchor in product(range(box_side-1), repeat=3):
                for start in range(0, box_side-length, length):
                    for level in range(start, start+length):
                        site = anchor + (level,)
                        assert (site, 3) in vertical_tree
                        for mu in range(3):
                            plaquette = (site, mu, 3)
                            assert plaquette in independent and plaquette not in used
                            used.add(plaquette)
            count = (box_side-1)**3 * ((box_side-1)//length)
            assert len(used) == 3 * length * count


def check_common_color():
    # A three-column Pauli array whose optimal direction is the third axis.
    vectors = [Matrix(x) for x in ((1, 0, 2), (-1, 0, 2), (0, 2, 1), (0, -2, 1))]
    scatter = sum((q * q.T for q in vectors), zeros(3))
    assert scatter == diag(2, 8, 10)
    minimum = scatter.trace() - max(scatter.eigenvals())
    assert minimum == 10
    anchor = min(vectors, key=lambda q: (q[0]**2 + q[1]**2) / q.dot(q))
    anchored_cost = sum((q.cross(anchor)).dot(q.cross(anchor))/anchor.dot(anchor) for q in vectors)
    assert anchored_cost == Fraction(58, 5)
    assert anchored_cost <= 4 * minimum

    # The plaquette parametrization gives the chord of an adjoint rotation.
    angle_cos, angle_sin = Fraction(3, 5), Fraction(4, 5)
    rotation = Matrix([[2*angle_cos**2-1, -2*angle_cos*angle_sin, 0],
                       [2*angle_cos*angle_sin, 2*angle_cos**2-1, 0], [0, 0, 1]])
    generator = Matrix([0, 0, 2*angle_sin])
    unit = Matrix([0, Fraction(3, 5), Fraction(4, 5)])
    moved = (eye(3) - rotation) * unit
    assert moved.dot(moved) == generator.cross(unit).dot(generator.cross(unit))


def check_translated_loops():
    # In an affine variation A_1=x^4 T the oriented loop derivative is its area
    # for every base point. An arbitrary outward stem cancels on its return.
    x, t, left, width, height, v = symbols("x t left width height v", real=True)
    bottom = integrate(t, (v, left+x, left+x+width))
    top = integrate(t+height, (v, left+x, left+x+width))
    assert factor(top-bottom) == width*height
    first, second, stem = symbols("first second stem")
    # Noncommuting stem rotations contribute zero at an identity loop.
    cross_x = Matrix([[0, 0, 0], [0, 0, -1], [0, 1, 0]])
    cross_y = Matrix([[0, 0, 1], [0, 0, 0], [-1, 0, 0]])
    cross_z = Matrix([[0, -1, 0], [1, 0, 0], [0, 0, 0]])
    variation = first*cross_x + second*cross_y
    transport = (eye(3) + t*stem*cross_z) * (eye(3) + t*variation) * (eye(3) - t*stem*cross_z)
    assert transport.diff(t).subs(t, 0) == variation

    # Integrating two transverse coordinates gives the power two of the chord
    # tolerance. Check the total count of constrained cycle directions as well.
    m = symbols("m", integer=True, positive=True)
    internal_edges = 4*(m-1)*m**3
    restricted = 2*(internal_edges - m**4 + 1)
    assert restricted.expand() == 6*m**4 - 8*m**3 + 2
    volume = symbols("volume", positive=True)
    assert diff(2*(4*volume-volume+1), volume) == 6


def check_scalar_trial_and_polar_inverse():
    gamma = run_path(str(Path(__file__).with_name("mixed_ward.py")))["gamma"]
    # Three color components of the four real covariant derivatives of a scalar.
    gradient = Matrix([[2, -1, 4], [-3, 1, 2], [0, 2, -1], [3, 5, 1]])
    trial = sum((kronecker_product(gradient.row(mu).T, gamma[mu]) for mu in range(4)),
                zeros(12, 4))
    assert (trial.H * trial).applyfunc(simplify) == (gradient.T * gradient).trace() * eye(4)

    # A noncommuting square-root factor and anti-Hermitian inverse.
    kinetic_root = Matrix([[3, 1], [1, 2]])
    dirac = I * diag(1, 3)
    normalized_dirac = dirac * kinetic_root.inv()
    square = normalized_dirac.H * normalized_dirac
    assert kinetic_root * square != square * kinetic_root
    positive_root = (square + sqrt(square.det()) * eye(2)) / sqrt(square.trace() + 2*sqrt(square.det()))
    polar = normalized_dirac * positive_root.inv()
    assert (positive_root**2 - square).applyfunc(simplify) == zeros(2)
    assert (polar.H * polar).applyfunc(simplify) == eye(2)

    lower, upper = (Rational(19, 5)-sqrt(13))/2, (Rational(19, 5)+sqrt(13))/2
    assert 0 < lower < Rational(1, 2) < upper < 4
    retained = (upper*eye(2) - square) / (upper-lower)
    assert (square*retained - lower*retained).applyfunc(simplify) == zeros(2)
    assert (retained**2 - retained).applyfunc(simplify) == zeros(2)
    kept = kinetic_root.inv() * retained * positive_root.inv() * polar.H
    omitted = kinetic_root.inv() * (eye(2)-retained) * positive_root.inv() * polar.H
    assert (kept + omitted - dirac.inv()).applyfunc(simplify) == zeros(2)
    # The omitted map has rank one, so its squared norm is the Gram trace.
    error_squared = simplify((omitted.H * omitted).trace())
    assert 0 < error_squared <= 2*max((kinetic_root.inv()**2).eigenvals())


if __name__ == "__main__":
    check_column_coordinates()
    check_common_color()
    check_translated_loops()
    check_scalar_trial_and_polar_inverse()
    print("Disjoint tree-frame column groups checked on the 6^4 torus.")
    print("Adjoint chord, optimal common color and anchored squared cost 58/5 checked.")
    print("Translated rectangle derivative, stem cancellation and internal cycle powers checked.")
    print("Four scalar-spin trial norms and the noncommuting projected polar inverse checked.")
