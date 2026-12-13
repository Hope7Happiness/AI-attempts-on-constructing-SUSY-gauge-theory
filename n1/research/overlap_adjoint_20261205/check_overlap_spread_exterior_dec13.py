"""Finite exterior identities and weight bounds for spread tags."""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations, product
from math import factorial

checks = Counter()


def check(key, value):
    if not value:
        raise ArithmeticError(key)
    checks[key] += 1


def wedge(a, b):
    z = Counter()
    for i, x in a.items():
        for j, y in b.items():
            if not i & j:
                odd = sum((j & ((1 << l)-1)).bit_count()
                          for l in range(i.bit_length()) if (i >> l) & 1)
                z[i | j] += (-1)**odd*x*y
    return z


def norm2(a, t=1):
    return sum(t**i.bit_count()*x*x for i, x in a.items())


def diff(a, b):
    z = a.copy()
    z.subtract(b)
    return z


def gaussian(a, n):
    power = Counter({0: 1})
    z = power.copy()
    for k in range(1, n//2+1):
        power = wedge(power, a)
        z.update({j: F(x, factorial(k)) for j, x in power.items()})
    return z


for n, seed in product(range(2, 9), range(7)):
    c, d = [Counter({j: (j*seed+h*j*j+1) % 13-6 for j in range(2**n)})
            for h in (1, 4)]
    check("all subsets", norm2(wedge(c, d)) <= norm2(c, 2)*norm2(d, 2))
    a, b = [Counter({(1 << i)+(1 << j): F((seed+i*h+j*j) % 7-3, 32)
                      for i, j in combinations(range(n), 2)}) for h in (3, 5)]
    x, y = gaussian(a, n), gaussian(b, n)
    check("commutation", wedge(a, b) == wedge(b, a))
    check("difference", diff(x, y) == wedge(y, diff(gaussian(diff(a, b), n),
                                                      Counter({0: 1}))))
    z = max(norm2(a), norm2(b))
    check("small", 4*z < 1)
    # exp(u) <= 1/(1-u) on [0,1). This gives rational tests.
    check("gaussian difference", (1-4*z)*norm2(diff(x, y)) <= 4*norm2(diff(a, b)))
    check("weight", norm2(diff(a, b), 2) == 4*norm2(diff(a, b)))
    pairs = Counter({3 << (2*i): F(seed+i-3, 9) for i in range(n//2)})
    for t in (1, 2, 5):
        z = 1
        for v in pairs.values():
            z *= 1+t*t*v*v
        check("paired", norm2(gaussian(pairs, n), t) == z)

for n, seed in product(range(1, 21), range(11)):
    w = [F((j*7+seed*j*j) % 13-6, 8) for j in range(n)]
    y = [[(7*i-3*j+i*j+seed) % 13-6 for i in range(n)] for j in range(n)]
    s = sum((w[i]*w[j]*y[i][j])**2 for i, j in product(range(n), repeat=2))
    rows = [sum(r*r for r in a) for a in y+list(zip(*y))]
    hs = sum(rows)//2
    for t in (0, F(1, 8), F(1, 4), F(1, 2), max(map(abs, w))):
        excess = sum(max(x**4-t**4, 0) for x in w)
        check("clipping", sum(x**4 for x in w) <= n*t**4+excess)
        check("two sided", s <= t**4*hs+max(rows)*excess)

for i in range(1, 50):
    b = 3**i
    n = 32*b
    v = n**4
    m = F(2, b+1)
    fourth = F(1, n**6)
    check("probe", 32 <= m*n < 64 and m <= F(1, 2))
    check("squared sum", 24*v*F(1, n**3) == 24*n)
    check("all tags", 24*v*fourth*n*n == 24)
    check("low term", v*fourth/m**2 <= F(1, 32**2))
    for p in range(1, i+1):
        u2 = F(1, p)
        e2 = u2*p+u2**2/m**2
        check("failure scale", (m*m*e2)**(-1) <= u2**(-2))
        check("physical power", 24*v*fourth*e2 <= 25*u2**2)
print("Overlap spread exterior:", sum(checks.values()), "exact checks passed")
