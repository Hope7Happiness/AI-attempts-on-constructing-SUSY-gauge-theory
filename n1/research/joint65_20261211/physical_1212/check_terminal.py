"""Rational quaternionic quartet tests for terminal.md. These are not gauge samples."""
from fractions import Fraction as F
from itertools import combinations_with_replacement, product
from math import prod
from collections import Counter

counts = Counter()


def check(what, result):
    if not result:
        raise AssertionError(what)
    counts[what] += 1


# D on a nonzero quartet has D^{-1} = I + t J with J^2=-I.
# None represents the EXACT zero quartet. r=4, Q=(x I,y I).
def pair(t, u, x, y, b, h):
    cb = F(b-1, 2*b)
    c = F(b+1, 2*b)
    v = 1/(b*c)
    p, q = x*x, y*y
    s = 0 if t is None else 1/(1+t*t)
    z = 0 if u is None else 1/(1+u*u)
    if t is None and u is None:
        top = low = F(0)
    elif t is None or u is None:
        w, a = (p, z) if t is None else (q, s)
        top = low = a * w*w / (b*b)
    else:
        top = s*z*(c*c+((p*t+q*u)/b)**2)
        low = c*c*s*z*(1+v*v*(p*t*(s <= h*h)+q*u*(z <= h*h))**2)

    # Direct determinants in the complex scalar representation of each
    # real rotation. aI+dJ becomes (a,d). The Pfaffian is |det|^2.
    def add(x, y):
        return x[0]+y[0], x[1]+y[1]

    def mul(x, y):
        return x[0]*y[0]-x[1]*y[1], x[0]*y[1]+x[1]*y[0]

    def sq(x):
        return x[0]**2+x[1]**2

    d1 = (s, -s*(t or 0))
    d2 = (z, -z*(u or 0))
    a, e = p/(b*cb), q/(b*cb)
    direct = add(mul(d1, d2), add(mul((a, 0), d2), mul((e, 0), d1)))
    check("unaltered terminal top", cb*cb*sq(direct) == top)
    # det[D+(1-D)M_h] by its two columns. Terms quadratic in M_h cancel.
    a, e = v*p*(s <= h*h), v*q*(z <= h*h)
    det = add(mul(d1, d2), add(mul(mul((a, 0), (1-d1[0], -d1[1])), d2),
                                mul(mul((e, 0), (1-d2[0], -d2[1])), d1)))
    check("mass update", c*c*sq(det) == low)
    check("kernel agreement", (top == 0) == (low == 0))
    # e^{2 asinh(u/2)} + e^{-2 asinh(u/2)} = 2+u^2.
    check("two-sided shear", (top-low)**2 <= v*v*(1-h*h)/(h*h)*top*low)
    a, e = sorted((s, z))
    check("quartet envelope", top <= c*c*(a+v*v*(1-a))*e)


spectra = (None, F(0), F(3, 4), F(-4, 3), F(7), F(-11), F(99))
for t, u, b, h, x in product(spectra, spectra, (3, 9, 81), (F(1), F(3, 5), F(1, 9)),
                              (F(0), F(1), F(3, 5), F(5, 13))):
    pair(t, u, x, {F(0):F(1), F(1):F(0), F(3, 5):F(4, 5), F(5, 13):F(12, 13)}[x], b, h)
for a in combinations_with_replacement((F(0), F(1, 101), F(1, 9), F(1, 2), F(1)), 5):
    vals = [prod(a[j:]) for j in range(6)]
    for l, v in product(range(6), (F(1, 2), F(1, 5), F(1, 41))):
        clip = prod(max(t, v*v) for t in a[:l])*vals[l]
        budget = prod(t+v*v*(1-t) for t in a[:l])*vals[l]
        check("clipping maximum", clip == max(v**(2*j)*vals[j] for j in range(l+1)))
        check("envelope comparison", clip <= budget <= (2**l)*clip)
print(sum(counts.values()), "checks passed", dict(counts))
