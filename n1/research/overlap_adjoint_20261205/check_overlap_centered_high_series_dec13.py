"""Exact exterior and curvature checks for the centered high series (#305)."""

from fractions import Fraction as Q
from functools import lru_cache
from itertools import combinations
from math import factorial


count = 0


def check(value):
    global count
    assert value
    count += 1


def elementary(w, m):
    terms = [1] + [0] * m
    for x in w:
        for j in range(m, 0, -1):
            terms[j] += x * terms[j - 1]
    return terms[m]


def exterior(l, e):
    # C is four copies of [[0,1],[-1,0]]. K has upper-right
    # block A tensor diag(1,-1), lower-left minus its transpose.
    def entry(i, j, a, identity):
        paired = j == (i ^ 1)
        z = (2 * (i % 2) - 1) * identity * int(paired)
        if i // 4 == j // 4 or i % 2 == j % 2:
            return z
        if i < 4:
            return -a[i // 2][j // 2 - 2]
        return a[j // 2][i // 2 - 2]

    low = ((l[0], 0), (0, l[1]))
    base = [[entry(i, j, low, 1) for j in range(8)] for i in range(8)]
    high = [[entry(i, j, e, 0) for j in range(8)] for i in range(8)]
    for matrix in (base, high):
        check(all(matrix[i][j] == -matrix[j][i]
                  for i in range(8) for j in range(8)))

    @lru_cache(None)
    def pf(slots):
        if not slots:
            return (1,)
        res = [0] * (len(slots) // 2 + 1)
        i = slots[0]
        for k, j in enumerate(slots[1:], start=1):
            for d, p in enumerate(pf(slots[1:k] + slots[k + 1:])):
                sign = (-1) ** (k + 1)
                res[d] += sign * p * base[i][j]
                res[d + 1] += sign * p * high[i][j]
        return tuple(res)

    return [[pf(slots) for slots in combinations(range(8), 2 * m)]
            for m in range(1, 5)]


def norm_at(p, x, y):
    u = v = 0
    for a in reversed(p):
        u, v = x * u - y * v + a, y * u + x * v
    return u * u + v * v


for seed in range(32):
    l = (seed % 5 - 2, seed // 5 - 3)
    e = tuple(tuple((7 * seed + 2 * i + 3 * j + i * j) % 9 - 4
                    for j in range(2)) for i in range(2))
    w = [1 + v * v for v in l] * 2
    cross = [l[i] * e[i][i] for i in range(2)] * 2
    y = [sum(t * t for t in row) for row in e]
    y += [sum(row[i] ** 2 for row in e) for i in range(2)]
    for m, terms in enumerate(exterior(l, e), start=1):
        s = sum(p[0] ** 2 for p in terms)
        g = sum(p[0] * p[1] for p in terms)
        sq = sum(p[1] ** 2 for p in terms)
        sec = sum(p[0] * p[2] for p in terms) if m > 1 else 0
        check(s == elementary(w, m) and s > 0)
        gradient = [elementary(w[:i] + w[i+1:], m-1) for i in range(4)]
        check(g == sum(x * a for x, a in zip(cross, gradient)))
        gamma = Q(g, s)
        c = Q(m * sum(y), 8)
        check(sum(a * r for a, r in zip(gradient, y)) <= 2 * c * s)
        real = Q(sq + 2 * sec, s) - 2 * gamma ** 2
        imag = Q(sq - 2 * sec, s)
        check(-2*c <= real <= 2*c)
        check(-2*c <= imag <= 2*c)
        check(real + imag == 2 * (Q(sq, s) - gamma ** 2) >= 0)
        if m == 4:
            check(gamma == sum(Q(a, v) for a, v in zip(cross, w)))
        for x, t in ((-1, 0), (2, 1), (0, 2), (-3, -1), (1, 0)):
            v = [w[i] + 2*x*cross[i] + (x*x + t*t)*y[i] for i in range(4)]
            actual = sum(norm_at(p, x, t) for p in terms)
            check(actual <= elementary(v, m))
            # The tangent of e_m^(1/m) gives a rational majorant.
            tangent = 1 + Q(sum(gradient[i]*(v[i]-w[i]) for i in range(4)), m*s)
            check(tangent >= 0 and elementary(v, m) <= s * tangent ** m)
            check(m * (tangent-1) <= 2*gamma*x + 2*c*(x*x + t*t))
        for p in terms:
            if not any(p):
                continue
            centered = [sum(p[i]*(-gamma)**(k-i)/factorial(k-i)
                            for i in range(min(k, m)+1)) for k in range(m+3)]
            for k in range(len(centered)):
                check(sum(centered[i]*gamma**(k-i)/factorial(k-i)
                          for i in range(k+1)) == (p[k] if k <= m else 0))

for j in range(1, 30):
    for c in (Q(1, 128), Q(1, 4), Q(1), Q(23)):
        r2 = 1 + j / (2*c)
        check(r2 ** (1-j)/(r2-1) <= (2*c/j)**j)
        check(c*r2 == c + Q(j, 2))
        if j >= 32*c:
            check(6*c/j <= Q(3, 16) and Q(3, 16) < Q(1, 3))
check(6*Q(441, 6600) == Q(441, 1100))
check(4 - 6*Q(2, 3) == 0)
check(4 - 6 == -2)
print(f"Overlap centered high series: {count} exact checks passed")
