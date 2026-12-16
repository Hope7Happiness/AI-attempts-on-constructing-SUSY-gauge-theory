"""Capacity and occupied-site checks in the adjoint overlap position law."""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations, permutations, product
from math import factorial, prod

checks = Counter()
base = F(4194304, 4782969)


def test(name, ok):
    if not ok:
        raise AssertionError(name)
    checks[name] += 1


def ratios():
    test("constant", F(8, 9)**8/F(2, 3)**2 == base > F(7, 8))
    for h in (2, 3, 5, 13):
        for q in range(1, 43):
            for n in range(q+1):
                s = F(n, q)
                # All powers in the ratio have been raised to q.
                R = (1-s/h)**(h*q-n)/(1-s)**(q-n)
                test("endpoints", 0 < R <= 1)
                if h == 3 and 3*n <= q:
                    test("log chord", R >= base**n)
                if not n:
                    continue
                T = s/(1-s/h)
                test("majorant minimum", T/(1+T/h) == s)
                major = (1+T/h)**(h*q)/T**n
                linear = 1
                if n < q:
                    t = s/(1-s)
                    test("linear minimum", t/(1+t) == s)
                    linear = (1+t)**q/t**n
                test("ratio", R*major == linear)
    for b in product(range(6), repeat=3):
        for x in (F(1, 11), F(3, 5), F(7), F(41, 13)):
            test("padding", prod(1+w*x for w in b) <= (1+sum(b)*x/3)**3)


def det(rows):
    d = len(rows)
    return sum((-1)**sum(i > j for i, j in combinations(p, 2)) *
               prod(row[j] for row, j in zip(rows, p))
               for p in permutations(range(d)))


def frame():
    # Twelve orthogonal bases, six of each kind, scaled by 1/sqrt(12).
    # Within each basis split the first three rows from the last row.
    # The doubled real frame has one quaternionic line per real row.
    I = [tuple(2*int(i == j) for j in range(4)) for i in range(4)]
    W = [tuple((-1)**((i & j).bit_count()) for j in range(4))
         for i in range(4)]
    for B in (I, W):
        for i, j in product(range(4), repeat=2):
            test("orthogonal", sum(a*b for a, b in zip(B[i], B[j]))
                 == 4*int(i == j))
    test("site spectrum", F(1, 12) <= F(203629, 2000000))
    # Distinct row types only, since repeated rows have zero determinant.
    law = Counter()
    denominator = (4*12)**4
    for rows in combinations(range(8), 4):
        weight = det([(I+W)[r] for r in rows])**2
        if not weight:
            continue
        for copies in product(range(6), repeat=4):
            sites = tuple(sorted(2*(6*(r//4)+c)+int(r % 4 == 3)
                                 for r, c in zip(rows, copies)))
            law[sites] += weight
    test("law", sum(law.values()) == denominator)
    counts = Counter()
    for sites, weight in law.items():
        test("site degree", max(Counter(sites).values()) <= 3)
        for i in sites:
            counts[i] += weight
    for i in range(24):
        test("site mean", F(counts[i], denominator) == F(1 if i % 2 else 3, 12))
    coarse = Counter()
    for sites, weight in law.items():
        coarse[tuple(sorted(i//6 for i in sites))] += weight
    for i in range(4):
        test("unit mean", sum(v*k.count(i) for k, v in coarse.items()) == denominator)
    for measure, size in ((coarse, 4), (law, 24)):
        current = measure.copy()
        for i in range(size):
            current = {k: v for k, v in current.items() if k.count(i) <= 1}
            test("truncation", 0 < sum(current.values()) < denominator)
        p = F(sum(current.values()), denominator)
        test("direct", p == F(sum(v for k, v in measure.items()
                                   if len(set(k)) == 4), denominator))
        if size == 4:
            test("coarse", p == F(factorial(4), 4**4) > F(1, 2)**4)
        else:
            test("distinct", 1 > p >= base**4)


if __name__ == "__main__":
    ratios()
    frame()
    print(dict(checks))
    print(sum(checks.values()), "exact checks passed")
