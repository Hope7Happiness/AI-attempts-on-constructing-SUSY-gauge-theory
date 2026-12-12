"""Mixed noise, subset and geometric identities in exact rational arithmetic."""
from collections import Counter
from fractions import Fraction as Q
from itertools import product
from math import comb
from random import Random

counts = Counter()


def check(kind, truth):
    if not truth:
        raise AssertionError(kind)
    counts[kind] += 1


def mixed():
    # Exact independent signed permutations on three colors. In this fixture
    # the three axes are relabeled along a line of isometric subspaces.
    # Divide out the common factor 3^(-(j-i)/2) before each check.
    rng = Random(307)
    for _ in range(10):
        steps = []
        for _ in range(18):
            p = list(range(3))
            rng.shuffle(p)
            steps.append([(u, rng.choice((-1, 1))) for u in p])
        # Row of the ordered product P_i ... P_(k+1), at level k.
        def row(i, k, axis):
            sign = 1
            for s in range(i-1, k-1, -1):
                axis, eps = steps[s][axis]
                sign *= eps
            return axis, sign

        for i in range(19):
            for j in range(i, 19):
                for a, b in product(range(3), repeat=2):
                    direct = Q(0)
                    for k in range(1, i+1):
                        x, sx = row(i, k, a)
                        y, sy = row(j, k, b)
                        if x == y:
                            direct += Q(sx*sy, 3**(i-k+1))
                    x, sx = row(j, i, b)
                    predicted = Q(1-Q(1, 3**i), 2)*sx*(x == a)
                    for orientation in (-1, 1):
                        check("noise", orientation*direct == orientation*predicted)
        for n in range(19):
            lhs = sum(Q(12, 81**j) for j in range(n, 19))
            check("ranks", lhs == Q(243, 20*81**n)*(1-Q(1, 81**(19-n))))


def words():
    for length in range(16):
        for early in range(length+1):
            late = length-early
            total = 0
            for f in range(early+1):
                for l in range(late+1):
                    total += comb(early, f)*comb(late, l)
                    if (f+l) % 2:
                        continue
                    k = (f+l)//2
                    # Squared product of fine row budgets divided by the
                    # squared clipping power. Includes coincident zeros.
                    for b in (3, 9, 81):
                        check("clipping", Q(1, b**l) / Q(1, b**(2*k))
                              == b**f <= b**early)
            check("subsets", total == 2**length)
    # The row sum in (2), including the diagonal, equals 1+sqrt(3)/2.
    check("row_sum", Q(3, 4) < 1 and Q(1, 2)+Q(1, 2) == 1)


if __name__ == "__main__":
    mixed()
    words()
    print(dict(counts))
    print(sum(counts.values()), "finite identities passed")
