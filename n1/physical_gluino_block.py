"""Exact physical blocking, the axial density equation and its four-gluino term."""

from itertools import combinations, product
from math import factorial
from pathlib import Path
from random import Random
from runpy import run_path

from sympy import Matrix, Rational, cancel, diag, eye, kronecker_product, sqrt, symbols, zeros


directory = Path(__file__).resolve().parent
exterior = run_path(str(directory / "quartic_ward.py"))
wedge = exterior["wedge"]
combine = exterior["linear_combination"]
pairing = exterior["pairing"]
apply_matrix = exterior["apply_matrix"]
pfaffian_minors = run_path(str(directory / "fermion_refinement.py"))["pfaffian_minors"]


def left_derivative(index, polynomial):
    bit = 1 << index
    return {mask ^ bit: (-1)**((mask & (bit - 1)).bit_count()) * value
            for mask, value in polynomial.items() if mask & bit}


def exponential(quadratic, dimension):
    power = {0: 1}
    terms = [(1, power)]
    for degree in range(1, dimension // 2 + 1):
        power = wedge(power, quadratic)
        terms.append((Rational(1, factorial(degree)), power))
    return combine(terms)


def integrate_block(polynomial, start, size):
    # The integrated blocks have size divisible by four in the site orientation.
    assert size % 4 == 0
    low_bits = (1 << start) - 1
    block_bits = ((1 << size) - 1) << start
    return {(mask & low_bits) | ((mask >> size) & ~low_bits): value
            for mask, value in polynomial.items() if mask & block_bits == block_bits}


def transport_kernel(variables, first, last, average, dilation, charge):
    old = variables[first:first + average.cols]
    new = variables[last:last + average.rows]
    mapped = apply_matrix(average, old)
    residual = [combine(((1, target), (-1/sqrt(dilation), source)))
                for target, source in zip(new, mapped)]
    precision = 2 / (1 - Rational(1, dilation))
    quadratic = combine(((-precision/2, pairing(residual, charge, residual)),))
    norm = pfaffian_minors(precision*charge)(tuple(range(charge.rows)))
    return combine(((1/norm, exponential(quadratic, charge.rows)),))


def contact_removed_source(density, charge, rows):
    size, probes = charge.rows, rows.rows
    spinors = [{1 << i: 1} for i in range(size)]
    sources = [{1 << (size+i): 1} for i in range(probes)]
    coupling = exponential(pairing(sources, rows, spinors), 2*probes)
    transformed = integrate_block(wedge(density, coupling), 0, size)
    sources = [{1 << i: 1} for i in range(probes)]
    contact = pairing(sources, rows * charge.inv() * rows.T, sources)
    return wedge(exponential(combine(((Rational(1, 4), contact),)), probes), transformed)


def check_multiscale_composition():
    plane = Matrix([[0, 1], [-1, 0]])
    charge = diag(plane, -plane)
    chirality = diag(1, 1, -1, -1)
    average = (3*eye(4)/5).row_join(4*eye(4)/5)
    assert average * average.T == eye(4)
    variables = [{1 << i: 1} for i in range(16)]
    first = transport_kernel(variables, 0, 8, average, 3, charge)
    second = transport_kernel(variables, 8, 12, eye(4), 3, charge)
    assert integrate_block(first, 8, 4) == {0: 1}
    composite = integrate_block(wedge(first, second), 8, 4)
    assert composite == transport_kernel(variables, 0, 8, average, 9, charge)

    fine_charge = diag(charge, charge)
    fine_chirality = diag(chirality, chirality)
    site = eye(8) + fine_chirality
    action = combine(((-Rational(1, 2), pairing(variables[:8], fine_charge*site, variables[:8])),))
    charged = exponential(action, 8)
    assert axial_density(charged, fine_charge, fine_chirality) == combine(((-4, charged),))
    charge_sources = contact_removed_source(charged, fine_charge, eye(8))
    assert set(charge_sources) == {sum(1 << i for i in (2, 3, 6, 7))}
    assert integrate_block(wedge(charged, first), 0, 8) == {}
    insertions = {sum(1 << i for i in (2, 3, 6, 7)): 1}
    saturated = wedge(charged, insertions)
    exact = integrate_block(saturated, 0, 8)
    assert exact.get(0) != 0
    assert integrate_block(integrate_block(wedge(saturated, first), 0, 8), 0, 4) == exact

    # A neutral mixture with a quartic term remains in the axial kernel after blocking.
    rotation = zeros(2).row_join(-eye(2)).col_join(eye(2).row_join(zeros(2)))
    terms = []
    for sign in (1, -1):
        site = eye(8) + diag(sign*rotation, -sign*rotation)
        action = combine(((-Rational(1, 2), pairing(variables[:8], fine_charge*site,
                                                   variables[:8])),))
        terms.append((Rational(1, 2), exponential(action, 8)))
    neutral = combine(terms)
    reduced = integrate_block(wedge(neutral, first), 0, 8)
    assert axial_density(reduced, charge, chirality) == {}
    assert contact_removed_source(reduced, charge, eye(4)) == contact_removed_source(
        neutral, fine_charge, average/sqrt(3))
    assert reduced[0] != 0
    quadratic = {mask: value / reduced[0] for mask, value in reduced.items() if mask.bit_count() == 2}
    assert combine(((1, reduced), (-reduced[0], exponential(quadratic, 4)))) != {}


def axial_density(polynomial, charge, chirality):
    size = charge.rows
    variables = [{1 << i: 1} for i in range(size)]
    contact = chirality * charge.inv() / 2
    linear = apply_matrix(chirality, variables)
    derivatives = [left_derivative(j, polynomial) for j in range(size)]
    second = apply_matrix(contact, derivatives)
    currents = [combine(((1, wedge(row, polynomial)), (1, correction)))
                for row, correction in zip(linear, second)]
    return combine((1, left_derivative(i, row)) for i, row in enumerate(currents))


def check_ward_and_covariance():
    plane = Matrix([[0, 1], [-1, 0]])
    charge = diag(plane, -plane)
    chirality = diag(1, 1, -1, -1)
    rotation = zeros(2).row_join(-eye(2)).col_join(eye(2).row_join(zeros(2)))
    variables = [{1 << i: 1} for i in range(4)]
    probabilities = (Rational(1, 3), Rational(2, 3))
    operators, actions, densities = [], [], []
    for sign in (1, -1):
        fine = sign * Rational(2, 3) * rotation
        lifted = fine + Rational(2, 3) * eye(4)
        site = 2 * eye(4) - Rational(4, 3) * lifted.inv()
        assert site == eye(4) + sign * rotation
        assert site.inv() == eye(4)/2 + fine.inv()/3
        assert site.T * charge == charge * site
        assert site.H == chirality * site * chirality
        assert site.H * site == site.H + site
        action = combine(((Rational(1, 2), pairing(variables, charge * site, variables)),))
        density = exponential(combine(((-1, action),)), 4)
        assert axial_density(density, charge, chirality) == {}
        operators.append(site)
        actions.append(action)
        densities.append(density)

    density = combine(zip(probabilities, densities))
    assert axial_density(density, charge, chirality) == {}
    mean = sum((p * site for p, site in zip(probabilities, operators)), zeros(4))
    variance = sum((p * (site - mean).H * (site - mean)
                    for p, site in zip(probabilities, operators)), zeros(4))
    assert mean + mean.H - mean.H * mean == variance == Rational(8, 9) * eye(4)
    hermitian = [chirality * site for site in operators]
    centered = chirality * mean
    assert hermitian[0] * centered != centered * hermitian[0]
    for degree in (2, 4):
        trace_error = sum(p * (h**degree).trace() for p, h in zip(probabilities, hermitian))
        trace_error -= (centered**degree).trace()
        linear_trace = sum(p * (degree * centered**(degree-1) * (h-centered)).trace()
                           for p, h in zip(probabilities, hermitian))
        assert linear_trace == 0
        if degree == 2:
            assert trace_error == variance.trace()
        else:
            assert 0 < trace_error <= 24 * variance.trace()
    quadratic = combine(zip(probabilities, actions))
    quartic = combine(((Rational(1, 2), wedge(quadratic, quadratic)),
                       (-1, {mask: value for mask, value in density.items()
                             if mask.bit_count() == 4})))
    variations = [combine(((1, action), (-1, quadratic))) for action in actions]
    cumulant = combine((-p/2, wedge(delta, delta)) for p, delta in zip(probabilities, variations))
    assert quartic == cumulant and quartic
    assert density == exponential(combine(((-1, quadratic), (-1, quartic))), 4)
    contraction = chirality * charge.inv()
    traced_quartic = combine((contraction[i, j], left_derivative(i, left_derivative(j, quartic)))
                             for i in range(4) for j in range(4) if contraction[i, j])
    assert traced_quartic == pairing(variables, charge * chirality * variance, variables)
    twice_traced = combine((contraction[i, j]/2, left_derivative(i, left_derivative(j, traced_quartic)))
                           for i in range(4) for j in range(4) if contraction[i, j])
    assert twice_traced == {0: variance.trace()}

    # Opposite fields have identical positive Pfaffians. Their equal-weight
    # two-point function therefore takes a mean of the two inverses.
    t = symbols("t", real=True, nonzero=True)
    opposite = [2*eye(4) - 4*(2*eye(4) + sign*3*t*rotation).inv() for sign in (1, -1)]
    gaussian_mean = ((opposite[0] + opposite[1])/2).applyfunc(cancel)
    physical_pair = ((opposite[0].inv() + opposite[1].inv())/2).applyfunc(cancel)
    pf = [cancel(pfaffian_minors(charge*site)(tuple(range(4)))) for site in opposite]
    assert pf[0] == pf[1] and pf[0] != 0
    assert physical_pair == eye(4)/2
    assert (gaussian_mean.inv() - physical_pair).applyfunc(cancel) == 2*eye(4)/(9*t**2)
    for site in opposite:
        shifted = site.inv() - eye(4)/2
        squared = (site.H * site).inv() - eye(4)/4
        assert (shifted.H * shifted - squared).applyfunc(cancel) == zeros(4)

    # Four unpaired fine zero modes map to one chirality of eight site modes.
    charge = diag(plane, plane, -plane, -plane)
    chirality = diag(eye(4), -eye(4))
    variables = [{1 << i: 1} for i in range(8)]
    for q, block in ((1, zeros(4).col_join(eye(4))), (-1, eye(4).col_join(zeros(4)))):
        lifted = Rational(2, 3) * block.T * block
        site = 2 * eye(8) - Rational(4, 3) * block * lifted.inv() * block.T
        density = exponential(combine(((-Rational(1, 2), pairing(variables, charge * site,
                                                                  variables)),)), 8)
        assert (chirality * (eye(8) - site/2)).trace() == -4 * q
        assert axial_density(density, charge, chirality) == combine(((-4*q, density),))
        assert 255 not in density and max(mask.bit_count() for mask in density) == 4


def check_fine_source_minors():
    plane = Matrix([[0, 1], [-1, 0]])
    fine_charge = diag(plane, plane, -plane, -plane)
    site_charge = diag(plane, -plane)
    chiral = diag(0, 0, 2, 2)
    fine = zeros(4).row_join(-chiral.T).col_join(chiral.row_join(zeros(4)))
    row = (eye(2)/2).row_join(eye(2)/3)
    block = diag(row, row)
    probes = eye(8)[[0, 1, 4, 5, 2, 6], :]
    for mass in (0, Rational(2, 5)):
        kinetic = fine + mass * eye(8)
        lifted = kinetic + Rational(2, 3) * block.T * block
        inverse = lifted.inv()
        site = 2 * eye(4) - Rational(4, 3) * block * inverse * block.T
        upper = 2/sqrt(3) * site_charge * block * inverse * fine_charge.inv() * probes.T
        lower = -2/sqrt(3) * probes * inverse * block.T
        assert upper.T == -lower
        contact = probes * inverse * fine_charge.inv() * probes.T
        reduced = pfaffian_minors((site_charge * site).row_join(upper).col_join(lower.row_join(contact)))
        direct = pfaffian_minors((fine_charge * kinetic).row_join(probes.T)
                                 .col_join((-probes).row_join(zeros(6))))
        prefactor = (pfaffian_minors(fine_charge * lifted)(tuple(range(8))) /
                     pfaffian_minors(2 * site_charge)(tuple(range(4))))
        for degree in range(0, 7, 2):
            for labels in combinations(range(6), degree):
                physical = direct(tuple(range(8)) + tuple(8 + i for i in labels))
                blocked = reduced(tuple(range(4)) + tuple(4 + i for i in labels))
                assert physical == prefactor * blocked
                if not mass and labels == (0, 1, 2, 3):
                    assert physical != 0
        if mass:
            assert site.inv() == eye(4)/2 + block * kinetic.inv() * block.T/3


def check_curvature_and_response():
    curvature = Rational(9, 10**6)
    assert 6 * curvature < Rational(3, 400)**2
    assert 1 - Rational(52, 3) * (39 * curvature/8 + Rational(3, 400)) > Rational(4, 5)
    assert 1 + Rational(52, 3) * Rational(5, 2) < 45
    assert (Rational(4, 5)/45)**2 > Rational(1, 3200)
    spin = run_path(str(directory / "joint_bv.py"))
    gamma, _, adjoint, _ = spin["current_matrices"]()
    response = Rational(3 * 78, 81) * sum((kronecker_product(t, g)
                                          for t, g in zip(adjoint, gamma)), zeros(12))
    scale = Rational(26, 9)
    assert response.det() == 16 * scale**12
    assert (response.H * response).eigenvals() == {scale**2: 8, 4*scale**2: 4}
    charge = gamma[1] * gamma[3]
    assert all(axis.T * charge == -charge * axis for axis in gamma)


def check_two_bundle_resolvent():
    # A singular map between the two lifts tests the identity without a bundle inverse.
    first = Matrix([[2, 1], [-1, 3]])
    second = Matrix([[1, 2, 0], [-2, 1, 1], [0, -1, 2]])
    bridge = Matrix([[1, -1, 0], [2, -2, 0]])
    left = Matrix([[1, 0], [1, 1]])
    right = Matrix([[0, 2, 0], [1, 0, 1]])
    inverse1, inverse2 = first.inv(), second.inv()
    mixed = inverse1 * (bridge * second - first * bridge) * inverse2
    assert mixed == inverse1 * bridge - bridge * inverse2
    terms = (left * inverse1 * (left.T - bridge * right.T),
             left * mixed * right.T,
             (left * bridge - right) * inverse2 * right.T)
    assert all(term != zeros(2) for term in terms)
    assert sum(terms, zeros(2)) == left * inverse1 * left.T - right * inverse2 * right.T


def check_joint_haar_coordinates():
    source = run_path(str(directory / "sector_normalization.py"))
    group = source["check_group"]()
    identity, multiply, inverse = source["IDENTITY"], source["multiply"], source["inverse"]
    rng = Random(314159)
    size = 6
    sites = list(product(range(size), repeat=4))
    links = {(x, axis): rng.choice(group) for x in sites for axis in range(4)}

    def advance(point, axis, count=1):
        return tuple((v + count) % size if i == axis else v for i, v in enumerate(point))

    def root(point):
        return tuple(v - v % 3 for v in point)

    paths = {}
    coarse = {}
    for x in sites:
        start = root(x)
        point, transport = start, identity
        for axis, coordinate in enumerate(x):
            for _ in range(coordinate % 3):
                transport = multiply(transport, links[point, axis])
                point = advance(point, axis)
        assert point == x
        paths[x] = transport
        if x == start:
            for axis in range(4):
                coarse[x, axis] = source["ordered_product"](
                    links[advance(x, axis, step), axis] for step in range(3))

    free_count = 0
    noncommuting = 0
    for (x, axis), link in links.items():
        y = advance(x, axis)
        forest_link = multiply(multiply(paths[x], link), inverse(paths[y]))
        reference = coarse[root(x), axis] if root(x) != root(y) else identity
        coordinate = multiply(forest_link, inverse(reference))
        local = tuple(v % 3 for v in y)
        on_tree = root(x) == root(y) and axis == max((i for i, v in enumerate(local) if v),
                                                      default=-1)
        on_last = root(x) != root(y) and not any(local)
        if on_tree or on_last:
            assert coordinate == identity
        else:
            free_count += 1
            noncommuting += multiply(coordinate, reference) != multiply(reference, coordinate)
        recovered = multiply(multiply(inverse(paths[x]), multiply(coordinate, reference)), paths[y])
        assert recovered == link
    coarse_sites = (size // 3)**4
    assert free_count == 240 * coarse_sites and noncommuting > 0
    assert free_count + 3*(coarse_sites-1) == 3*(len(sites)-1)


if __name__ == "__main__":
    check_ward_and_covariance()
    check_fine_source_minors()
    check_curvature_and_response()
    check_two_bundle_resolvent()
    check_joint_haar_coordinates()
    check_multiscale_composition()
    print("Three-to-one block: 32 source minors at each of two masses, including a saturated quartet.")
    print("Axial Grassmann divergence at charge 0 and +/-1; traced quartic equals the variance 8I/9.")
    print("Coarse lift inverse bound 3200; squared constant-spin response (26/9)^2 times {1:8, 4:4}.")
    print("Two-bundle resolvent with a singular bridge; 5184 non-Abelian fine links recovered at fixed coarse links.")
    print("Noncommuting Hermitian spectra: quadratic trace error equals the variance, quartic trace remainder bounded.")
    print("Equal-weight opposite fields: exact conditional propagator I/2; Gaussian inverse error 2I/(9t^2).")
    print("Two physical source kernels compose to dilation 9; charge-one saturation and a non-Gaussian axial density passed.")
