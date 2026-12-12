"""Finite algebra checks for the terminal plaquette and visibility estimates."""
from itertools import combinations, product

from sympy import I, Matrix, Rational, diag, exp, eye, integrate, oo, simplify, sqrt, symbols, zeros


def check_plaquette_covariance():
    pauli = (
        Matrix([[0, 1], [1, 0]]),
        Matrix([[0, -I], [I, 0]]),
        diag(1, -1),
    )
    generators = [I * matrix for matrix in pauli]
    mean = zeros(3)
    gram = zeros(3)
    for signs in product((-1, 1), repeat=3):
        color = sum((sign * basis for sign, basis in zip(signs, generators)), zeros(2))
        columns = []
        for basis in generators:
            bracket = color * basis - basis * color
            columns.append(Matrix([-(element * bracket).trace() / 2 for element in generators]))
        commutator = Matrix.hstack(*columns)
        mean += commutator / (8 * sqrt(2))
        gram += commutator.T * commutator / 16
    assert mean.applyfunc(simplify) == zeros(3) and gram.applyfunc(simplify) == 4 * eye(3)


def check_curvature_spectrum():
    small, gap, h = symbols("small gap h", positive=True)
    density = 2 * exp(-2 * small) * gap * exp(-gap)
    small_cdf = integrate(density, (gap, 0, oo), (small, 0, h))
    large_cdf = integrate(density, (gap, 0, h - small), (small, 0, h))
    trace_cdf = integrate(density, (gap, 0, h - 2 * small), (small, 0, h / 2))
    expected = 3 - 2 * exp(-2 * h) - exp(-h) * (1 + 3 * h + h**2 / 2)
    assert simplify(small_cdf + large_cdf + trace_cdf - expected) == 0


def check_orientation_incidence():
    # Use the nonzero discrete momenta on the 2^4 torus; the omitted
    # zero mode changes the diagonal compared with the infinite-volume law.
    faces = list(combinations(range(4), 2))
    incidence = zeros(4, 6)
    for column, (first, second) in enumerate(faces):
        incidence[first, column] = 1
        incidence[second, column] = -1
    covariance = zeros(6)
    for phases in product((-1, 1), repeat=4):
        steps = [1 - phase for phase in phases]
        laplacian = sum(step**2 for step in steps)
        if not laplacian:
            continue
        currents = zeros(4, 6)
        for column, (first, second) in enumerate(faces):
            currents[first, column] = steps[second]
            currents[second, column] = -steps[first]
        covariance += currents.T * currents / (16 * laplacian)
    shared = covariance[0, 1]
    assert shared > 0
    assert covariance == (covariance[0, 0] - 2 * shared) * eye(6) + shared * incidence.T * incidence
    assert covariance[0, 0] == Rational(15, 32)
    return shared


if __name__ == "__main__":
    check_plaquette_covariance()
    check_curvature_spectrum()
    print("Adjoint Gram = 4 I; two-plaquette spectral distribution verified.")
    print("Fourier current incidence signs verified; finite shared covariance =", check_orientation_incidence())
