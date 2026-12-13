"""Positive physical response, homogeneous polynomials and derivatives."""
from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import comb, factorial, prod

checks = Counter()


def check(k, ok):
    if not ok:
        raise ArithmeticError(k)
    checks[k] += 1


def multiply(x, y):
    a, b, c = x
    d, e, f = y
    return (a*d, b*d+a*e, c*d+2*b*e+a*f)


def power(x, r):
    z = (1, 0, 0)
    while r:
        if r % 2:
            z = multiply(z, x)
        x = multiply(x, x)
        r //= 2
    return z


for r, k in product(range(2, 303), range(3)):
    check('binomial', F(comb(r+k, k+2), r**(k+2)) >= F(1, 2*factorial(k+2)))

for r, i, j in product((2, 3, 4, 9, 13, 24, 64, 127),
                       (1, 2, 3, 8, 36, 64), range(17)):
    v = F(j, 16)
    t = F(1, i)
    l2 = t/r
    d = v+t*(1-v)
    p = t*(1-v)/d
    z = multiply((t*(1-v), -t, 0),
                 (1/d, -(1-t)/d**2, 2*(1-t)**2/d**3))
    check('derivatives', z == (p, -t/d**2, 2*t*(1-t)/d**3))
    out = power(z, r)
    check('scaling', out[0]/l2**2 == r*r*t**(r-2)*((1-v)/d)**r)
    check('first', out[1] == r*z[1]*p**(r-1))
    check('second', out[2] == r*(r-1)*z[1]**2*p**(r-2)+r*z[2]*p**(r-1))
    for k in range(3):
        bound = 3*l2**(-2-k)*(t/d)**(2*k)*p**(r-k)
        check('factor', abs(out[k])/l2**2 <= bound)
        check('decay', bound <= 3*4**k*l2**(-2-k)*(1+v/t)**(-r-k))
        check('uniform', abs(out[k])/l2**2*(l2+v)**(2+k) <= 4096)

# Mass polynomial and log derivative before and after integration.
def coeff(v):
    p = [F(1)]
    for a in v:
        new = [F(0)]*(len(p)+1)
        for i, b in enumerate(p):
            new[i] += a*b
            new[i+1] += (1-a)*b
        p = new
    return p


def evaluate(p, t):
    return sum(b*t**j for j, b in enumerate(p))


def derivative(p, t):
    return sum(j*b*t**(j-1) for j, b in enumerate(p) if j)


for i, j in product(range(6), range(6)):
    fields = [(F(2), [F(i, 5), F(j, 5), F(1)]),
              (F(3), [F(j, 5), F(0), F(1, 3)]),
              (F(5), [F(1, 9), F(2, 5), F(3, 5)])]
    poly = [sum(w*coeff(v)[k] for w, v in fields) for k in range(4)]
    check('vacuum support', poly[0] > 0)
    for t in (F(1), F(1, 2), F(1, 19), F(1, 1024)):
        z = evaluate(poly, t)
        mu = F(0)
        for w, v in fields:
            val = prod(b+t*(1-b) for b in v)
            odds = sum((1-b)/(b+t*(1-b)) for b in v)
            check('product', evaluate(coeff(v), t) == val)
            check('slot', derivative(coeff(v), t) == val*odds)
            check('odds', sum(1/(b+t*(1-b)) for b in v) == 3+(1-t)*odds)
            mu += w*val*odds/z
        check('mixture', derivative(poly, t) == mu*z)

for n in range(1, 60):
    h = F(1, 2**n)
    levels = [h*2**k for k in range(n+1)]
    check('trace', sum(t**(-2) for t in levels) <= 2/h**2)
    check('kernel', sum(t**(-1) for t in levels) <= 2/h)
    check('first kernel', sum(levels) <= 2)
    check('first trace', sum(t*t*t**(-2) for t in levels) == n+1)
print('Overlap sharp response:', sum(checks.values()), 'exact checks passed')
