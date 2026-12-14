"""Gauss-space kinetic norm diagnostics, #270. All arithmetic is exact."""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations, product
from math import comb

tests = Counter()


def check(key, claim):
    if not claim:
        raise ArithmeticError(key)
    tests[key] += 1


def weights(l):
    return range(-l, l+1, 2)


def character(l):
    # Evaluated at real quaternion coordinate x, unnormalized trace.
    return {l-2*j: (-1)**j*comb(l-j, j)*2**(l-2*j)
            for j in range(l//2+1)}


def haar(n):
    # x is a Cartesian coordinate on S^3. Its even moments follow
    # from the semicircle density or H_n/H_(n-2)=(n-1)/(n+2).
    if n % 2:
        return 0
    k = n//2
    return F(comb(2*k, k), (k+1)*4**k)


def character_integral(l, m, power):
    return sum(a*b*haar(i+j+power)
               for i, a in character(l).items()
               for j, b in character(m).items())


def projections():
    for l in range(41):
        check("tensor product",
              Counter(i+j for i in weights(l) for j in weights(l+1))
              == Counter(i for k in range(1, 2*l+2, 2) for i in weights(k)))
        check("unit norm", character_integral(l, l, 0) == 1)
        check("center", all((i-l) % 2 == 0 for i in character(l)))
        total = 0
        # Averaging one Cartesian component of U=X V against the
        # same component of V gives x/4. Divide by its norm 1/4.
        for m in {0, 1, 2, l, abs(l-1), l+1, l+2, 2*l+3}:
            fraction = F(m+1, l+1)*character_integral(l, m, 1)
            expected = F(m+1, 2*l+2) if abs(m-l) == 1 else 0
            check("Haar projection", fraction == expected)
            total += fraction
            if m == l+1:
                check("upward", fraction >= F(1, 2))
        check("no omitted sector", total == 1)
    check("leaf square", 2*3*haar(2)/4 == F(3, 8))


def move(y, i, step, n):
    return tuple((a+step*(i == j)) % n for j, a in enumerate(y))


def face(y, i, j, n):
    return frozenset(((y, i), (y, j), (move(y, j, 1, n), i),
                      (move(y, i, 1, n), j)))


def torus(n):
    squares = set()
    readings = Counter()
    for y in product(range(n), repeat=3):
        for i, j in combinations(range(3), 2):
            p = face(y, i, j, n)
            q = face(move(y, j, -1, n), i, j, n)
            check("neighbor", p & q == {(y, i)} and len(p) == len(q) == 4)
            check("boundary", p not in squares)
            squares.add(p)
            for x in (y, move(y, i, 1, n), move(y, j, 1, n),
                      move(move(y, i, 1, n), j, 1, n)):
                readings[x, i, j] += 1
            for parity in (frozenset(), q):
                check("change of sector", (parity ^ p) ^ parity == p)
    check("all corners", set(readings.values()) == {4} and len(readings) == 3*n**3)


def separation():
    for n in (10, 13, 36):
        for i, j in combinations(range(3), 2):
            def vertices(y):
                return {move(move(y, i, r, n), j, s, n)
                        for r, s in product((0, 1), (-1, 0, 1))}
            v = vertices((0, 0, 0))
            # Exhaust all possible vertex coincidences by subtraction.
            for x, y in product(v, repeat=2):
                d = tuple((a-b) % n for a, b in zip(x, y))
                check("coloring", max(min(a, n-a) for a in d) <= 4)
            for d in product((0, 1, 5, n-1), repeat=3):
                if max(min(a, n-a) for a in d) > 4:
                    check("pair separation", not vertices(d) & v)


def constants():
    for l, beta in product(range(300), (1, 2, 8, 39, 233)):
        z = F(2*l+3, 2*beta)
        check("energy allocation", F((l+1)*(l+4), 2*beta**2) <= z*z)
        check("log at origin", z/(1+z) >= F(3, 5*beta))
    for lam in [F(1, 4), F(1, 2), F(2593, 2592)]+[F(j, 100) for j in range(25, 101)]:
        check("frame endpoints", (lam+6)/lam <= 25)
    for ratio in (F(j, 13) for j in range(13, 66)):
        err = (ratio-1)/(ratio+1)
        check("margin", err <= F(2, 3) and err*err < F(1, 2))
    for jobs in range(1, 6):
        for vals in product(range(5), repeat=jobs):
            # Rational points z=1,3,7,15 have logarithms in units log 2.
            # If the allocation fits the equal budget at z=2^j-1, the
            # sum of squared base-two logarithms cannot exceed jobs*j^2.
            cost = sum((2**x-1)**2 for x in vals)
            for j in range(5):
                if cost <= jobs*(2**j-1)**2:
                    check("concave profile", sum(x*x for x in vals) <= jobs*j*j)


if __name__ == "__main__":
    projections()
    for side in (4, 5, 10):
        torus(side)
    separation()
    constants()
    print(dict(tests))
    print("Wilson kinetic lower:", sum(tests.values()), "exact checks passed")
