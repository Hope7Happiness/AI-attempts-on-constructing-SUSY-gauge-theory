"""Cubical center fluxes, the torus index parity and the quaternionic lift."""

from collections import Counter
from itertools import combinations, permutations, product

from sympy import I, Matrix, symbols


PLANES = tuple(combinations(range(4), 2))


def step(site, axis, period):
    point = list(site)
    point[axis] = (point[axis] + 1) % period
    return tuple(point)


def face_curl(links, site, first, second, period):
    return (links[site, first] + links[step(site, first, period), second]
            - links[step(site, second, period), first] - links[site, second])


def link_turns(site, axis, flux, period):
    # Real oriented-plane connection, in units of 1/N^2 of a full turn.
    angle = 0
    for (i, j), value in flux.items():
        if axis == j:
            angle += value * site[i]
        if axis == i and site[i] == period - 1:
            angle -= period * value * site[j]
    return angle


def wedge_square(flux):
    def component(i, j):
        return flux[i, j] if i < j else -flux[j, i]

    total = 0
    for ordering in permutations(range(4)):
        i, j, k, l = ordering
        inversions = sum(x > y for x, y in combinations(ordering, 2))
        total += (-1)**inversions * component(i, j) * component(k, l)
    assert total % 4 == 0
    return total // 4


def check_fluxes():
    period = 3
    sites = tuple(product(range(period), repeat=4))
    sheet = {(x, j): (sum(x) * x[j] + x[(j+1) % 4] + j) % 2
             for x in sites for j in range(4)}
    shifts = {(x, i, j): face_curl(sheet, x, i, j, period)
              for x in sites for i, j in PLANES}
    responses = Counter()
    for bits in product((0, 1), repeat=6):
        flux = dict(zip(PLANES, bits))
        turns = {(x, j): link_turns(x, j, flux, period) for x in sites for j in range(4)}
        signs = {}
        for x in sites:
            for i, j in PLANES:
                curl = face_curl(turns, x, i, j, period)
                wraps, remainder = divmod(curl - flux[i, j], period**2)
                assert remainder == 0
                signs[x, i, j] = (wraps + shifts[x, i, j]) % 2
        for x in sites:
            for i, j, k in combinations(range(4), 3):
                boundary = (signs[x, i, j] + signs[step(x, k, period), i, j]
                            + signs[x, i, k] + signs[step(x, j, period), i, k]
                            + signs[x, j, k] + signs[step(x, i, period), j, k])
                assert boundary % 2 == 0
        for i, j in PLANES:
            for u, v in product(range(period), repeat=2):
                other = sorted(set(range(4)) - {i, j})
                face_sum = sum(signs[x, i, j] for x in sites
                               if (x[other[0]], x[other[1]]) == (u, v))
                assert face_sum % 2 == flux[i, j]
        parity = bits[0]*bits[5] - bits[1]*bits[4] + bits[2]*bits[3]
        assert wedge_square(flux) == 2 * parity
        other_lift = {plane: bit + 2*(i-2) for i, (plane, bit) in enumerate(flux.items())}
        assert (wedge_square(other_lift) - 2 * parity) % 4 == 0
        responses[(-1)**(parity % 2)] += 1
    assert responses == {1: 36, -1: 28}


def check_mass_orientation():
    for positive, negative in product(range(0, 13, 2), repeat=2):
        zero_pairs = (positive + negative) // 2
        half_index = (negative - positive) // 2
        assert (-1)**(zero_pairs % 2) == (-1)**(half_index % 2)
    x, y, z, w = symbols("x y z w", real=True)
    q = Matrix(((x+I*y, z+I*w), (-z+I*w, x-I*y)))
    assert q.det().expand() == x**2 + y**2 + z**2 + w**2


if __name__ == "__main__":
    check_fluxes()
    check_mass_orientation()
    print("64 center fluxes on 3^4 sites with changed edge lifts: 36 even, 28 odd.")
    print("All slice fluxes, cube boundaries, index signs and quaternionic ranks passed.")
