"""Finite exact diagnostics for overlap_chiral_points_dec15.md."""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations_with_replacement, product
from math import prod

counts = Counter()


def check(key, flag):
    if not flag:
        raise AssertionError(key)
    counts[key] += 1


def segments():
    # Radial law to the facet, translated simplex volumes.
    grid = [F(i, 16) for i in range(17)]
    for ell in range(1, 10):
        m = sum(b**ell - a**ell for a, b in zip(grid, grid[1:]))
        check("volume", m == 1)
        for a, b in combinations_with_replacement(grid, 2):
            mass = b**ell - a**ell
            check("radial", 0 <= mass <= ell*(b-a))
    for dim in (2, 4, 6, 12, 30):
        for n in (32, 96, 288, 864):
            check("union", n**(4*dim)*F(1, n**(4*dim+4)) == F(1, n**4))
    # Disk Blaschke factors with real roots and rational test points.
    # Absolute value R |x-a| / |R^2-a x| on [-1,1], 2 <= R <= 3.
    for r in (F(2), F(5, 2), F(3)):
        for i in range(-15, 16):
            a = r*i/16
            for x in grid:
                val = r*abs(x-a)/abs(r*r-a*x)
                check("distance", abs(x-a)/4 <= val <= 1)
                check("zero", (val == 0) == (a == x))


def costs():
    D = F(27, 100)
    q = F(103, 100)
    event = F(51, 50)
    tail = F(99, 100)
    pressure = F(221, 220)
    for exponent in (4*D, 2-D, q, q+1, 6-1, 6-q-F(1, 5)):
        check("absorption", exponent > event > pressure > tail)
    check("fourth", 4*D == F(27, 25))
    check("rate", pressure-1 == F(1, 220))
    # Singular values are powers of 2. Only log ratios occur.
    for d in (2, 4, 6):
        for power in (2, 5, 7):
            for vals in combinations_with_replacement(range(9), 4):
                clipped = -d*power - sum(min(i, power) for i in vals)
                loss = sum(max(0, i-power) for i in vals)
                check("clipping", -sum(vals)+loss == clipped+d*power)
                for i in vals:
                    a, u, t = F(1, 2**i), F(1, 2**power), F(1, 2**(2*power))
                    check("imaginary", max(u, a)**2 <= (a*a+t*t) *
                          ((u/t)**2 if a < u else 1))


def weighted():
    # The bad points for the individual lists can cover the whole grid.
    # Test Markov on weighted excess, including boundary simplex points.
    for m in (4, 7, 13):
        rows = [[m if i == j else (i-j) % 3 - 2
                 for j in range(m)] for i in range(m)]
        check("exceptional", all(max(row) > 2 for row in rows))
        for step, size in product(range(1, m+1), range(1, 6)):
            w = [F(0)]*m
            for i in range(size):
                w[(i*step) % m] += F(1, size)
            check("simplex", sum(w) == 1)
            logs = []
            for row in rows:
                excess = sum(b*max(x, 0) for b, x in zip(w, row))
                value = sum(b*x for b, x in zip(w, row))
                logs.append(value)
                check("geometric", max(0, value) <= excess)
            check("half", 2*sum(x > 2 for x in logs) <= m)


def entropy():
    # On two common atoms the losses in units log 2 are (0,2a),
    # (2b,0), (0,0). Two other atoms have disjoint support.
    # Minimize the sum of the tilted masses with a,b fixed.
    # At optimum their ratio is a/b. Choose the base weights so
    # that the minimizing mixture puts 1/2 on each active column.
    for a, b in product(range(1, 10), repeat=2):
        base = [a*2**b, b*2**a, a, b]
        losses = [(0, 2*a, 0, None), (2*b, 0, None, 0),
                  (0, 0, 0, 0)]
        common = [i for i in range(4) if all(col[i] is not None for col in losses)]
        check("support", common == [0, 1])
        means = [(x+y)//2 for x, y in zip(*[c[:2] for c in losses[:2]])]
        star = [F(base[i], 2**means[i]) for i in common]
        check("tilt", star == [a, b])
        J = sum(star)
        E = sum(x*h for x, h in zip(star, means))/J
        for j, col in enumerate(losses):
            Z = sum(F(p, 2**h) for p, h in zip(base, col) if h is not None)
            vertex = sum(F(base[i], 2**col[i]) for i in common)
            check("vertex", J <= vertex < Z <= sum(base))
            Ei = sum(star[i]*col[i] for i in common)/J
            check("direction", (Ei == E) if j < 2 else (Ei < E))
            # Exponentiate the entropy identity at integer multiplier a+b.
            raw = prod((star[i]*Z*2**col[i]/(J*base[i]))**int(star[i])
                       for i in common)
            check("relative", raw == (Z/J)**int(J)*F(2)**int(J*(Ei-E)))
            check("entropy", 1 <= raw <= (sum(base)/J)**int(J))
        # Any convex weights with integral losses on both atoms.
        for i in range(2*a+1):
            for j in range(2*b+1):
                if F(i, 2*a)+F(j, 2*b) <= 1:
                    check("minimum", F(base[0], 2**j)+F(base[1], 2**i) >= J)


if __name__ == "__main__":
    segments()
    costs()
    weighted()
    entropy()
    print(dict(counts))
    print(sum(counts.values()), "exact checks passed")
