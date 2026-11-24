"""Exact checks for the one-flux vacuum and the charge-one-half source."""

from collections import Counter
from itertools import permutations, product
from math import comb
from pathlib import Path
from runpy import run_path

from sympy import I, Matrix, Poly, Rational, cyclotomic_poly, diag, eye, factor
from sympy import kronecker_product, pi, prod, simplify, sqrt, symbols, zeros
from sympy.physics.matrices import msigma


def check_holonomies_and_orbit_factor():
    first, second = I * msigma(1), I * msigma(2)
    assert first * second == -second * first
    components = symbols("x:4")
    matrix = Matrix(2, 2, components)
    commutators = (matrix * first - first * matrix, matrix * second - second * matrix)
    equations = Matrix([entry for commutator in commutators for entry in commutator])
    null_space = equations.jacobian(components).nullspace()
    assert null_space == [eye(2).reshape(4, 1)]  # The SU(2) stabilizer is {+1,-1}.
    traces = set()
    for third, fourth in product((eye(2), -eye(2)), repeat=2):
        traces.add((third.trace(), fourth.trace()))
    assert len(traces) == 4
    twists = []
    for color in (1, 2, 3):
        axis = msigma(color)
        phases = []
        for holonomy in (first, second, eye(2), eye(2)):
            transported = holonomy * axis * holonomy.H
            assert transported in (axis, -axis)
            phases.append(int(transported == -axis))
        twists.append(tuple(phases))
    assert sorted(twists) == [(0, 1, 0, 0), (1, 0, 0, 0), (1, 1, 0, 0)]
    # Four equal orbits, each divided by the twofold covering of the orbit.
    ratio = len(traces) * (16*pi**2) * (2*pi)**Rational(9, 2)
    ratio /= 2 * 512 * sqrt(2) * pi**Rational(13, 2)
    assert simplify(ratio) == 1
    return twists


def check_twisted_laplacian(twists):
    # Build the lattice gradients in position space. Use exact determinants
    # to compare the orbit Jacobians with the shifted Fourier products.
    sites = list(product(range(2), repeat=4))
    indices = {site: i for i, site in enumerate(sites)}
    for twist in twists:
        laplacian = zeros(len(sites))
        for axis in range(4):
            shift = zeros(len(sites))
            for row, site in enumerate(sites):
                target = list(site)
                target[axis] = 1 - site[axis]
                seam = (-1)**twist[axis] if site[axis] == 1 else 1
                shift[row, indices[tuple(target)]] = seam
            gradient = shift - eye(len(sites))
            laplacian += gradient.T * gradient
        shifted = sum(twist)
        spectrum = {2*shifted + 4*j: 2**shifted * comb(4-shifted, j)
                    for j in range(5-shifted)}
        assert laplacian.eigenvals() == spectrum
        assert laplacian.det() == prod(level**count for level, count in spectrum.items()) > 0
        assert sum(spectrum.values()) == len(sites)


def check_fourier_selection(twists):
    root = symbols("z")
    for n in (2, 3, 5):
        modulus = Poly(cyclotomic_poly(2*n, root), root)
        # z is a primitive 2n-th root. The two one-dimensional transforms
        # give the sums over all momenta of a single Fourier character.
        table = {}
        for mode, twist in product(range(-n, 2*n+1), (0, 1)):
            powers = [(mode * (2*j + twist)) % (2*n) for j in range(n)]
            value = Poly(sum(root**power for power in powers), root).rem(modulus)
            assert value.degree() <= 0
            table[mode, twist] = value.as_expr()
        for first, second in product(range(-n, 2*n+1), repeat=2):
            modes = (first, second, -n, 2*n)
            total = sum(prod(table[k, bit] for k, bit in zip(modes, twist))
                        for twist in twists)
            total -= 3 * prod(table[k, 0] for k in modes)
            contributes = (all(k % n == 0 for k in modes)
                           and any(k % (2*n) != 0 for k in modes[:2]))
            assert total == (-4*n**4 if contributes else 0)


def check_cartan_transports():
    # In cell units the radial potential is one half of the contraction
    # of the position with dy1^dy2 + dy3^dy4, times the plaquette angle.
    def twice_area(start, displacement):
        return (start[0]*displacement[1] - start[1]*displacement[0]
                + start[2]*displacement[3] - start[3]*displacement[2])

    start = (2, -1, 3, 1)
    for displacement in ((3, -2, 1, 4), (-1, 2, 4, -3), (0, 3, 1, -1)):
        path_areas = Counter()
        for ordering in permutations(range(4)):
            position = list(start)
            total = 0
            for axis in ordering:
                step = [0] * 4
                step[axis] = displacement[axis]
                total += twice_area(position, step)
                position[axis] += step[axis]
            path_areas[total - twice_area(start, displacement)] += 1
        # The average phasor is the straight transport times two real
        # cosines. Its polar part is the straight transport at small flux.
        relative = Counter(sign12 * displacement[0] * displacement[1]
                           + sign34 * displacement[2] * displacement[3]
                           for sign12, sign34 in product((-1, 1), repeat=2))
        assert path_areas == {angle: 6 * count for angle, count in relative.items()}


def check_action_defect():
    # The six entries correspond to 12,13,14,23,24,34 in an oriented frame.
    curvature = Matrix(symbols("F:6", real=True))
    dual = Matrix([curvature[5], -curvature[4], curvature[3],
                   curvature[2], -curvature[1], curvature[0]])
    negative = (curvature - dual) / 2
    assert factor(curvature.dot(curvature-dual) / 2 - negative.dot(negative)) == 0
    n = symbols("N", positive=True, integer=True)
    b = 2*pi/n**2
    sampled = Matrix([b, 0, 0, 0, 0, b])
    assert simplify(n**4 * sampled.dot(sampled) / 2) == 4*pi**2
    assert simplify(n**4 * b**6) == (2*pi)**6/n**8


def check_saturated_determinant():
    minors = run_path(str(Path(__file__).with_name("fermion_refinement.py")))["pfaffian_minors"]
    skew = Matrix([[0, 1], [-1, 0]])
    mass = symbols("u", real=True)
    for tangent, index in ((Rational(1, 3), 0), (Rational(3, 4), 2),
                           (Rational(1, 2), 6), (Rational(0), 0), (Rational(0), 2)):
        # One conjugate pair on the GW circle with quaternionic multiplicity.
        real = 2*tangent**2 / (1 + tangent**2)
        imag = 2*tangent / (1 + tangent**2)
        mixed = kronecker_product(Matrix([[real, imag], [-imag, real]]), eye(2))
        # Balance every protected negative pair with a positive pair at D=2.
        pairs = max(1, index//2)
        exceptional = diag(2*eye(2), zeros(2) if index else 2*eye(2))
        dirac = diag(mixed, *([exceptional]*pairs))
        chirality = diag(*([diag(eye(2), -eye(2))]*(1+pairs)))
        charge = diag(*([diag(skew, -skew)]*(1+pairs)))
        size = dirac.rows
        assert dirac.H == chirality * dirac * chirality
        squared = dirac.H * dirac
        assert dirac + dirac.H == squared == dirac * dirac.H
        projector = (eye(size) - chirality) / 2
        normalization = minors(2*charge)(tuple(range(size)))
        numerator = minors(charge * (dirac + mass*projector))(tuple(range(size)))
        pfaffian = Poly(numerator / normalization, mass)
        positive = [j for j in range(size) if chirality[j, j] == 1]
        negative = [j for j in range(size) if chirality[j, j] == -1]
        block = squared.extract(positive, positive) / 4
        shift = Rational(1, 7)
        lifted = block + shift*eye(block.rows)
        correction = sqrt((block * lifted.inv()).det())
        assert sqrt(lifted.det()) * correction == sqrt(block.det())
        assert 0 <= sqrt(lifted.det()) - sqrt(block.det()) <= (1+shift)**(block.rows//2)-1
        assert block.rank() - squared.extract(negative, negative).rank() == index
        if index == 0:
            assert pfaffian.nth(0) == sqrt(block.det())
        elif index == 2:
            assert pfaffian.nth(0) == 0 and 2*pfaffian.nth(1) == sqrt(block.det())
        else:
            assert block.det() > 0 and pfaffian.nth(1) == 0


def check_rational_force():
    variation = Matrix([[1, I], [-I, -2]])
    kernel = Matrix([[Rational(1, 2), Rational(1, 6)],
                     [Rational(1, 6), Rational(1, 3)]])
    assert kernel.is_positive_definite and kernel*variation != variation*kernel
    direction = symbols("t", real=True)
    phi = Matrix([1+I, 2-I])
    energy = 0
    force = 0
    for residue, shift in ((Rational(3, 5), Rational(1, 8)), (Rational(2, 7), Rational(1, 3))):
        shifted = kernel + shift*eye(2)
        energy += residue * (phi.H * (shifted + direction*variation).inv() * phi)[0]
        solve = shifted.inv() * phi
        force -= residue * (solve.H * variation * solve)[0]
    assert simplify(energy.diff(direction).subs(direction, 0) - force) == 0


if __name__ == "__main__":
    phases = check_holonomies_and_orbit_factor()
    check_twisted_laplacian(phases)
    check_fourier_selection(phases)
    check_cartan_transports()
    check_action_defect()
    check_saturated_determinant()
    check_rational_force()
    print("Four single-flux flat orbits, order-two stabilizer, Gaussian prefactor ratio 1.")
    print("Three seam Laplacians and the Fourier correction -4*N^4 passed over exact roots of unity.")
    print("All 24 coordinate orders, half-charge action 4*pi^2, and N^4*b^6=(2*pi)^6/N^8 passed.")
    print("Chiral determinants and Pfaffian minors agree at indices 0 and 2, including accidental kernels.")
    print("At index 6 the opposite-chirality determinant is positive and the one-bilinear coefficient vanishes.")
    print("The shifted determinant correction, its absolute bound, and the noncommuting rational force passed.")
