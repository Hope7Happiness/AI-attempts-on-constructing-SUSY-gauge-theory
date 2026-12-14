"""Exact finite tests for the growing Wilson orders. No fitted constants."""
from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import comb, factorial, prod

from sympy import Poly, ZZ, chebyshevt, cyclotomic_poly, symbols

counts = Counter()


def check(label, ok):
    if not ok:
        raise AssertionError((label, counts[label]))
    counts[label] += 1


# Repeated hops on three links. Adjoint hops have doubled-spin cost two.
for r in product(range(7), repeat=3):
    changes = tuple(product(*(range(-v, v + 1) for v in r)))
    check('shift count', len(changes) == prod(2*v+1 for v in r))
    check('exponential', len(changes) <= 3**sum(r))
    # Fix a translation before summing orthogonal blocks, on either input.
    for h in (r, tuple(-v for v in r)):
        targets = {tuple(v+w for v, w in zip(l, h))
                   for l in product(range(7), repeat=3)}
        check('orthogonal', len(targets) == 7**3)

for beta, H, M in product((1, 4, 9, 100, 625), range(1, 18), range(0, 60, 5)):
    root = next(x for x in range(1, 26) if x*x == beta)
    y = 1 + F(M, root)
    # H adjacent changes, starting at labels no greater than M.
    terms = [F(M+j+2, beta) for j in range(H)]
    check('linear', root*sum(terms) <= 3*H**2*y)
    base = 1 + F(H+M, beta)
    check('product', prod(1+2*x for x in terms) <= (5*base)**H)
    q = 4*H
    check('moment', H*factorial(q) <= (2*q)**q)

# Diagonal powers tagged by actual left, intermediate and spectator indices.
# An imaginary shift is a pair of inverse phases in Z/13, independent
# of the real exponential tilt. Keep all density exponents in units 1/N.
for N, r, j in product((96, 180, 360), range(-2, 3), range(13)):
    a0, b = F(N, 4)-2, F(2)
    check('interval intermediate', 2*b-4+r == r)
    check('interval spectator', a0+4-r == F(N, 2)-r-a0)
    for a in (F(N, 6)+r, F(N, 3)+r):
        u = F(N, 48)
        check('Schatten', (u+a/2)+(F(N, 2)-a/2-u) == F(N, 2))
        check('interior', min(u, a/2, F(N, 2)-a-u) >= 2)
        for i, k in ((1, 7), (2, 2), (12, 3)):
            check('phase', (k-j) % 13 == ((i-j)-(i-k)) % 13)

for p in range(36):
    check('Cauchy sum', sum(comb(p, j)*factorial(j)*factorial(p-j)
                            for j in range(p+1)) == (p+1)*factorial(p))
    check('even moment', factorial(2*p) <= 4**p*factorial(p)**2)

# Cosine-node orthogonality modulo the cyclotomic polynomial of order
# 4n, using twice the cosine for each factor, including frequency zero.
x = symbols('x')
for n in range(1, 17):
    modulus = Poly(cyclotomic_poly(4*n, x), x, domain=ZZ)

    def trace(k):
        coeff = Counter((sign*(2*j+1)*k) % (4*n)
                        for j in range(n) for sign in (-1, 1))
        pol = Poly.from_dict({(i,): v for i, v in coeff.items()}, x, domain=ZZ)
        return pol.rem(modulus).as_expr()

    sums = [trace(k) for k in range(2*n)]
    for i, j in product(range(n), repeat=2):
        target = 0 if i != j else 2*n if i else 4*n
        check('cosine Gram', sums[i+j]+sums[abs(i-j)] == target)

    # In the Chebyshev basis a derivative of T_n has positive entries
    # of total mass n^2. Verify both endpoints and every coefficient.
    basis = [Poly(chebyshevt(j, x), x) for j in range(n+1)]
    weights = Counter({n: 1})
    orig = basis[n]
    for p in range(n+2):
        check('all coefficients', sum(v*basis[k] for k, v in weights.items())
              == orig if weights else orig.is_zero)
        check('derivative cost', sum(weights.values()) <= n**(2*p))
        new = Counter()
        for j, v in weights.items():
            for k in range(j):
                new[abs(j-1-2*k)] += j*v
        weights, orig = new, orig.diff()

print(dict(counts))
print('Wilson growing time orders:', sum(counts.values()), 'exact checks passed')
