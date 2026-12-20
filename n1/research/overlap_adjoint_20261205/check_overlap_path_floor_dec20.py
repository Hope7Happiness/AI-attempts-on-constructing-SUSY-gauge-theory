"""Rational block, floor and update tests. No sampling of the original law."""
from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import prod

counts = Counter()


def check(key, ok):
    if not ok:
        raise AssertionError(key)
    counts[key] += 1


def mm(a, b):
    return tuple(tuple(sum(x*y for x, y in zip(row, col)) for col in zip(*b)) for row in a)


def block():
    for a, b, c, d in product((-17, -1, 0, 11, 17), (-1, 0, 1), (-1, 0, 1), (-15, 16, 25)):
        h, k, l, t = [F(v, 32) for v in (a, b, c, d)]
        s = h-k*l/t
        check("schur", mm(mm(((1, k/t), (0, 1)), ((s, 0), (0, t))),
                          ((1, 0), (l/t, 1))) == ((h, k), (l, t)))
        check("small", abs(s) <= F(17, 32)+F(1, 480) < 1)
        check("inverse", max(abs(k/t), abs(l/t))+1 <= F(16, 15))
        check("det", h*t-k*l == s*t)
        check("threshold", F(1, 8)*F(16, 15)**2 < abs(t))


def floors():
    for r in (1, 3, 9, 81):
        u = F(1, 8*r)
        vals = (F(0), u/2, u, 3*u, F(1))
        for p in product(vals, repeat=3):
            old = F(0)
            for m in (F(0), u/2, u, 3*u, F(1)):
                squares = [v*v+(1-v*v)*m*m for v in p]
                ratio = prod(squares)/prod(max(u*u, v) for v in squares)
                check("mass", old <= ratio <= 1)
                check("zero", (ratio == 0) == (m == 0 and 0 in p))
                old = ratio
            for eps in (F(1, 27), F(1, 243)):
                check("shift", prod(max(u, t+eps) for t in p) <=
                      prod(max(u, t) for t in p)*(1+eps/u)**3)
        for j in range(1, 17):
            h = F(j, 16*r)
            check("free", 1+1/(r*h) <= 2/(r*h))
            check("integrate", (h**4-(h-F(1, 16*r))**4)/4 > 0)
        check("integral", sum(((F(j, 16*r))**4-F(j-1, 16*r)**4)/4
                              for j in range(1, 17)) == F(1, 4*r**4))


def update():
    for r in (1, 3, 9):
        u = F(1, 8*r)
        for a, b in product((0, u/2, 2*u, F(1)), repeat=2):
            for x, y, v, w in product((-1, 0, 1), repeat=4):
                eps = F(1, 64*r)
                raw = ((a+eps*x*v, eps*x*w), (eps*y*v, b+eps*y*w))
                e, f = max(u, a), max(u, b)
                fac = ((a/e+eps*x*v/e, eps*x*w/e), (eps*y*v/f, b/f+eps*y*w/f))
                check("factor", mm(((e, 0), (0, f)), fac) == raw)
                det = raw[0][0]*raw[1][1]-raw[1][0]*raw[0][1]
                check("rank_one", abs(det) <= e*f*(1+2*eps/u))
                check("saturation", det == a*b+eps*(a*y*w+b*x*v))


if __name__ == "__main__":
    block()
    floors()
    update()
    print(dict(sorted(counts.items())), "total", sum(counts.values()))
