"""Exact band rectangles, squared-variable remainders and row traces."""
from collections import Counter
from fractions import Fraction as F
from itertools import product

checks = Counter()


def check(k, ok):
    if not ok:
        raise ArithmeticError(k)
    checks[k] += 1


def band(x, h):
    t = h
    while abs(x) > t:
        t *= 2
    return t


def scalar(x, m, r):
    return (m*m+x)**(-r)


def slope(x, m, r):
    return -r*scalar(x, m, r+1)


# For g(v)=(m^2+v)^(-r), m>=h. The supremum ratios
# (t^2+v)/(m^2+v) decrease when t>=m.
def bound(t, h, m, r):
    low = 0 if t == h else t*t/16
    rat = max(1, (t*t+low)/(m*m+low))
    return scalar(low, m, r)*(1+r*rat+r*(r+1)*rat**2)


grid = [F(i, 16) for i in (-16, -12, -8, -7, -4, -3, -2, -1, 0,
                           1, 2, 3, 4, 7, 8, 12, 16)]
for h, a, b in product((F(1), F(1, 4), F(1, 16), F(3, 64)), grid, grid):
    if not b:
        continue
    x, y = band(a, h), band(b, h)
    first, second = x >= y/2, y > 2*x
    check('cover', first+second == 1)
    if first:
        check('interval', y <= 2*h or min(abs(a), abs(b)) > y/4)
    else:
        check('gap', abs(b) > 2*x and 2*abs(a-b) >= abs(b))
    for m, r in product((h, 2*h), (1, 2, 5)):
        d = scalar(a*a, m, r)-scalar(b*b, m, r)
        correction = slope(b*b, m, r)*(a*a-b*b)
        if first:
            u = h if y == 2*h else y
            dmax = bound(u, h, m, r)
            check('first', abs(d) <= 12*dmax*abs(a-b)/y)
            check('Taylor', abs(d-correction) <= 72*dmax*(a-b)**2/y**2)
        else:
            dmax = bound(x, h, m, r)
            check('large b', abs(d) <= 2*dmax)
            check('far Taylor', abs(d-correction) <= 12*dmax*(a-b)**2/b**2)

# A rectangular row with three independent modes. Orthogonality
# fixes its trace, and b is signed inside the residual.
for p, q, c in ((3, 4, 5), (5, 12, 13), (8, 15, 17)):
    j, k = F(p, c), F(q, c)
    row = [j, k*j, k*k]
    check('row', sum(f*f for f in row) == 1)
    for a in grid:
        for modes in ((F(1, 2), F(-1), F(1, 4)), (F(1), F(1, 8), F(-1, 4))):
            for r in (1, 3, 8):
                m = F(1, 8)
                actual = scalar(a*a, m, r)
                reference = sum(f*f*scalar(b*b, m, r) for f, b in zip(row, modes))
                linear = sum(f*f*slope(b*b, m, r)*(a*a-b*b)
                             for f, b in zip(row, modes))
                remainder = sum((actual-scalar(b*b, m, r) -
                                 slope(b*b, m, r)*(a*a-b*b))*f*f
                                for f, b in zip(row, modes))
                check('trace', actual-reference == linear+remainder)
                check('weighted residual', sum((a-b)**2*f*f for f, b in zip(row, modes)) ==
                      a*a+sum((b*b-2*a*b)*f*f for f, b in zip(row, modes)))

for j in range(1, 60):
    h = F(1, 2**j)
    terms = [h*2**k for k in range(j+1)]
    for p in (2, 3):
        check('first substitution', (2*h)**p*h**(-4) <=
              2**p*sum(t**(p-4) for t in terms))
    check('inverse', sum(t**(-2) for t in terms) <= 2/h**2)
    check('linear', sum(t**(-1) for t in terms) <= 2/h)
print('Overlap smooth comparison:', sum(checks.values()), 'exact checks passed')
