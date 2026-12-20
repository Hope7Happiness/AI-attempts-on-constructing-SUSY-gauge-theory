"""Rational checks for coordinate weights and the color row recursion."""
from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import isqrt

counts = Counter()


def check(key, ok):
    if not ok:
        raise AssertionError(key)
    counts[key] += 1


def weights():
    for d in (1, 2, 4, 8):
        sites = dict()
        for p in product(range(1-d, d), repeat=4):
            sites[p] = d-max(map(abs, p))
        n = sum(w*w for w in sites.values())
        check("norm", d**6 <= 4*n and n <= 16*d**6)
        for h in range(1, 2*d+1):
            corr = sum(w*sites.get((x+h, y, z, t), 0) for (x, y, z, t), w in sites.items())
            check("translate", 0 <= 2*(n-corr)*d*d <= 128*min(d, h)**2*n)
    for j in range(9):
        d = 1 << j
        for h in range(1, d+1):
            meet = Counter()
            for i in range(d):
                k = next((1 << k for k in range(1, j+1)
                          if i//(1 << k) == (i+h)//(1 << k)), None)
                meet[k] += 1
            check("miss", meet[None] == h)
            root = h*(isqrt(d << 32)+1)
            cost = h*d
            for k, m in meet.items():
                if k is not None:
                    check("meet", h < k and m*k <= 2*d*h)
                    cost += k*m
                    root += m*(isqrt(k << 32)+1)
            check("sum", cost <= (1+2*j)*h*d)
            check("geometric", root**2 <= (1 << 32)*100*h*d*d)


def norm(x):
    return sum(t*t for t in x)


def diff(x, y):
    return tuple(u-v for u, v in zip(x, y))


def rows():
    # Three diagonal SO(3) rotations in one column. Use rational path weights.
    states = ((1, 1, 1), (-1, -1, 1), (1, -1, -1))
    for i in range(13):
        for j in range(13-i):
            w = (F(i, 12), F(j, 12), F(12-i-j, 12))
            v = tuple(sum(p*q[k] for p, q in zip(w, states)) for k in range(3))
            e = 3-norm(v)
            check("variance", 2*e == sum(a*b*norm(diff(x, y)) for a, x in zip(w, states)
                                         for b, y in zip(w, states)))
            check("lower", e >= F(1, 2) or min(t*t for t in v) > F(1, 2))
            theta = min(1, max(0, 4*e-1))
            check("cutoff", (theta > 0) == (e > F(1, 4)) and
                  (theta < 1) == (e < F(1, 2)) and theta <= 4*e)
    cs = ((1, 0), (F(3, 5), F(4, 5)), (F(12, 13), F(5, 13)), (0, 1))
    for (c, s), (d, t), x, y in product(cs, cs, states, states):
        a = tuple(c*u for u in x)+tuple(s*u for u in y)
        b = tuple(d*u for u in y)+tuple(t*u for u in x)
        check("identity", norm(a) == norm(b) == 3)
        check("recursive", norm(diff(a, b)) == norm(diff(a[:3], b[:3])) +
              3*(s-t)**2+s*t*norm(diff(x, y)))
    for n in range(12):
        for h in (1, 3, 8, 31, 257):
            d = 1 << n
            check("fallback", min(1, F(h, d))*2*d <= 2*h)


if __name__ == "__main__":
    weights()
    rows()
    print(dict(sorted(counts.items())), "total", sum(counts.values()))
