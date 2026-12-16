"""Exact finite checks for localized paired lower bounds, with no gauge sampling."""

from collections import Counter
from fractions import Fraction as F
from itertools import combinations, permutations, product
from math import comb, factorial, prod


def matchings(labels):
    if not labels:
        yield ()
        return
    for i in range(1, len(labels)):
        for tail in matchings(labels[1:i]+labels[i+1:]):
            yield ((labels[0], labels[i]),)+tail


def assignments():
    one = F(96*64**2, 4*2)
    assert one == 49152 and 2*one == 98304
    cases = 0
    for j in range(1, 6):
        pairs = list(matchings(tuple(range(2*j))))
        assert len(set(pairs)) == len(pairs) == factorial(2*j)//(2**j*factorial(j))
        charges = Counter()
        for pattern in pairs:
            assert sorted(x for pair in pattern for x in pair) == list(range(2*j))
            for orientation in product((0, 1), repeat=j):
                plus = tuple(sorted(pair[o] for pair, o in zip(pattern, orientation)))
                charges[plus] += 1
                cases += 1
        assert len(charges) == comb(2*j, j)
        assert set(charges.values()) == {factorial(j)}
        assert sum(charges.values())*one**j == len(pairs)*98304**j
        # Distinct ordered cells prevent two different matchings being counted twice.
        if j <= 3:
            cells = set()
            for pattern in pairs:
                for chosen in permutations(range(4), j):
                    indices = [None]*(2*j)
                    for pair, cell in zip(pattern, chosen):
                        for x in pair:
                            indices[x] = cell
                    assert tuple(indices) not in cells
                    cells.add(tuple(indices))
            expected = {x for x in product(range(4), repeat=2*j)
                        if set(Counter(x).values()) == {2}}
            assert cells == expected
            assert len(cells) == len(pairs)*factorial(4)//factorial(4-j)
    return cases


def chord(x, y):
    # Squared circle chord from two rational stereographic parameters.
    # Only the first of the four torus axes varies.
    return min(F(1), 4*(x-y)**2/((1+x*x)*(1+y*y)))


def tree(n, distance):
    seen = {0}
    weight = F(1)
    while len(seen) < n:
        cost, j = min((distance(i, j), j) for i in seen for j in range(n) if j not in seen)
        weight *= cost
        seen.add(j)
    return weight


def geometry():
    cases = 0
    centers = tuple(F(i, 4) for i in (0, 1, 2, 3, 4, 6, 8))
    for j in range(1, 5):
        for points in combinations(centers, j):
            base = tree(j, lambda i, k: chord(points[i], points[k]))
            for eps in (F(1, 256), F(1, 1024)):
                for signs in product((-1, 1), repeat=j):
                    pairs = tuple((x+eps*t, x-eps*t/2) for x, t in zip(points, signs))
                    edges = [chord(a, b) for a, b in pairs]
                    cross = {(i, k): min(chord(x, y) for x in pairs[i] for y in pairs[k])
                             for i, k in combinations(range(j), 2)}
                    assert min(edges) > 0 and max(edges) < min(cross.values(), default=1)
                    collapsed = tree(j, lambda i, k: cross[min(i, k), max(i, k)])
                    labels = tuple(x for pair in pairs for x in pair)
                    total = tree(2*j, lambda i, k: chord(labels[i], labels[k]))
                    assert total == prod(edges)*collapsed
                    # A parameter shift eps moves a point by at most 2 eps.
                    # Clipping the squared distance gives a 2-Lipschitz response.
                    assert abs(collapsed-base) <= 8*eps*(j-1)
                    cases += 1
    return cases


def boxes():
    cases = 0
    for n in (4, 5, 7, 11):
        # By translation, fix one cell and count nearby partners exactly.
        for gap in range((n-1)//2+1):
            nearby = sum(max(min(x, n-x) for x in p) <= gap for p in product(range(n), repeat=4))
            assert nearby == (2*gap+1)**4
            for j in range(1, 9):
                total = n**(4*j)
                distinct = prod(n**4-i for i in range(j))
                assert total-distinct <= F(comb(j, 2), n**4)*nearby*total
                if gap == 0 and j == 2:
                    assert total-distinct == n**4
                cases += 1
    return cases


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Assertions are required")
    print("Exact oriented assignments, tree and box cases", assignments(), geometry(), boxes())
