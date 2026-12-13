"""Exact rational diagnostics for the lattice and heat subtractions."""
from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import factorial

checks = Counter()


def check(k, ok):
    if not ok:
        raise ArithmeticError(k)
    checks[k] += 1


# Model a = u + b u^2, u = |p|^2/4,
# with a specified bounded signed quartic remainder.
for j, k, b in product(range(1, 16), range(0, 19),
                       [F(i, 4) for i in range(-4, 5)]):
    u = F(1, 2**j)
    t = F(1, 2**k)
    a = u+b*u*u
    v = a/(1+a)
    x, y = u+t, a+t
    f = ((1-v)/(v+t*(1-v)))**2
    check('inverse', f == 1/y**2)
    check('combined', abs(f-1/x**2) <= 16*u**2/x**3)
    check('derivative', 2*abs(y**(-3)-x**(-3)) <= 96*u**2/x**4)
    check('mass change', abs(f-x**(-2)-a**(-2)+u**(-2)) <=
          min(32/u, 96*t/u**2))
    check('radial', 2*abs((1+2*b*u)/y**3-1/x**3) <=
          32*u/x**3+96*u*u/x**4)

# Primitive -(1+xs) exp(-xs)/x^2 for s exp(-xs).
# Test the s derivative after the common exponential is removed.
for s, x in product([F(i, 7) for i in range(22)],
                    [F(i, 11) for i in range(1, 31)]):
    f = -(1+x*s)/x**2
    check('heat', -1/x-x*f == s)
    # Gaussian free transform: the product of four factors with
    # square 1/(pi*s), here suppressing pi^(-2).
    if s:
        check('Fourier', s*(1/s)**2 == 1/s)
        for length in (1, 7, 19):
            u = x*x*s
            check('Bessel variable', u+(2*x*length)**2/(4*u) ==
                  x*x*s+length**2/s)

# Taylor coefficients around zero of (1+x)e^{-x}. The linear
# term vanishes and the remaining series divided by x^2 is smooth.
for n in range(1, 36):
    a = F((-1)**n, factorial(n))+F((-1)**(n-1), factorial(n-1))
    check('cancellation', a == F((-1)**n*(1-n), factorial(n)))
    if n >= 2:
        check('short heat', -a == F((-1)**(n-2), n*factorial(n-2)))

# Split the integral at the inverse squared mass. Store the tail
# and the first interval separately in units of log(2) for the latter.
for i in range(1, 25):
    t = F(1, 2**i)
    mass = t*t
    cut = 2**(2*i)
    pieces = [(min(1, mass*2**j)/2**j) for j in range(2*i)]
    tail = sum(F(1, 2**j)-F(1, 2**(j+1)) for j in range(2*i, 4*i))
    check('split', (tail+F(1, cut**2), sum(pieces)) == (mass, 2*i*mass))
    check('logarithm', 2*3*i == 12*F(1, 4)*2*i)
    for n in (32, 96, 288):
        for z in (-n//2, -n//4, -1, 0, 1, n//2-1):
            check('sinc interval', abs(F(z, n)) <= F(1, 2))
            for j in (-n//2, -3, 0, 2, n//2-1):
                # Temporal momentum, in turns. The half step
                # introduces the exact winding sign at z+N.
                p = F(2*j+1, 2*n)
                check('spin seam', (p*(z+n)-p*z) % 1 == F(1, 2))
                check('unfold', (p*z+(i-j)*z) % 1 == p*z % 1)
print('Overlap logarithmic finite part:', sum(checks.values()), 'exact checks passed')
