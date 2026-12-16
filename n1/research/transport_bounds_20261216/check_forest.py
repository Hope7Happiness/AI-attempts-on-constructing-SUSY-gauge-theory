"""Exact path-change matrices and inverse products for every tree through five sites."""
from itertools import combinations, permutations, product
from math import prod


def tree_paths(k):
    for tree in combinations(combinations(range(k), 2), k - 1):
        potential = {0: (0,) * (k - 1)}
        for _ in range(k - 1):
            for pos, (a, b) in enumerate(tree):
                for x, y, s in ((a, b, 1), (b, a, -1)):
                    if x in potential and y not in potential:
                        vector = list(potential[x])
                        vector[pos] += s
                        potential[y] = tuple(vector)
        if len(potential) != k:
            continue
        paths = {}
        for a, b in combinations(range(k), 2):
            paths[a, b] = tuple(y-x for x, y in zip(potential[a], potential[b]))
            assert set(paths[a, b]) <= {-1, 0, 1}
        yield tree, paths


def main():
    count = 0
    for k in range(2, 6):
        trees = list(tree_paths(k))
        assert len(trees) == k**(k-2)
        indices = range(k - 1)
        terms = [(p, (-1)**sum(p[i] > p[j] for i, j in combinations(indices, 2)))
                 for p in permutations(indices)]
        for (first, first_paths), (second, second_paths) in product(trees, repeat=2):
            matrix = [first_paths[e] for e in second]
            reverse = [second_paths[e] for e in first]
            assert all(sum(matrix[i][a] * reverse[a][j] for a in indices) == (i == j)
                       for i, j in product(indices, repeat=2))
            products = [sign*prod(matrix[i][p[i]] for i in indices) for p, sign in terms]
            assert abs(sum(products)) == 1 and any(products)
            count += 1
    assert count == 15891
    print(count, "ordered pairs of trees with exact inverse, determinant and path matching")


if __name__ == "__main__":
    main()
