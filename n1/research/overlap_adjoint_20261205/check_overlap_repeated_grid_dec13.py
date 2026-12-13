"""Exact scalar calculus and frame tests for the thermal repeated inverse."""
from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import comb, factorial, prod

checks = Counter()


def check(k, ok):
    if not ok:
        raise ArithmeticError(k)
    checks[k] += 1


def odds(a, t):
    return (1-a)/(a+t*(1-a))


def difference(a, s, h, k):
    return sum((-1)**j*comb(k, j)*odds(a, s+j*h)
               for j in range(k+1))/(factorial(k)*h**k)


values = [F(i, 8) for i in range(9)]
for r, t, a in product(range(2, 12), (F(1, 4), F(1, 9), F(1, 64)), values):
    b = 1-a
    k = r-1
    for h in (t/(2*k), t/(5*k)):
        for s in (t-k*h, t):
            avg = difference(a, s, h, k)
            check('interval', t/2 <= s <= s+k*h <= 3*t/2 < F(9, 16))
            check('difference', avg == prod(odds(a, s+j*h) for j in range(k+1)))
            check('bounds', odds(a, s+k*h)**r <= avg <= odds(a, s)**r)
            check('derivative control', abs(odds(a, t)**r-avg) <=
                  k*h*r*odds(a, t/2)**(r+1))
            check('one', odds(a, s) == (1/(a+s*b)-1)/(1-s))
    if a in (0, 1):
        check('endpoint', odds(a, t)**r == (t**(-r) if a == 0 else 0))

# Rational dual numbers evaluate derivatives with both numerator
# and denominator changing, including the unit singular value.
def times(x, y):
    return x[0]*y[0], x[0]*y[1]+x[1]*y[0]


def inverse(x):
    return 1/x[0], -x[1]/x[0]**2


def scaled(s, t, r):
    return r*r*t**(r-2)*odds(s*s, t)**r


for t, r, s in product((F(1), F(1, 4), F(1, 49), F(1, 576)),
                       (2, 3, 4, 5, 9, 16, 32, 64), values):
    a = s*s
    b = 1-a
    d = a+t*b
    z = times((b, -2*s), inverse((d, 2*s*(1-t))))
    out = (r*r*t**(r-2), 0)
    for j in range(r):
        out = times(out, z)
    f, df = out
    check('scaled', f == scaled(s, t, r))
    check('calculus', -df == r*r*t**(r-2)*2*r*s*b**(r-1)/d**(r+1))
    check('positive majorant', 0 <= f <= (r/t)**2/(1+r*a/(2*t))**2)
    if s >= F(1, 4):
        factor = r*r*(1+F(1, 16))**(2-r)
        check('geometric', 0 <= t*b/d <= 1/(1+F(1, 16)))
        check('upper', f <= 16**2*factor and -df <= 2*r*16**3*factor)
    threshold = F(1, 2)
    jumps = sum(scaled(x, t, r)-scaled(y, t, r)
                for x, y in zip(values, values[1:]) if s <= x < threshold)
    check('projection', f == scaled(max(s, threshold), t, r)+jumps)

# For a free momentum on a coordinate axis the polar denominator
# is one and the squared singular value is (1-cos(p))/2.
for u in [F(j, 12) for j in range(-24, 25)]:
    c, d = (1-u*u)/(1+u*u), 2*u/(1+u*u)
    check('polar', c*c+d*d == 1)
    v = ((1-c)**2+d*d)/4
    check('free odds', v == (1-c)/2 and odds(v, F(1, 4)) == 1/(u*u+F(1, 4)))

for t, r, e, w in product((F(1, 4), F(1, 25)), (2, 5, 12), values, values):
    def phi(a):
        return scaled(max(F(1, 2), abs(a)), t, r)
    for sign in (-1, 1):
        a = sign*e
        b = w
        lip = 2*r**3*4**3*(1+F(1, 4))**(2-r)
        check('Lipschitz', abs(phi(a)-phi(b)) <= lip*abs(a-b))
        # One row of F in eigenbases of the Hermitian pair.
        for h in (F(1), F(1, 3)):
            x, y = h*F(3, 5), h*F(4, 5)
            delta = x*x*(phi(a)-phi(b))**2+y*y*(phi(a)-phi(1))**2
            check('localized', delta <= lip**2*(x*x*(a-b)**2+y*y*(a-1)**2))
            err = phi(a)-x*x*phi(b)-y*y*phi(1)
            check('loss', (err-(1-h*h)*phi(a))**2 <= h*h*delta)
print('Overlap repeated grid:', sum(checks.values()), 'exact checks passed')
