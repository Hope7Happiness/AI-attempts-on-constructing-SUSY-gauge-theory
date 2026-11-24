"""Exact checks for plaquette entropy, reconstruction, and the gluino spectrum."""

from collections import Counter
from fractions import Fraction
from itertools import combinations, permutations, product
from math import prod
from pathlib import Path
from random import Random
import runpy

from sympy import I, Matrix, Poly, Rational, cos, coth, cyclotomic_poly, exp, eye, factorial, integrate
from sympy import oo, pi, simplify, sin, symbols, zeros


AXES = tuple(range(4))
PLANES = tuple(combinations(AXES, 2))


def check_plaquette_selection():
    tree = runpy.run_path(str(Path(__file__).with_name("sector_normalization.py")))
    even_permutations = [
        order for order in permutations(AXES)
        if sum(order[i] > order[j] for i, j in PLANES) % 2 == 0
    ]
    assert len(even_permutations) == 12
    for period in (2, 3, 4):
        _, _, coordinates = tree["coordinate_order"]((period,) * 4)
        selected = [p for p, _ in coordinates]
        # Each translated plaquette contributes once at every possible base site.
        coverage = Counter(
            tuple(sorted((order[i], order[j])))
            for _, i, j in selected for order in even_permutations
        )
        assert set(coverage) == set(PLANES)
        assert set(coverage.values()) == {6 * (period**4 - 1)}
        assert len(selected) * 3 == 9 * (period**4 - 1)

    # Haar radial density at distance 2 sin(u), with u half the class angle.
    u = symbols("u", real=True)
    assert integrate(16 * sin(u)**2 * cos(u)**2 / pi, (u, 0, pi / 2)) == 1


def check_affine_sampling():
    vertices = tuple(product((0, 1), repeat=4))
    point = tuple(map(Fraction, ("1/5", "2/7", "3/8", "4/9")))
    # Corner weights form a finite fixture for the two exact moment identities.
    weights = {
        i: prod(y if bit else 1 - y for bit, y in zip(i, point))
        for i in vertices
    }
    assert sum(weights.values()) == 1
    orders = tuple(permutations(AXES))
    for mu, nu in PLANES:
        def segment(start, end):
            return Fraction(start[mu] * end[nu] - start[nu] * end[mu]) / 2

        rows = {}
        for i in vertices:
            mean = Fraction(0)
            for j, weight in weights.items():
                path_sum = 0
                for order in orders:
                    current = list(i)
                    for axis in order:
                        following = current.copy()
                        following[axis] = j[axis]
                        path_sum += segment(current, following)
                        current = following
                mean += weight * path_sum / len(orders)
            # The straight backward transporter W and the projector variation
            # have the same coefficient at each vertex.
            rows[i] = mean
            assert mean == segment(i, point)
        assert sum(weights[i] * rows[i] for i in vertices) == 0
        for axis in AXES:
            direction = tuple(int(axis == j) for j in AXES)
            frame_connection = sum(weights[i] * segment(i, direction) for i in vertices)
            assert frame_connection == segment(point, direction)


def check_rectangle_coordinates():
    source = runpy.run_path(str(Path(__file__).with_name("sector_normalization.py")))
    group = source["check_group"]()
    multiply, inverse = source["multiply"], source["inverse"]
    periods = (3, 3, 3, 5)
    tree, cycles, steps = source["coordinate_order"](periods)
    rng = Random(50123)
    cycle_values = {edge: rng.choice(group) for edge in cycles}
    selected = {p: rng.choice(group) for p, _ in steps}

    def reconstruct(data):
        return source["from_plaquettes"](tree, cycle_values, steps, data, periods)

    original = reconstruct(selected)
    edges = (((0, 0, 0, 1), 0), ((0, 0, 0, 3), 0),
             ((1, 2, 1, 2), 0), ((2, 0, 1, 1), 1))
    for sample in range(len(group)):
        changed = selected.copy()
        expected = original.copy()
        for index, (site, axis) in enumerate(edges):
            previous = site[:-1] + (site[-1]-1,)
            lower, upper = (previous, axis, 3), (site, axis, 3)
            rectangle = multiply(selected[lower], selected[upper])
            x = group[(sample + 5*index) % len(group)]
            changed[lower], changed[upper] = x, multiply(inverse(x), rectangle)
            expected[site, axis] = multiply(inverse(x), original[previous, axis])
        assert reconstruct(changed) == expected

    root = symbols("root")
    for period in (3, 4, 5, 6):
        cyclotomic = Poly(cyclotomic_poly(period, root), root)
        for label in range(2*period + 1):
            average = Poly(sum(root**((j*label) % period) for j in range(period)), root)
            constant = average.rem(cyclotomic).as_expr()
            assert constant == (period if label % period == 0 else 0)


def check_majorana_scale():
    time = symbols("t", positive=True)
    coefficients = {}
    for first, second in ((1, 1), (1, 2), (2, 3)):
        charged_trace = 8 * first * second * coth(first * time) * coth(second * time)
        constant = charged_trace.series(time, 0, 1).removeO().expand().coeff(time, 0)
        action = 8 * pi**2 * (first**2 + second**2)
        assert simplify(constant - 16 * action / (3 * (4*pi)**2)) == 0
        coefficients[first, second] = constant
    # Subtraction-time derivative at two flux backgrounds and the change from
    # dimensionless to physical mass for their two different kernel dimensions.
    assert (coefficients[1, 2] - coefficients[1, 1]) / 4 == 2
    kernel_difference = (4 + 8 * 1 * 2) - (4 + 8 * 1 * 1)
    spacing = Rational(1, 3)
    assert (spacing**2)**2 * spacing**(-kernel_difference // 2) == 1

    z = symbols("z")
    left = Matrix([[1, I/5, 0, 1], [0, 2, I/5, 0]])
    right = Matrix([[1, I/5], [0, 2], [I/5, 0], [1, 0]])
    operator = zeros(6)
    operator[:2, 2:] = left
    operator[2:, :2] = right
    assert operator != operator.H and (left * right).det() != 0
    assert len(operator.nullspace()) == 2
    assert all(v[:2, :] == zeros(2, 1) for v in operator.nullspace())
    assert (operator.charpoly(z).as_expr() - z**2 * (z**2 * eye(2) - left * right).det()).expand() == 0


def ball_count(coordinates, radius_squared):
    """Enumerate an integer four-ball by pairing its two planar radii."""
    first = Counter(x*x + y*y for x, y in product(*coordinates[:2]))
    last = Counter(z*z + w*w for z, w in product(*coordinates[2:]))
    return sum(n * m for h, n in first.items() for k, m in last.items()
               if h + k <= radius_squared)


def check_cube_spectrum():
    twist = (4, 3, 0, -2)  # Twelfth parts of a period in the charged colors.
    for cubes, radius in product((2, 3), (3, 4, 5, 6)):
        lower = ball_count([range(1, radius + 1)] * 4, radius**2)
        upper = ball_count([range(radius + 1)] * 4, radius**2)
        cutoff = 6 * cubes * radius
        periodic = 0
        for charge in (-1, 0, 1):
            coordinates = [
                [x for x in range(-cutoff, cutoff + 1) if (x - charge*h) % 12 == 0]
                for h in twist
            ]
            n = ball_count(coordinates, cutoff**2)
            if charge == 0:
                # Jacobi's four-square identity includes signs and order.
                maximum = cutoff**2 // 144
                jacobi = 1 + sum(8 * divisor * (maximum // divisor)
                                 for divisor in range(1, maximum + 1) if divisor % 4)
                assert n == jacobi
            periodic += 2 * n
        assert 6 * cubes**4 * lower <= periodic <= 6 * cubes**4 * upper

    r = symbols("r", positive=True)
    ball_volume = pi**2 / factorial(2)
    coefficient = simplify(6 * ball_volume / (2*pi)**4)
    assert coefficient == 3 / (16*pi**2)
    assert integrate(2 * r**5 * exp(-r**2), (r, 0, oo)) * coefficient == 6 / (4*pi)**2


if __name__ == "__main__":
    check_plaquette_selection()
    check_rectangle_coordinates()
    check_affine_sampling()
    check_majorana_scale()
    check_cube_spectrum()
    print("Three translated tree counts, Haar normalization, six affine sampling polarizations.")
    print("Four independently changed links in rectangle coordinates; 24 noncommuting group choices.")
    print("Translation averages project exactly onto reciprocal lattice modes at four periods.")
    print("Three magnetic heat coefficients, mass/subtraction conversion, two protected complex modes.")
    print("Eight twisted-torus cube brackets; chiral count 3/(16*pi^2), heat density 6/(4*pi)^2.")
