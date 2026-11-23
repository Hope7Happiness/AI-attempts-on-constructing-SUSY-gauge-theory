"""Count SU(5) scalar mass terms and quartics with two fields and two conjugates.

Run with Python 3.8 or later. All character coefficients and weights are integers.
"""

from collections import Counter
from itertools import combinations, combinations_with_replacement
from math import prod


def add(left, right):
    return tuple(a + b for a, b in zip(left, right))


def subtract(left, right):
    return tuple(a - b for a, b in zip(left, right))


def symmetric_square(weights):
    return Counter(add(u, v) for u, v in combinations_with_replacement(weights, 2))


def weyl_denominator(fundamental):
    # Product of (1 - z_j/z_i) for i < j. Keep the signed coefficients.
    polynomial = Counter({(0, 0, 0, 0): 1})
    for u, v in combinations(fundamental, 2):
        root = subtract(v, u)
        shifted = {add(w, root): n for w, n in polynomial.items()}
        polynomial.subtract(shifted)
        polynomial = Counter({w: n for w, n in polynomial.items() if n})
    return polynomial


def constituents(character, denominator):
    # The dominant terms of character * denominator give the highest weights.
    alternating = Counter()
    for weight, multiplicity in character.items():
        for shift, sign in denominator.items():
            alternating[add(weight, shift)] += multiplicity * sign

    result = {}
    for weight, coefficient in alternating.items():
        # z5 was eliminated, so the same weight has row lengths (*weight, 0).
        rows = (*weight, 0)
        dynkin = tuple(rows[i] - rows[i + 1] for i in range(4))
        if coefficient and min(dynkin) >= 0:
            # Weyl dimension formula for SU(5).
            pairs = list(combinations(range(5), 2))
            numerator = prod(rows[i] - rows[j] + j - i for i, j in pairs)
            divisor = prod(j - i for i, j in pairs)
            dimension, remainder = divmod(numerator, divisor)
            assert remainder == 0 and coefficient > 0
            result[dynkin] = (dimension, coefficient)
    assert sum(d * m for d, m in result.values()) == sum(character.values())
    return result


def invariant_count(character, denominator):
    # Weyl's character inner product of the character with itself.
    return sum(
        m * n * denominator[subtract(v, u)]
        for u, m in character.items()
        for v, n in character.items()
    )


def main():
    # On the diagonal torus z1*z2*z3*z4*z5 = 1. Store exponents of z1,...,z4.
    fundamental = [tuple(int(i == j) for j in range(4)) for i in range(4)]
    fundamental.append((-1, -1, -1, -1))
    antisymmetric = [add(u, v) for u, v in combinations(fundamental, 2)]
    antifundamental = [tuple(-k for k in w) for w in fundamental]
    matter = antisymmetric + antifundamental
    denominator = weyl_denominator(fundamental)

    sectors = {
        "Sym^2(10)": symmetric_square(antisymmetric),
        "10 x 5bar": Counter(add(u, v) for u in antisymmetric for v in antifundamental),
        "Sym^2(5bar)": symmetric_square(antifundamental),
    }
    for name, sector in sectors.items():
        print(name, " (Dynkin labels, dimension, multiplicity)")
        for labels, (dimension, multiplicity) in sorted(constituents(sector, denominator).items()):
            print("   ", labels, dimension, multiplicity)

    masses = invariant_count(Counter(matter), denominator)
    quartics = invariant_count(symmetric_square(matter), denominator)
    separate_counts = [invariant_count(c, denominator) for c in sectors.values()]
    assert masses == 2 and separate_counts == [2, 2, 1]
    assert quartics == sum(separate_counts)
    print(f"Independent Hermitian mass terms: {masses}")
    print(f"Independent quartics with two fields and two conjugates: {quartics}")


if __name__ == "__main__":
    main()
