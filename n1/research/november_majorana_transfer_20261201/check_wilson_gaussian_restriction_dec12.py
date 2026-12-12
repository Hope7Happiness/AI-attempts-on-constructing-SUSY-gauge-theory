"""Exact cut-Gaussian and reflection checks. Finite fixtures only."""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations, product
from random import Random
import sympy as sp

checks = Counter()
rng = Random(535)


def ck(key, answer):
    if not answer:
        raise AssertionError(key)
    checks[key] += 1


x, y, z, b, r = sp.symbols('x y z b r', positive=True)
ck('midpoint', sp.expand((z-x)**2+(z-y)**2-2*(z-(x+y)/2)**2-(x-y)**2/2) == 0)
tail = sp.integrate(2*sp.pi**2*z**3*(2*b/sp.pi)**2*sp.exp(-2*b*z**2),
                    (z, r/4, sp.oo))
ck('tail', sp.simplify(tail-(1+b*r**2/8)*sp.exp(-b*r**2/8)) == 0)
ck('unit norm', sp.simplify(tail.subs(r, 0)) == 1)
# e^x >= 1+x+x^2/2 and x>=16 on the stated cap.
for t in range(16, 630):
    ck('half', 2*(1+t) <= 1+t+F(t*t, 2))
    ck('split', 1+t <= 2*(1+F(t, 2)))
    ck('ball', 4*F(1, 16) <= 1 and F(1, 4)**2 <= F(t, 2))

for n in (2, 4, 6, 8):
    N = 4*n
    ck('cost', 6*N**4//n**4 == 1536)
    for mu, nu in combinations(range(4), 2):
        # A face with its lower vertex at offset one in all coordinates.
        vertices = [tuple(1+s*(j == mu)+t*(j == nu) for j in range(4))
                    for s, t in product((0, 1), repeat=2)]
        seen = set()
        for cell in product(range(n), repeat=4):
            points = [tuple(4*i+(4-a if i % 2 else a) for i, a in zip(cell, v))
                      for v in vertices]
            ck('strict interior', all(all(0 < a % 4 < 4 for a in v) for v in points))
            ck('new cell', not any(v in seen for v in points))
            seen.update(points)
            edges = [sum(abs(h-k) for h, k in zip(points[0], q)) for q in points]
            ck('reflection', edges == [0, 1, 1, 2])
        ck('replicas', len(seen) == 4*n**4)

# Positive Gram endpoints whose difference is indefinite.
X = sp.Matrix([[4, 1], [1, 4]])
Y = sp.Matrix([[4, 0], [0, 4]])
K = X*X.T
cut = Y*Y.T
H = K-cut
ck('comparison', all(s >= 0 for s in H) and H.det() < 0)
for n in (2, 4, 6, 8):
    for t in range(21):
        W = cut+sp.Rational(t, 20)*H
        S = sp.diag(1+rng.randint(1, 3), 1+rng.randint(1, 3))
        A = S*W*S
        B = S*H*S
        T = A**4
        U = A*B*(A**2)
        ck('Gram', W.det() > 0 and W[0, 0] > 0)
        ck('slab reversal', U.T == A**2*B*A)
        P = sp.diag(1, -1)
        v = sp.trace(T**n)
        for parity in (sp.eye(2), P):
            w = sp.trace(parity*U*T**(n-1))
            ck('slab trace', abs(w)**n <= v**(n-1)*sp.trace((U.T*U)**(n//2)))
        ck('one mark', sp.trace(A**(4*n-1)*B) == sp.trace(U*T**(n-1)))
        ck('spatial sign', sp.trace(A**(4*n)*sp.diag(t, 20-t)) >= 0)
print(dict(checks))
print('Total', sum(checks.values()))
