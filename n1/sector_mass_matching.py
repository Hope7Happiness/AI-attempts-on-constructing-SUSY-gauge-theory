"""Exact finite spectral and resolvent checks for the two sector comparisons."""

from math import comb, factorial

from sympy import Rational, cancel, diag, diff, exp, eye
from sympy import prod, series, symbols, zeros


def chiral_square(singular_pairs, charge):
    """Each listed singular value occurs twice on positive chirality."""
    values = [s for s in singular_pairs for _ in range(2)]
    block = diag(*values).col_join(zeros(4 * charge, len(values)))
    size = len(values) + block.rows
    dirac = zeros(size)
    dirac[len(values):, :len(values)] = block
    dirac[:len(values), len(values):] = -block.T
    return dirac.T * dirac


def check_sector_average():
    u, heat_character = symbols("u h", positive=True)
    # The two sectors have different link weights. One sample in each has
    # accidental zero modes and contributes positive mass but zero endpoint.
    samples = (
        ((2, (1, 3)), (5, (0, 2)), (7, (2, 3))),
        ((3, (1, 2)), (11, (0, 3)), (5, (2, 4))),
    )
    partitions, resolvents = [], []
    for charge, sector in enumerate(samples):
        partition = weighted_trace = weighted_product = endpoint_reverse = 0
        for link_weight, singular_pairs in sector:
            square = chiral_square(singular_pairs, charge)
            weight = u**charge * prod(u + s**2 for s in singular_pairs)
            assert (square + u * eye(square.rows)).det().expand() == (weight**4).expand()
            heat = sum(heat_character**v for v in square.diagonal())
            positive_heat = 2 * sum(heat_character**(s**2) for s in singular_pairs)
            assert (heat - 4 * charge - 2 * positive_heat).expand() == 0
            trace = sum(1 / (u + v) for v in square.diagonal())
            partition += link_weight * weight
            weighted_trace += link_weight * weight * trace
            # The two identical complex factors combine to one rational factor.
            low_product = prod(s**2 / (u + s**2) for s in singular_pairs if s < 3)
            reverse_high = prod((u + s**2) / s**2 for s in singular_pairs if s >= 3)
            endpoint_weight = prod(s**2 for s in singular_pairs)
            weighted_product += link_weight * weight * low_product
            endpoint_reverse += link_weight * endpoint_weight * reverse_high
        assert cancel(weighted_product / u**charge - endpoint_reverse) == 0
        partitions.append(partition)
        resolvents.append(weighted_trace / partition)
    ratio = partitions[1] / (u * partitions[0])
    assert cancel(diff(ratio, u) / ratio
                  - (resolvents[1] - resolvents[0] - 4/u) / 4) == 0
    assert cancel(ratio).subs(u, 0) == Rational(332, 270)


def check_heat_subtractions():
    # Match all singular powers before differentiating the two heat integrals.
    t, u, a0, a4, remainder, charge = symbols("t u a0 a4 r q")
    heat = a0/t**2 + a4 + remainder*t
    subtractions = a0/t**2 - u*a0/t + a4 + u**2*a0/2
    rate = -diff((exp(-t*u)*heat - subtractions)/t, u)
    expected = exp(-t*u)*heat - a0/t**2 + u*a0/t
    assert cancel(rate - expected) == 0
    finite = series(expected - 4*charge*exp(-t*u), t, 0, 1).removeO()
    assert (finite - a4 - a0*u**2/2 + 4*charge).expand() == 0


def check_resolvent_localization():
    # A local perturbation of a gapped ring. Schur's formula and the whole
    # exterior block are checked with rational entries at all separations.
    size = 15
    adjacency = zeros(size)
    for i in range(size):
        adjacency[i, (i + 1) % size] = adjacency[(i + 1) % size, i] = 1
    operator = 3 * eye(size) - adjacency
    delta = zeros(size, 1)
    delta[0] = 1
    inverse = operator.inv()
    change = inverse - (operator + delta * delta.T).inv()
    column = inverse * delta
    assert change == column * column.T / (1 + inverse[0, 0])
    for radius in range(1, size // 2 + 1):
        exterior = [i for i in range(size) if min(i, size - i) >= radius]
        block = change.extract(exterior, exterior)
        # A nonnegative rank-one compression has norm equal to its trace.
        assert block.rank() == 1
        assert block.trace() <= len(exterior) * Rational(2, 3)**(2 * radius)
    length = symbols("L", nonnegative=True)
    moments = sum(comb(4, j) * (1 + length)**(4-j) * factorial(j) for j in range(5))
    assert moments.expand() == (length**4 + 8*length**3 + 30*length**2 + 64*length + 65)
    assert diff(((1 + length)**5 - 1)/5, length) == (1 + length)**4


def check_small_mode_example():
    u = symbols("u", positive=True)
    for n in (3, 6, 9, 12):
        volume = n**4
        tiny_squared = Rational(1, 2**(2*volume))
        for power in (1, 3, 5):
            mass_squared = Rational(1, n**(2*power))
            ratio = u * (u + tiny_squared) / (1 + u)
            assert cancel(ratio/u).subs(u, 0) == tiny_squared
            value = ratio.subs(u, mass_squared)
            assert mass_squared**2/2 <= value <= mass_squared
            assert tiny_squared < mass_squared**2


def check_separated_reweighting():
    u = Rational(1, 81)
    spectra = ((0, 3), (Rational(1, 10), 4), (Rational(1, 5), 8))
    for grams in ((1, 1, 1), (0, Rational(1, 128), Rational(1, 16))):
        endpoint, reweighted = [], []
        for i, ((low, high), gram) in enumerate(zip(spectra, grams), start=1):
            endpoint.append(i * gram * low**2 * high**2)
            massive_weight = i * (u + low**2) * (u + high**2)
            reweighted.append(gram * massive_weight * low**2 / (u + low**2))
            assert reweighted[-1] == endpoint[-1] * (1 + u / high**2)
        assert endpoint[0] == reweighted[0] == 0
        total_variation = sum(abs(y / sum(reweighted) - x / sum(endpoint))
                              for x, y in zip(endpoint, reweighted)) / 2
        assert 0 < total_variation <= u / 9


if __name__ == "__main__":
    check_heat_subtractions()
    check_sector_average()
    check_resolvent_localization()
    check_small_mode_example()
    check_separated_reweighting()
    print("Mass subtraction, chirality, sector resolvents and reverse reweighting passed.")
    print("Seven exterior compressions, fourth moments and twelve mass diagonals passed.")
    print("Endpoint measures with constant and separated-profile weights passed.")
