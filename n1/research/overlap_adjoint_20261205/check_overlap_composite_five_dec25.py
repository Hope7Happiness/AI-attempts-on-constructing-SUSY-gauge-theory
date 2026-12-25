"""Exact finite tests of overlap_composite_five_dec25.md. Standard library only.

Radial tangent links, every clover leaf, both orientations of the quadratic
stencil, the exterior color signs and the independent SU(2) multiplicities.
No test of an interacting estimate, a limit or a reflection theorem.
"""
from collections import Counter
from fractions import Fraction as Q
from functools import lru_cache
from itertools import combinations, combinations_with_replacement, permutations, product
from math import factorial, prod

axes = range(4)
planes = tuple(combinations(axes, 2))
zero = (0,) * 4
linear = tuple(product(axes, planes))


def step(z, mu, t):
    return tuple(v + (i == mu) * t for i, v in enumerate(z))


def orientation(i, j):
    return int(i < j) - int(j < i)


def cyclic(i, j, k):
    return {(i, (j, k)): 1, (j, (i, k)): -1, (k, (i, j)): 1}


constraints = tuple(cyclic(*abc) for abc in combinations(axes, 3))


def projected(row, col):
    return int(row == col) - Q(sum(c.get(row, 0) * c.get(col, 0)
                                      for c in constraints), 3)


def check_bianchi():
    for row, col in product(linear, repeat=2):
        assert projected(row, col) == projected(col, row)
        assert sum(projected(row, j) * projected(j, col) for j in linear) == projected(row, col)
    assert sum(projected(row, row) for row in linear) == 20
    for c, col in product(constraints, linear):
        assert sum(v * projected(row, col) for row, v in c.items()) == 0
    # A projected coordinate off the repeated-index block really mixes rows.
    assert projected((0, (1, 2)), (1, (0, 2))) == Q(1, 3)


def curvature(test, z, i, j):
    plane = tuple(sorted((i, j)))
    if test in planes:
        return orientation(i, j) * (plane == test)
    return orientation(i, j) * sum(z[k] * projected((k, plane), test) for k in axes)


@lru_cache(maxsize=None)
def edge(test, z, mu, sign):
    """Exact integral because the radial contraction along this edge is affine."""
    mid = step(z, mu, Q(sign, 2))
    return Q(sign, 2 if test in planes else 3) * sum(
        mid[i] * curvature(test, mid, i, mu) for i in axes if i != mu and mid[i])


def path(test, z, steps):
    value = 0
    for mu, sign in steps:
        value += edge(test, z, mu, sign)
        z = step(z, mu, sign)
    return value, z


def clover(test, center, plane):
    i, j = plane
    cycle = ((i, 1), (j, 1), (i, -1), (j, -1))
    value = 0
    for k in range(4):
        leaf, end = path(test, center, cycle[k:] + cycle[:k])
        assert end == center
        value += 2 * leaf
    return value / 8


def check_gauge():
    jets = {}
    for test in planes + linear:
        for plane in planes:
            value = clover(test, zero, plane)
            assert value == (test == plane)
            for mu in axes:
                plus = clover(test, step(zero, mu, 1), plane)
                minus = clover(test, step(zero, mu, -1), plane)
                derivative = (plus - minus) / 2
                assert derivative == (0 if test in planes else projected((mu, plane), test))
                jets[test, mu, plane] = (value, derivative)
    for p, q, mu, const, slope in product(planes, planes, axes, planes, linear):
        # Both orders in the Hessian. The two linear factors have no values at identity.
        got = (jets[const, mu, p][0] * jets[slope, mu, q][1]
               + jets[slope, mu, p][0] * jets[const, mu, q][1])
        assert got == (p == const) * projected((mu, q), slope)
    for test, mu, nu in product(planes, axes, axes):
        def unsym(i, j):
            return sum(a * b * path(test, zero, ((i, a), (j, b)))[0]
                       for a, b in product((-1, 1), repeat=2)) / 4
        assert unsym(mu, nu) + unsym(nu, mu) == 0
        assert unsym(mu, nu) == Q(curvature(test, zero, mu, nu), 2)
    assert unsym(2, 3) == Q(1, 2)  # last test is plane (2,3)


def diagonal(mtheta, powers, z):
    """Same-chirality component of the projected polynomial to order two."""
    if not powers:
        return Q(1)
    if len(powers) == 1:
        return Q(z[powers[0]])
    i, j = powers
    return Q(z[i] * z[j], 1 + (i == j)) + (Q(1, 4) / mtheta**2 if i == j else 0)


def wedge(alpha, beta, left, right, first, second):
    return (int(alpha == first[0] and beta == second[0]) * left[first[1]] * right[second[1]]
            - int(alpha == second[0] and beta == first[0]) * left[second[1]] * right[first[1]])
def check_pairs():
    first = tuple((mu,) for mu in axes)
    second = tuple(combinations_with_replacement(axes, 2))
    powers = ((),) + first + second
    const = tuple(product(axes, ((),)))
    slope = tuple(product(axes, first))
    quad = tuple(product(axes, second))
    tests = (tuple(combinations(const, 2)) + tuple(product(const, slope))
             + tuple(combinations(slope, 2)) + tuple(product(const, quad)))
    assert len(tests) == 6 + 64 + 120 + 160
    for mtheta in (Q(1), Q(3, 2), Q(9, 5)):
        data = {(): {test: diagonal(mtheta, test, zero) for test in powers}}
        for word in first + second:
            row = {}
            for test in powers:
                total = Q(0)
                for signs in product((-1, 1), repeat=len(word)):
                    z = zero
                    for i, sign in zip(word, signs):
                        z = step(z, i, sign)
                    total += prod(signs) * diagonal(mtheta, test, z)
                row[test] = total / 2**len(word)
                assert row[test] == (word == test)
            data[word] = row
        # K and the two new blocks. Compare with all lower and equal test degrees.
        for a, b in tests[6:]:
            for c, d in tests:
                if len(c[1]) + len(d[1]) > len(a[1]) + len(b[1]):
                    continue
                got = wedge(a[0], b[0], data[a[1]], data[b[1]], c, d)
                assert got == ((a, b) == (c, d))
        for mu in axes:
            # Dropping the projection correction would miss the higher reading on P3.
            assert data[()][(mu, mu)] == Q(1, 4) / mtheta**2


def sign(word):
    return (-1)**sum(i > j for i, j in combinations(word, 2))


def check_alternating():
    """Distinct exterior test colors, including every spin multiplicity."""
    for k in (2, 3):
        spins = tuple(combinations_with_replacement(axes, k))
        assert len(spins) == (10 if k == 2 else 20)
        for row, col in product(spins, repeat=2):
            value = 0
            for perm in permutations(range(k)):
                # For k=2 the clover uses the first color and the slots use the other two.
                if all(row[i] == col[j] for i, j in enumerate(perm)):
                    colors = perm if k == 3 else (0, perm[0] + 1, perm[1] + 1)
                    value += sign(colors) * sign(perm)
            denominator = prod(factorial(v) for v in Counter(col).values())
            assert Q(value, denominator) == (row == col)
        assert denominator == (2 if k == 2 else 6)


def count_singlets():
    # SU(2) triplets have the three integer weights -1,0,1.
    # Keep twice the dimension as a degree, and use the whole exterior algebra.
    # F, DF are bosonic. X, DX and symmetric DDX are fermionic.
    states = Counter({(0, 0): 1})
    for dim, species, even in ((4, 6, True), (6, 20, True), (3, 4, False),
                               (5, 16, False), (7, 40, False)):
        for _, weight in product(range(species), (-1, 0, 1)):
            nxt = states.copy()
            for (degree, m), value in states.items():
                limit = (10 - degree) // dim
                for n in range(1, 1 + (limit if even else min(1, limit))):
                    nxt[degree + n * dim, m + n * weight] += value
            states = nxt
    out = [states[d, 0] - states[d, 1] for d in range(11)]
    assert out == [1, 0, 0, 0, 0, 0, 6, 24, 85, 196, 460]
    return out[6:]


def main():
    if not __debug__:
        raise RuntimeError("Run with assertions enabled")
    check_bianchi()
    check_gauge()
    check_pairs()
    check_alternating()
    print("PASS exact readings, projected rank 20, clovers, path order, exterior factors")
    print("SU(2) singlet counts for twice dimension 6..10", count_singlets())


if __name__ == "__main__":
    main()
