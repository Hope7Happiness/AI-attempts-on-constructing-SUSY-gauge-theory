"""Exact response identities and finite neighborhood tests for the Ward ratio."""
from collections import Counter
from fractions import Fraction as Q
from itertools import product

checks = Counter()


def test(name, ok):
    if not ok:
        raise AssertionError(name)
    checks[name] += 1


def kernel(t, a):
    return t/(t*t+a*a)


for j, k, l in product(range(-12, 13), range(1, 8), range(-3, 4)):
    x, a, y = Q(j, 3), Q(k, 8), Q(l, 9)
    if abs(x) >= 1:
        test("midpoint subtraction", abs(kernel(x-y, a)-kernel(x, a)) <= 4*abs(y)/x**2)
    test("kernel derivative", abs(a*a-x*x)*x*x <= (x*x+a*a)**2)

for x, y, eps in product(range(-10, 11), range(1, 9), range(1, 4)):
    # Real and imaginary parts of the reciprocal, plus conjugate cancellation.
    re, im = kernel(Q(x), Q(y)), Q(y, x*x+y*y)
    test("reciprocal", x*re+y*im == 1 and x*im-y*re == 0)
    test("added widths", kernel(Q(x), Q(y+eps)) == Q(x, x*x+(y+eps)**2))

for n in (1, 3, 4, 9, 21, 40):
    for h in (Q(1, 3), Q(1, 23), Q(1, 128)):
        roots = [(-1)**i*h*i/n for i in range(1, n+1)]
        test("ordered sum", sum(1/r**2 for r in roots) < 2*(n/h)**2)
        slope = sum(-1/r for r in roots)
        test("signed gain", abs(slope) <= n/h)
        for sign in (-1, 1):
            z = sign*h/(32*n)
            v, w = Q(1), Q(1)
            for j, r in enumerate(roots):
                if j % 4 < 2:
                    v *= 1-z/r
                else:
                    w *= 1-z/r
                test("zero avoidance", abs(z/r) <= Q(1, 32))
            test("product ratio", abs(v/w-1) < Q(1, 2))
            test("common factor", (v*7**2)/(w*7**2) == v/w)

for m, d, i, curvature in product(range(-3, 4), range(1, 5), range(5, 11), (0, 1, 2)):
    h = Q(d, 97)
    x = Q(m, 7)
    u = x-2*h
    y = x-Q(i, 10)*h
    r = (x-y)/(y-u)
    f = lambda z: 11*z+3+curvature*z*z/2
    err = f(x)-(f(y)+r*(f(y)-f(u)))
    test("lower tangent", 0 <= r <= 1 and 0 <= err <= curvature*h*h)
    test("secant remainder", err == curvature*(x-y)*(x-u)/2)
    test("first secant", (f(x)-f(x-h))/h <= 11+curvature*x <= (f(x+h)-f(x))/h)

for j in range(4, 45):
    s = Q(1, j)
    test("excluded length", 4*s*s/128 < s*s/2)
    test("offset", 2*s**2 <= s/2)
    test("window radius", s/s**4 == 1/s**3)
print(dict(checks))
print("Total", sum(checks.values()))
