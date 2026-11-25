"""Proper-hypercubic characters and the compact action's rotation coefficient."""

from collections import Counter
from itertools import combinations, permutations, product
from math import factorial

from sympy import I, Matrix, Rational, cos, diag, diff, eye, kronecker_product
from sympy import pi, simplify, sin, symbols, zeros
from sympy.physics.matrices import msigma


def check_characters():
    spinor_summands = Counter()
    vector_sum = 0
    corners = Counter()
    for permutation in permutations(range(4)):
        for signs in product((-1, 1), repeat=4):
            rotation = zeros(4)
            for i, j in enumerate(permutation):
                rotation[j, i] = signs[i]
            if rotation.det() == 1:
                trace = rotation.trace()
                two_form_trace = (trace**2 - (rotation**2).trace()) / 2
                spin_trace_squared = (eye(4) + rotation).det()
                summand = spin_trace_squared * (
                    spin_trace_squared + 5*(two_form_trace-2) - 2*trace + 2) / 6
                spinor_summands[summand] += 1
                vector_sum += trace**2 * two_form_trace
            # Image of the ordered 12 plane under all signed permutations.
            first, second = sorted(((permutation[0], signs[0]),
                                    (permutation[1], signs[1])))
            corners[(first, second)] += 1
    assert spinor_summands == {80: 1, 8: 12, 4: 12, 0: 87, -2: 48, -4: 32}
    assert sum(value * count for value, count in spinor_summands.items()) == 0
    assert vector_sum == 2 * 192
    assert len(corners) == 6 * 4 and set(corners.values()) == {16}


def commutator_coefficients(first, second, generators):
    # Compute the actual based plaquette in the fundamental representation.
    order = 4
    loop = [eye(2)] + [zeros(2) for _ in range(order)]
    for step in (first, second, -first, -second):
        exponential = [step**k / factorial(k) for k in range(order + 1)]
        loop = [sum((loop[j] * exponential[k-j] for j in range(k + 1)), zeros(2))
                for k in range(order + 1)]
    vectors = []
    for value in loop:
        skew = (value - value.H) / 2
        vectors.append(Matrix([-2*(generator * skew).trace() for generator in generators]))
    return vectors


def cross(vector):
    x, y, z = vector
    return Matrix(((0, -z, y), (z, 0, -x), (-y, x, 0)))


def check_proper_rotation():
    generators = tuple(-I*msigma(i)/2 for i in (1, 2, 3))
    first, second = generators[0], generators[0] + generators[1]
    d, e = cross((1, 0, 0)), cross((1, 1, 0))
    leading = -d**2 - e**2
    assert leading == Matrix(((1, -1, 0), (-1, 2, 0), (0, 0, 3)))
    fourth = Matrix(3, 3, symbols("z0:9", real=True))
    # The full fourth-order Taylor coefficient of the covariant filter can
    # be left arbitrary. It is identical for the two reflected link fields.
    energies = []
    for axis_one in (first, -first):
        p = commutator_coefficients(axis_one, second, generators)
        assert p[0] == p[1] == zeros(3, 1)
        y4 = leading * p[2]
        y5 = leading * p[3]
        y6 = leading * p[4] + fourth * p[2]
        energies.append((y4.dot(y4)/2, y4.dot(y5), y4.dot(y6) + y5.dot(y5)/2))
    differences = tuple(simplify(y-x) for x, y in zip(*energies))
    assert differences == (0, 0, Rational(1, 2))
    # Independently commute the two color maps in the exact corner transport.
    c = Matrix([0, 0, 1])
    commutator = d * leading**2 - leading**2 * d
    assert c.dot(commutator * c) == 0
    assert (e*c).dot(commutator * c) == 1


def check_inversion_and_consistency():
    generators = tuple(-I*msigma(i)/2 for i in (1, 2, 3))
    vectors = [Matrix([1, 0, 0]), Matrix([1, 1, 0]), Matrix([0, 1, 1])]
    fields = [sum((v[j]*generators[j] for j in range(3)), zeros(2)) for v in vectors]
    leading = -sum((cross(v)**2 for v in vectors), zeros(3))
    differences = []
    for mu, nu in combinations(range(3), 2):
        energies = []
        for sign in (1, -1):
            coeff = commutator_coefficients(sign*fields[mu], sign*fields[nu], generators)
            energies.append((leading*coeff[2]).dot(leading*coeff[3]))
        differences.append(simplify(energies[1] - energies[0]))
    assert differences == [-15, -8, 24] and sum(differences) == 1

    multiplicity_sum = 0
    for order in permutations(range(4)):
        perm = eye(4)[:, list(order)]
        two_form_trace = (perm.trace()**2 - (perm**2).trace()) / 2
        odd_clifford_trace = perm.trace() + perm.det() * perm.inv().trace()
        multiplicity_sum += two_form_trace * odd_clifford_trace
    assert multiplicity_sum == 2 * 24

    gamma = [kronecker_product(msigma(2), msigma(i)) for i in (1, 2, 3)]
    gamma.append(kronecker_product(msigma(1), eye(2)))
    n = Matrix([1, 1, 1, 1])
    w, z = Matrix([1, -1, 0, 0]), Matrix([0, 0, 1, -1])
    gamma_n = sum(gamma, zeros(4))
    for first, second, weights in ((n, w, (8, 0)), (w, z, (0, 4))):
        curvature = first*second.T - second*first.T
        spin = zeros(4)
        contraction = zeros(4)
        for mu, nu in product(range(4), repeat=2):
            spin += (gamma[mu]*gamma[nu] - gamma[nu]*gamma[mu])*curvature[mu, nu]/4
            contraction += n[mu]*gamma[nu]*curvature[mu, nu]
        wedge = gamma_n*spin - contraction
        assert (-contraction*spin - weights[0]*gamma_n).applyfunc(simplify) == zeros(4)
        assert (-wedge*spin - weights[1]*gamma_n).applyfunc(simplify) == zeros(4)
    # In this spin basis gamma_1 and gamma_3 are antisymmetric, the other two
    # symmetric. This choice solves the transpose equation of the project.
    charge_conjugation = gamma[1] * gamma[3]
    bilinear = charge_conjugation * gamma_n
    assert charge_conjugation.T == -charge_conjugation
    assert all(g.T * charge_conjugation == -charge_conjugation * g for g in gamma)
    assert bilinear == bilinear.T and bilinear.det() != 0
    for first, second in combinations(range(4), 2):
        spin = gamma[first] * gamma[second]
        for axis in range(4):
            # The commuting-parameter odd derivation has Q A positive and
            # Q lambda negative after the physical odd parameter is moved left.
            square = -spin.T * charge_conjugation * gamma[axis]
            translation = charge_conjugation * (
                -int(axis == first)*gamma[second] + int(axis == second)*gamma[first])
            assert (square + square.T)/2 == translation

    # Polarize the squared curvature Clifford matrix in every pair of planes.
    planes = list(combinations(range(4), 2))
    volume = gamma[0] * gamma[1] * gamma[2] * gamma[3]
    for (i, j), (k, l) in product(planes, repeat=2):
        first, second = gamma[i]*gamma[j], gamma[k]*gamma[l]
        scalar = -2*int((i, j) == (k, l)) * eye(4)
        order = (i, j, k, l)
        signed_volume = zeros(4)
        if len(set(order)) == 4:
            parity = sum(order[mu] > order[nu] for mu, nu in planes)
            signed_volume = 2*(-1)**parity * volume
        assert first*second + second*first == scalar + signed_volume
    assert all((generators[i]*generators[j]).trace() == -Rational(int(i == j), 2)
               for i, j in product(range(3), repeat=2))


def check_current_divergence():
    gamma = [kronecker_product(msigma(2), msigma(i)) for i in (1, 2, 3)]
    gamma.append(kronecker_product(msigma(1), eye(2)))
    axes = range(4)
    for first in axes:
        for second in range(first, 4):
            for component in axes:
                def curvature_derivative(mu, rho, sigma):
                    # One independent second derivative of the local potential.
                    return (int(sigma == component and sorted((mu, rho)) == [first, second])
                            - int(rho == component and sorted((mu, sigma)) == [first, second]))

                divergence = zeros(4)
                gauge_equation = zeros(4)
                dirac_curvature = zeros(4)
                for mu in axes:
                    for rho in axes:
                        gauge_equation += 2*gamma[rho]*curvature_derivative(mu, mu, rho)
                        for sigma in axes:
                            coefficient = curvature_derivative(mu, rho, sigma)
                            if coefficient:
                                commutator = gamma[rho]*gamma[sigma] - gamma[sigma]*gamma[rho]
                                divergence -= coefficient*commutator*gamma[mu]/2
                                dirac_curvature += coefficient*gamma[mu]*commutator/4
                assert divergence == gauge_equation
                assert 2*dirac_curvature == gauge_equation

    plane = Matrix(((0, 1), (-1, 0)))
    dirac = diag(2*plane, plane, zeros(4))
    block = eye(4).row_join(eye(4)) / 2
    for mass in (Rational(1, 5), Rational(2, 7)):
        fine = (dirac + mass*eye(8) + 2*block.T*block).inv()
        site = 2*eye(4) - 4*block*fine*block.T
        covariance = fine + 4*fine*block.T*site.inv()*block*fine
        assert covariance == (dirac + mass*eye(8)).inv()
        assert dirac*covariance == eye(8) - mass*covariance


def check_gauge_contact():
    generators = tuple(-I*msigma(i)/2 for i in (1, 2, 3))
    assert sum((generator**2 for generator in generators), zeros(2)) == -3*eye(2)/4
    # A unit quaternion with all three color components present.
    scalar = Rational(1, 2)
    link = scalar*eye(2) + sum(generators, zeros(2))
    assert (link.H * link).applyfunc(simplify) == eye(2)
    energy = 2 - link.trace()
    derivatives = [simplify(-(generator * link).trace()) for generator in generators]
    assert sum(value**2 for value in derivatives) == energy * (1-energy/4)
    angle = symbols("theta", real=True)
    assert simplify(diff(-sin(angle)**3/pi, angle)
                    - (-3*cos(angle)/2)*2*sin(angle)**2/pi) == 0


if __name__ == "__main__":
    check_proper_rotation()
    check_inversion_and_consistency()
    check_characters()
    check_current_divergence()
    check_gauge_contact()
    print("Rotation coefficients at degrees eight, nine and ten: 0, 0, 1/2.")
    print("Inversion at degree nine: -15-8+24=1. Two permutation spinors, Ward tests (8,4).")
    print("Squared gauge variation: all 24 components give positive translation modulo gauge.")
    print("36 curvature Clifford pairs and nine color trace factors give the zero-momentum contact.")
    print("192 proper rotations: 0 cubic spinor maps, 2 derivative contractions.")
    print("All 24 signed plane corners occur sixteen times in the full group.")
    print("Forty curvature jets give +2. Both covariances and the Haar contact passed.")
