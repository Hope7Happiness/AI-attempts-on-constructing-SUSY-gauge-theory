"""Exact finite checks for the four-gluino site law and the two determinant comparisons."""
from itertools import combinations_with_replacement, product
from math import prod

import sympy as sp


def qt(real=0, i=0, j=0, k=0):
    """Complex representation of real + i I + j J + k K in the quaternions."""
    a = real + sp.I * i
    b = j + sp.I * k
    return sp.Matrix([[a, b], [-sp.conjugate(b), sp.conjugate(a)]])


def tr(matrix):
    return sp.expand_complex(sp.trace(matrix)).as_real_imag()[0] / 2


def killed_walk():
    for radius, iterations in [(7, 45), (8, 79)]:
        sites = [site for site in combinations_with_replacement(range(radius+1), 4)
                 if sum(site) <= radius]
        index = {site: i for i, site in enumerate(sites)}
        edges = []
        for site in sites:
            neighbors = []
            for axis, step in product(range(4), [-1, 1]):
                new = list(site)
                new[axis] = abs(new[axis] + step)
                destination = tuple(sorted(new))
                if destination in index:
                    neighbors.append(index[destination])
            edges.append(neighbors)
        weights = [1]*len(sites)
        for _ in range(iterations):
            weights = [8*value + sum(weights[j] for j in neighbors)
                       for value, neighbors in zip(weights, edges)]
        sums = [sum(weights[j] for j in neighbors) for neighbors in edges]
        if radius == 7:
            assert len(sites) == 38 and all(25*s < 8*23*v for s, v in zip(sums, weights))
        else:
            assert len(sites) == 53 and all(100*s > 8*93*v for s, v in zip(sums, weights))
        print("exact killed walk, radius", radius, "certified orbits", len(sites))


def site_pair_law():
    # Two quaternionic colors at three fine sites; the third color is empty.
    blocks = [qt(1, 1), qt(j=1), qt(k=1), qt(2), qt(i=1, j=1), qt(1, k=1)]
    column = sp.Matrix.vstack(*blocks)
    reflection = sp.eye(12) - 2 * column * (column.H * column).inv() * column.H
    second = sp.Matrix.vstack(qt(k=1), qt(1), qt(i=1), qt(j=1), qt(1, j=1), qt(2, i=1))
    rotated = sp.eye(12) - 2 * second * (second.H * second).inv() * second.H
    frame = (reflection * rotated[:, :4]).applyfunc(sp.expand_complex)
    assert (frame.H * frame).applyfunc(sp.simplify) == sp.eye(4)
    rows = [frame[4*i:4*i+4, :] for i in range(3)]
    site = [(row.H * row).applyfunc(sp.simplify) for row in rows]
    assert sum(site, sp.zeros(4)) == sp.eye(4)
    assert site[0] * site[1] != site[1] * site[0]
    p = [tr(a) / 2 for a in site]
    pair = sp.Matrix(3, 3, lambda i, j: (tr(site[i])*tr(site[j]) - tr(site[i]*site[j]))/2)
    assert all(q >= 0 for q in pair)
    assert pair * sp.ones(3, 1) == sp.Matrix(p)
    transition = sp.diag(*[1 / value for value in p]) * pair
    independent = sp.ones(3, 1) * sp.Matrix(p).T
    assert all(x >= 0 for x in transition + transition**2 - independent)
    strengths = sp.Matrix([2, 3, 5])
    weighted = sum((strengths[i]*site[i] for i in range(3)), sp.zeros(4))
    assert (strengths.T * pair * strengths)[0]**2 == weighted.det()
    def moore(a):
        return sp.sqrt(a.det())

    for i, j in product(range(3), repeat=2):
        # The finite difference is exact for the quadratic Moore determinant.
        assert moore(site[i]+site[j])-moore(site[i])-moore(site[j]) == 2*pair[i, j]

    # A signed permutation of the two occupied colors, extended by +1 on color three.
    rotate = sp.kronecker_product(sp.Matrix([[0, 1], [-1, 0]]), sp.eye(2))
    physical = (rows[0] + rotate * rows[1] + rows[2]) / 9
    gram = (physical.H * physical).applyfunc(sp.simplify)
    volume = sp.sqrt(gram.det())
    assert 0 < volume <= (tr(gram)/2)**2
    # All other rows are padded by zero in this width-three cell. At one site
    # a complete pair of color lines attains the geometric power exactly.
    assert sp.sqrt((sp.eye(4)/81).det()) == sp.Rational(1, 3**8)
    print("noncommuting ordered sites, contact masses", list(pair.diagonal()), "physical volume", volume)


def pfaffian(matrix):
    """Skew Gaussian elimination with the sign of the pivot permutation."""
    a = matrix.copy()
    value = sp.Integer(1)
    while a.rows:
        pivot = next((j for j in range(1, a.rows) if a[0, j] != 0), None)
        if pivot is None:
            return sp.Integer(0)
        if pivot != 1:
            a.row_swap(1, pivot)
            a.col_swap(1, pivot)
            value = -value
        weight = a[0, 1]
        value *= weight
        u, v = a[0:1, 2:], a[1:2, 2:]
        a = (a[2:, 2:] + (v.T*u-u.T*v)/weight).applyfunc(sp.cancel)
    return sp.cancel(value)


def surgery_polynomial():
    t = sp.Rational(1, 7)
    inverse = sp.diag(1+sp.I, 1+3*sp.I, 1-sp.I, 1-3*sp.I)
    fine = inverse.inv()
    # The rational coisometry mixes the two spectral lines in each sign.
    row = sp.Matrix([[sp.Rational(3, 5), sp.Rational(4, 5)]])
    average = sp.diag(row, row)
    proj = average.H * average
    terminal_inverse = (fine + t * proj).inv()
    charge = sp.kronecker_product(sp.eye(4), sp.Matrix([[0, 1], [-1, 0]]))
    eye = sp.eye(8)
    y = sp.symbols("y", real=True)
    g = (1-y/t)*inverse + (y/t)*terminal_inverse
    zero = sp.eye(2) - sp.ones(2)/2
    neutral = sp.diag(1/(1+2*sp.I), 1/(1+sp.I), 1/(1-2*sp.I), 1/(1-sp.I))
    for d, outgoing in [(4, sp.diag(zero, zero)), (0, neutral)]:
        delta = outgoing-fine
        normalized = sp.cancel((outgoing+t*proj).det()/(fine+t*proj).det())
        pencil = (sp.eye(4)+g*delta).applyfunc(sp.cancel)
        # Each coordinate has its full two-component charge pair.
        half = sp.factor(pencil[:2, :2].det() * pencil[2:, 2:].det())
        h = sp.Poly(half**2, y)
        assert min(power[0] for (power, _) in h.terms()) == d
        assert sp.simplify(h.eval(t) - normalized**2) == 0
        for point in [0, -1, t, 1]:
            skew_a = sp.kronecker_product(g.subs(y, point), sp.eye(2))*charge.inv()
            skew_b = charge*sp.kronecker_product(delta, sp.eye(2))
            lifted = sp.Matrix.vstack(skew_a.row_join(eye), (-eye).row_join(skew_b))
            assert lifted == -lifted.T
            assert sp.simplify(pfaffian(lifted)**2 - h.eval(point)) == 0
        print("surgery nullity", d, "determinant order", d, "positive terminal ratio", abs(normalized))


def positive_mass_odds():
    x = sp.Rational(1, 8)
    m2 = sp.Rational(8, 3)*x**2
    fields = [
        (2, 0, [sp.Rational(1, 4), sp.Rational(1, 2)], 0),
        (3, 1, [0, sp.Rational(2, 5)], sp.Rational(1, 3)),
        (5, 0, [0, sp.Rational(3, 4)], 0),
        (1, -1, [0, sp.Rational(5, 7)], 0),
    ]

    def factor(u, y):
        return (u+y*(1-u))**3 * (u+3*y*(1-u)) / (u+2*y*(1-u))**3

    raw = [0, 0]
    marked = [0, 0]
    for weight, charge, values, detection in fields:
        values = [sp.Rational(v) for v in values]
        factors = [factor(v, m2) for v in values]
        raw[0] += weight*prod(values)
        if charge == 1:
            raw[1] += weight*x**2*detection*prod(v for v in values if v)
        law = weight*prod(factors)
        for mask in product([False, True], repeat=len(values)):
            probability = prod(1-v/f if marked_i else v/f for v, f, marked_i in zip(values, factors, mask))
            if not any(mask):
                marked[0] += law*probability
            if charge == 1 and sum(mask) == 1 and mask[values.index(0)]:
                marked[1] += law*probability*detection
    assert raw == marked
    assert raw[1]/raw[0] == sp.Rational(1, 40)
    def readings(y):
        neutral = 0
        charged = 0
        for weight, charge, values, detection in fields:
            density = weight * prod(factor(sp.Rational(u), y) for u in values)
            if charge == 0:
                neutral += density
            if charge == 1:
                charged += 8*x**2*detection*density/(3*y)
        return neutral, charged

    rho2 = sp.Rational(1, 4)
    d_large, a_large = readings(m2)
    d_small, a_small = readings(rho2*m2)
    assert d_small > rho2*d_large
    lower = max(0, a_small-rho2*a_large) / ((1-rho2)*d_small)
    upper = (1-rho2)*a_small / (d_small-rho2*d_large)
    assert 0 < lower < raw[1]/raw[0] < upper
    print("compensated mark odds and undivided susceptibility", raw[1]/raw[0])


if __name__ == "__main__":
    killed_walk()
    site_pair_law()
    surgery_polynomial()
    positive_mass_odds()
