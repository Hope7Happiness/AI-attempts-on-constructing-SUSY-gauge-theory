"""Exact checks for the one-flux vacuum and the charge-one-half source."""

from collections import Counter
from itertools import combinations, permutations, product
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
    half_mass = symbols("v", positive=True)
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
        massive = half_mass*eye(size) + (1-half_mass)*dirac/2
        scaled_square = half_mass**2*eye(size) + (1-half_mass**2)*squared/4
        assert (massive.H * massive - scaled_square).applyfunc(factor) == zeros(size)
        mass_polynomial = Poly(minors(charge * massive)(tuple(range(size))) /
                               minors(charge)(tuple(range(size))), half_mass)
        assert mass_polynomial.eval(1) == 1
        assert all(coefficient >= 0 and power % 2 == index//2 % 2
                   for (power,), coefficient in mass_polynomial.terms())
        shift = Rational(1, 7)
        lifted = block + shift*eye(block.rows)
        correction = sqrt((block * lifted.inv()).det())
        assert sqrt(lifted.det()) * correction == sqrt(block.det())
        assert 0 <= sqrt(lifted.det()) - sqrt(block.det()) <= (1+shift)**(block.rows//2)-1
        assert block.rank() - squared.extract(negative, negative).rank() == index
        if index == 0:
            assert pfaffian.nth(0) == sqrt(block.det())
            assert mass_polynomial.nth(0) == sqrt(block.det())
        elif index == 2:
            assert pfaffian.nth(0) == 0 and 2*pfaffian.nth(1) == sqrt(block.det())
            # On the reflected partner the protected pair occupies positive chirality.
            reflected_source = Poly(minors(charge * (dirac + mass*(eye(size)-projector)))(
                tuple(range(size))) / normalization, mass)
            assert reflected_source.nth(1) == 0
            assert 2*mass_polynomial.nth(1) == 4*(pfaffian.nth(1) + reflected_source.nth(1))
        else:
            assert block.det() > 0 and pfaffian.nth(1) == mass_polynomial.nth(1) == 0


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


def check_mass_endpoint_bounds():
    for x, y in ((Rational(1, 4), Rational(1, 2)), (Rational(1, 10), Rational(1, 3)),
                 (Rational(1, 256), Rational(1, 128))):
        for degree in range(20):
            constant = int(degree == 0)
            intercept = (y*x**degree - x*y**degree) / (y-x)
            assert 0 <= constant - intercept <= x*y
            if degree >= 2:
                powers = sum(y**(degree-2-h) * x**h for h in range(degree-1))
                assert constant - intercept == x*y*powers
            if degree == 2:
                assert constant - intercept == x*y
    # On the two-torus encode the unit center flux by a plaquette at (0,0).
    # Moving it one step in either direction is precisely the boundary
    # sign change of its common edge. Tensoring with the other plane
    # implements the two-flux construction on a four-torus.
    n = 3
    for axis in (0, 1):
        delta = (1-axis, axis)
        seam_edge = (delta, 1-axis)

        def edge(i, j, direction):
            return int(((i % n, j % n), direction) == seam_edge)

        for i, j in product(range(n), repeat=2):
            curl = (edge(i, j, 0) + edge(i+1, j, 1)
                    - edge(i, j+1, 0) - edge(i, j, 1)) % 2
            assert curl == (int((i, j) == (0, 0)) ^ int((i, j) == delta))

    # Enumerate all edge signs on a 2x2 torus. Exact plaquette signs
    # and a translated flux coset have equal multiplicities.
    sites = list(product(range(2), repeat=2))
    edge_indices = {(site, axis): 2*j + axis for j, site in enumerate(sites) for axis in range(2)}
    multiplicities = Counter()
    for assignment in range(1 << len(edge_indices)):
        curls = []
        for i, j in sites:
            edges = (((i, j), 0), (((i+1) % 2, j), 1),
                     ((i, (j+1) % 2), 0), ((i, j), 1))
            curls.append(sum((assignment >> edge_indices[e]) & 1 for e in edges) % 2)
        multiplicities[tuple(curls)] += 1
    odd = {(1-first, *rest): count for (first, *rest), count in multiplicities.items()}
    assert not multiplicities.keys() & odd.keys()
    assert len(odd) == len(multiplicities) == 8 and set(odd.values()) == set(multiplicities.values()) == {32}

    shift = run_path(str(Path(__file__).with_name("center_axial_response.py")))["step"]
    for n in (2, 3):
        sites = list(product(range(n), repeat=4))
        indices = {site: j for j, site in enumerate(sites)}
        basis = {}
        for site in sites:
            for mu, nu in combinations(range(4), 2):
                edges = ((site, mu), (shift(site, mu, n), nu),
                         (shift(site, nu, n), mu), (site, nu))
                row = 0
                for start, axis in edges:
                    row ^= 1 << (4*indices[start] + axis)
                while row:
                    pivot = row.bit_length()-1
                    if pivot not in basis:
                        basis[pivot] = row
                        break
                    row ^= basis[pivot]
        assert len(basis) == 3*n**4 - 3


if __name__ == "__main__":
    phases = check_holonomies_and_orbit_factor()
    check_twisted_laplacian(phases)
    check_fourier_selection(phases)
    check_cartan_transports()
    check_action_defect()
    check_saturated_determinant()
    check_rational_force()
    check_mass_endpoint_bounds()
    print("Four single-flux flat orbits, order-two stabilizer, Gaussian prefactor ratio 1.")
    print("Three seam Laplacians and the Fourier correction -4*N^4 passed over exact roots of unity.")
    print("All 24 coordinate orders, half-charge action 4*pi^2, and N^4*b^6=(2*pi)^6/N^8 passed.")
    print("Chiral determinants and Pfaffian minors agree at indices 0 and 2, including accidental kernels.")
    print("At index 6 the opposite-chirality determinant is positive and the one-bilinear coefficient vanishes.")
    print("The shifted determinant correction, its absolute bound, and the noncommuting rational force passed.")
    print("Positive-mass polynomials, reflected chiral factor 1/4, quadratic endpoint bounds and flux-coset counts passed.")
