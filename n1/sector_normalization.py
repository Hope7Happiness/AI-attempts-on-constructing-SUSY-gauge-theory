"""Exact non-Abelian Haar-coordinate and constant-curvature checks."""

from fractions import Fraction
from itertools import combinations, permutations, product
from math import prod
from random import Random


AXES = tuple(range(4))
PLANES = tuple(combinations(AXES, 2))
IDENTITY = (2, 0, 0, 0)


def multiply(left, right):
    """Binary tetrahedral group, represented by twice each unit quaternion."""
    w, x, y, z = left
    r, s, t, u = right
    components = (w*r - x*s - y*t - z*u, w*s + x*r + y*u - z*t,
                  w*t - x*u + y*r + z*s, w*u + x*t - y*s + z*r)
    assert all(value % 2 == 0 for value in components)
    return tuple(value // 2 for value in components)


def inverse(value):
    w, x, y, z = value
    return (w, -x, -y, -z)


def ordered_product(values):
    result = IDENTITY
    for value in values:
        result = multiply(result, value)
    return result


def check_group():
    axes = tuple(tuple(sign*2 if i == j else 0 for i in AXES)
                 for j in AXES for sign in (1, -1))
    group = axes + tuple(product((1, -1), repeat=4))
    assert len(set(group)) == 24
    for value in group:
        assert multiply(inverse(value), value) == IDENTITY
        real_part = Fraction(value[0], 2)
        plaquette_energy = 2 - 2*real_part
        assert 4*(1 - real_part**2) == (4 - plaquette_energy)*plaquette_energy
        assert all(multiply(value, other) in group for other in group)
    left, right = (0, 2, 0, 0), (1, 1, 1, 1)
    commutator = ordered_product((left, right, inverse(left), inverse(right)))
    assert multiply(left, commutator) != multiply(commutator, left)
    return group


def shift(site, axis, periods):
    result = list(site)
    result[axis] = (result[axis] + 1) % periods[axis]
    return tuple(result)


def boundary(plaquette, periods):
    site, mu, nu = plaquette
    return (((site, mu), 1), ((shift(site, mu, periods), nu), 1),
            ((shift(site, nu, periods), mu), -1), ((site, nu), -1))


def coordinate_order(periods):
    """Rooted tree, cycle edges, and triangular (plaquette, unknown slot) pairs."""
    axis = len(periods) - 1
    n = periods[-1]
    if axis == 0:
        return [((t,), 0) for t in range(n-1)], [((n-1,), 0)], []
    base_tree, base_cycles, base_steps = coordinate_order(periods[:-1])
    sites = tuple(product(*(range(length) for length in periods[:-1])))
    tree = [(site + (0,), mu) for site, mu in base_tree]
    tree.extend((site + (t,), axis) for t in range(n-1) for site in sites)
    cycles = [(site + (0,), mu) for site, mu in base_cycles]
    cycles.append(((0,)*axis + (n-1,), axis))

    steps = [((site + (0,), mu, nu), slot) for (site, mu, nu), slot in base_steps]
    for t in range(n-1):
        for site in sites:
            steps.extend(((site + (t,), mu, axis), 2) for mu in range(axis))
    for site, mu in base_tree:
        steps.append(((site + (n-1,), mu, axis), 1))
    return tree, cycles, steps


def oriented_value(links, factor):
    edge, orientation = factor
    return links[edge] if orientation == 1 else inverse(links[edge])


def to_plaquettes(links, steps, periods):
    return {p: ordered_product(oriented_value(links, factor) for factor in boundary(p, periods))
            for p, _ in steps}


def from_plaquettes(tree, cycle_values, steps, plaquettes, periods):
    links = dict.fromkeys(tree, IDENTITY)
    links.update(cycle_values)
    for p, slot in steps:
        factors = boundary(p, periods)
        edge, orientation = factors[slot]
        assert edge not in links
        before = ordered_product(oriented_value(links, factor) for factor in factors[:slot])
        after = ordered_product(oriented_value(links, factor) for factor in factors[slot+1:])
        solved = ordered_product((inverse(before), plaquettes[p], inverse(after)))
        links[edge] = solved if orientation == 1 else inverse(solved)
    return links


def check_coordinates(periods, group):
    rng = Random(2381 + sum(periods))
    dimension, volume = len(periods), prod(periods)
    sites = product(*(range(length) for length in periods))
    edges = [(site, mu) for site in sites for mu in range(dimension)]
    tree, cycles, steps = coordinate_order(periods)
    assert len(set(tree)) == len(tree) == volume - 1
    assert len(set(cycles)) == len(cycles) == dimension
    assert len({p for p, _ in steps}) == len(steps) == (dimension-1)*(volume-1)
    assert len(tree) + len(cycles) + len(steps) == len(edges)
    links = {edge: rng.choice(group) for edge in edges}
    links.update(dict.fromkeys(tree, IDENTITY))
    cycle_values = {edge: links[edge] for edge in cycles}
    plaquettes = to_plaquettes(links, steps, periods)
    assert from_plaquettes(tree, cycle_values, steps, plaquettes, periods) == links

    assigned = {p: rng.choice(group) for p, _ in steps}
    cycle_values = {edge: rng.choice(group) for edge in cycles}
    reconstructed = from_plaquettes(tree, cycle_values, steps, assigned, periods)
    assert to_plaquettes(reconstructed, steps, periods) == assigned
    assert all(reconstructed[e] == value for e, value in cycle_values.items())
    if dimension == 4:
        assert 3*(len(edges)-len(tree)) == 9*volume + 3
        assert 3*len(steps) == 9*volume - 9
        assert 3*(len(edges)-len(tree)-len(steps)) + 60 == 72
    return len(steps)


def constant_flux_paths(start, end):
    # Twice the integral of A_mu(x)=x^nu X_{nu mu}/2 for each of the six X.
    totals = [0]*len(PLANES)
    for order in permutations(AXES):
        point = list(start)
        for axis in order:
            distance = end[axis] - point[axis]
            for label, (i, j) in enumerate(PLANES):
                if axis == j:
                    totals[label] += distance * point[i]
                if axis == i:
                    totals[label] -= distance * point[j]
            point[axis] += distance
        assert tuple(point) == end
    assert totals == [24*(start[i]*end[j] - start[j]*end[i]) for i, j in PLANES]


if __name__ == "__main__":
    group = check_group()
    shapes = ((3,), (3, 4), (1, 3, 2), (3, 3, 3), (3, 3, 3, 3), (2, 3, 2, 4))
    counts = [check_coordinates(shape, group) for shape in shapes]
    start = (2, -1, 3, 1)
    for displacement in product((-3, 0, 2), repeat=4):
        end = tuple(a + b for a, b in zip(start, displacement))
        constant_flux_paths(start, end)
    assert counts == [0, 11, 10, 52, 240, 141]
    print("Both Haar-coordinate inverses on the 24-unit group passed; plaquette counts", counts)
    print("All six flux components, 81 signed displacements and 24 coordinate orders passed.")
    print("Free/selected real dimensions are 9V+3 and 9V-9; the log-coupling cost is 72.")
