"""Exact checks of wilson_clipped_normalization_dec13.md, issue 270.

OpenAI Codex GPT-6 /root, under Li Botao. These small matrices and
rational enclosures do not test gauge integration or uniformity.
"""

from fractions import Fraction as Q
from itertools import product
from math import comb

checks = 0


def check(b):
    global checks
    if not b:
        raise AssertionError(checks)
    checks += 1


def at_most(t, d, x):
    # Number of roots of z^2-tz+d at most x, including BOTH ties.
    f = x*x-t*x+d
    if f < 0:
        return 1
    if f == 0:
        return 2 if t <= 2*x else 1
    return 2 if t < 2*x else 0


for a, b, m, n, k in product((Q(0), Q(1, 3), Q(1, 2), Q(1), Q(7, 4)),
                              repeat=5):
    # B diag(m,n) with B=diag(a,b) times a rational rotation.
    m, n = 2+m, 2+n
    co, si = (1-k*k)/(1+k*k), 2*k/(1+k*k)
    t = a*a*((m*co)**2+(n*si)**2)+b*b*((m*si)**2+(n*co)**2)
    d = (a*b*m*n)**2
    check(co*co+si*si == 1 and t*t >= 4*d)
    bound = (m*n*max(1, a)*max(1, b))**2
    for u in (Q(1, 8), Q(1), Q(2)):
        # The squared clipped product is max(u^4,d,u^2 times top root).
        check(max(u**4, d) <= bound)
        check(at_most(t, d, bound/u**2) == 2)
    for v in (Q(0), Q(1, 4), Q(1, 2), Q(1), Q(9, 8), Q(2)):
        check(at_most(t, d, v*v) <= int(m <= 2*v)+int(n <= 2*v)
              +int(a < Q(1, 2))+int(b < Q(1, 2)))


def log_one_plus(x, length):
    z = x/(2+x)
    low = sum(2*z**(2*i+1)/(2*i+1) for i in range(length))
    high = low+2*z**(2*length+1)/((2*length+1)*(1-z*z))
    return low, high


for s, ell in product((Q(0), Q(1, 3), Q(3, 5), Q(1), Q(2), Q(5)), range(1, 6)):
    x = min(s, 1/s if s else 0)**(2*ell)
    r = s**(2*ell)/(1+s**(2*ell))**2
    check(r == x/(1+x)**2 and x/4 <= r <= x)
    lo, hi = log_one_plus(x, 32)
    sub = Q(0)
    for j in range(1, 8):
        term = Q(comb(2*j, j), 2*j)*r**j
        if r == Q(1, 4) and j == 1:
            check(sub == 0 and lo > term)
        else:
            check(lo-sub >= term and hi-sub <= log_one_plus(Q(1), 32)[0]*(4*r)**j)
        sub += term

for p in range(1, 10):
    for n in range(2, 22):
        v = [Q(2**j, 2**n) for j in range(n+1)]
        low = sum((v[0]/x)**(2*p) for x in v)
        high = sum(x**(2-2*p) for x in v)
        check(1 <= low <= Q(4, 3))
        check(high == n+1 if p == 1 else high <= Q(4, 3)*v[0]**(2-2*p))

print(f"Wilson clipped normalization: {checks} exact checks passed")
