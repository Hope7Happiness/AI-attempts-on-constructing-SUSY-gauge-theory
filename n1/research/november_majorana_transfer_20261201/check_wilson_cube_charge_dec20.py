"""Thermal Wick order, tree separation and the split spin in the Gauss sum."""
from collections import Counter
from fractions import Fraction as F
from functools import lru_cache
from itertools import combinations, product
from math import comb
from random import Random

counts = Counter()


def check(label, value):
    if not value:
        raise AssertionError(label)
    counts[label] += 1


def frames():
    rng = Random(270)
    for b in range(1, 13):
        for _ in range(29):
            points = [rng.randint(-1, 1)*rng.randrange(1, 63)*(20*b)**rng.randrange(4)
                      for _ in range(b)]
            for i in range(b*b+1):
                length = 10*(20*b)**i
                if all(not length < abs(x-y) <= 20*b*length
                       for x, y in combinations(points, 2)):
                    break
            else:
                raise AssertionError("distance band")
            groups = []
            for x in sorted(points):
                if groups and x-groups[-1][-1] <= length:
                    groups[-1].append(x)
                else:
                    groups.append([x])
            check("tree cover", all(max(g)-min(g) <= b*length for g in groups))
            for g, h in combinations(groups, 2):
                check("disjoint cubes", max(g)+4*b*length < min(h)-4*b*length)


def vacuum(word):
    state, sign = 0, 1
    for slot, creation in reversed(word):
        bit = 1 << slot
        if bool(state & bit) == creation:
            return 0
        sign *= (-1)**((state & (bit-1)).bit_count())
        state ^= bit
    return sign if not state else 0


@lru_cache(None)
def contract(word):
    if not word:
        return 1
    slot, creation = word[0]
    if creation:
        return 0
    return sum((-1)**(j-1)*contract(word[1:j]+word[j+1:])
               for j in range(1, len(word)) if word[j] == (slot, True))


def fermions():
    modes = tuple(product(range(2), (False, True)))
    for size in range(8):
        for w in product(modes, repeat=size):
            check("signed contractions", vacuum(w) == contract(w))
    for i in range(3):
        entries = [[(int((j-k) % 3 == 1)-int((k-j) % 3 == 1))
                    *int(i != j and i != k) for k in range(3)] for j in range(3)]
        check("generator", sum(row[j] for j, row in enumerate(entries)) == 0 and
              all(entries[j][k] == -entries[k][j] for j, k in product(range(3), repeat=2)))


def symmetric():
    # Unnormalized symmetric vectors: one copy of each binary string.
    for k in range(1, 11):
        for p in range(1, k+1):
            diagonal = Counter()
            raising = Counter()
            for mask in range(2**k):
                j = mask.bit_count()
                local = (mask % 2**p).bit_count()
                diagonal[j] += 2*local-p
                raising[j] += p-local
            for j in range(k+1):
                check("diagonal compression", k*diagonal[j] == p*(2*j-k)*comb(k, j))
                check("raising compression", k*raising[j] == p*(k-j)*comb(k, j))
            check("Gauss term", F(p, k)*F(k*(k+2), 4) == F(p*(k+2), 4))


if __name__ == "__main__":
    frames()
    fermions()
    symmetric()
    print(dict(counts))
    print("PASS", sum(counts.values()))
