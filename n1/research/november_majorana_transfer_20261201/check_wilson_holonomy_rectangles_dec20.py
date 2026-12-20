"""Rational tests of distant cuts, signed trace moments and energy constants."""
from fractions import Fraction as Q
from itertools import combinations_with_replacement, product
from collections import Counter
from random import Random

counts = Counter()


def check(name, valid):
    if not valid:
        raise ArithmeticError((name, counts[name]))
    counts[name] += 1


def cut(N, slots):
    # Doubled coordinates give the actual gap and its opposite gap or site.
    n = len(slots)
    def far(g, x):
        t = (2*x - g) % N
        return min(t, N-t)*5*(1+n) >= N
    for x in set(slots):
        excluded = sum(not far(g, x) for g in range(1, 2*N, 2))
        check("excluded", 10*(n+1)*(excluded-4) <= 4*N)
    choice = next((g for g in range(1, 2*N, 2) if all(far(g, x) for x in slots)), None)
    check("exists", choice is not None)
    half = [[x for x in slots if ((2*x-choice) % (2*N) < N) == first]
            for first in (False, True)]
    for group in half:
        for x, y in product(group, repeat=2):
            t = (x+y-choice) % N
            check("mirror distance", min(t, N-t)*5*(1+n) >= N)
    for x, y in product(*half):
        t = (x-y) % N
        check("split distance", min(t, N-t)*5*(1+n) >= N)
    check("slot count", sum(2*len(group) for group in half) == 2*n)


def moments():
    # Orthogonal rational embedding with a nontrivial final projection.
    p = [[Q(1)-Q(2*i*j, 14) if i == j else -Q(2*i*j, 14)
          for j in (1, 2)] for i in (1, 2, 3)]
    for i, j in product(range(2), repeat=2):
        check("isometry", sum(row[i]*row[j] for row in p) == int(i == j))
    for inp, out in product([(2, 5), (8, 3), (1, 1)], [(1, 2, 3), (7, 5, 4), (1, 1, 1)]):
        for N in (3, 5, 6, 8, 12, 15):
            z, zs = sum(x**N for x in inp), sum(x**N for x in out)
            full = sum(x**N * sum(v*v for v in row) for x, row in zip(out, p))
            check("strict projection", 0 < full < zs)
            vals = []
            for d in range(N+1):
                direct = sum(y**(N-d)*x**d * v*v for x, row in zip(out, p)
                             for y, v in zip(inp, row))/z
                prob = sum(Q(y**N, z)*Q(x, y)**d*v*v for x, row in zip(out, p)
                           for y, v in zip(inp, row))
                check("moment", direct == prob > 0)
                check("interpolation", direct**N <= (full/z)**d <= Q(zs, z)**d)
                vals.append(direct)
            check("endpoints", vals[0] == 1 and vals[-1] == full/z)
            for i in range(1, N):
                check("log convex", vals[i]**2 <= vals[i-1]*vals[i+1])


def casimir(s):
    return Q(s*(s+2), 4)


def energies():
    for s in range(35):
        c = casimir(s)
        for origin in (Q(1, 4), Q(5, 18), Q(31, 120)):
            for g in (origin, origin - Q(1, 6), Q(1, 53)):
                energies = []
                for j in range(0, 2*s+1, 2):
                    dot = (casimir(j)-2*c)/2
                    energy = 4*origin*c+4*g*dot
                    check("spectrum", energy == 4*c*(origin-g)+2*g*casimir(j))
                    energies.append(energy)
                check("minimum", min(energies) == energies[0] and len(set(energies)) == s+1)
                if origin-g == Q(1, 6):
                    check("adjacent", energies[0] == Q(s*(s+2), 6))
        check("dimension", sum(j+1 for j in range(0, 2*s+1, 2)) == (s+1)**2)
    check("fundamental", 2*casimir(1)/3 == Q(1, 2))
    check("adjoint", 2*casimir(2)/3 == Q(4, 3))
    for n in range(1, 513):
        check("clock", Q(4, n) == Q(12, 3*n))


if __name__ == "__main__":
    for side in range(5, 15):
        for size in range(5):
            for points in combinations_with_replacement(range(side), size):
                cut(side, points)
    rng = Random(270)
    for side in (45, 46, 81, 256, 729, 1000):
        for size in range(1, 21):
            cut(side, [rng.randrange(side) for _ in range(size)])
    moments()
    energies()
    print(dict(counts))
    print("PASS", sum(counts.values()), "exact assertions")
