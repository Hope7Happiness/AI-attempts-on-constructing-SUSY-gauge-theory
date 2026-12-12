"""Exact finite fixtures for the strip transfer and determinant estimates."""
from collections import Counter
from fractions import Fraction as Q
from itertools import product
from math import comb

import sympy as s

counts = Counter()


def check(key, value):
    if not value:
        raise AssertionError(key)
    counts[key] += 1


def traces():
    eye = s.eye(2)
    for a, b, c in product(range(-2, 3), repeat=3):
        x = s.Matrix([[a, b], [0, c]])
        A = x.T*x
        for d in range(-2, 3):
            S = s.Matrix([[0, d], [-d, 0]])
            M = A+S
            for p in (2, 4, 6, 8):
                check('skew', s.trace((M.T*M)**(p//2)) <= s.trace((A*A+4*S.T*S)**(p//2)))
            for u in eye.columnspace():
                for v in (eye[:, 0], eye[:, 1], s.Matrix([s.Rational(3, 5), s.Rational(4, 5)])):
                    w, z = (u+v)/2, (u-v)/2
                    check('vector', u.dot(M*v) == w.dot(A*w)-z.dot(A*z)+2*z.dot(S*w))


def transfer():
    # A finite central convolution with one retained site action.
    P = s.ones(4)/4
    A = s.Matrix(4, 4, lambda i, j: (7, 3, 2, 3)[(j-i) % 4])
    check('gauge', P*A == A*P and P*P == P and A.is_positive_definite)
    for h in (2, 3, 5):
        D = s.diag(1, h, h**2, h**3)
        B = D*A*D.inv()
        for n in (4, 6, 8, 10, 12):
            for ell in range(1, n):
                left = s.trace((P*A)**(n-ell)*B**ell)
                right = s.trace((P*A)**(n-ell)*D*A**ell*D.inv())
                check('telescope', left == right)
                check('holder', left**n <= s.trace((P*A)**n)**(n-ell)*s.trace((B.T*B)**(n//2))**ell)
        for i, j in product(range(4), repeat=2):
            check('bond', B[i, j] == A[i, j]*s.Rational(h)**(i-j))
    for n in (4, 6, 8, 10):
        for i in range(3):
            bonds = set()
            for h in (0, 1):
                x = tuple(h*int(i == a) for a in range(3))
                for j in range(3):
                    bonds.add((x, j))
                    bonds.add((tuple((x[a]-int(a == j)) % n for a in range(3)), j))
            check('incident', len(bonds) == 11 and Q(3, 2)*len(bonds) <= 18)


def subtraction():
    z = s.symbols('z', real=True)
    f = s.log(1+z)-z+z*z/2-z**3/3
    for j in range(1, 5):
        check('subtraction', s.diff(f, z, j).subs(z, 0) == (0 if j < 4 else -6))
    X = s.Matrix([[0, 1], [-2, 3]])
    Y = s.Matrix([[4, -2], [1, 0]])
    for a, b in product(range(-2, 3), repeat=2):
        M, N = X+a*Y, b*X+Y
        for k in range(1, 4):
            check('ordered', M**k-N**k == sum((M**j*(M-N)*N**(k-1-j)
                                               for j in range(k)), s.zeros(2)))
    for q in range(1, 9):
        for b in (3, 9, 27):
            c = Q(b-1, 2*b)
            t = 1/(b*c)
            u = Q(1, 13)
            check('top', c**q*sum(comb(q, k)*(t/u)**k for k in range(q+1)) == (c+1/(b*u))**q)
    check('strip_scale', (Q(2, 3)-1)/2 == -Q(1, 6))
    check('fourth', 4*Q(1, 6) == Q(2, 3) and -2+Q(1, 6) < -Q(2, 3))


if __name__ == '__main__':
    traces()
    transfer()
    subtraction()
    print('long strip', dict(counts), 'total', sum(counts.values()))
