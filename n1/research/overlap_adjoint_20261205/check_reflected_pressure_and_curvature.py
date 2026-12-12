"""Exact finite identities used in the rectangle and constant-curvature proofs."""

from collections import Counter
from fractions import Fraction
from itertools import combinations, product
from math import prod


def clifford_trace(word):
    """Gamma matrices in increasing Euclidean order with gamma_i squared equal to one."""
    mask = 0
    sign = 1
    for axis in word:
        if (mask >> (axis + 1)).bit_count() % 2:
            sign = -sign
        mask ^= 1 << axis
    return 4 * sign if mask == 0 else 0


def sphere_moment(indices):
    powers = Counter(indices)
    if any(n % 2 for n in powers.values()):
        return Fraction(0)
    numerator = prod(prod(range(1, n, 2)) for n in powers.values())
    return Fraction(numerator, prod(range(4, 4 + len(indices), 2)))


def spin_mean(word):
    total = Fraction(0)
    for momenta in product(range(4), repeat=len(word)):
        gammas = [i for pair in zip(momenta, word) for i in pair]
        total += clifford_trace(gammas) * sphere_moment(momenta)
    return total


def mul(left, right):
    return [[sum(x * y for x, y in zip(row, col)) for col in zip(*right)]
            for row in left]


def trace(matrix):
    return sum(row[i] for i, row in enumerate(matrix))


def rotation(axis):
    x, y, z = axis
    # Real cross matrices times 2 stand for 2 J / i. Four factors cancel i^4.
    return [[0, -2*z, 2*y], [2*z, 0, -2*x], [-2*y, 2*x, 0]]


def curvature():
    for mu, nu in combinations(range(4), 2):
        assert spin_mean([mu, mu, nu, nu]) == Fraction(4, 3)
        assert spin_mean([mu, nu, mu, nu]) == Fraction(-8, 3)
    for u, v in [((1,0,0), (0,1,0)), ((1,2,-1), (2,-1,3)),
                 ((1,2,3), (2,4,6))]:
        left, right = rotation(u), rotation(v)
        mixed = mul(left, right)
        reverse = mul(right, left)
        comm = [[a-b for a, b in zip(row, col)] for row, col in zip(mixed, reverse)]
        cross2 = sum((u[i]*v[j]-v[i]*u[j])**2 for i, j in combinations(range(3), 2))
        assert trace(mul(comm, comm)) == -32 * cross2
        adjacent = trace(mul(mul(left, left), mul(right, right)))
        alternate = trace(mul(mixed, mixed))
        assert Fraction(16, 3)*(adjacent-alternate) == Fraction(256, 3)*cross2


def edge_path(steps, origin=(0, 0, 0, 0)):
    """Oriented bonds in genuine lattice order; edge IDs distinguish all sites."""
    site = list(origin)
    path = []
    for axis, step in steps:
        if step < 0:
            site[axis] -= 1
        path.append(((tuple(site), axis), step))
        if step > 0:
            site[axis] += 1
    return path


def inverse(path):
    return [(e, -s) for e, s in reversed(path)]


def reduce_path(path):
    stack = []
    for edge, sign in path:
        if stack and stack[-1] == (edge, -sign):
            stack.pop()
        else:
            stack.append((edge, sign))
    return stack


def strip_decomposition():
    cases = 0
    for coords in product(range(1, 3), repeat=4):
        for signs in product((-1, 1), repeat=4):
            runs = [[(i, signs[i])] * coords[i] for i in range(4)]
            for mu in range(4):
                step = [(mu, signs[mu])]
                old_steps = sum(runs, []) + step
                target_steps = sum(runs[:mu+1], []) + step + sum(runs[mu+1:], [])
                product_loop = []
                for nu in reversed(range(mu+1, 4)):
                    prefix = sum(runs[:nu], [])
                    run = runs[nu]
                    prefix_path = edge_path(prefix)
                    before = edge_path(prefix + run + step)[len(prefix):]
                    after = edge_path(prefix + step + run)[len(prefix):]
                    product_loop += prefix_path + before + inverse(after) + inverse(prefix_path)
                actual = edge_path(old_steps) + inverse(edge_path(target_steps))
                assert reduce_path(actual) == reduce_path(product_loop)
                cases += 1
    return cases


def transfer():
    # Q is the orthogonal rational matrix with rows (3,4)/5, (-4,3)/5.
    lambdas, mus = [Fraction(1, 3), Fraction(2, 3)], [Fraction(1, 5), Fraction(3, 5)]
    overlaps = [[Fraction(9, 25), Fraction(16, 25)],
                [Fraction(16, 25), Fraction(9, 25)]]
    period = 10
    neutral_trace = sum(x**period for x in lambdas)
    values = [sum(x**(period-length) * y**length * overlaps[i][j]
                  for i, x in enumerate(lambdas) for j, y in enumerate(mus)) / neutral_trace
              for length in range(period+1)]
    assert values[0] == 1
    assert all(y*y <= x*z for x, y, z in zip(values, values[1:], values[2:]))
    assert all(x >= values[1]**i for i, x in enumerate(values))


if __name__ == "__main__":
    curvature()
    transfer()
    print("Passed six Clifford planes, three color pairs, a rational transfer trace,")
    print(f"and {strip_decomposition()} reflected ordered path decompositions.")
