"""Subtracted radial integral, collision term and normalized positive tests."""
from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import comb, factorial

checks = Counter()


def check(key, value):
    if not value:
        raise ArithmeticError(key)
    checks[key] += 1


# Coefficients of integral from a to infinity of (1+u) exp(-u) du/u,
# after removing -log(a)-gamma. The constant term comes from exp(-a).
for j in range(40):
    e = F((-1)**j, factorial(j))
    c = e-e/j if j else e
    prev = F((-1)**(j-1), factorial(j-1)) if j else 0
    check("derivative", (j*c if j else -1) == -e-prev)
    if j < 2:
        check("hard term", c == 1-j)
    # d^4p/(2pi)^4 on |p|=2 sqrt(u), pi^-2 suppressed.
    radius = F(2*(j+1))
    u = F((j+1)**2)
    check("surface", F(2, 16)*radius**3*F(1, j+1) == u)

for i in range(1, 32):
    b = 3**i
    n = 32*b
    v = n**4
    x = F(2, b+1)
    for alpha in (F(1, 9), F(4, 5), F(21, 8)):
        mass = v*alpha*x*x
        k = int(mass)
        check("floor", k <= mass < k+1)
        check("physical", v*x**4 == F(64*b, b+1)**4)
        check("limit", 0 < 64**4-v*x**4 <= F(4*64**4, b+1))
        main = v*x**4/2
        quad = F(comb(k, 2), v)/alpha**2
        check("prefactor", 0 <= main-quad <= F(3, 2)*x*x/alpha)


def elementary(w, d):
    a = [1]+[0]*d
    for x in w:
        for j in range(d, 0, -1):
            a[j] += x*a[j-1]
    return a


for n in range(18, 47):
    for seed in range(6):
        w = [(seed*i+7*i*i) % 5+1 for i in range(n)]
        a = elementary(w, 6)
        s, t, r = (sum(x**j for x in w) for j in (1, 2, 3))
        p = F(1)
        for k in range(1, 7):
            z = F(k*a[k], s*a[k-1])
            err = abs(1-z-F((k-1)*t, s*s))
            check("increment", err+(1-z)**2 <= F(16*(k-1)**2*r, s**3))
            p *= z
            check("collision product", p == F(factorial(k)*a[k], s**k))

for n, seed, d in product(range(1, 14), range(7), range(2, 6)):
    y = [F(1)]+[F((j*seed+7) % 13, 13) for j in range(1, n)]
    a = [F(1)]+[F((j+seed)**d, 13) for j in range(1, n)]
    factor = F(7, 3)**d
    err = F(1, n+1)
    b = [x*factor*(1+(-1)**(j+seed)*err) for j, x in enumerate(a)]
    masses = [sum(x*v for x, v in zip(z, y)) for z in (a, b)]
    ratio = b[0]*masses[0]/(a[0]*masses[1])
    check("conditional", (1-err)/(1+err) <= ratio <= (1+err)/(1-err))
    tv = sum(v*abs(x/masses[0]-w/masses[1]) for x, w, v in zip(a, b, y))/2
    check("variation", tv <= err/(1-err))
print("Overlap hard constant:", sum(checks.values()), "exact checks passed")
