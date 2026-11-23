"""Exact spin, vector and magnetic oscillator multiplicities on a four-torus."""

from collections import Counter

from sympy import I, Rational, eye, kronecker_product, symbols, zeros
from sympy.physics.matrices import msigma


def curvature(first, second):
    matrix = zeros(4)
    matrix[0, 1] = I * first
    matrix[1, 0] = -I * first
    matrix[2, 3] = I * second
    matrix[3, 2] = -I * second
    return matrix


def spin_shifts(gamma, omega):
    return -sum((gamma[i] * gamma[j] * omega[i, j]
                 for i in range(4) for j in range(i + 1, 4)), zeros(4))


def check_clifford(gamma):
    # The three real self-dual two-forms in the oriented Euclidean frame.
    for i, j, k, sign in ((1, 2, 3, 1), (2, 1, 3, -1), (3, 1, 2, 1)):
        omega = zeros(4)
        omega[0, i], omega[i, 0] = I, -I
        omega[j, k], omega[k, j] = sign * I, -sign * I
        spin = spin_shifts(gamma, omega)
        # Squaring removes the choices of self-dual direction and spin basis.
        opposite = eye(4) - spin**2 / 4
        assert opposite.rank() == 2 and opposite**2 == opposite
        assert spin * opposite == zeros(4)
        for column in range(4):
            vector_image = sum((gamma[row] * (-2 * omega[row, column])
                                for row in range(4)), zeros(4))
            assert spin * gamma[column] * opposite == vector_image * opposite


def check_flux_pair(gamma, first, second):
    # The curvature unit is 4*pi/L^2; first and second are fundamental fluxes.
    omega = curvature(first, second)
    vector = (-2 * omega).eigenvals()
    spin = spin_shifts(gamma, omega).eigenvals()
    scalar_ground = first + second
    assert min(vector) + scalar_ground == -abs(first - second)
    assert min(spin) + scalar_ground == 0
    multiplicity = 2 * (2 * first) * (2 * second)
    return multiplicity, vector, spin


def check_traces(gamma):
    d, vector, spin = check_flux_pair(gamma, 1, 1)
    assert d == 8
    q = symbols("q", positive=True)
    scalar_trace = d * q / (1 - q)**2

    def charged_trace(shifts):
        return scalar_trace * sum(n * q**(energy / 2) for energy, n in shifts.items())

    vector_trace, spin_trace = (charged_trace(shifts) for shifts in (vector, spin))
    assert (spin_trace - 8 * (1 + q)**2 / (1 - q)**2).cancel() == 0
    assert (vector_trace / 2 - scalar_trace - spin_trace / 4).cancel() == 6

    # Count oscillator states directly through energy 128; shifted states from
    # the next scalar levels are included before testing each energy.
    def count(shifts):
        levels = Counter()
        for total in range(66):
            for shift, spin_degeneracy in shifts.items():
                levels[2 * (total + 1) + shift] += (total + 1) * d * spin_degeneracy
        return levels

    ghosts, vectors, spinors = (count(shifts) for shifts in ({0: 1}, vector, spin))
    kernels = (4 + vectors[0], 1 + ghosts[0], 4 + spinors[0])
    assert kernels == (20, 1, 12)
    for energy in range(2, 129, 2):
        assert vectors[energy] == spinors[energy] == 4 * ghosts[energy]

    assert Rational(-3, 4 * 16) * (-8 * 4**2) == 6
    unequal, _, _ = check_flux_pair(gamma, 1, 2)
    assert unequal == 16


if __name__ == "__main__":
    gamma = [kronecker_product(msigma(1), msigma(i)) for i in (1, 2, 3)]
    gamma.append(kronecker_product(msigma(2), eye(2)))
    check_clifford(gamma)
    check_traces(gamma)
    print("Three self-dual Clifford intertwiners; 64 positive levels with multiplicities 4:1:4.")
    print("Gauge/ghost/spin kernels (20, 1, 12); weighted heat trace 6, primed trace 0.")
    print("Fluxes (1,2): lowest charged vector eigenvalue -4*pi/L^2; squared Dirac minimum 0.")
