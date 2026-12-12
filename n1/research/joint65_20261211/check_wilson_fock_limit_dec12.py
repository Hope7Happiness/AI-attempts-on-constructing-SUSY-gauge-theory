"""Exact two-mode Fock matrices and independent finite checks. Python 3."""
from collections import Counter
from fractions import Fraction as Q
from itertools import product

checks = Counter()


def check(k, ok):
    assert ok, k
    checks[k] += 1


def adj(a):
    return tuple(zip(*a))


def scale(t, a):
    return tuple(tuple(t*x for x in row) for row in a)


def add(*args):
    return tuple(tuple(map(sum, zip(*rows))) for rows in zip(*args))


def mul(a, b):
    return tuple(tuple(sum(x*y for x, y in zip(r, s)) for s in adj(b)) for r in a)


def power(a, n):
    u = eye
    for _ in range(n):
        u = mul(u, a)
    return u


def tr(a):
    return sum(r[i] for i, r in enumerate(a))


def diag(*entries):
    return tuple(tuple(x*int(i == j) for j in range(4))
                 for i, x in enumerate(entries))


eye = diag(1, 1, 1, 1)
zero = scale(0, eye)


def annihilator(j):
    return tuple(tuple((-1)**((x & (j-1)).bit_count())*int(x & j != 0 and y == x-j)
                       for x in range(4)) for y in range(4))


c, d = annihilator(1), annihilator(2)
rows = (c, d, adj(c), adj(d))


def lin(row):
    return add(*(scale(x, a) for x, a in zip(row, rows)))


def anti(a, b):
    return add(mul(a, b), mul(b, a))


def fock():
    # Parametrize a rational circle so both eigenvalues are rational.
    for r, u in product(map(Q, (2, 3, 4, 7)), (0, -2, Q(2, 3), Q(-1, 3), 7)):
        h = (r+u*u/r)/(1+u*u)
        p = u*(h-1/r)
        check("pair energy", h*h+p*p+1 == h*(r+1/r))
        left = add(eye, scale(-p, mul(c, d)))
        F = mul(mul(left, diag(h*h, h, h, 1)), adj(left))
        q = h*h+p*p
        S = scale(1/h, ((q, 0, 0, -p), (0, q, p, 0),
                        (0, p, 1, 0), (-p, 0, 0, 1)))
        inv = add(scale(r+1/r, eye), scale(-1, S))
        check("inverse", mul(S, inv) == eye)
        for x, row in zip(rows, S):
            check("intertwiner", mul(F, x) == mul(lin(row), F))
        for i, j in product(range(2), repeat=2):
            check("joint contact", anti(lin(inv[i]), rows[2+j])
                  == scale(Q(i == j)/h, eye))
        project = scale(1/(r-1/r), add(S, scale(-1/r, eye)))
        check("positive energy", mul(project, project) == project and tr(project) == 2)
        b = [lin(row) for row in project]
        for a in b:
            check("annihilator", mul(F, a) == scale(r, mul(a, F)))
            for v in b:
                check("isotropic", anti(a, v) == zero)
        occ = add(*(mul(adj(a), a) for a in b))
        twice = scale(Q(1, 2), mul(occ, add(occ, scale(-1, eye))))
        once = add(occ, scale(-2, twice))
        vac = add(eye, scale(-1, once), scale(-1, twice))
        check("multiplicities", [tr(a) for a in (vac, once, twice)] == [1, 2, 1])
        check("spectrum", F == scale(h, add(scale(r, vac), once, scale(1/r, twice))))
        for a in b:
            check("right vacuum", mul(a, vac) == zero)
        for n in (1, 3, 5, 12):
            G = power(F, n)
            check("thermal occupation", tr(mul(G, occ))*(1+r**n) == 2*tr(G))
            check("trace product", tr(G) == (h*r)**n*(1+r**(-n))**2)
        words = [mul(x, y) for x, y in product(rows, repeat=2)]
        pairs = [tr(mul(vac, a)) for a in words]
        for i, j, k, l in product(range(4), repeat=4):
            val = tr(mul(vac, mul(words[4*i+j], words[4*k+l])))
            check("ordered contraction", val == pairs[4*i+j]*pairs[4*k+l]
                  - pairs[4*i+k]*pairs[4*j+l]+pairs[4*i+l]*pairs[4*j+k])


def tangent():
    # K need not commute with F. Differentiate at an exactly rational
    # exponential with integer exponents (logarithms in units log 2).
    L = ((2, 1, 0, 1), (1, 3, 1, 0), (0, 1, 3, -1), (1, 0, -1, 4))
    K = mul(L, L)
    for n, exps in product((3, 4, 7), ((2, 0, -1, 1), (-1, -1, 3, -2))):
        H = diag(*exps)

        def trace_at(x):
            D = diag(*(x**i for i in exps))
            T = mul(mul(L, mul(D, D)), L)
            spatial = mul(mul(D, K), D)
            derivative = mul(mul(L, mul(H, mul(D, D))), L)
            z = tr(power(T, n))
            check("center", z == tr(power(spatial, n)))
            check("pressure derivative", tr(mul(derivative, power(T, n-1)))
                  == tr(mul(H, power(spatial, n))))
            return z
        check("convexity", trace_at(Q(2))**2 <= trace_at(Q(1))*trace_at(Q(4)))


def symbol():
    for m, *angles in product((Q(-1, 2), Q(-1, 2592), Q(0), Q(1, 2)),
                              *[(Q(-1), Q(-3, 5), Q(0), Q(4, 5), Q(1))]*3):
        w = [1-x for x in angles]
        H = m+4-sum(angles)
        diff = (H-1)**2+sum(1-x*x for x in angles)
        check("gap", diff == m*m+2*(1+m)*sum(w)
              +2*sum(x*y for i, x in enumerate(w) for y in w[i+1:]))
        check("zero", (diff == 0) == (m == 0 and sum(w) == 0))


if __name__ == "__main__":
    fock()
    tangent()
    symbol()
    print(dict(checks))
    print("Total", sum(checks.values()))
