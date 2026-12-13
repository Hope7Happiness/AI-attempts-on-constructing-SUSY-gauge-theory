"""Rational diagnostics for Wilson kinetic compression and weighted tails."""
from fractions import Fraction as Q
from itertools import product
from math import prod

checks = 0


def require(ok):
    global checks
    if not ok:
        raise ArithmeticError(checks)
    checks += 1


def outer(x):
    return [[a*b for b in x] for a in x]


def multiply(a, b):
    return [[sum(x*y for x, y in zip(r, c, strict=True))
             for c in zip(*b, strict=True)] for r in a]


def change(a, b, t):
    return [[s+t*u for s, u in zip(x, y, strict=True)]
            for x, y in zip(a, b, strict=True)]


def sq(a):
    return sum(x*x for row in a for x in row)


p = [[1, 0], [0, 0]]
ident = [[1, 0], [0, 1]]
high = change(ident, p, -1)
for k in range(1, 12):
    x = Q(1, k+1)
    u = [(1-x*x)/(1+x*x), 2*x/(1+x*x)]
    cut = outer(u)
    require(multiply(cut, cut) == cut)
    require(multiply(p, cut) != multiply(cut, p))
    for i in range(1, 13):
        low = change([[0, 0], [0, 0]], cut, i)
        a = change(low, change(ident, cut, -1), Q(1, i+1))
        kernel = [[Q(i, 5), -1], [2, Q(k, 3)]]
        err = change(a, kernel, -1)
        require(sq(multiply(high, low)) == i*i*u[1]**2)
        require(sq(change(low, multiply(multiply(p, low), p), -1))
                <= 2*sq(multiply(high, low)))
        remainder = change(err, multiply(multiply(p, a), p), -1)
        require(sq(remainder) <= 4*(2*sq(change(err, low, -1))
                + 2*sq(multiply(high, low)) + sq(multiply(multiply(p, kernel), p))))
for n in range(2, 15):
    for seed in range(1, 35):
        y = [[(i*i+4*j+seed*i*j) % 17-8 for j in range(n)] for i in range(n)]
        w = [(seed*j+3*j*j) % 7-3 for j in range(n)]
        total = sum(w[(i+a) % n]**2*w[(j+a) % n]**2*z*z
                    for a in range(n) for i, r in enumerate(y) for j, z in enumerate(r))
        require(total <= sq(y)*sum(t**4 for t in w))
for n in (2, 3, 4):
    sites = list(product(range(n), repeat=4))
    for seed in range(1, 21):
        f = {x: sum((seed+j)*i*i+seed*i**3 for j, i in enumerate(x)) % 13 for x in sites}
        total = sum(x**4 for x in f.values())
        v = sum(x**3 for x in f.values())
        bounds = []
        for j in range(4):
            pairs = [(a, f[x[:j]+((x[j]+1) % n,)+x[j+1:]]) for x, a in f.items()]
            diff = sum(abs(a**3-b**3) for a, b in pairs)
            require(diff**2 <= 9*total*sum((a-b)**2 for a, b in pairs))
            bounds.append(Q(v, n)+diff)
        require(total**3 <= prod(bounds))
print(f"Wilson fourth-power sources: {checks} exact checks passed")
