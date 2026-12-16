"""Rational compression and tree tests for pair_growth.md."""
from fractions import Fraction as F
from itertools import combinations
from math import prod
from random import Random


def matrix(n, f):
    return [[F(f(i, j)) for j in range(n)] for i in range(n)]


def diff(a, b):
    return [[x-y for x, y in zip(u, v)] for u, v in zip(a, b)]


def scale(t, a):
    return [[t*x for x in row] for row in a]


def mul(a, *rest):
    for b in rest:
        a = [[sum(x*y for x, y in zip(u, v)) for v in zip(*b)] for u in a]
    return a


def inverse(a):
    n = len(a)
    work = [row[:] + [F(i == j) for j in range(n)] for i, row in enumerate(a)]
    # The symmetric part is strictly positive for every tested matrix.
    for i in range(n):
        work[i] = [x/work[i][i] for x in work[i]]
        for j in range(n):
            if j != i:
                work[j] = [x-work[j][i]*y for x, y in zip(work[j], work[i])]
    return [row[n:] for row in work]


def bracket(q, a):
    return diff(mul(q, a), mul(a, q))


def squared(a):
    return sum(x*x for row in a for x in row)


def matrices():
    rng = Random(261216)
    cases = 0
    for n in (4, 6, 8):
        eye = matrix(n, lambda i, j: i == j)
        for _ in range(7):
            r = matrix(n, lambda i, j: rng.randrange(-6, 7) if i < n//2 <= j else 0)
            k = matrix(n, lambda i, j: r[i][j]-r[j][i])
            k[0][-1], k[-1][0] = F(2**30), -F(2**30)
            d = inverse(diff(eye, scale(-1, k)))
            keep = [rng.randrange(2) for _ in range(n//2)]*2
            q = matrix(n, lambda i, j: keep[i]*(i == j))
            b = mul(q, k, q)
            corr = matrix(n, lambda i, j: (i == 0 and j == n-1) -
                          (j == 0 and i == n-1))
            ell = diff(b, mul(q, corr, q))
            u = matrix(n, lambda i, j: (i == j)*(-1)**(i//2))
            for m in (F(1, 2), F(1, 17), F(1, 800)):
                ri, rb, rl = [inverse(diff(eye, scale(-m, z))) for z in (k, b, ell)]
                km, bm, lm = mul(k, ri), mul(b, rb), mul(ell, rl)
                inv_dm = inverse(diff(d, scale(-m, diff(eye, d))))
                assert km == scale(1/(1-m), diff(inv_dm, eye))
                assert bracket(q, km) == scale(-1, mul(inv_dm, bracket(q, d), inv_dm))
                assert diff(bm, mul(q, km, q)) == scale(
                    m, mul(rb, q, k, diff(eye, q), km, q))
                assert diff(lm, bm) == mul(rl, diff(ell, b), rb)
                assert bracket(u, lm) == mul(rl, bracket(u, ell), rl)
                assert squared(bracket(u, lm)) <= squared(bracket(u, ell))
                cases += 1
    return cases


def tree(sites, n):
    if not sites:
        return F(1)
    # Prim on the clipped circle metric. The proof uses only the triangle inequality.
    used = {sites[0]}
    costs = []
    while len(used) < len(sites):
        t, v = min((min(F(1), F(4*min(abs(a-b), n-abs(a-b)), n)), b)
                   for a in used for b in sites if b not in used)
        costs.append(t*t)
        used.add(v)
    return prod(costs)


def geometry():
    cases = 0
    n = 13
    delta = F(4, n)
    # No old site is closer than delta to either distinct new site.
    for size in (0, 2, 4):
        for sites in combinations(range(n), size+2):
            total = tree(sites, n)
            for pair in combinations(sites, 2):
                old = tuple(x for x in sites if x not in pair)
                assert total >= F(1, 4**(2*(size+2))) * delta**4 * tree(pair, n)*tree(old, n)
                cases += 1
    return cases


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError("Assertions required")
    print("Exact compression and geometry cases", matrices(), geometry())
