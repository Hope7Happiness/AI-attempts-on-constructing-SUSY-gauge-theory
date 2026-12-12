"""Exact finite tests for the two positive comparison laws and fixed degrees."""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations_with_replacement
from math import prod
import sympy as sp

checks = Counter()


def ck(test, valid):
    if not valid:
        raise ArithmeticError(test)
    checks[test] += 1


for n in range(1, 7):
    for sigma in combinations_with_replacement((0, 1, 2, 3, 4), n):
        w = [prod(sigma[k:]) for k in range(n+1)]
        for s in (1, 2, 3, 4):
            c = prod(max(s, v) for v in sigma)
            j = sum(v <= s for v in sigma)
            ck('clipped', c == max(s**k*w[k] for k in range(n+1)))
            ck('right exponent', c == s**j*w[j])
            z = s+F(1, 3)
            ck('right polynomial', prod(max(z, v) for v in sigma) == c*(z/s)**j)
            for k in range(n+1):
                b = F(s**k*w[k], c)
                direct = prod(F(v, s) for v in sigma[k:j])*prod(F(s, v) for v in sigma[j:k])
                ck('minor', b == direct <= 1)
                delta = F(3, 2) if s >= 2 else F(1, 2)
                if sum(v <= s-delta for v in sigma) < k < sum(v <= s+delta for v in sigma):
                    ck('window', b >= ((s-delta)/(s+delta))**abs(j-k))
                if k < sigma.count(0):
                    ck('kernel', b == 0)

a, y, c, d = sp.symbols("a y c d", positive=True)
h = c/2*(y**4/4-a**2*y**2+3*a**4/4+a**4*sp.log(y/a))
ck('lower', sp.simplify(h.subs(y, a)) == 0)
ck('derivative', sp.simplify(y*h.diff(y)-c*(y**2-a**2)**2/2) == 0)
ck('zero mass', sp.limit(h, a, 0, dir='+') == c*y**4/8)
action = h-d*sp.log(y)
point = sp.sqrt(a**2+sp.sqrt(2*d/c))
ck('minimizer', sp.simplify(action.diff(y).subs(y, point)) == 0)
ck('curvature', sp.simplify(y*(y*action.diff(y)).diff(y)-2*c*(y**2-a**2)*y**2) == 0)
for coefficient, final in [(F(3, 8), F(3, 64)), (6, F(3, 4))]:
    ck('two pressures', F(coefficient, 8) == final)

for power in range(2, 55):
    beta = 2**(3*power)
    q = F(1, 2**power)
    for n in range(1, power):
        t = F(1, 2**n)
        r = max(q, t*t)
        ck('moving parameter', r**(-3) == min(beta, t**(-6)))
        ck('exceptional allowance', r*r >= t**4)
        ck('moving count', r <= t)
        ck('domination', t**4+r**4 <= 2*t**4)
print(dict(checks))
print('Total', sum(checks.values()))
