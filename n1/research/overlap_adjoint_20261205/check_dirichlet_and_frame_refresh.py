"""Exact checks for the Dirichlet plaquette coordinates and one physical-row Haar moment."""

from fractions import Fraction
from itertools import permutations, product
from math import prod

# A matrix in the quaternion group is encoded by sign times 1, i, j, k = 1, 2, 3, 4.
TABLE = (
    (1, 2, 3, 4),
    (2, -1, 4, -3),
    (3, -4, -1, 2),
    (4, 3, -2, -1),
)


def multiply(*factors):
    result = 1
    for element in factors:
        sign = 1 if result * element > 0 else -1
        result = sign * TABLE[abs(result) - 1][abs(element) - 1]
    return result


def inverse(element):
    return element if abs(element) == 1 else -element


def step(site, axis, count=1):
    return tuple(value + count if i == axis else value for i, value in enumerate(site))


def check_sweep(length, time_axis):
    spatial = [i for i in range(4) if i != time_axis]
    all_sites = list(product(range(length + 1), repeat=4))
    edges = [(site, i) for site in all_sites for i in range(4) if site[i] < length]
    group = (1, -1, 2, -2, 3, -3, 4, -4)
    # Products vary with both position and orientation on the boundary and in the bulk.
    links = {(site, i): group[(11 * i + sum((j + 3) * (site[j] + 1) ** 2
                                             for j in range(4))) % 8] for site, i in edges}
    variable = {(site, i) for site, i in edges
                if all(0 < site[j] < length for j in range(4) if j != i)}
    trees = {(site, i) for site, i in variable if i == time_axis and site[i] < length - 1}
    recovered = {edge: value for edge, value in links.items() if edge not in variable - trees}
    faces = set()

    def use_face(site, axis):
        key = (site, axis, time_axis)
        assert key not in faces
        faces.add(key)
        # First traverse the spatial edge, then the temporal edge.
        return multiply(links[site, axis], links[step(site, axis), time_axis],
                        inverse(links[step(site, time_axis), axis]), inverse(links[site, time_axis]))

    for site, axis in sorted(variable, key=lambda edge: edge[0][time_axis]):
        if axis == time_axis:
            continue
        lower = step(site, time_axis, -1)
        face = use_face(lower, axis)
        recovered[site, axis] = multiply(inverse(recovered[lower, time_axis]), inverse(face),
                                         recovered[lower, axis], recovered[step(lower, axis), time_axis])
    first = spatial[0]
    for site, axis in sorted(variable - trees, key=lambda edge: edge[0][first]):
        if axis != time_axis:
            continue
        previous = step(site, first, -1)
        face = use_face(previous, first)
        recovered[site, axis] = multiply(inverse(recovered[previous, first]), face,
                                         recovered[previous, time_axis],
                                         recovered[step(previous, time_axis), first])
    assert recovered == links
    assert len(variable) == 4 * length * (length - 1) ** 3
    assert len(faces) == (3 * length + 1) * (length - 1) ** 3 == len(variable - trees)


def check_four_readings():
    # Proper signed coordinate permutations have the same first two matrix-entry
    # moments as Haar SO(3), as checked entry by entry below.
    rotations = []
    for perm in permutations(range(3)):
        parity = (-1) ** sum(perm[i] > perm[j] for i in range(3) for j in range(i + 1, 3))
        for signs in product((-1, 1), repeat=3):
            if parity * prod(signs) == 1:
                rotations.append([[signs[i] * int(perm[i] == j) for j in range(3)] for i in range(3)])
    for i, j in product(range(3), repeat=2):
        assert sum(r[i][j] for r in rotations) == 0
        for k, l in product(range(3), repeat=2):
            assert Fraction(sum(r[i][j] * r[k][l] for r in rotations), 24) == Fraction(i == k and j == l, 3)
    # Two orthonormal color columns, each assigned equally to two distinct free
    # roots at the same terminal site, each with its full spin pair. Remove the
    # common factor 1/(4 m^8). The four-volume is det of this real 2 by 2 Gram.
    def volume(r):
        return (2 + 2*r[0][0]) * (2 + 2*r[1][1]) - (r[0][1] + r[1][0])**2

    haar = Fraction(sum(volume(r) for r in rotations), 24)
    aligned = volume([[int(i == j) for j in range(3)] for i in range(3)])
    assert (haar, aligned - haar) == (Fraction(10, 3), Fraction(38, 3))
    for rho in (Fraction(0), Fraction(1, 7), Fraction(1, 2), Fraction(1)):
        assert (1-rho)**2*haar + 2*rho*(1-rho)*haar + rho**2*aligned == (10+38*rho**2)/3


if __name__ == "__main__":
    for width in range(2, 7):
        for axis in range(4):
            check_sweep(width, axis)
    check_four_readings()
    print("20 noncommuting box reconstructions; 9 Haar means, 81 Haar covariances; "
          "four-reading polynomial (10 + 38 rho^2)/3 after the common factor is removed: PASS")
