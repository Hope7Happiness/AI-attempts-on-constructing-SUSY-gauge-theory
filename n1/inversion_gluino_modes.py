"""Replay the inversion index, equivariant forests, and paired-link curl norms."""

from itertools import product
from pathlib import Path
from runpy import run_path

from sympy import I, Matrix, Rational, diag, eye, kronecker_product, zeros


def check_fourier_index():
    library = run_path(str(Path(__file__).with_name("joint_bv.py")))
    gamma, _, color, _ = library["current_matrices"]()
    chirality = gamma[0] * gamma[1] * gamma[2] * gamma[3]
    assert chirality == diag(1, 1, -1, -1)
    # The standing-wave derivative maps cosine to minus sine. Each nonzero
    # momentum contributes a square invertible chiral block in each parity map.
    for momentum in ((1, 0, 0, 0), (0, 1, -2, 1), (1, -1, 1, -1)):
        frequency = sum((p * vector for p, vector in zip(momentum, gamma)), zeros(4))
        assert frequency[2:, :2].rank() == frequency[:2, 2:].rank() == 2

    # Compress a spatially varying odd non-Abelian connection on the Fourier
    # interval -1,0,1: inversion interchanges the two extreme momenta.
    reflection = Matrix([[0, 0, 1], [0, 1, 0], [1, 0, 0]])
    cosine = Matrix([[0, 1, 0], [1, 0, 1], [0, 1, 0]]) / 2
    sine = Matrix([[0, -1, 0], [1, 0, -1], [0, 1, 0]]) / (2 * I)
    assert reflection * sine * reflection == -sine
    assert reflection * cosine * reflection == cosine
    derivative = kronecker_product(diag(-I, 0, I), gamma[3], eye(3))
    odd_potential = kronecker_product(sine, gamma[0], color[0])
    odd_potential += kronecker_product(sine, gamma[1], color[1])
    operator = derivative + odd_potential
    parity = kronecker_product(reflection, eye(12))
    assert parity * operator * parity == -operator and operator.H == -operator
    spin_chirality = kronecker_product(eye(3), chirality, eye(3))
    for sign in (1, -1):
        even_domain = (eye(36) + parity) * (eye(36) + sign * spin_chirality) / 4
        odd_target = (eye(36) - parity) * (eye(36) - sign * spin_chirality) / 4
        assert odd_target * operator * even_domain == operator * even_domain
        compressed = even_domain.columnspace()
        rank = (operator * Matrix.hstack(*compressed)).rank()
        kernel = even_domain.rank() - rank
        cokernel = odd_target.rank() - rank
        assert kernel >= 6 and kernel - cokernel == 6


def check_forest(period):
    def reflect(site):
        return tuple((-x) % period for x in site)

    def shift(site, axis, step):
        return tuple((x + step) % period if i == axis else x for i, x in enumerate(site))

    def partner(edge):
        site, axis = edge
        return shift(reflect(site), axis, -1), axis

    roots_on_circle = (0,) if period % 2 else (0, period // 2)

    def distance(site):
        return sum(min(min((x - root) % period, (root - x) % period)
                       for root in roots_on_circle) for x in site)

    sites = list(product(range(period), repeat=4))
    edges = {(site, axis) for site in sites for axis in range(4)}
    roots = {site for site in sites if reflect(site) == site}
    fixed_edges = {edge for edge in edges if partner(edge) == edge}
    assert (len(roots), len(fixed_edges)) == ((1, 4) if period % 2 else (16, 0))
    tree = set()
    parents = {}
    for site in sites:
        if site >= reflect(site):
            continue
        for axis, step in product(range(4), (-1, 1)):
            nearby = shift(site, axis, step)
            if distance(nearby) < distance(site):
                parents[site], parents[reflect(site)] = nearby, reflect(nearby)
                edge = (site if step > 0 else nearby, axis)
                tree.update((edge, partner(edge)))
                break
    assert len(tree) == len(sites) - len(roots) and tree.isdisjoint(fixed_edges)
    assert set(parents) == set(sites) - roots
    assert all(distance(parent) == distance(site) - 1 for site, parent in parents.items())
    pairs = [edge for edge in sorted(edges - tree) if edge < partner(edge)]
    assert 2 * len(pairs) + len(fixed_edges) == 3 * len(sites) + len(roots)

    def curl(edge):
        site, axis = edge
        entries = {}
        for other in range(4):
            if other == axis:
                continue
            plane = tuple(sorted((axis, other)))
            sign = 1 if axis < other else -1
            entries[site, plane] = sign
            entries[shift(site, other, -1), plane] = -sign
        return entries

    total_norm = 0
    for edge in pairs:
        first, second = curl(edge), curl(partner(edge))
        squared = sum((first.get(p, 0) - second.get(p, 0))**2 for p in first.keys() | second.keys())
        assert squared in (12, 14)
        total_norm += squared
    assert total_norm >= 12 * len(pairs)
    dimension_narrow = 3 * (len(pairs) + len(fixed_edges))
    net_codimension = 3 * ((len(edges) - len(fixed_edges)) - (len(sites) - len(roots))) // 2
    assert dimension_narrow - net_codimension == 3 * len(fixed_edges)
    fraction = Rational(9, 2)
    assert dimension_narrow == fraction * len(sites) + 3 * Rational(len(roots) + len(fixed_edges), 2)
    return len(roots), len(fixed_edges), len(pairs), dimension_narrow, net_codimension, total_norm


if __name__ == "__main__":
    check_fourier_index()
    print("Standing waves and odd non-Abelian Fourier block: both even-to-odd chiral indices are 6.")
    for period in (3, 4, 6, 9):
        count = check_forest(period)
        print(f"N={period}: fixed vertices/edges, free pairs, narrow dimension, mesh codimension, curl trace = {count}")
