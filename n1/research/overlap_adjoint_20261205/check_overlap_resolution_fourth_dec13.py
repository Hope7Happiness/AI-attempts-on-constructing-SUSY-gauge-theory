"""Exact tests for the two moments and bounded part of the color rows."""
from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import isqrt

checks = Counter()


def check(k, ok):
    if not ok:
        raise ArithmeticError(k)
    checks[k] += 1


# Directed integer enclosures of the squared p-norm multiplied by
# 2^48, without rounding any enclosure inward. The common site
# factor cancels in each of the inequalities.
def bounds(u, p):
    n = sum((a*a+b*b)**(p//2) for a, b in u)
    target = n << (48*(p//2))
    low = isqrt(target) if p == 4 else isqrt(isqrt(target))
    high = low + int(low**(p//2) != target)
    assert low**(p//2) <= target <= high**(p//2)
    return low, high


def add(u, v, sign=1):
    return [(a+sign*c, b+sign*d) for (a, b), (c, d) in zip(u, v)]


def shift(u):
    return [(-b, a) for a, b in u[1:]+u[:1]]


for i, j, k, l in product(range(-3, 4), repeat=4):
    u = [(i, j), (j-k, l), (i+j, k+l), (-k, i)]
    v = [(l, k), (i, 1+j), (k, 2*l), (i-j+1, 3)]
    for p in (4, 8):
        plus, minus = bounds(add(u, v), p), bounds(add(u, v, -1), p)
        x, y = bounds(u, p), bounds(v, p)
        check('smoothness', plus[1]+minus[1] <= 2*(x[0]+(p-1)*y[0]))
        check('isometry', bounds(shift(u), p) == x)
    w = shift(u)
    q = shift(w)
    d = add(w, u, -1)
    t = add(q, u, -1)
    r = add(d, shift(d), -1)
    check('half sum', add(d, shift(d)) == t)
    check('half difference', add(t, r) == [(2*a, 2*b) for a, b in d])
    check('bounded split', all((a+c)**2+(b+e)**2 <=
          2*(a*a+b*b+c*c+e*e) for (a, b), (c, e) in zip(t, r)))

delta = F(1, 1760)
check('rare', 4*delta == F(1, 440))
for n, b in product(range(1, 48), range(1, 7)):
    beta = 2**(4*n)
    h = 2**n
    area = F(h*h, 2**b)
    a = area/beta
    check('lower', area < 1 or a >= F(1, beta))
    check('layer', a*a*a**3 == a**4*area/beta)
    check('upper power', a**5 <= a**4)
    # Square the coefficient weights to avoid irrational powers.
    for j in (0, n//2, n):
        term = F(1, 8**(n+1-j)*4**j)
        check('tail', term == F(1, 8*4**n*2**(n-j)))
        check('convolution', F(4**(n-j), 8**(n-j)) == F(1, 2**(n-j)))
    e = [F(2**j)*(1+F(2**j, h)) for j in range(n+1)]
    check('levels', sum(e) <= 2*e[-1])
    check('squares', sum(e[j]**2/F(4**j) for j in range(n+1))
          <= 2*(n+1)+3)
    check('adaptive sum', sum(e[j+1]**2/F(4**j) for j in range(n))
          <= 8*(n+1)+12)

# Indicator estimates used on the actual square of each bond cost.
for n, k in product((4, 8, 16, 64), range(19)):
    e = [F((x*k+3*x*x+1) % 17, 32) for x in range(n)]
    y = [F((3*x+k*k) % 9, 16) for x in range(n)]
    sel = [v for v, w in zip(y, e) if w > F(1, 4)]
    check('eighth', sum(v**4 for v in sel)**2 <= len(sel)*sum(v**8 for v in y))
    check('second', len(sel) <= 16*sum(w*w for w in e))
print('Overlap resolution fourth:', sum(checks.values()), 'exact checks passed')
