"""Exact checks for the two-site Majorana mass correlation and its short-distance bound."""

from itertools import product
from math import isqrt
from pathlib import Path
from random import Random
from runpy import run_path

from sympy import I, Matrix, Rational, diag, diff, eye, integrate, kronecker_product, oo, pi, simplify, sqrt, symbols, zeros


def check_profiled_site_contact():
    # Two quaternionic site lines in each chirality. The left and right
    # singular frames mix sites independently, so the position multipliers
    # do not commute with the spectral split.
    left = Matrix([[3, -4], [4, 3]]) / 5
    right = Matrix([[5, -12], [12, 5]]) / 13
    chiral = kronecker_product(left * diag(2, 9) * right.T, eye(2))
    covariance = zeros(4).row_join(chiral).col_join((-chiral.T).row_join(zeros(4)))
    chirality = diag(eye(4), -eye(4))
    site = (eye(8)/2 + covariance).inv()
    hermitian = chirality * site
    assert hermitian == hermitian.H
    assert covariance.T * covariance == (hermitian**2).inv() - eye(8)/4

    # The band with squared site singular value 4/17 has covariance norm 2.
    # Recover its projector from H^2, independently of the two singular frames.
    high_value, low_value = Rational(4, 17), Rational(4, 325)
    band = (hermitian**2 - low_value*eye(8)) / (high_value - low_value)
    assert band**2 == band and band.rank() == 4
    high = covariance * band
    low = covariance - high
    assert high.T * low == zeros(8)
    assert (high.T * high).trace()/4 == 4
    assert (covariance.T * covariance).trace()/4 == 85

    # Negative-chirality rows at the first site, positive columns at the
    # second. The discarded part changes the squared amplitude by interference.
    rows, cols = (4, 5), (2, 3)
    h = high.extract(rows, cols)
    l = low.extract(rows, cols)
    total = covariance.extract(rows, cols)
    assert total == h + l and h.T * l != zeros(2)
    assert (total.T * total).trace() / 2 == Rational(284, 65)**2
    assert (h.T*l).trace()**2 <= (h.T*h).trace() * (l.T*l).trace()


def check_lift_and_rank_loss():
    chiral = diag(Rational(1, 8), Rational(1, 3), Rational(2, 5))
    fine = zeros(3).row_join(chiral).col_join((-chiral.T).row_join(zeros(3)))
    left = Matrix([[1, 0, 0], [0, Rational(3, 5), Rational(4, 5)]])
    right = Matrix([[Rational(5, 13), Rational(12, 13), 0], [0, 0, 1]])
    average = diag(left, right)
    assert average * average.T == eye(4)
    gapped = fine + 2*average.T*average
    lift = 2*gapped.inv()*average.T
    site = 2*eye(4) - 2*average*lift
    assert average*lift == eye(4) - site/2
    assert fine*lift == average.T*site
    transfer = 2*average*gapped.inv()
    assert average*fine.inv() == site.inv()*transfer
    assert transfer.T*transfer == gapped.inv() + gapped.inv().T == lift*lift.T

    # Equality in the loss of one squared top singular value.
    u = Matrix([[3, -4], [4, 3]])/5
    v = Matrix([[5, -12], [12, 5]])/13
    high = u*diag(5, 3)*v.T
    difference = u*diag(-5, 0)*v.T
    total = high + difference
    assert difference.rank() == 1
    assert (total.T * total).trace() == (high.T * high).trace() - 25 == 9


def check_collar_transfer():
    # The third unsampled continuum coordinate is in the second region.
    # Double each real entry by the identity on a quaternionic spin pair.
    t = symbols("t", positive=True)
    chiral_inverse = Matrix([[1/t, 0, 1], [0, 1, 0], [0, 0, 1]])
    continuum_inverse = zeros(3).row_join(chiral_inverse).col_join(
        (-chiral_inverse.T).row_join(zeros(3)))
    sample = eye(3)[:2, :]
    average = diag(sample, sample)
    fine = continuum_inverse.inv()
    gapped = fine + 2*average.T*average
    assert gapped.subs(t, 0).det() != 0
    covariance = average*continuum_inverse*average.T
    assert covariance[0, 3] == 0
    collar_source = eye(6)[:, 5]
    observed = average*continuum_inverse*collar_source
    transferred = average*gapped.inv()*collar_source
    assert observed == eye(4)[:, 0]
    assert (transferred - Matrix([t**2, 0, 2*t, 0])/(t**2 + 4)).applyfunc(simplify) == zeros(4, 1)
    assert ((eye(4) + 2*covariance)*transferred - observed).applyfunc(simplify) == zeros(4, 1)
    assert simplify(transferred.dot(transferred) - t**2/(t**2 + 4)) == 0
    # With quaternionic multiplicity the integrated Majorana half-trace is
    # the quadratic coefficient in the real scalar site-mass partition ratio.
    mass = symbols("m", real=True)
    ratio = (eye(4) + mass*covariance).det().factor()
    assert simplify(ratio - (1 + mass**2/t**2)*(1 + mass**2)) == 0
    assert simplify(ratio.expand().coeff(mass, 2) - (1 + t**-2)) == 0

    # Start from the gapped factor, retaining its normalization at the
    # singular field. The coefficient of the two chiral masses then survives.
    first_mass, second_mass = symbols("m_minus m_plus", real=True)
    source = diag(first_mass, first_mass, second_mass, second_mass)
    site = (eye(4)/2 + covariance).inv()
    relative = (site/2 + source*(eye(4) - site/2)/2).det().factor()
    mixed = first_mass*second_mass
    assert simplify(relative - (t**2 + mixed)*(1 + mixed)/(5*(t**2 + 4))) == 0
    saturated = relative.subs(t, 0).expand()
    assert saturated.coeff(first_mass, 1).coeff(second_mass, 1) == Rational(1, 20)
    assert (Rational(1, 6)/(2*9))**2 == Rational(1, 11664)


def check_mass_partition_zeros():
    # Two equally weighted backgrounds with two quaternionic singular lines
    # each. The average of their mass polynomials can have nonreal zeros.
    u = symbols("u", real=True)
    partition = ((1 + u)**2 + (1 + 9*u)**2).expand()/2
    roots = [(-5 + 4*I)/41, (-5 - 4*I)/41]
    assert all(simplify(partition.subs(u, root)) == 0 for root in roots)
    assert simplify(partition.diff(u).subs(u, 0) + sum(1/root for root in roots)) == 0
    assert partition.diff(u).subs(u, 0) == 10
    assert all(simplify(root*root.conjugate()) == Rational(1, 41) for root in roots)


def check_local_chiral_pair():
    # On the eight-site circle the dominant entry joins neighboring sites,
    # and two distant entries leak out of its source and target balls.
    size = 8
    block = eye(size)
    block[1, 2], block[4, 2], block[1, 6] = 256, Rational(1, 4), Rational(1, 3)
    covariance = zeros(size).row_join(block).col_join((-block.T).row_join(zeros(size)))
    site = (eye(2*size)/2 + covariance).inv()
    assert site*covariance == eye(2*size) - site/2

    def distance(i, j):
        difference = abs(i - j)
        return min(difference, size - difference)

    far_squared = sum(block[i, j]**2 for i, j in product(range(size), repeat=2)
                      if distance(i, j) >= 2)
    assert far_squared == Rational(25, 144)
    for column, row in ((size + 2, 1), (1, size + 2)):
        original = covariance[:, column]
        core = original.copy()
        for i in range(2*size):
            if distance(i % size, column % size) >= 2:
                core[i] = 0
        assert abs(core[row]) == 256
        assert all(distance(i % size, 1) <= 2 for i in range(2*size) if core[i])
        discarded = original - core
        assert discarded.dot(discarded) <= far_squared
        residual = site*core
        assert residual.dot(residual)/core.dot(core) <= ((1 + 2*Rational(5, 12))/256)**2


def check_temporal_weight():
    # The square has a contribution from the derivative of a nonconstant
    # tangential operator. Both components vanish at the slab endpoints.
    t = symbols("t", real=True)
    kinetic = Matrix([[1, t], [t, 2 + t**2]])
    section = (1 - t**2)*Matrix([1 + t, 2 - t])
    slope = 3*t
    tangential = (kinetic - slope*eye(2))*section
    derivative = section.diff(t)
    correction = section.dot((slope.diff(t)*eye(2) - kinetic.diff(t))*section)
    assert kinetic*kinetic.diff(t) != kinetic.diff(t)*kinetic
    assert integrate(correction, (t, -1, 1)) > 0
    assert integrate((2*derivative.dot(tangential) - correction).expand(), (t, -1, 1)) == 0
    radius = symbols("R", positive=True)
    s = symbols("s", real=True)
    left = (radius + s)*(radius - t)/(2*radius)
    right = (radius + t)*(radius - s)/(2*radius)
    assert simplify(left.subs(s, t) - right.subs(s, t)) == 0
    assert simplify(right.diff(s) - left.diff(s)) == -1
    mass = integrate(left, (s, -radius, t)) + integrate(right, (s, t, radius))
    assert simplify(mass - (radius**2 - t**2)/2) == 0


def check_chiral_curvature_action():
    gamma, charge, colors, _ = run_path(str(Path(__file__).with_name('joint_bv.py')))['current_matrices']()
    gamma5 = gamma[0]*gamma[1]*gamma[2]*gamma[3]
    conjugation = kronecker_product(eye(3), charge)
    assert conjugation*conjugation.conjugate() == -eye(12)
    for orientation in (1, -1):
        planes = [gamma[0]*gamma[i] + orientation*gamma[j]*gamma[k]
                  for i, j, k in ((1, 2, 3), (2, 3, 1), (3, 1, 2))]
        basis = [-kronecker_product(color, plane) for plane in planes for color in colors]
        inactive = kronecker_product(eye(3), (eye(4) + orientation*gamma5)/2)
        for first, curvature in enumerate(basis):
            assert curvature.H == curvature and curvature.trace() == 0
            assert inactive*curvature == zeros(12)
            assert curvature*conjugation == conjugation*curvature.conjugate()
            for second, other in enumerate(basis):
                # Each unnormalized Hodge basis two-form has squared norm two.
                assert (curvature*other).trace() == 16*int(first == second)
        isotropic = basis[0] + basis[4] + basis[8]
        assert isotropic.eigenvals() == {0: 6, 4*orientation: 2, -2*orientation: 4}
        assert (isotropic**2).trace() == 48
        assert 4**2 == Rational(8, 3)*6

    radius = symbols('r', positive=True)
    extremal = 1/(1 + radius**2)
    radial_measure = 2*pi**2*radius**3
    fourth = integrate(extremal**4*radial_measure, (radius, 0, oo))
    gradient = integrate(diff(extremal, radius)**2*radial_measure, (radius, 0, oo))
    assert fourth == pi**2/6 and gradient == 4*pi**2/3
    sobolev = simplify(sqrt(fourth)/gradient)
    assert simplify(sqrt(Rational(8, 3))*sobolev) == 1/(2*pi)
    assert simplify(Rational(3, 2)/sobolev) == 2*sqrt(6)*pi

    h = symbols('h', positive=True)
    k, u = h**(-Rational(2, 3)), h**Rational(2, 3)
    squared_gradient = diff(u, h)**2
    assert simplify((Rational(4, 3)*k + h*diff(k, h))/squared_gradient) == Rational(3, 2)
    assert simplify(Rational(4, 3)*sqrt(k)/diff(u, h)) == 2
    volume, residual = symbols('volume residual', positive=True)
    eta = volume**(-Rational(1, 4))*residual
    x = (volume**Rational(1, 4)*residual)**Rational(2, 3)
    assert simplify(eta**Rational(2, 3)*volume**Rational(1, 3) - x) == 0
    assert simplify(eta**(-Rational(1, 3))*residual*volume**Rational(1, 12) - x) == 0


def check_ordered_tree_strip():
    group = run_path(str(Path(__file__).with_name('sector_normalization.py')))
    multiply, inverse = group['multiply'], group['inverse']
    elements = group['check_group']()
    rng = Random(614)
    links = {(x, axis): rng.choice(elements) for x in product(range(5), repeat=4)
             for axis in range(4)}

    def step(x, axis):
        return tuple(value + (j == axis) for j, value in enumerate(x))

    def transport(word):
        x = (0, 0, 0, 0)
        value = group['IDENTITY']
        for axis in word:
            value = multiply(value, links[x, axis])
            x = step(x, axis)
        return x, value

    endpoint = (1, 2, 3, 2)
    tree_word = [axis for axis, length in enumerate(endpoint) for _ in range(length)]
    for axis in range(4):
        word = tree_word + [axis]
        _, initial = transport(word)
        pos = len(word) - 1
        factors = []
        while pos > 0 and word[pos-1] > axis:
            neighbor = word[pos-1]
            x, prefix = transport(word[:pos-1])
            loop = group['ordered_product']((
                links[x, neighbor], links[step(x, neighbor), axis],
                inverse(links[step(x, axis), neighbor]), inverse(links[x, axis]),
            ))
            factors.append(group['ordered_product']((prefix, loop, inverse(prefix))))
            word[pos-1], word[pos] = word[pos], word[pos-1]
            pos -= 1
        final_site, ordered = transport(word)
        assert word == sorted(tree_word + [axis]) and final_site == step(endpoint, axis)
        assert len(factors) == sum(endpoint[axis+1:])
        assert group['ordered_product'](factors) == multiply(initial, inverse(ordered))


def check_free_green_coefficient():
    gamma = run_path(str(Path(__file__).with_name('mixed_ward.py')))['gamma']
    chirality = gamma[0]*gamma[1]*gamma[2]*gamma[3]
    negative = (eye(4)-chirality)/2
    n = Matrix([1, 2, -1, 1])
    squared_length = n.dot(n)
    kernel = sum((value*axis for value, axis in zip(n, gamma)), zeros(4)) / (2*pi**2*squared_length**2)
    mass = 3*((negative*kernel).H*(negative*kernel)).trace()/2
    assert simplify(squared_length**3 * mass) == 3/(4*pi**4)

    coordinates = symbols('x0:4', real=True)
    squared_radius = sum(x**2 for x in coordinates)
    component = coordinates[0] / squared_radius**2
    assert simplify(sum(diff(component, x, 2) for x in coordinates)) == 0
    radius = symbols('r', positive=True)
    flux = (2*pi**2*radius**3) * diff(-1/(4*pi**2*radius**2), radius)
    assert simplify(flux) == 1
    tail = 3/(4*pi**4) * 2*pi**2 * integrate(radius**-3, (radius, 1, oo))
    assert tail == 3/(4*pi**2)


def check_four_square_shells():
    upper = 160
    axis = range(-isqrt(upper), isqrt(upper)+1)
    planar = [0] * (upper+1)
    for x, y in product(axis, repeat=2):
        squared = x*x + y*y
        if squared <= upper:
            planar[squared] += 1
    shells = [0] * (upper+1)
    for m in range(1, upper+1):
        shells[m] = sum(planar[j]*planar[m-j] for j in range(m+1))
        assert shells[m] == 8*sum(d for d in range(1, m+1) if m % d == 0 and d % 4)
    # Partial summation excludes the boundary shell at the lower endpoint.
    lower = 36
    cumulative = [sum(shells[:m+1]) for m in range(upper+1)]
    by_shells = sum(Rational(shells[m], m**3) for m in range(lower+1, upper+1))
    by_parts = Rational(cumulative[upper], upper**3) - Rational(cumulative[lower], lower**3)
    by_parts += sum(cumulative[m]*(Rational(1, m**3)-Rational(1, (m+1)**3))
                    for m in range(lower, upper))
    assert by_shells == by_parts


def check_periodic_annular_cover():
    # Enumerate the covering step on a circle. The unequal last interval
    # and the periodic seam exercise both boundaries of the distance test.
    period, radius, outer = 151, 6, 18
    sites = range(period)
    boxes = [tuple(range(i, min(i+3, period))) for i in range(0, period, 3)]
    boxes[-2:] = [boxes[-2] + boxes[-1]]

    def distance(x, y):
        return min(abs(x-y), period-abs(x-y))

    def distance_to_box(y, box):
        return min(distance(y, x) for x in box)

    colors = []
    for box in boxes:
        for group in colors:
            if all(distance_to_box(y, previous) > 2*(outer+radius)
                   for previous in group for y in box):
                group.append(box)
                break
        else:
            colors.append([box])
    assert any(len(group) > 1 for group in colors)
    pairs = set()
    for group in colors:
        sources = {x for box in group for x in box}
        targets = {y for y in sites if any(radius < distance_to_box(y, box) <= outer for box in group)}
        product = {(x, y) for x in sources for y in targets}
        assert not (pairs & product)
        pairs.update(product)
    diameter = max(distance(x, y) for box in boxes for x in box for y in box)
    annulus = {(x, y) for x in sites for y in sites if radius + diameter < distance(x, y) <= outer}
    assert annulus <= pairs
    assert all(distance(x, y) > radius for x, y in pairs)
    assert (period-2, 9) in annulus and (period-2, 1) not in pairs


def check_four_dimensional_cover():
    # On the 48^4 torus this color has 2^4 boxes of width two. Any two
    # boxes have distance at least 23, so their six-cell collars are disjoint.
    side, radius, outer = 48, 3, 6
    axis_sites = (0, 1, 24, 25)
    axis_distance = [
        min(min(abs(i-j), side-abs(i-j)) for j in axis_sites)
        for i in range(side)
    ]

    def in_collar(y):
        distance_squared = sum(axis_distance[i % side]**2 for i in y)
        return radius**2 < distance_squared <= outer**2

    displacements = [
        n for n in product(range(-outer, outer+1), repeat=4)
        if sum(i*i for i in n) <= outer**2
    ]
    for x in product((0, 1), repeat=4):
        for n in displacements:
            distance_squared = sum(i*i for i in n)
            y = tuple(i+j for i, j in zip(x, n))
            if distance_squared <= radius**2:
                assert not in_collar(y)
            if distance_squared > (radius+2)**2:  # box diameter is two
                assert in_collar(y)
    assert in_collar((side-6, 0, 0, 0)) and in_collar((29, 0, 0, 0))


if __name__ == '__main__':
    check_profiled_site_contact()
    check_lift_and_rank_loss()
    check_collar_transfer()
    check_mass_partition_zeros()
    check_local_chiral_pair()
    check_temporal_weight()
    check_chiral_curvature_action()
    check_ordered_tree_strip()
    check_free_green_coefficient()
    check_four_square_shells()
    check_periodic_annular_cover()
    check_four_dimensional_cover()
    print('Majorana half-traces 4 and 85, noncommuting profile interference and both lift identities checked.')
    print('Collar transfer recovers a unit continuum column from leakage of squared norm t^2/(t^2+4).')
    print('The separated site block vanishes in that matrix; the scalar site-mass coefficient is 1+t^(-2).')
    print('The gapped factor gives the mixed coefficient 1/20 directly at a (2,2) kernel.')
    print('The averaged mass polynomial has roots (-5 +/- 4i)/41 and susceptibility 10.')
    print('Opposite columns share entry 256, with squared distant norm 25/144 on the circle.')
    print('The slab square has the positive weight Hessian and the negative tangential curvature derivative.')
    print('Both Hodge spin-color trace forms, doubled eigenvalues, sharp Sobolev constant and weighted Dirac factors checked.')
    print('Ordered-tree link strip equals the exact product of one conjugated plaquette per crossed step.')
    print('Unit Dirac flux, harmonic Hessian trace, point coefficient 3/(4*pi^4) and tail 3/(4*pi^2) checked.')
    print('Jacobi counts on 160 four-square shells and strict-endpoint partial summation checked.')
    print('Colored products on 151 periodic sites cover the annulus and exclude every pair within six cells.')
    print('Four-dimensional collars checked on every displacement through six cells from each box source.')
