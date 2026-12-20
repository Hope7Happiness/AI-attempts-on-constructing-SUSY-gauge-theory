"""Exact tests for the paired exterior minor estimate. Issue #305.
Li Botao, operator. OpenAI Codex GPT-6. No numerical integration.
"""
from collections import Counter
from functools import lru_cache
from itertools import combinations, product
from math import comb, factorial
from sympy import I, Matrix, Rational as R, Symbol, diag, eye, zeros, expand

hits = Counter()


def check(tag, value):
    if not value:
        raise AssertionError(tag)
    hits[tag] += 1


def equal(tag, left, right):
    pairs = zip(left, right) if isinstance(left, Matrix) else [(left, right)]
    for a, b in pairs:
        check(tag, expand(a-b) == 0)


@lru_cache(None)
def exterior(k):
    return tuple(combinations(range(6), 2*k))


@lru_cache(None)
def contraction(k, l):
    rows, cols = exterior(l), exterior(k)
    w = zeros(len(rows), len(cols))
    for i, s in enumerate(cols):
        full = [m for m in range(3) if 2*m in s and 2*m+1 in s]
        for c in combinations(full, k-l):
            v = tuple(m for m in s if m//2 not in c)
            w[rows.index(v), i] = 1
    return w


def vol(a):
    if a.cols == 0:
        return Matrix([1])
    return Matrix([a.extract(s, range(a.cols)).det().expand()
                   for s in exterior(a.cols//2)])


def finite():
    j = Matrix([[0, -1], [1, 0]])
    q = diag(j, j, j)
    w = diag(I, -I, j, 1, 1)
    u = eye(6)
    u[:4, :4] = Matrix([[3, 0, 4, 0], [0, 3, 0, 4],
                        [-4, 0, 3, 0], [0, -4, 0, 3]])/5
    v = eye(6)
    v[2:, 2:] = u[:4, :4]
    z = Symbol('z', real=True)
    cases = []
    for a in (eye(6), u*w*v, v*w*u*v):
        equal('isometric', a.H*a, eye(6))
        equal('paired', q*a.conjugate(), a*q)
        for k in range(4):
            b = a[:, :2*k]
            g = vol(b)
            for l in range(k+1):
                x = eye(len(exterior(k)))
                for m in range(k, l, -1):
                    x = contraction(m, m-1)*x
                equal('divided contractions', x, factorial(k-l)*contraction(k, l))
                y = zeros(len(exterior(l)), 1)
                for s in combinations(range(k), l):
                    cols = [i for h in s for i in (2*h, 2*h+1)]
                    y += vol(b[:, cols])
                equal('subplanes', contraction(k, l)*g, y)
            cases.append((k, b, g))
    for k, a, g in cases:
        for l, b, h in cases:
            s = min(k, l)
            cross = a.H*b
            gram = cross*cross.H if k <= l else cross.H*cross
            expr = 0
            for m in range(s+1):
                c = expand(((contraction(k, m)*g).H*(contraction(l, m)*h))[0])
                check('nonnegative coefficient', c.is_nonnegative)
                expr += c*z**m
            equal('all paired minors', expr**2, (eye(2*s)+z*gram).det())
            avg = a*a.H+b*b.H-eye(6)
            top = expr.coeff(z, k) if k == l else 0
            equal('physical root', top**2, avg.det())
            t = R(1, 47)
            lifted = sum(t**(k+l-2*m)*
                         ((contraction(k, m)*g).H*(contraction(l, m)*h))[0]
                         for m in range(s+1))
            equal('inhomogeneous exponential', lifted,
                  expand(t**(k+l)*expr.subs(z, 1/t**2)))


def bounds():
    for n in (1, 2, 3, 4):
        for k, l in product(range(n+1), repeat=2):
            h, s = abs(k-l), min(k, l)
            for cs in product((R(0), R(1, 200), R(3, 5), R(1)), repeat=s):
                base = R(1) if k == l else R(0)
                for c in cs:
                    base *= c**2
                for eps in (R(1, 512), R(1, 17)):
                    alpha = n*eps
                    e = (eps**2*(1+1/alpha))
                    comparison = R(1)
                    lower = R(1)
                    upper = eps**h
                    for c in cs:
                        comparison *= c*c+e
                        upper *= (c+eps)**2
                        lower *= max(0, c-eps)**2
                    check('upper by squared shift', upper <=
                          (1+alpha)**s*eps**h*comparison)
                    if h == 0:
                        first = sum(c*prod_except(cs, i)
                                    for i, c in enumerate(cs))
                        check('one deleted pair', base-lower <= 2*eps*first)
                        check('quadratic estimate', first**2 <=
                              k*base*sum(prod_except(cs, i)
                                         for i in range(k)))
            for m in range(s+1):
                check('contraction dimension', comb(n, s-m) <=
                      R(n**(s-m), factorial(s-m)))


def prod_except(cs, i):
    t = R(1)
    for j, c in enumerate(cs):
        if j != i:
            t *= c*c
    return t


if __name__ == '__main__':
    finite()
    bounds()
    print(*sorted(hits.items()), sep='\n')
    print(sum(hits.values()), 'exact checks')
