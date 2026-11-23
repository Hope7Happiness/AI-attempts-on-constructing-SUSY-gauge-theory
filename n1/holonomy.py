"""Periodic SU(2) SYM on 2^4 sites. All bounds use integer arithmetic."""

from fractions import Fraction
from itertools import combinations, product
from math import comb, isqrt


def sqrt_bounds(value):
    """Enclose the positive square root by rationals on a fixed grid."""
    scale = 10**12
    floor = isqrt(value.numerator * scale**2 // value.denominator)
    lower = Fraction(floor, scale)
    if lower**2 == value:
        return lower, lower
    return lower, Fraction(floor + 1, scale)


def mode_ratio(cosines):
    """Transverse Wilson gauge kernel divided by the squared overlap kernel."""
    wilson_sum = sum(1 - c for c in cosines)
    mass = wilson_sum - 1
    norm_squared = mass**2 + sum(1 - c**2 for c in cosines)
    if wilson_sum == 0:
        raise ValueError("The common gauge and gluino zero mode must be separated")
    # At fixed mass, w/(w+mass) is monotone on w+mass > 0.
    roots = sqrt_bounds(norm_squared)
    assert min(roots) + mass > 0
    ratios = [wilson_sum * root / (root + mass) for root in roots]
    return min(ratios), max(ratios)


def charged_product(half_angle_cosine):
    # The two charged adjoint colors have the same momentum multiset on two sites.
    lower = upper = Fraction(1)
    for spatial in product((1, -1), repeat=3):
        for temporal in (half_angle_cosine, -half_angle_cosine):
            lo, hi = mode_ratio((*spatial, temporal))
            lower *= lo**2
            upper *= hi**2
    return lower, upper


def check_symbols():
    grid = [Fraction(i, 2) for i in range(-2, 3)]
    for cosines in product(grid, repeat=4):
        shifts = [1 - c for c in cosines]
        mass = sum(shifts) - 1
        direct = mass**2 + sum(1 - c**2 for c in cosines)
        paired = 1 + 2 * sum(a * b for a, b in combinations(shifts, 2))
        assert direct == paired and direct >= 1
    assert mode_ratio((-1, -1, 1, 1)) == (2, 2)


def main():
    check_symbols()
    numerator = charged_product(Fraction(1, 2))  # adjoint holonomy angle 2*pi/3
    reference = charged_product(Fraction(0))     # adjoint holonomy angle pi
    lower, upper = numerator[0] / reference[1], numerator[1] / reference[0]

    # Reconstruct the same interval by grouping the spatial momenta by their
    # number of pi components. This checks all volume and adjoint multiplicities.
    grouped_low = grouped_high = Fraction(1)
    for count in range(4):
        spatial = (-1,) * count + (1,) * (3 - count)
        plus = mode_ratio((*spatial, Fraction(1, 2)))
        minus = mode_ratio((*spatial, Fraction(-1, 2)))
        base = mode_ratio((*spatial, 0))
        exponent = 2 * comb(3, count)
        grouped_low *= (plus[0] * minus[0] / base[1]**2)**exponent
        grouped_high *= (plus[1] * minus[1] / base[0]**2)**exponent
    assert (grouped_low, grouped_high) == (lower, upper)
    assert Fraction(704153, 10**6) < lower <= upper < Fraction(704154, 10**6)
    print("32 charged color-momentum modes at each holonomy on the periodic 2^4 torus")
    print("704153/1000000 < exp(Gamma_1(2*pi/3) - Gamma_1(pi)) < 704154/1000000")


if __name__ == "__main__":
    main()
