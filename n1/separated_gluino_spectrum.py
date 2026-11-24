"""Rational enclosures for the finite-propagation filter on an antiperiodic circle."""

from fractions import Fraction
from math import factorial


def arctangent_interval(x):
    # The last retained term is negative. The next positive term bounds the tail.
    lower = sum((-1)**j * x**(2*j + 1) / (2*j + 1) for j in range(14))
    return lower, lower + x**29 / 29


def pi_interval():
    first, last = arctangent_interval(Fraction(1, 5)), arctangent_interval(Fraction(1, 239))
    # Machin's formula, with a fixed short decimal rational enclosure for the calculation.
    lower = Fraction(3141592653589793, 10**15)
    upper = lower + Fraction(1, 10**15)
    assert lower < 16*first[0] - 4*last[1] < 16*first[1] - 4*last[0] < upper
    return lower, upper


def absolute_sinc_interval(turns, pi_bounds):
    # For x = pi*turns, reduce the sine numerator to the first quadrant.
    reduced = turns % 1
    reduced = min(reduced, 1 - reduced)
    x = pi_bounds[0] * reduced
    lower = sum((-1)**j * x**(2*j + 1) / factorial(2*j + 1) for j in range(8))
    upper = lower + x**17 / factorial(17) + reduced * (pi_bounds[1] - pi_bounds[0])
    return lower/(pi_bounds[1]*turns), upper/(pi_bounds[0]*turns)


def check_separated_inverse(m, pi_bounds):
    # Circle of length 2*pi and intervals of width pi/2, centers pi apart.
    # J=-i*d/dx has wave speed one and its inverse kernel between these
    # intervals is i/2. Both interval tests have integral one.
    lower = upper = Fraction(0)
    k = 0
    while True:
        energy = Fraction(2*k + 1, 2)
        if energy * pi_bounds[0] > 8*m:
            break
        assert energy * pi_bounds[1] < 8*m
        box = absolute_sinc_interval(energy/4, pi_bounds)
        filtered = absolute_sinc_interval(energy/(4*m), pi_bounds)
        # m is even, so both sinc powers are nonnegative.
        term_lower = box[0]**2 * filtered[0]**m / energy
        term_upper = box[1]**2 * filtered[1]**m / energy
        if k % 2:
            lower -= term_upper
            upper -= term_lower
        else:
            lower += term_lower
            upper += term_upper
        k += 1
    assert lower > 0
    lower /= pi_bounds[1]
    upper /= pi_bounds[0]
    # The spectral theorem error is 2^-m/B times the two L2 norms.
    # B=8m/pi and their product is 2/pi.
    error = Fraction(1, 4*m * 2**m)
    assert Fraction(1, 2) - error <= lower <= upper <= Fraction(1, 2) + error
    return 2*k


if __name__ == "__main__":
    bounds = pi_interval()
    counts = [check_separated_inverse(m, bounds) for m in (2, 4, 8)]
    assert counts == [10, 20, 40]
    print("Antiperiodic inverse i/2 on disjoint intervals, 10, 20 and 40 retained signed modes.")
    print("Rational error bounds 1/32, 1/256 and 1/8192 at filter orders 2, 4 and 8.")
