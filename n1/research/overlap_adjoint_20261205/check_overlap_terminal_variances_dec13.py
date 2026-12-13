"""Exact two-ended inverse, connected restrictions and conditional means."""
from fractions import Fraction as F
from itertools import product
from math import comb

import sympy as sp


count = 0


def check(ok):
    global count
    if not ok:
        raise AssertionError(count)
    count += 1


def inverse():
    # The column plane of the terminal restriction lies inside the first
    # plane. Neither the first projection nor the test commutes with D.
    eye = sp.eye(4)
    first = eye[:3, :]
    terminal = first[1:, :]
    for a in range(1, 6):
        x = sp.Matrix([a, 2, -1, a+1])
        h = eye-2*x*x.T/x.dot(x)
        q = first*h
        p = terminal*h
        for i, j in product(range(3), repeat=2):
            K = sp.Matrix([[0, i, 0, j], [-i, 0, 1, 0],
                           [0, -1, 0, i+j], [-j, 0, -i-j, 0]])
            D = (eye+K).inv()
            for d in (D, sp.diag(0, 1, 1, 1)):
                check(d.T+d == 2*d.T*d)
                check(q.T*q*p.T == p.T)
                for z in (sp.S.Zero, sp.Rational(1, 1248), -sp.Rational(1, 625),
                          sp.Rational(1, 2), sp.S.One, sp.I/1248):
                    g = (d+z*(eye-d)+q.T*q).inv()
                    diff = ((1+z)**2*p*g*p.T - (1+z)*sp.eye(2) +
                            (1-z)*p*d*p.T - (1-z)**2*p*d*g*d*p.T)
                    check(diff.applyfunc(sp.cancel) == sp.zeros(2))


def cumulants():
    # Coefficients on j disjoint commuting Grassmann pairs. Recursion
    # for the coefficient of log E exp(A) under translation of A.
    def connected(values, weights):
        m = [sum(w*x**k for w, x in zip(weights, values)) for k in range(10)]
        c = [F(0)]
        for j in range(1, len(m)):
            c.append(m[j]-sum(comb(j-1, i-1)*c[i]*m[j-i] for i in range(1, j)))
        return c

    for data in product(range(-2, 3), repeat=3):
        w = [F(1, 2), F(1, 3), F(1, 6)]
        raw = connected(data, w)
        for d in (F(1), F(1, 9), F(1, 100)):
            shifted = connected([F(4, 7)+d*u for u in data], w)
            for j in range(1, 10):
                check(shifted[j] == (F(4, 7) if j == 1 else 0)+raw[j]*d**j)
    for j in range(1, 7):
        for degrees in product((0, 1, 2), repeat=j):
            check(sum(F(a, 2) for a in degrees) == F(sum(degrees), 2))


def mixed():
    for points in product(range(-2, 3), repeat=3):
        for u in ((1, 2, 3), (0, 1, 0), (2, 0, 1)):
            for v in ((1, 0, 0), (0, 3, 2), (1, 1, 1)):
                a, b = sum(u), sum(v)
                h = F(sum(t*x for t, x in zip(u, points)), a)
                g = F(sum(t*x for t, x in zip(v, points)), b)
                within = sum(t*(x-g)**2 for t, x in zip(v, points))
                both = within+b*(h-g)**2
                check(both == sum(t*(x-h)**2 for t, x in zip(v, points)))
                check(0 <= both <= 16*b)
                for x in (F(1, 5), F(1, 101), F(1, 2**17)):
                    joint = [(c+x*d) for c, d in zip(u, v)]
                    avg = (a*h+x*b*g)/(a+x*b)
                    var = sum(t*(y-avg)**2 for t, y in zip(joint, points))
                    zero = sum(t*(y-h)**2 for t, y in zip(u, points))
                    check(x*both-(var-zero) == x**2*b**2/(a+x*b)*(h-g)**2)


if __name__ == "__main__":
    inverse()
    cumulants()
    mixed()
    print(f"overlap terminal variances: {count} exact assertions passed")
