"""Finite exact tests for the anchored fourth-order comparison."""
from collections import Counter
from fractions import Fraction as F
from math import prod
from random import Random
import sympy as sp

checks = Counter()
rng = Random(534)


def ck(test, answer):
    if not answer:
        raise AssertionError(test)
    checks[test] += 1


def tracepoly(matrix):
    return sum((-1)**(j+1)*sp.trace(matrix**j)/j for j in range(1, 5))


h = sp.Symbol('h')
for _ in range(30):
    U = sp.Matrix(3, 3, [rng.randint(-4, 4) for _ in range(9)])
    B = U.T*U+sp.eye(3)
    R = sp.Matrix(3, 3, [rng.randint(-4, 4) for _ in range(9)])
    D = B+R-R.T
    G = D.inv()
    ck('inverse', G*D == sp.eye(3))
    polynomial = sp.Poly(tracepoly(h*G), h)
    # Differentiate the determinant instead of expanding a logarithm.
    P = sp.Poly((D+h*sp.eye(3)).det(), h)
    residual = P.diff()-polynomial.diff()*P
    for i in range(4):
        ck('real log derivative', residual.nth(i) == 0)
    E = sp.Matrix([1, -2, 3])*sp.Matrix([[0, sp.I, -1]])
    for z in [1+sp.I, 1-2*sp.I, -1, -3]:
        Y = (z*sp.eye(3)+E)*G
        ck('complex determinant', sp.cancel((sp.eye(3)+Y).det()*D.det() -
                                           (D+z*sp.eye(3)+E).det()) == 0)
        X = z*G
        for j in range(1, 5):
            terms = [Y**i*E*G*X**(j-1-i) for i in range(j)]
            ck('ordered difference',
               (Y**j-X**j-sum(terms, sp.zeros(3))).applyfunc(sp.expand) == sp.zeros(3))

J = sp.Matrix([[0, 1], [-1, 0]])
for _ in range(55):
    vals = sorted(rng.choices([0, 0, 1, 2, 3, 4, 5], k=4))
    units = rng.choices([1, -1, sp.I, -sp.I], k=8)
    U = sp.diag(*units)
    original = U*sp.diag(*(x*J for x in vals))*U.T
    for r in range(1, 5):
        A = U*sp.diag(*(max(x, r)*J for x in vals))*U.T
        ck('rank', (A-original).rank() == 2*sum(x < r for x in vals))
        ck('lift', abs(A.det()) == prod(max(x, r)**2 for x in vals))
        ck('skew', A == -A.T)
        ck('maximum', max(r**k*prod(vals[k:]) for k in range(5))**2 == abs(A.det()))

nodes = [F(i, 8) for i in range(5)]
for i in range(-99, 100):
    x = F(i, 3)
    l = [prod((x-y)/(z-y) for y in nodes if z != y) for z in nodes]
    for j in range(5):
        ck('five nodes', sum(t*z**j for t, z in zip(l, nodes)) == x**j)
    ck('fixed constant', sum(abs(t) for t in l) <= 5*268**4)
for j in range(3, 88):
    a = F(1, 2**j)
    b = a*a
    ck('fifth moment', sum(F(1, 2**n) for n in range(j)) < 2)
    ck('cartan length', 4*a*a/128 < b/2)
    ck('nested costs', a**4 < a*a < a)
    ck('hats', (a**(-3))**(-2) == a**6)
    for p in range(1, 13):
        C1, C2 = j+p, (j+p)**2
        B1, B2 = p*C1+2, p*C2+2
        ck('first event', p*C1*a-B1*a <= -a)
        ck('second event', p*C2*b-B2*b <= -b)
        y = -(F(1, 2)+F(p, 24))*b
        u = -2*b
        factor = -y/(y-u)
        ck('convex sign', 0 <= factor <= 1)
        ck('affine cancellation', y+factor*(y-u) == 0)
        ck('secant', abs(y*y+factor*(y*y-u*u)) <= 4*b*b)
print(dict(checks))
print("Total", sum(checks.values()))
