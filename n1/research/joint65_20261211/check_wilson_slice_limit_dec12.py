"""Rational tests of the slice limit. No external libraries."""
from collections import Counter
from fractions import Fraction as Q
from functools import lru_cache
from itertools import product

checks = Counter()


def check(k, cond):
    assert cond, k
    checks[k] += 1


def poly(a):
    return a if isinstance(a, tuple) else (Q(a),)


def add(*args):
    terms = [poly(a) for a in args]
    return tuple(sum(t[j] for t in terms if j < len(t))
                 for j in range(max(map(len, terms))))


def mul(*args):
    r = poly(1)
    for a in args:
        t = [Q(0)]*(len(r)+len(poly(a))-1)
        for i, x in enumerate(r):
            for j, y in enumerate(poly(a)):
                t[i+j] += x*y
        r = tuple(t)
    return r


def derivative(p):
    return tuple(i*x for i, x in enumerate(poly(p)) if i) or poly(0)


def gaussian(p, precision):
    moment, value = Q(1), Q(0)
    for i, c in enumerate(poly(p)):
        if i % 2 == 0:
            value += c*moment
            moment *= Q(i+1)/precision
    return value


def corrected():
    # v=exp(-b t^2/2), Y=exp(-s t^2/2)*u(t),
    # F=R^T R with upper-triangular shear entry w(t), d=ordinary derivative.
    t = poly((Q(0), Q(1)))
    for b, s, k in product((1, 3, 7), (1, 2, 4), (1, 2, 3, 4)):
        w = add(t, mul(k, t, t))
        u = [add(k, t), add(1, mul(t, t))]
        F = [[poly(1), w], [w, add(1, mul(w, w))]]
        alpha = mul(-b, t)

        def Yprime(row):
            return [add(derivative(z), mul(-s, t, z)) for z in row]

        def times(a, row):
            return [mul(a, z) for z in row]

        def form(x, A, y):
            p = add(*(mul(x[i], A[i][j], y[j]) for i, j in product(range(2), repeat=2)))
            return gaussian(p, 2*s+b)

        def diff(A):
            return [[derivative(v) for v in row] for row in A]

        Du = Yprime(u)
        DDu = Yprime(Du)
        Pu = [add(x, mul(Q(1, 2), alpha, y)) for x, y in zip(Du, u)]
        F1, F2 = diff(F), diff(diff(F))
        term = -form(u, F, DDu)+form(times(alpha, u), F, times(alpha, u))/4
        term += (form(u, F1, times(alpha, u))+form(u, F2, u))/2
        check("corrected energy", form(Pu, F, Pu) == term)
        for z in (1, t, w, mul(t, w)):
            left = form(Pu, F, times(z, u))+form(times(z, u), F, Pu)
            right = -form(u, F, times(derivative(z), u))-form(u, F1, times(z, u))
            check("cross term", left == right)


def adj(A):
    return tuple(tuple(x.conjugate() for x in col) for col in zip(*A))


def dot(A, B):
    return tuple(tuple(sum(x*y for x, y in zip(r, c)) for c in zip(*B)) for r in A)


def curl(z):
    return tuple(tuple((j == b)*z[a]-(j == a)*z[b] for j in range(len(z)))
                 for a in range(len(z)) for b in range(a+1, len(z)))


def symbols():
    # Exact small Gaussian integers. Component arithmetic stays below 2^20.
    ds = (0, -1+1j, -2, -1-1j)
    total = Q(0)
    for *z, t in product(ds, repeat=4):
        c, D = curl(z), curl(z+[t])
        a = int(sum((x*x.conjugate()).real for x in z))
        b = int((t*t.conjugate()).real)
        X = dot(adj(c), c)
        check("spatial curl", all(X[i][j] == (i == j)*a-z[i]*z[j].conjugate()
                                  for i, j in product(range(3), repeat=2)))
        P = dot(D, adj(D))
        check("full projection", dot(P, P) == tuple(tuple((a+b)*x for x in r) for r in P))
        check("temporal trace", sum(P[i][i] for i in (2, 4, 5)) == a+3*b)
        Y = dot(c, adj(c))
        check("spatial block", tuple(tuple(P[i][j] for j in (0, 1, 3))
                                      for i in (0, 1, 3)) == Y)
        if a+b:
            total += Q(2*a, a+b)
    check("trace shares", total == Q(3, 2)*(4**4-1))


def saturation():
    for r in map(Q, (2, 3, 4, 5, 7, 9)):
        a, h = r+1/r-2, r-1/r
        check("dispersion", h*h == a*(a+4))
        # Fourier coefficients r^(-|n|)/h solve the full scalar recursion.
        def G(n):
            return r**(-abs(n))/h
        for n in range(-6, 7):
            check("temporal inversion", (a+2)*G(n)-G(n-1)-G(n+1) == (n == 0))
        for q in (0, 1, h/a, Q(-2), Q(1, 2), Q(3, 5)):
            norm = a/(4*h)+a*a/(16*h)-q*a/8+(q*a)**2/(16*h)
            check("residual", norm == (h-q*a)**2/(16*h) >= 0)
            check("saturation", (norm == 0) == (q == h/a))


def ordered():
    # x=curvature coordinate in one nonzero mode,
    # derivative p=(sqrt(a)/2) d/dx on the Gaussian wavefunction.
    # Choose a square a with rational sqrt(a+4) by a Pythagorean triple.
    for u in (Q(3, 2), Q(2), Q(5, 2)):
        c = u-1/u
        h = c*(u+1/u)
        a = c*c
        precision = h/a
        pairs = {("x", "x"): a/h, ("x", "p"): -c/4,
                 ("p", "x"): c/4, ("p", "p"): -h/16}
        t = (Q(0), Q(1))

        @lru_cache(None)
        def wick(w):
            if not w:
                return Q(1)
            return sum(pairs[w[0], w[j]]*wick(w[1:j]+w[j+1:])
                       for j in range(1, len(w)))

        @lru_cache(None)
        def apply(w):
            if not w:
                return poly(1)
            r = apply(w[1:])
            if w[0] == "x":
                return mul(t, r)
            return mul(c/2, add(derivative(r), mul(-precision/2, t, r)))

        for n in range(11):
            for w in product("xp", repeat=n):
                check("ordered Wick", gaussian(apply(w), precision) == wick(w))
        apply.cache_clear()
        wick.cache_clear()


if __name__ == "__main__":
    corrected()
    symbols()
    saturation()
    ordered()
    print(dict(checks))
    print("Total", sum(checks.values()))
