"""Exact diagnostics for the Wilson change of probability, issue 270."""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations, product
from math import prod

counts = Counter()


def test(name, ok):
    if not ok:
        raise AssertionError(name)
    counts[name] += 1


def repeated():
    # One bad subcell suffices in each large cell. Union bound uses
    # a witness tuple, with no independence requirement on its law.
    for count, length in product(range(1, 4), repeat=2):
        rows = [list(range(i*length, i*length+length)) for i in range(count)]
        tuples = list(product(*rows))
        test('subdivide', len(tuples) == length**count)
        for state in product((0, 1), repeat=count*length):
            bad = all(any(state[j] for j in row) for row in rows)
            hits = sum(all(state[j] for j in mark) for mark in tuples)
            test('all labels', bad <= hits and bad == (hits > 0))
        test('distinct labels', all(len(set(t)) == count for t in tuples))


def fourth():
    # On this rational positive law the two local tests may be identical.
    for x, y, b in product(range(6), range(6), (1, 2, 4)):
        col = [F(x, 5), F(y, 5), F(1, 11), F(x, 5)]
        for q in col:
            test('fourth', (1+b*q)**4 <= 1+15*b**4*q)
        all_subsets = sum((15*b**4)**j*prod(t) for j in range(len(col)+1)
                          for t in combinations(col, j))
        test('expand once', prod(1+b*q for q in col)**4 <= all_subsets ==
             prod(1+15*b**4*q for q in col))
        weights = [F(1, 7), F(2, 7), F(3, 7), F(1, 7)]
        clip = [F(1, 2), F(4), F(7, 3), F(1)]
        for signs in product((-1, 0, 1), repeat=4):
            # Signed minor dominated by the clipped weight, in anchor units.
            U = [1+b*q for q in col]
            bad = [int(q >= F(3, 5)) for q in col]
            value = sum(w*c*u*e*t for w, c, u, e, t in
                        zip(weights, clip, U, bad, signs))
            test('holder', value**4 <=
                 sum(w*c*c for w, c in zip(weights, clip))**2
                 * sum(w*u**4 for w, u in zip(weights, U))
                 * sum(w*e for w, e in zip(weights, bad)))


def scales():
    for t in range(1, 91):
        c = F(3*t, 11)
        b = F(1, 3*t)
        K0, K1 = 128*t*t, 1000*t*t
        test('witness', 32*c/K0 < b/2)
        test('markov', c/K0+c/K1 < b/2)
    for j in range(1001):
        mass = F(1, 2)+F(j, 18000)
        cell = (2+mass+F(1, 2000))/4
        test('height', mass <= F(5, 9))
        test('length', F(441, 880) < cell < 1)
        test('subcell', mass/2 < F(1, 3) < cell)
        test('small rectangle', F(1, 8)-1 < -mass)
        test('wall', 3*mass/2 < 1)
        test('meshes', 4*mass < 3)
        test('fixed conditions', 2*mass-1 <= F(1, 9) < F(1, 8))
        if j <= 810:
            radius = (2*mass-1)/4
            test('admissible volume example', mass+4*radius < cell)
    test('short fold', F(5, 32) < F(1, 5) and F(4, 5) < F(221, 220))


if __name__ == "__main__":
    repeated()
    fourth()
    scales()
    print(dict(counts))
    print(sum(counts.values()), "exact checks passed")
