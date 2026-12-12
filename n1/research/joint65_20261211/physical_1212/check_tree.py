"""Exact finite tree metrics, coincident mass pairs and signed branch factors.

Run python3 -I -B check_tree.py. Only the Python standard library is used.
"""
from collections import Counter
from fractions import Fraction as F
from functools import cache
from itertools import combinations_with_replacement, product
from math import lcm
from random import Random


counts = Counter()


def check(group, actual, expected):
    if actual != expected:
        raise AssertionError((group, actual, expected))
    counts[group] += 1


def metric(parents, lengths):
    """Explicit shortest paths, independent of the odd-load calculation."""
    n = len(parents) + 1
    scale = lcm(*(F(x).denominator for x in lengths))
    edges = [int(F(x)*scale) for x in lengths]
    infinity = sum(edges) + 1
    d = [[0 if i == j else infinity for j in range(n)] for i in range(n)]
    for j, (i, w) in enumerate(zip(parents, edges), 1):
        assert 0 <= i < j and w >= 0
        d[i][j] = d[j][i] = w
    for k, i, j in product(range(n), repeat=3):
        d[i][j] = min(d[i][j], d[i][k]+d[k][j])

    @cache
    def matching(rows):
        if not rows:
            return 0
        # Every possible partner of the first occurrence, including duplicates.
        return min(d[rows[0]][rows[j]] + matching(rows[1:j]+rows[j+1:])
                   for j in range(1, len(rows)))

    def odd_load(rows):
        loads = Counter(rows)
        cost = 0
        for j in range(n-1, 0, -1):
            cost += (loads[j] % 2)*edges[j-1]
            loads[parents[j-1]] += loads[j]
        assert loads[0] == len(rows) and not loads[0] % 2
        return cost

    return matching, odd_load


def test_trees():
    rng = Random(2026121275)
    trees = [
        # Single vertex, path, star, balanced tree, zero edges, asymmetry.
        ((), ()),
        ((0, 1, 2, 3), (F(1, 3), F(5, 7), 0, F(7, 8))),
        ((0, 0, 0, 0, 0), (1, 1, F(1, 2), F(3, 2), 2)),
        ((0, 0, 1, 1, 2, 2), (2, 3, 5, 7, 11, 13)),
        ((0, 1, 1, 0, 4), (0, 0, 0, 0, 0)),
        ((0, 1, 2, 2, 1, 5, 6), (0, F(2, 3), F(3, 8), 1, 0, F(5, 2), 2)),
    ]
    for n in range(3, 11):
        trees.append((tuple(rng.randrange(j) for j in range(1, n)),
                      tuple(F(rng.randrange(6), rng.randrange(1, 10))
                            for _ in range(n-1))))
    for parents, lengths in trees:
        n = len(parents)+1
        matching, odd_load = metric(parents, lengths)
        cases = [rows for k in (0, 2, 4)
                 for rows in combinations_with_replacement(range(n), k)]
        # Sources may be on the root, internal vertices, leaves or repeated.
        for k in (6, 8, 10):
            cases.extend(tuple(sorted(rng.randrange(n) for _ in range(k)))
                         for _ in range(18))
        for rows in cases:
            expected = odd_load(rows)
            check("minimum", matching(rows), expected)
            i, j = rng.randrange(n), rng.randrange(n)
            for marked in ((i, i), (i, i, j, j), (0, 0, 0, 0)):
                expanded = tuple(sorted(rows+marked))
                check("marked cut", odd_load(expanded), expected)
                check("marked minimum", matching(expanded), expected)
        matching.cache_clear()


def test_signs():
    # Check the whole formal Laurent polynomial by its coefficient dictionary.
    # Label zero includes a source at the branch point, of height zero.
    for degree in range(1, 9):
        heights = [F(j*(j+1), 2*j+1) for j in range(degree)]
        signs = list(product((-1, 1), repeat=degree))
        for i, j in product(range(degree), repeat=2):
            terms = Counter()
            left_sq = right_sq = 0
            for eps in signs:
                left = 2*int(eps[i] == 1)
                right = 2*int(eps[j] == -1)
                left_sq += left**2
                right_sq += right**2
                if left*right:
                    terms[eps[i]*heights[i]-eps[j]*heights[j]] += left*right
            check("cross exponent and weight", dict(terms),
                  {heights[i]+heights[j]: len(signs)} if i != j else {})
            check("left squared", F(left_sq, len(signs)), 2)
            check("right squared", F(right_sq, len(signs)), 2)


if __name__ == "__main__":
    test_trees()
    test_signs()
    print(sum(counts.values()), "checks passed", dict(counts))

