"""Exact finite tests for wilson_pairing_range_dec12.md, Python standard library."""
from fractions import Fraction as Q
from functools import lru_cache
from itertools import combinations, product

checks = 0


def check(condition):
    global checks
    if not condition:
        raise AssertionError("failed test %d" % (checks + 1))
    checks += 1


def add(p, q, factor=1):
    return [(p[i] if i < len(p) else 0) +
            factor * (q[i] if i < len(q) else 0)
            for i in range(max(len(p), len(q)))]


def mul(p, q):
    out = [0] * (len(p) + len(q) - 1)
    for i, u in enumerate(p):
        for j, v in enumerate(q):
            out[i+j] += u*v
    return out


def value(poly, x):
    result = 0
    for a in reversed(poly):
        result = result*x + a
    return result


def chebyshev(n):
    p, q = [1], [0, 1]
    for _ in range(1, n):
        p, q = q, add([0] + [2*a for a in q], p, -1)
    return q


for n in range(3, 38, 2):
    sign = (-1)**((n-1)//2)
    t = chebyshev(n)
    R = [Q(sign*a, n*16**j) for j, a in enumerate(t[1:])]
    check(R[0] == 1 and not any(R[1::2]))
    shell = [0]
    power = [1]
    for j in range(6):
        node = mul([-x for x in R[1:]], power)
        check(len(node)-1 <= (j+1)*(n-1)-1)
        shell = add(shell, node)
        power = mul(power, R)
        check(add([0]+shell, power) == [1]+[0]*(len(power)-1))
    for x in range(-64, 65):
        y = Q(x, 4)
        check(abs(y*value(R, y)) <= Q(16, n))
        if n*abs(y) >= 32:
            check(abs(value(R, y)) <= Q(1, 2))


@lru_cache(None)
def pairings(labels):
    if not labels:
        return ((),)
    return tuple(((labels[0], labels[j]),)+tail
                 for j in range(1, len(labels))
                 for tail in pairings(labels[1:j]+labels[j+1:]))


def distance(x, y):
    return min(min(abs(i-j), 7-abs(i-j)) for i in x for j in y)


def verify_rows(rows):
    n = len(rows)
    d = [[distance(i, j) for j in rows] for i in rows]
    optimum = min(sum(d[i][j] for i, j in matching)
                  for matching in pairings(tuple(range(n))))
    for sites in ((), (6,), (1, 5)):
        allrows = rows + tuple((x,) for x in sites for _ in range(2))
        ds = [[distance(i, j) for j in allrows] for i in allrows]
        for matching in pairings(tuple(range(len(allrows)))):
            check(sum(ds[i][j] for i, j in matching) >= optimum)
    return optimum


check(verify_rows(((0, 2, 4), (0,), (2,), (4,))) == 2)
for rows in product(((0,), (2,), (0, 4), (1, 2, 6)), repeat=4):
    verify_rows(rows)
verify_rows(((0,), (1,), (2, 6), (3,), (3,), (0, 2, 4)))


def pf(matrix, labels):
    if not labels:
        return Q(1)
    return sum((-1)**(j-1) * matrix[labels[0]][labels[j]] *
               pf(matrix, labels[1:j]+labels[j+1:])
               for j in range(1, len(labels)))


# Negative-exponent Berezin coefficient with diagonal two-slot blocks.
# Test site-pair restoration by its actual insertion signs, even at zeros.
for m in product((-2, 0, 1), repeat=3):
    lifted = (3, 4, 5)
    cov = [[Q(0) for j in range(6)] for i in range(6)]
    for j, x in enumerate(lifted):
        cov[2*j][2*j+1] = -Q(1, x)
        cov[2*j+1][2*j] = Q(1, x)
    for k in range(0, 7, 2):
        for rows in combinations(range(6), k):
            direct = Q(1)
            for j, x in enumerate(m):
                direct *= (x, 0, -1)[(2*j in rows)+(2*j+1 in rows)]
            derived = Q(0)
            for mask in range(8):
                factors = rows
                coef = Q(3*4*5)
                for j, x in enumerate(m):
                    if mask & (1 << j):
                        coef *= lifted[j]-x
                        factors += (2*j, 2*j+1)
                if len(set(factors)) == len(factors):
                    derived += coef*pf(cov, factors)
            check(direct == derived)
print("Wilson range and signed restoration:", checks, "exact checks passed")
