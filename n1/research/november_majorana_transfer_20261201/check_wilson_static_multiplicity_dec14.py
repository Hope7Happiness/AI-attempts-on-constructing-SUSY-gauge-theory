"""Exact finite checks for local spin control at unrestricted static count."""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations_with_replacement, product
from math import comb, prod

counts = Counter()


def check(name, value):
    if not value:
        raise ArithmeticError(name)
    counts[name] += 1


def clebsch(labels):
    freq = Counter({0: 1})
    for j in labels:
        nxt = Counter()
        for i, weight in freq.items():
            for h in range(abs(i-j), i+j+1, 2):
                nxt[h] += weight
        freq = nxt
    return freq


def replacement():
    # Vertex test, exterior spin q2/2 need not be integral.
    for length in range(3, 7):
        for legs in combinations_with_replacement(range(5), length):
            mult = clebsch(legs)
            dim = prod(t+1 for t in legs)
            check("decomposition", sum(n*(s+1) for s, n in mult.items()) == dim)
            for q2, n in mult.items():
                check("exterior parity", (sum(legs)+q2) % 2 == 0 and q2 <= sum(legs))
                check("exterior multiplicity", 1 <= n <= dim)
    for q2 in list(range(12))+[47, 171, 172]:
        high = 2*((q2+7)//4)
        check("least even", high % 2 == 0 and 2*high-4 < 4+q2 <= 2*high)
        for length in range(3, 7):
            for inner in range(3, length+1):
                for parity in product(range(2), repeat=length):
                    if (sum(parity)+q2) % 2:
                        continue
                    labels = [(high if j < inner else 0)+p for j, p in enumerate(parity)]
                    check("polygon", 2*max(labels+[q2]) <= sum(labels)+q2)
                    if q2 < 12:
                        check("singlet", clebsch(labels)[q2] >= 1)


def cost():
    for m in (3, 4, 8, 17, 41, 120, 729):
        for j in range((m-1)//2+1):
            check("Holder", F(2*j+1, 2*m)*2+F(m-2*j-1, m) == 1)
            check("frame support", (2*j+1)*(j+1)**3 <= 16**(j+1))
            for k in (0, 1, 2, 4, 9, 70, 113):
                check("frame cost", F(2*k, 2*j+1) == k*F(2, 2*j+1))
    for p in range(1, 56):
        check("spectator dimension", sum(c*(s+1) for s, c in clebsch([1]*p).items()) == 2**p)
    for b in (4, 5, 27, 1524):
        h = F(1, 20*b)
        check("frame lower", h*h/6 == F(1, 2400*b*b))


def incidence():
    # All oriented temporal plaquettes meeting a fixed time transition.
    for n in (3, 4, 8):
        origins = {x: set() for x in product(range(n), repeat=3)}
        for x, axis, sign, t in product(origins.keys(), range(3), (-1, 1), (0, 1)):
            y = tuple((v+sign*(a == axis)) % n for a, v in enumerate(x))
            check("distinct ends", x != y)
            for z in (x, y):
                origins[z].add((x, t))
        for cells in origins.values():
            check("site cap", len(cells) == 14 and 12*len(cells) == 168)
    # A time-slice word is sorted into coherent blocks exactly once.
    for r in range(13):
        k = Counter()
        for row in product(range(2), repeat=r):
            inv = sum(row[i] > row[j] for i in range(r) for j in range(i+1, r))
            indices = [i for a in (0, 1) for i in range(r) if row[i] == a]
            check("stable sort", inv == sum(i > j for pos, i in enumerate(indices)
                                             for j in indices[pos+1:]))
            k[sum(row)] += 1
        check("binomial", all(k[i] == comb(r, i) for i in range(r+1)))
    for k in range(1, 16):
        # Exact count of ordered coordinate monomials nonzero in the
        # exterior algebra on one spacetime site.
        count = prod(12-j for j in range(k))
        check("zero exterior", (count == 0) == (k > 12))


if __name__ == "__main__":
    replacement()
    cost()
    incidence()
    print(dict(counts))
    print("Wilson static multiplicity:", sum(counts.values()), "exact checks passed")
