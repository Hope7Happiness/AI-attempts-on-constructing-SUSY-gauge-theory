"""Exact tests of positive coefficients, circle, moment transfer and thresholds."""
from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import prod

counts = Counter()


def check(k, t):
    if not t:
        raise AssertionError(k)
    counts[k] += 1


def coefficient(weights, m):
    poly = [F(1)]
    for v in weights:
        nxt = [F(0)]*(len(poly)+1)
        for j, p in enumerate(poly):
            nxt[j] += p*v
            nxt[j+1] += p*(1-v)
        poly = nxt
    return [p*m**(2*j) for j, p in enumerate(poly)]


def laws():
    for weights in product((F(0), F(1, 4), F(1, 2), F(1)), repeat=4):
        for m in (F(0), F(1, 10), F(1, 3), F(1, 2)):
            terms = coefficient(weights, m)
            z = sum(terms)
            check("polynomial", z == prod(v+m*m*(1-v) for v in weights))
            check("positive", min(terms) >= 0)
            if z:
                mean = sum(j*w for j, w in enumerate(terms))/z
                second = sum(j*j*w for j, w in enumerate(terms))/z
                odds = [m*m*(1-v)/(v+m*m*(1-v)) for v in weights]
                check("marks", mean == sum(odds))
                check("variance", second-mean*mean == sum(r*(1-r) for r in odds))
                check("forced", all(terms[j] == 0 for j in range(weights.count(0))))
            for h in (F(1, 1024), F(1, 13), F(1, 2)):
                msq = (m*m+h)/(1+h)
                check("real lift", (1+h)**len(weights)*prod(v+msq*(1-v) for v in weights)
                      == prod(v+m*m*(1-v)+h for v in weights))
    for a, b, c in product(range(1, 11), repeat=3):
        check("lower integral", (a+b+c)*(F(1, a)+F(1, b)+F(1, c)) >= 9)


def circle():
    # Exact complex pairs and their two-sign normalization; the four
    # slots of one chirally paired quartet give the factor sixteen.
    def times(x, y):
        return (x[0]*y[0]-x[1]*y[1], x[0]*y[1]+x[1]*y[0])

    def sq(z):
        return z[0]**2+z[1]**2

    for i, j, m in product(range(-8, 9), range(-10, 11),
                           (F(1, 51), F(1, 9), F(1, 2))):
        z = F(1, 1+i*i), F(i, 1+i*i)
        v = sq(z)
        b = v+m*m*(1-v)
        sin, cos = F(2*j, 1+j*j), F(1-j*j, 1+j*j)
        norm = []
        for sign in (1, -1):
            w = (m*cos, sign*m*sin)
            d = times(w, (1-z[0], -z[1]))
            y = z[0]+d[0], z[1]+d[1]
            norm.append(sq(y)/b)
            check("phase", sq(y)-b == sign*2*m*sin*z[1])
        check("real mean", sum(norm) == 2)
        check("HS cost", 4*(norm[0]-1)**2 == 16*m*m*sin*sin*v*(1-v)/b**2)
        check("norm", 0 <= min(norm) <= max(norm) <= 2)
    for a, b in product(range(-20, 21), repeat=2):
        check("perturbation", (a+b)**2 >= F(a*a, 2)-b*b)
        check("completion", 2*a*b-a*a <= b*b)


def transfer():
    for ell in range(2, 80):
        beta = ell**144
        s, eta = F(ell**33, ell**216), F(ell**33, ell**72)
        u, q = F(1, beta), F(ell**4, ell**72)
        check("price", beta*s == eta and u*u < s)
        check("small mass", u*eta == s)
        check("rank", s/beta == F(ell**33, ell**360))
        check("inverse", q**4/eta**2 == F(1, beta*ell**50))
        check("gain", eta**4 == F(ell**132, beta**2))
        check("cyclic", u**6 <= eta**4)
        check("absorption", q**4*ell <= s)
        check("contour limitation", u*u/eta**4 > s)
        for j in range(1, 20):
            v = F(j, j+5)
            check("increment", v*u <= (v*v+u*u)/2)
            check("matching", (1+v)**j >= 1+j*v)
    for r, h, n in product(range(1, 6), range(1, 10), range(1, 9)):
        # After at most 2r complex slots are removed, all remaining small
        # factors keep the exponentially gaining ratio to the clip.
        vals = sorted([F(1, h+3)]*n+[F(1, 2)]*(2*r))
        floor = F(1, 2)
        clip = prod(max(v, floor) for v in vals)
        minor = prod(vals[2*r:])
        check("minor", minor/clip <= floor**(-2*r)*(F(2, h+3)**max(0, n-2*r)))


if __name__ == "__main__":
    laws()
    circle()
    transfer()
    print(dict(counts))
    print(sum(counts.values()), "exact assertions passed")
