"""Exact pointwise and summation checks for the scaled Fourier limit."""
from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import comb

checks = Counter()


def check(k, ok):
    if not ok:
        raise ArithmeticError(k)
    checks[k] += 1


def level(r, x):
    return (1+x/r)**(-r)


for r in range(3, 261):
    check('inverse cubic', F(comb(r, 3), r**3) >= F(1, 27))
    check('derivative', F(comb(r+1, 4), r**4) >= F(1, 108))
    if r >= 4:
        check('quartic', F(comb(r, 4), r**4) >= F(1, 256))
        check('fifth', F(comb(r+1, 5), r**5) >= F(1, 1024))
    integral = 1/F(r-2)-1/F(r-1)
    check('radial', (r-1)*(r-2)*integral == 1)
    check('Gaussian', r*r*integral-1 == F(3*r-2, (r-1)*(r-2)))
    check('multiplicity', 12*r*r*integral/(4*r*r) == F(3, (r-1)*(r-2)))

# Argument x is the model quadratic term in units of lambda squared.
# Test signed quartic perturbations in those units and the exact
# conversion from squared singular value to the repeated multiplier.
for r, m, i, j in product((3, 4, 5, 9, 17, 32), (F(1), F(1, 8), F(1, 32)),
                          range(-5, 6), range(-4, 5)):
    l2 = m*m/r
    x = F(2)**i
    y = x*(1+F(j, 8)*min(1, x*l2))
    a = y*l2
    v = a/(1+a)
    d = v+m*m*(1-v)
    check('symbol', r*r*m**(2*r-4)*((1-v)/d)**r == level(r, y)/l2**2)
    check('perturbation', x/2 <= y and abs(x-y) <= l2*x*x/2)
    diff = abs(level(r, x)-level(r, y))
    check('derivative bound', diff <= abs(x-y)*(1+min(x, y)/r)**(-r-1))
    check('binomial monotonicity', level(r, y) >= level(r+1, y))
    check('spatial decay', (1+x)**4*diff <= 256*l2*x*x)
    if r > 3:
        check('improved decay', (1+x)**5*diff <= 4096*l2*x*x)

# Dyadic annuli weighed by the four-dimensional volume bound.
for j in range(1, 51):
    z = F(1, 2**j)
    scales = [F(2)**i for i in range(j+1)]
    check('border', sum(z*z*h**4*h**4*h**(-8) for h in scales) == z*z*(1+j))
    check('interior', sum(z*z*h**4*h**4*h**(-10) for h in scales) <= 2*z*z)
    check('exterior', sum((z**(-1)*h)**(-2) for h in scales) <= 2*z*z)

# Exact shifted thermal rectangles. Lengths are in turns, so
# h below is the side divided by 2 pi. Test the cell normalization,
# half step, and bounds on the cell center phases before integration.
for n, r, m in product((32, 96, 288, 864, 2592), (4, 9, 16, 25),
                       (F(1), F(1, 4), F(1, 16))):
    root = next(k for k in range(1, r) if k*k == r)
    lam = m/root
    h = 1/(n*lam)
    check('weights', h**4 == r*r/(n**4*m**4))
    for i in (-n//2, -1, 0, 1, n//2-1):
        left = (i+F(1, 2))*h-h/2
        check('half step', left == i*h and (left+h)*lam == F(i+1, n))
        for z in (-n//2, -1, 0, 1, n//2-1):
            y = lam*z
            check('phase', h*y == F(z, n) and abs(h*y) <= F(1, 2))
            check('centered', (i+F(1, 2))*h*y == F((2*i+1)*z, 2*n))
print('Overlap repeated continuum:', sum(checks.values()), 'exact checks passed')
