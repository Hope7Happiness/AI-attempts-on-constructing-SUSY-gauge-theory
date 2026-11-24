"""Exact checks for the two-site Majorana mass correlation and its short-distance bound."""

from itertools import product
from math import isqrt
from pathlib import Path
from random import Random
from runpy import run_path

from sympy import Matrix, Rational, diag, diff, eye, integrate, kronecker_product, oo, pi, simplify, symbols, zeros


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

    # Equality in the loss of one squared top singular value.
    u = Matrix([[3, -4], [4, 3]])/5
    v = Matrix([[5, -12], [12, 5]])/13
    high = u*diag(5, 3)*v.T
    difference = u*diag(-5, 0)*v.T
    total = high + difference
    assert difference.rank() == 1
    assert (total.T * total).trace() == (high.T * high).trace() - 25 == 9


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
    check_ordered_tree_strip()
    check_free_green_coefficient()
    check_four_square_shells()
    check_periodic_annular_cover()
    check_four_dimensional_cover()
    print('Majorana half-traces 4 and 85, noncommuting profile interference and both lift identities checked.')
    print('Ordered-tree link strip equals the exact product of one conjugated plaquette per crossed step.')
    print('Unit Dirac flux, harmonic Hessian trace, point coefficient 3/(4*pi^4) and tail 3/(4*pi^2) checked.')
    print('Jacobi counts on 160 four-square shells and strict-endpoint partial summation checked.')
    print('Colored products on 151 periodic sites cover the annulus and exclude every pair within six cells.')
    print('Four-dimensional collars checked on every displacement through six cells from each box source.')
