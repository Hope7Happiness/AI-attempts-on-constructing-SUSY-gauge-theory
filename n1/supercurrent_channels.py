"""Proper-hypercubic characters and the compact action's rotation coefficient."""

from collections import Counter
from itertools import permutations, product
from math import factorial

from sympy import I, Matrix, Rational, eye, simplify, symbols, zeros
from sympy.physics.matrices import msigma


def check_characters():
    spinor_summands = Counter()
    vector_sum = 0
    corners = Counter()
    for permutation in permutations(range(4)):
        for signs in product((-1, 1), repeat=4):
            rotation = zeros(4)
            for i, j in enumerate(permutation):
                rotation[j, i] = signs[i]
            if rotation.det() == 1:
                trace = rotation.trace()
                two_form_trace = (trace**2 - (rotation**2).trace()) / 2
                spin_trace_squared = (eye(4) + rotation).det()
                summand = spin_trace_squared * (
                    spin_trace_squared + 5*(two_form_trace-2) - 2*trace + 2) / 6
                spinor_summands[summand] += 1
                vector_sum += trace**2 * two_form_trace
            # Image of the ordered 12 plane under all signed permutations.
            first, second = sorted(((permutation[0], signs[0]),
                                    (permutation[1], signs[1])))
            corners[(first, second)] += 1
    assert spinor_summands == {80: 1, 8: 12, 4: 12, 0: 87, -2: 48, -4: 32}
    assert sum(value * count for value, count in spinor_summands.items()) == 0
    assert vector_sum == 2 * 192
    assert len(corners) == 6 * 4 and set(corners.values()) == {16}


def commutator_coefficients(first, second, generators):
    # Compute the actual based plaquette in the fundamental representation.
    order = 4
    loop = [eye(2)] + [zeros(2) for _ in range(order)]
    for step in (first, second, -first, -second):
        exponential = [step**k / factorial(k) for k in range(order + 1)]
        loop = [sum((loop[j] * exponential[k-j] for j in range(k + 1)), zeros(2))
                for k in range(order + 1)]
    vectors = []
    for value in loop:
        skew = (value - value.H) / 2
        vectors.append(Matrix([-2*(generator * skew).trace() for generator in generators]))
    return vectors


def cross(vector):
    x, y, z = vector
    return Matrix(((0, -z, y), (z, 0, -x), (-y, x, 0)))


def check_proper_rotation():
    generators = tuple(-I*msigma(i)/2 for i in (1, 2, 3))
    first, second = generators[0], generators[0] + generators[1]
    d, e = cross((1, 0, 0)), cross((1, 1, 0))
    leading = -d**2 - e**2
    assert leading == Matrix(((1, -1, 0), (-1, 2, 0), (0, 0, 3)))
    fourth = Matrix(3, 3, symbols("z0:9", real=True))
    # The full fourth-order Taylor coefficient of the covariant filter can
    # be left arbitrary. It is identical for the two reflected link fields.
    energies = []
    for axis_one in (first, -first):
        p = commutator_coefficients(axis_one, second, generators)
        assert p[0] == p[1] == zeros(3, 1)
        y4 = leading * p[2]
        y5 = leading * p[3]
        y6 = leading * p[4] + fourth * p[2]
        energies.append((y4.dot(y4)/2, y4.dot(y5), y4.dot(y6) + y5.dot(y5)/2))
    differences = tuple(simplify(y-x) for x, y in zip(*energies))
    assert differences == (0, 0, Rational(1, 2))
    # Independently commute the two color maps in the exact corner transport.
    c = Matrix([0, 0, 1])
    commutator = d * leading**2 - leading**2 * d
    assert c.dot(commutator * c) == 0
    assert (e*c).dot(commutator * c) == 1


if __name__ == "__main__":
    check_proper_rotation()
    check_characters()
    print("Rotation coefficients at degrees eight, nine and ten: 0, 0, 1/2.")
    print("192 proper rotations: 0 cubic spinor maps, 2 derivative contractions.")
    print("All 24 signed plane corners occur sixteen times in the full group.")
