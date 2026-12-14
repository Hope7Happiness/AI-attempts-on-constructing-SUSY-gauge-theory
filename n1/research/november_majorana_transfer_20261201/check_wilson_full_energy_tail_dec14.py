"""Exact checks on the full-row energy estimate, independent of any spin cutoff."""
from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import prod

from sympy import Matrix, Rational, diag, eye, kronecker_product

checks = Counter()


def check(label, ok):
    if not ok:
        raise AssertionError((label, checks[label]))
    checks[label] += 1


for n, seed in product(range(2, 6), range(5)):
    L = diag(*(Rational(1, 1+seed+i) for i in range(n)))
    v = Matrix([seed+i-1 for i in range(n)])
    M = eye(n)+v*v.T/(1+v.dot(v))
    W = Matrix(n, n, lambda i, j: ((5*i*j+2*i+seed+3*j) % 11)-5)
    G = M*L
    T = G.T*G
    Tp = G*G.T
    A, B = M*W*M.inv(), M.inv()*W*M
    E = L.inv()*W*L-L*W*L.inv()
    check('exact intertwining', T*E*T == G.T*A*G*T-T*G.T*B*G)
    check('noncommuting order', A*Tp == Tp*B+G*E*G.T)

# Paired diagonal bases with an independent nondiagonal spectator column.
for n, seed in product(range(2, 6), range(5)):
    h = diag(*(Rational(1, i+2) for i in range(n)))
    T = h*h
    X = Matrix(n, n, lambda i, j: 1+(i+seed*j+2*i*j) % 7)
    A = Matrix(n, n, lambda i, j: ((i+3*j+seed+2*i*j) % 11)-5)
    B = Matrix(n, n, lambda i, j: ((4*i+j+seed+i*j) % 7)-2)
    E = h.inv()*(A*T-T*B)*h.inv()

    def shift(Y, twice):
        return h**twice*Y*h**(-twice)

    for z in range(-4, 5):
        check('contracted sums', A*shift(X, z) ==
              shift(B*shift(X, z-2), 2)+shift(E*shift(X, z-1), 1))

# Count all possible changes at repeated links and both orientations.
for n in range(1, 13):
    for a in range(n+1):
        sizes = (2*a, 2*(n-a), 4)
        check("shifts", prod(2*s+1 for s in sizes) <= (4*n+9)**3)
        for root, l in product((1, 2, 13, 151), (0, 1, 7, 49, 10**5)):
            beta = root**2
            Y = 1+F(l, root)
            for s in sizes:
                top = sum((F(l+k+2, beta) for k in range(s)), F(0))
                check('linear adjacent', top*root <= 24*n*n*Y)
                check('ratio product',
                      prod(1+2*F(l+k+2, beta) for k in range(s)) <=
                      (16*n*Y)**s)

J = Matrix([[0, 1], [1, 0]])
Z = diag(1, -1)
for n in range(2, 6):
    rows = [kronecker_product(*([Z]*i+[J]+[eye(2)]*(n-i-1)))
            for i in range(n)]
    for i, j in product(range(n), repeat=2):
        check("odd translates", rows[i]*rows[j]+rows[j]*rows[i] ==
              (2 if i == j else 0)*eye(2**n))

# d in [2^k,2^(k+1)); replace log(2+H) by a binary upper bound.
for k, C in product(range(6, 70), (1, 3, 13, 101)):
    d = 2**k
    H = d//(8*C*(k+2))
    if H:
        check("choice of length", 8*C*H*(H+2).bit_length() <= d)
        check("length lower", 16*C*H*(k+2) >= d)
    for u in (F(1, 8), F(1, 20)):
        check("negative tail", C-u*(2*C/u) <= -u*(2*C/u)/2)
print(dict(checks))
print("Wilson full energy tail:", sum(checks.values()), "exact checks passed")
