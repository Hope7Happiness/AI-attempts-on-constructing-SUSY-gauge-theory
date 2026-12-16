"""Exact finite tests for the graded Wilson estimates. Standard library only."""
from collections import Counter
from fractions import Fraction
from itertools import combinations, permutations, product
from math import prod, isqrt
from random import Random

rng = Random(26_121_602)
counts = Counter()


def check(name, truth):
    if not truth:
        raise AssertionError(name)
    counts[name] += 1


def sub(a, rows, cols):
    return [[a[i][j] for j in cols] for i in rows]


def pf(a):
    if not a:
        return 1
    return sum((-1)**(j + 1) * a[0][j] *
               pf(sub(a, rest, rest))
               for j in range(1, len(a))
               for rest in [[i for i in range(1, len(a)) if i != j]])


def det(a):
    if not a:
        return 1
    cols = list(range(len(a)))
    return sum((-1)**j * a[0][j] *
               det(sub(a, cols[1:], cols[:j] + cols[j+1:]))
               for j in cols if a[0][j])


def balanced():
    for h in range(6):
        n = 2*h
        for _ in range(8):
            b = [[rng.randrange(-4, 5) for _ in range(n)] for _ in range(n)]
            a = [[b[i][j] - b[j][i] for j in range(n)] for i in range(n)]
            acc = 0
            for rows in combinations(range(n), h):
                cols = [j for j in range(n) if j not in rows]
                sign = (-1)**sum(i > j for i in rows for j in cols)
                acc += sign * det(sub(a, rows, cols))
            check("balanced Pfaffian", pf(a) * (2**h) ==
                  (-1)**(h*(h-1)//2) * acc)


def torus_distance(x, y):
    shifts = [min(abs(i-j), 24-abs(i-j)) for i, j in zip(x, y)]
    s = sum(a*a for a in shifts)
    if isqrt(s)**2 != s:
        raise AssertionError("nonintegral distance in exact test")
    return isqrt(s)


def transport():
    # All corner distances are exact, including torus wraps.
    points = list(product([0, 21], [1, 21], [0], [3]))
    costs = {(x, y): torus_distance(x, y) for x in points for y in points}
    sets = [p for j in range(1, 4) for p in combinations(points, j)]
    for n in range(1, 7):
        for _ in range(40):
            left, right = [[rng.choice(sets) for _ in range(n)] for _ in range(2)]
            c = [[min(costs[x, y] for x in X for y in Y) for Y in right] for X in left]
            best, order = min((sum(c[i][p[i]] for i in range(n)), p)
                              for p in permutations(range(n)))
            c = [[row[j] for j in order] for row in c]
            right = [right[j] for j in order]
            v = [0]*n
            for step in range(n):
                v = [min(v[i], min(v[j]+c[i][j]-c[i][i] for j in range(n)))
                     for i in range(n)]
            psi = {x: min(costs[x, y]+v[j] for j in range(n) for y in right[j])
                   for x in points}
            for x, y in costs:
                check("Euclidean Lipschitz", psi[x]-psi[y] <= costs[x, y])
            for i in range(n):
                for j in range(n):
                    check("dual constraints", v[i]-v[j] <= c[i][j]-c[i][i])
            value = sum(min(psi[x] for x in left[i])-max(psi[y] for y in right[i])
                        for i in range(n))
            check("attained assignment", best == value)


def saturation():
    # Full four-slot fine skew form and arbitrary integer row maps.
    # The block Pfaffian gives the original complementary coefficients at zero.
    for z in [-1, 0, 1, 2]:
        p, q = 1-z, 2-z
        a = [[0, p, 0, 0], [-p, 0, 0, 0], [0, 0, 0, q], [0, 0, -q, 0]]
        for _ in range(5):
            F = [[rng.randrange(-2, 3) for _ in range(4)] for _ in range(5)]
            for i in range(4):
                F[i][i] += 12  # Invertible leading matrix.
            for size in [0, 2, 4]:
                for I in combinations(range(5), size):
                    block = [a[j]+[F[i][j] for i in I] for j in range(4)]
                    block += [[-aij for aij in F[i]]+[0]*size for i in I]
                    if size == 4:
                        expected = det(sub(F, I, range(4)))
                    elif size == 2:
                        expected = -(q*det(sub(F, I, [0, 1])) + p*det(sub(F, I, [2, 3])))
                    else:
                        expected = p*q
                    check("saturated coefficients", pf(block) == expected)
                    if p*q == 0 and I == (0, 1, 2, 3):
                        check("nonzero at kernel", expected != 0)


def gram():
    # Strictly integral contractions scaled by 1/16 and diagonal source maps.
    # A skew matrix has spectral norm no larger than the maximum absolute row sum.
    for n in range(2, 7):
        for _ in range(6):
            A = [[rng.randrange(-1, 2) for _ in range(n)] for _ in range(n)]
            f = [rng.randrange(0, 5) for i in range(n)]
            W = [[Fraction((A[i][j]-A[j][i])*f[i]*f[j], 16) for j in range(n)]
                 for i in range(n)]
            dims = [list(combinations(range(n), k)) for k in range(n+1)]
            sums = [sum(det(sub(W, I, J))**2 for I in sets for J in sets)
                    for sets in dims]
            poly = [sum(prod(f[i]**4 for i in I) for I in sets) for sets in dims]
            for i, val in enumerate(sums):
                check("exterior fourth powers", val <= poly[i])
            Pf = [sum(pf(sub(W, I, I))**2 for I in sets) if k % 2 == 0 else 0
                  for k, sets in enumerate(dims)]
            for t in [Fraction(1, 4), 1, 2, 9]:
                norm2 = sum(t**k*p for k, p in enumerate(Pf))
                check("determinant identity",
                      norm2**2 == sum(t**(2*k)*p for k, p in enumerate(sums)))
                check("nonempty estimate",
                      (norm2-1)**2 <= sum(t**(2*k)*poly[k] for k in range(2, n+1)))


def clifford():
    # The complex values are Gaussian integers of exactly represented small size.
    sigmas = [[[0, 1], [1, 0]], [[0, -1j], [1j, 0]], [[1, 0], [0, -1]]]
    gammas = [[[int(i == j)*(1 if i < 2 else -1) for j in range(4)]
               for i in range(4)]]
    for s in sigmas:
        gammas.append([[(1j if i < 2 else -1j) * s[i % 2][j % 2]
                        if (i < 2) != (j < 2) else 0 for j in range(4)]
                       for i in range(4)])
    for v in product(range(-2, 3), repeat=4):
        z = [[sum(v[k]*gammas[k][i][j] for k in range(4)) for j in range(4)]
             for i in range(4)]
        for i in range(4):
            for j in range(4):
                check("Clifford tilt", sum(z[i][k]*z[k][j] for k in range(4))
                      == (i == j)*sum(s*s for s in v))


def scales():
    # Powers of epsilon; all three remainders must be positive.
    g = Fraction(17, 2)
    check("powers", 2*g-2-1 == 14)
    check("powers", g-1 == Fraction(15, 2))
    check("powers", g-1-5 == Fraction(5, 2))
    check("powers", (1+2*g)/(2*g) == Fraction(18, 17))
    for k in range(1, 21):
        check("block sum", sum(Fraction(1, 3**(6*j)) for j in range(k)) ==
              (1-Fraction(1, 3**(6*k)))/(1-Fraction(1, 3**6)))


if __name__ == "__main__":
    for run in (balanced, transport, saturation, gram, clifford, scales):
        run()
    print(dict(counts))
    print(sum(counts.values()), "checks passed")

