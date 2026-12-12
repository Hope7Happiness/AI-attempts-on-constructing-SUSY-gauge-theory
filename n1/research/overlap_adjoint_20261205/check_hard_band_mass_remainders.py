"""Exact finite quartet checks for endpoint Taylor and Hermite errors in m and m^2."""

from fractions import Fraction
from itertools import combinations
from math import comb, factorial, prod


def multiply(left, right):
    result = [0] * (len(left) + len(right) - 1)
    for i, a in enumerate(left):
        for j, b in enumerate(right):
            result[i + j] += a * b
    return result


def check_spectrum(squares, mass, power):
    # For power two expand at m. For power one expand at x=m^2.
    center = mass if power == 2 else mass**2
    weights = [mass**2 * (1 - u) / u for u in squares]
    elementary = [sum(prod(subset) for subset in combinations(weights, k))
                  for k in range(len(weights) + 1)]
    massless = prod(squares, start=Fraction(1))
    massive = prod((u + (1 - u) * mass**2 for u in squares), start=Fraction(1))
    assert sum(elementary) == massive / massless

    shifted = [1]
    generating = [1]
    for u, w in zip(squares, weights):
        # Multiply the original spectral factors about the positive center.
        factor = [(1 - u) * comb(power, j) * center**(power - j)
                  for j in range(power + 1)]
        factor[0] += u
        shifted = multiply(shifted, factor)
        factor = [w * comb(power, j) for j in range(power + 1)]
        factor[0] += 1
        generating = multiply(generating, factor)

    generating[0] -= 1
    quotient = []
    for coefficient in generating:
        quotient.append(coefficient - (quotient[-1] if quotient else 0))
    assert quotient[-1] == 0  # exact division by 1+z

    t = Fraction(7, 3)
    at_t = (prod(1 + w * (1 + t)**power for w in weights) - 1) / (1 + t)
    truncation = 0
    for h in range(len(shifted) + 2):
        if h < len(shifted):
            truncation += shifted[h] * (-center)**h
        absolute = sum(elementary[k] * comb(power*k - 1, h)
                       for k in range(1, len(elementary)))
        assert absolute == (quotient[h] if h < len(quotient) else 0)
        assert truncation - massless == (-1)**h * massless * absolute
        assert abs(truncation / massive - massless / massive) == absolute / sum(elementary)
        assert 0 <= absolute * t**h <= at_t

    total = sum(weights)
    if total:
        p_max = max(weights) / total
        for k, symmetric in enumerate(elementary):
            no_collision = factorial(k) * symmetric / total**k
            lower = prod(max(0, 1 - j * p_max) for j in range(k))
            assert 0 <= lower <= no_collision <= 1
    return len(shifted) + 2


def interpolant(polynomial, nodes):
    """Remainder modulo the monic nodal polynomial, valid for repeated nodes."""
    divisor = [1]
    for node in nodes:
        divisor = multiply(divisor, [-node, 1])
    remainder = polynomial.copy()
    while len(remainder) >= len(divisor):
        offset = len(remainder) - len(divisor)
        leading = remainder[-1]
        for i, coefficient in enumerate(divisor):
            remainder[offset + i] -= leading * coefficient
        assert remainder.pop() == 0

    for node in set(nodes):
        for j in range(nodes.count(node)):
            difference = sum(comb(i, j) * node**(i - j)
                             * (polynomial[i] - (remainder[i] if i < len(remainder) else 0))
                             for i in range(j, len(polynomial)))
            assert difference == 0
    return remainder


def check_nodes(physical_masses, power):
    nodes = [m if power == 2 else m**2 for m in physical_masses]
    h = len(nodes) - 1
    quartet_product = [1]
    for square in (Fraction(4, 13), Fraction(4, 13), Fraction(9, 25)):
        quartet_product = multiply(quartet_product,
                                   [square] + [0] * (power - 1) + [1 - square])
    largest_degree = 6 * power
    # Coefficients of the product of geometric series for the complete symmetric functions.
    homogeneous = [1] + [0] * largest_degree
    for node in nodes:
        for i in range(1, len(homogeneous)):
            homogeneous[i] += node * homogeneous[i - 1]

    errors = []
    for degree in range(largest_degree + 1):
        monomial = [0] * degree + [1]
        signed = (-1)**h * (interpolant(monomial, nodes)[0] - monomial[0])
        expected = prod(nodes) * homogeneous[degree - h - 1] if degree > h else 0
        assert signed == expected
        binomial = comb(degree - 1, h) if degree > h else 0
        assert binomial * min(nodes)**degree <= signed <= binomial * max(nodes)**degree
        # Raise the geometric-mean bound to an integer power to retain exact rationals.
        assert binomial**len(nodes) * prod(nodes)**degree <= signed**len(nodes)
        errors.append(signed)

    signed = (-1)**h * (interpolant(quartet_product, nodes)[0] - quartet_product[0])
    assert signed == sum(c * e for c, e in zip(quartet_product, errors))
    extreme_errors = []
    for extremum in (min(nodes), max(nodes)):
        taylor = interpolant(quartet_product, [extremum] * len(nodes))
        extreme_errors.append((-1)**h * (taylor[0] - quartet_product[0]))
    assert extreme_errors[0] <= signed <= extreme_errors[1]
    return len(errors) + 1


if __name__ == "__main__":
    spectra = [(), (Fraction(1),), (Fraction(1, 256), Fraction(255, 256)),
               (Fraction(4, 13), Fraction(4, 13), Fraction(9, 25), Fraction(1))]
    checked = sum(check_spectrum(squares, mass, power)
                  for squares in spectra for mass in (Fraction(1, 32), Fraction(3, 8))
                  for power in (1, 2))
    print(f"Verified {checked} signed endpoint remainders using exact rational arithmetic.")
    low, mid, high = Fraction(1, 32), Fraction(1, 8), Fraction(3, 8)
    node_lists = [[mid], [mid] * 4, [high, low], [mid, high, low],
                  [high, low, mid, low, high], [low] * 8]
    checked = sum(check_nodes(masses, power) for masses in node_lists for power in (1, 2))
    print(f"Verified {checked} signed Hermite endpoint remainders and Taylor brackets.")
