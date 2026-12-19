"""Exact finite tests for kinetic commutators and path ordering."""
from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import comb
from random import Random

tests = Counter()


def check(kind, ok):
    if not ok:
        raise AssertionError(kind)
    tests[kind] += 1


# Homogeneous polynomials on R^4, stored by exponent tuple.
def combine(*args):
    out = Counter()
    for p in args:
        out.update(p)
    return {k: v for k, v in out.items() if v}


def scaled(p, c):
    return {k: v*c for k, v in p.items() if v*c}


def change(power, i, step):
    return power[:i]+(power[i]+step,)+power[i+1:]


def x(p, i):
    return {change(k, i, 1): v for k, v in p.items()}


def deriv(p, i):
    return {change(k, i, -1): k[i]*v for k, v in p.items() if k[i]}


def norm2(p):
    return combine(*(x(x(p, i), i) for i in range(4)))


def laplace(p):
    return combine(*(deriv(deriv(p, i), i) for i in range(4)))


def project(p, i, l, sign):
    low = scaled(deriv(p, i), F(1, 2*(l+1)))
    return combine(x(p, i), scaled(norm2(low), -1)) if sign == 1 else low


def harmonics():
    # Real part of (x0+i x1)^d (x2+i x3)^(l-d).
    for l in range(9):
        for d in range(l+1):
            p = {(d-i, i, l-d-j, j): (-1)**((i+j)//2)*comb(d, i)*comb(l-d, j)
                 for i in range(d+1) for j in range(l-d+1) if (i+j) % 2 == 0}
            check("harmonic", not laplace(p))
            for i, j in product(range(4), repeat=2):
                def branch(a, b, sign):
                    if not l and sign < 0:
                        return {}
                    f = project(p, b, l, sign)
                    check("intermediate harmonic", not laplace(f))
                    return project(f, a, l+sign, -sign)
                up, down = branch(i, j, 1), branch(i, j, -1)
                up2, down2 = branch(j, i, 1), branch(j, i, -1)
                total = combine(up, down)
                check("commuting", total == combine(up2, down2))
                lhs = scaled(combine(up, scaled(down2, -1)), l+1)
                rhs = combine(scaled(p, F(int(i == j), 2)), scaled(total, -1))
                check("diagonal cancellation", lhs == rhs)


def multiply(a, b):
    return tuple(tuple(sum(xx*yy for xx, yy in zip(row, col))
                       for col in zip(*b)) for row in a)


def minus(a, b):
    return tuple(tuple(x-y for x, y in zip(r, s)) for r, s in zip(a, b))


def tr(a):
    return sum(a[i][i] for i in range(len(a)))


def transpose(a):
    return tuple(zip(*a))


def ordering():
    # Independent link spaces. Matrices on one link deliberately do not commute.
    rng = Random(270)
    words = [(0, 0), (0, 1), (1, 0), (1, 1)]
    for length in range(1, 5):
        matrices = [{x: tuple(tuple(rng.randint(-4, 4) for _ in range(3))
                             for _ in range(3)) for x in words} for _ in range(length)]
        for _ in range(256):
            lines = [tuple(rng.randrange(2) for _ in range(length+1)) for _ in range(4)]
            factors = []
            direct = 1
            for i, m in enumerate(matrices):
                a, b, c, d = (m[v[i], v[i+1]] for v in lines)
                a, c = transpose(a), transpose(c)
                # One weighted matrix entry, no cyclic reordering.
                j, k = rng.randrange(3), rng.randrange(3)
                def read(y):
                    return multiply(multiply(a, y), d)[j][k]
                bc, cb = multiply(b, c), multiply(c, b)
                direct *= read(bc)
                factors.append((read(cb), read(minus(bc, cb))))
            expanded = Counter()
            for choices in product((0, 1), repeat=length):
                value = 1
                for table, selector in zip(factors, choices):
                    value *= table[selector]
                expanded[sum(choices)] += value
                check("interval count", sum(v == 0 and (not i or choices[i-1])
                       for i, v in enumerate(choices)) <= sum(choices)+1)
            check("ordered sum", sum(expanded.values()) == direct)


def labels():
    for l, s in product(range(100), range(1, 18)):
        values = range(abs(l-s), l+s+1, 2)
        check("product", sum(v+1 for v in values) == (s+1)*(l+1))
        if l >= 2*s:
            check("lower branch", min(values) == l-s and 2*(l-s+1) >= l+1)
        else:
            check("upper branch", max(values) == l+s <= 3*s)
        check("paired ends", all(v % 2 == 0 for v in range(abs(s-s), 2*s+1, 2)))
    for beta, l in product((4, 5, 8, 32, 256), range(64)):
        # Algebraic branch discrepancy with the adjacent recurrence imposed.
        r = F(beta, beta+2*l+3)
        inverse_lower = r+F(2*(l+1), beta)
        for x1, x2, y1 in product((-2, 0, 1), repeat=3):
            y2 = x1+x2-y1
            adj = inverse_lower*x1 + r*x2-r*y1-inverse_lower*y2
            check("recurrence cancellation", adj == F(2*(l+1), beta)*(x1-y2))


if __name__ == "__main__":
    harmonics()
    ordering()
    labels()
    print(dict(tests))
    print(sum(tests.values()), "exact checks passed")
