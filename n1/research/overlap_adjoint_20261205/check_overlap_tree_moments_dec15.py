"""Exact checks for physical averaging and the inverse spanning-tree weight."""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations, permutations, product
from math import factorial, prod

checks = Counter()


def check(label, ok):
    if not ok:
        raise AssertionError(label)
    checks[label] += 1


def lists():
    for n in range(1, 6):
        for k in range(n+1):
            total = sum(prod(I) for I in permutations(range(1, n+1), k))
            subset = sum(prod(I) for I in combinations(range(1, n+1), k))
            check("ordering", total == factorial(k)*subset)
        for b in (3, 9, 27):
            c = F(b-1, 2*b)
            x = F(2, b+1)
            check("mass", x/(1-x) == 1/(b*c))
            check("scalar", (c/(1-x))**n == F(b+1, 2*b)**n)
            # A diagonal kernel factor vanishes on the first n0 lines.
            for n0 in range(n+1):
                t = 1/(b*c)
                raw = c**n*prod(t+int(i >= n0) for i in range(n))
                centered = sum(x**len(I) for k in range(n+1)
                               for I in combinations(range(n), k) if I == tuple(range(n0)))
                check("selection", raw == F(b+1, 2*b)**n * centered)


def transport():
    rows = [(1, 2, 2), (2, 1, -2), (2, -2, 1)]
    for i, j in product(range(3), repeat=2):
        check("orthogonal", sum(x*y for x, y in zip(rows[i], rows[j])) == 9*int(i == j))
    for k in range(1, 6):
        for b in (3, 9):
            entries = [(prod(F(rows[i % 3][a], 3*b*b) for i, a in enumerate(J)),
                        prod(i+1+a for i, a in enumerate(J)))
                       for J in product(range(3), repeat=k)]
            check("cell", sum(x*x for x, _ in entries) == F(1, b**(4*k)))
            check("color", sum(abs(x*y) for x, y in entries)**2 <=
                  F(sum(y*y for _, y in entries), b**(4*k)))


def trees(n):
    pairs = list(combinations(range(n), 2))
    out = []
    for T in combinations(pairs, n-1):
        seen = {0}
        for _ in range(n-1):
            for i, j in T:
                if i in seen or j in seen:
                    seen.update((i, j))
        if len(seen) == n:
            out.append(T)
    check("trees", len(out) == n**(n-2))
    return pairs, out


def inverse():
    # Dyadic monotone rational weights t^4*(1+j/2)^2 for t=2^(-j).
    # The spatial sets are an exact finite product with equal point mass.
    for n in (2, 3, 4, 5):
        pairs, T = trees(n)
        for mesh in (2, 3):
            weights = [F((2+j)**2, 4*16**j) for j in range(mesh+1)]
            check("mesh", all(x > y > 0 for x, y in zip(weights, weights[1:])))
            for x in product(range(3), repeat=n):
                index = {e: max(0, mesh-abs(x[e[0]]-x[e[1]])) for e in pairs}
                edge = max(index, key=index.get)
                values = {t: prod(weights[index[e]] for e in t) for t in T}
                best = min(values.values())
                check("exchange", best == min(v for t, v in values.items() if edge in t))
                check("inverse", 1/best <= sum(1/v for t, v in values.items() if edge in t))
                check("contacts", best <= weights[mesh]**(n-len(set(x))))
    for j in range(64):
        # log(2) >= 1/2 suffices for this one-sided series bound.
        z = F(16*4, (2+j)**2)
        check("tail", z <= 64*(F(1, j+1)-F(1, j+2)))
    for j in range(4, 21):
        b = 3**j
        for m in range(j):
            length = 2**m
            if 16*length <= b:
                check("borderline", F(length**4, b**4)*F(32*b, 8*length)**4 == 256)


if __name__ == "__main__":
    lists()
    transport()
    inverse()
    print(dict(checks))
    print(sum(checks.values()), "exact checks passed")
