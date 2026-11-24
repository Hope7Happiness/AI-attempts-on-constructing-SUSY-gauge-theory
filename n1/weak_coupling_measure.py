"""Exact Jacobian, nearly commuting Schur matrix, and Ward power checks."""

from itertools import product
from math import comb, prod
from pathlib import Path
from runpy import run_path

from sympy import (
    I, Matrix, Rational, diag, diff, eye, factor, integrate, kronecker_product,
    limit, pi, simplify, sin, sqrt, symbols, zeros,
)
from sympy.physics.matrices import msigma


def check_rooted_density():
    side = 3
    sites = tuple(product(range(side), repeat=4))
    index = {site: i for i, site in enumerate(sites)}
    laplacian = zeros(len(sites))
    for site in sites:
        for direction in range(4):
            neighbor = list(site)
            neighbor[direction] = (neighbor[direction] + 1) % side
            i, j = index[site], index[tuple(neighbor)]
            laplacian[i, i] += 1
            laplacian[j, j] += 1
            laplacian[i, j] -= 1
            laplacian[j, i] -= 1
    assert laplacian * Matrix.ones(len(sites), 1) == zeros(len(sites), 1)
    cofactor = int(laplacian[1:, 1:].to_DM().det())
    product_nonzero = prod((3 * j) ** (comb(4, j) * 2**j) for j in range(1, 5))
    assert len(sites) * cofactor == product_nonzero

    radius = symbols("radius", positive=True)
    haar_density = sin(radius / 2)**2 / (4 * pi**2 * radius**2)
    assert limit(haar_density, radius, 0) == 1 / (16 * pi**2)
    assert integrate(4 * pi * radius**2 * haar_density, (radius, 0, 2*pi)) == 1

    # Compute the elementary commutator angle without expanding around zero.
    first = (3*eye(2) - 4*I*msigma(1)) / 5
    second = (5*eye(2) - 12*I*(3*msigma(1)+4*msigma(2))/5) / 13
    loop = first * second * first.H * second.H
    expected_distance = 2 * Rational(4, 5) * Rational(12, 13) * Rational(4, 5)
    squared = (eye(2) - loop).H * (eye(2) - loop)
    assert squared.applyfunc(simplify) == expected_distance**2 * eye(2)


def check_neutral_quartet():
    clifford = run_path(str(Path(__file__).with_name("mixed_ward.py")))
    gamma = clifford["gamma"]
    axes = [eye(3)[:, i] for i in range(3)]
    color = [Matrix.hstack(*(axis.cross(other) for other in axes)) for axis in axes]
    r, u, v = symbols("r u v", real=True, nonzero=True)
    ref = r * kronecker_product(color[2], gamma[3])
    variation = (u * kronecker_product(color[0], gamma[0])
                 + v * kronecker_product(color[1], gamma[1]))
    neutral = kronecker_product(axes[2], eye(4))
    charged = eye(12)[:, :8]
    assert neutral.H * variation * neutral == zeros(4)
    assert charged.H * variation * charged == zeros(8)
    inverse_charged = (charged.H * ref * charged).inv()
    coupling = neutral.H * variation * charged
    schur = (coupling * inverse_charged * coupling.H).applyfunc(factor)
    assert schur.H == -schur
    assert schur.H * schur == 4*u**2*v**2/r**2 * eye(4)

    # The full Pfaffian times its neutral inverse remains polynomial at u v = 0.
    field = Matrix([[u, 0, 0], [0, v, 0], [0, 0, 0], [0, 0, r]])
    weight = 4 * (field.T * field).det()
    inverse_neutral = neutral.H * (ref + variation).inv() * neutral
    assert (weight * inverse_neutral + r**4 * schur).applyfunc(simplify) == zeros(4)
    assert schur.subs(u, -u) == -schur

    chirality = gamma[0] * gamma[1] * gamma[2] * gamma[3]
    inversion = kronecker_product(diag(1, -1, -1), chirality)
    assert inversion * ref * inversion.H == ref
    assert inversion * variation * inversion.H == variation.subs(u, -u)
    assert neutral.H * inversion * neutral == -chirality
    left, right = Matrix([1, 2, 0, 1]), Matrix([0, 1, 3, 2])
    entry = factor((left.H * (-r**4 * schur) * right)[0])
    assert entry != 0 and entry + entry.subs(u, -u) == 0


def check_powers():
    g, r, radius, cutoff = symbols("g r radius cutoff", positive=True)
    # Remove the common g^d. The rescaled normal moments use r >= sqrt(g).
    radial_measure = r**5 * (g/r)**6
    weight = r**2 * (g/r)**4
    assert factor(radial_measure * weight) == g**10 / r**3
    assert simplify(integrate(r**-3, (r, radius*sqrt(g), 1)) -
                    (1/(2*radius**2*g) - Rational(1, 2))) == 0
    row_product = g**2
    assert factor(radial_measure * row_product * r**3 * (g/r)**2) == g**10
    assert factor(radial_measure * row_product * cutoff * r**4) == g**8 * cutoff * r**3
    assert Rational(12, 2) + Rational(5, 2) + 2 == Rational(21, 2)

    volume, t = symbols("volume t", positive=True)
    normal_dimension = 9 * (volume - 1)
    assert normal_dimension + 6 + 3 == 9*volume
    assert simplify(volume**6 / (volume**Rational(9, 2) * volume**Rational(3, 2))) == 1
    transform = (1+t)**(-9*volume/2)
    assert -diff(transform, t).subs(t, 0) == 9*volume/2
    variance = diff(transform, t, 2).subs(t, 0) - (9*volume/2)**2
    assert simplify(variance) == 9*volume/2


if __name__ == "__main__":
    check_rooted_density()
    check_neutral_quartet()
    check_powers()
    print("3^4 rooted cofactor, normalized SU(2) Haar density and noncommuting plaquette checked.")
    print("Neutral Schur square 4*u^2*v^2/r^2; the two-row Pfaffian minor changes sign exactly.")
    print("Central tail g^(d+9)/M^2, Ward annular powers and gamma shape 9V/2 checked.")
