"""Exact Jacobian, nearly commuting Schur matrix, and Ward power checks."""

from itertools import product
from math import comb, prod
from pathlib import Path
from runpy import run_path

from sympy import (
    I, Matrix, Rational, cos, diag, diff, expand, eye, factor, integrate, kronecker_product,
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
    mixed_inverse = (eye(4) - chirality) * inverse_neutral * (eye(4) + chirality) / 4
    # On the two parallel neutral chiral spin spaces the squared pole cancels
    # exactly against the Pfaffian. Four charged factors remain.
    assert factor(weight * (mixed_inverse.H * mixed_inverse).trace() / 2) == r**4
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


def check_flat_mass_coefficient():
    side, ell = symbols("N ell", positive=True)
    volume = side**4
    gauge_dimension = 9 * (volume - 1)
    assert 12 * volume - ((3 * volume - 1) + 4) == (gauge_dimension + 6).expand()
    # On a one-vertex orbit choose angles pi, pi/2, 0, 0. The two axis
    # variations have the same metric multiplier as the orbit differential.
    half_turn = diag(-1, -1, 1)
    quarter_turn = Matrix([[0, -1, 0], [1, 0, 0], [0, 0, 1]])
    orbit_gram = sum(((eye(3) - g).T * (eye(3) - g)
                      for g in (half_turn, quarter_turn)), zeros(3))
    assert orbit_gram == diag(6, 6, 0)
    assert sqrt(orbit_gram[:2, :2].det()) * 16*pi**2 / (2 * 4*pi) == 12*pi
    assert (sqrt(volume)/side)**4 == volume

    # Divide out the common P_N(0), (2*pi)^(d/2) and link-group volume.
    regular = (ell / side)**2 * (2*pi)**3 * 16*pi**2 * sqrt(volume) / (8*pi)
    central = 16 * 32 * sqrt(2) * pi**Rational(13, 2)
    toron_volume = (4*pi)**4
    assert simplify(regular * toron_volume / central) == 4*sqrt(2)*pi**Rational(3, 2)*ell**2
    angle = symbols("alpha", real=True)
    trace_square = 4 * cos(angle / 2)**2
    assert integrate(trace_square, (angle, 0, 4*pi)) / (4*pi) - trace_square.subs(angle, 0) == -2

    # Exact Fourier-grid selection for each of the four directions, including
    # a mode which survives on a shifted grid and the one which is killed.
    fourth_root = I
    for frequency in (-8, -3, 0, 4, 5):
        sampled = sum(fourth_root**(j*frequency) for j in range(4))
        assert sampled == (4 if frequency % 4 == 0 else 0)
    phase = symbols("phase", nonzero=True)
    shift = (phase, Rational(-1), Rational(1), -I)
    for mode in ((4, -4, 0, 8), (4, -3, 0, 8)):
        grid_value = sum(prod((fourth_root**j * s)**n
                              for j, s, n in zip(representative, shift, mode))
                         for representative in product(range(4), repeat=4))
        expected = 0
        if all(n % 4 == 0 for n in mode):
            expected = 4**4 * prod(s**n for s, n in zip(shift, mode))
        assert grid_value == expected

    # The shifted one-dimensional lattice Laplacian gives an exact winding
    # determinant for a nontrivial phase, including its massless endpoint.
    for nsites in (3, 6):
        shift_matrix = zeros(nsites)
        for j in range(nsites - 1):
            shift_matrix[j + 1, j] = 1
        shift_matrix[0, nsites - 1] = phase
        laplacian = 2 * eye(nsites) - shift_matrix - shift_matrix.inv()
        assert factor(laplacian.det() - (2 - phase - 1/phase)) == 0
        assert nsites * laplacian.subs(phase, 1)[1:, 1:].det() == nsites**2


def check_maxwell_adjugate():
    # A complex reconstruction matrix and an anisotropic transverse kernel
    # test the opposite-momentum transpose and the gradient scalar together.
    k = Matrix([1, 2, -1, 3])
    z = k.dot(k)
    transverse = z * eye(4) - k * k.T
    reconstruction = Matrix([[2, I, 0, 0], [0, 1, 0, 1], [0, 0, 3, -I], [0, 0, 0, 1]])
    gradient_factor = 1 + 2*I
    q = (I * gradient_factor * reconstruction.inv() * k).applyfunc(expand)
    kinetic = eye(4) + z * transverse * diag(1, 3, 2, 1) * transverse
    hessian = (reconstruction.H * kinetic * transverse * reconstruction).applyfunc(expand)
    assert hessian.H == hessian and (hessian * q).applyfunc(expand) == zeros(4, 1)
    assert kinetic * k == k
    mass = symbols("mass")
    det_transverse = (hessian + mass * eye(4)).det(method="domain-ge").as_poly(mass).nth(1)
    predicted = z**2 * abs(reconstruction.det())**2 * kinetic.det() / abs(gradient_factor)**2
    assert simplify(det_transverse / (q.H * q)[0] - predicted) == 0
    assert transverse.adjugate() == z**2 * k * k.T


def check_separated_site_minors():
    # Two sites on a circle with adjoint holonomy diag(-1, -1, 1).
    # Each real chiral matrix is repeated on a symplectic spin pair, so
    # the oriented Majorana polynomial is the determinant for one copy.
    shift_periodic = Matrix([[0, 1], [1, 0]])
    shift_charged = Matrix([[0, -1], [1, 0]])
    charged = eye(2) - shift_charged
    neutral = eye(2) - shift_periodic
    flat = diag(charged, charged, neutral)
    at_first = (0, 2, 4)
    at_second = (1, 3, 5)
    first_profile = diag(1, 0)
    second_profile = diag(0, 1)
    left_mass, right_mass, lift = symbols("left_mass right_mass lift", real=True)
    lifted_neutral = neutral + diag(lift, 0)

    def spin_pair_polynomial(chiral):
        top = (left_mass * first_profile).row_join(chiral)
        bottom = (-chiral.T).row_join(right_mass * second_profile)
        return top.col_join(bottom).det(method="domain-ge")

    polynomial = (spin_pair_polynomial(charged)**2
                  * spin_pair_polynomial(lifted_neutral)).expand()
    coefficient = polynomial.coeff(left_mass, 1).coeff(right_mass, 1)
    # At the flat field the sole neutral null vector is constant at the
    # two sites. Each profile therefore supplies half the scalar mass.
    uniform_mass = symbols("uniform_mass")
    uniform = flat.row_join(uniform_mass * eye(6))
    uniform = uniform.col_join((-uniform_mass * eye(6)).row_join(flat.T))
    prime = uniform.det(method="domain-ge").expand().coeff(uniform_mass, 2)
    assert prime == 64 and coefficient.subs(lift, 0) == prime / 4

    # Independent minor and inverse calculations use different color frames
    # at the two sites. The inverse swaps source and target indices.
    frame = eye(6)
    frame[1, 1], frame[1, 3], frame[3, 1], frame[3, 3] = 0, -1, 1, 0
    for amplitude in (0, Rational(2, 5), Rational(-3, 7)):
        chiral = frame * diag(charged, charged, lifted_neutral.subs(lift, amplitude)) * frame.T
        minors = sum(chiral.minor_submatrix(i, j).det()**2
                     for i in at_first for j in at_second)
        assert minors == coefficient.subs(lift, amplitude)
        if amplitude:
            transfer = chiral.inv().extract(at_second, at_first)
            assert minors == chiral.det()**2 * (transfer.T * transfer).trace()


if __name__ == "__main__":
    check_rooted_density()
    check_neutral_quartet()
    check_powers()
    check_flat_mass_coefficient()
    check_maxwell_adjugate()
    check_separated_site_minors()
    print("3^4 rooted cofactor, normalized SU(2) Haar density and noncommuting plaquette checked.")
    print("Neutral Schur square 4*u^2*v^2/r^2; the two-row Pfaffian minor changes sign exactly.")
    print("Central tail g^(d+9)/M^2, Ward annular powers and gamma shape 9V/2 checked.")
    print("Mixed neutral mass minor r^4, Cartan and Weyl volumes, and 4*sqrt(2)*pi^(3/2)*ell^2 checked.")
    print("Rank-three Maxwell adjugate with a complex gradient factor and four-axis phase sampling checked.")
    print("Separated site masses give 16 from the primed weight 64; minors agree at three lifts.")
