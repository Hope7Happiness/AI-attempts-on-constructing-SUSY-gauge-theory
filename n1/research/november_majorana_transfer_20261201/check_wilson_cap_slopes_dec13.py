"""Exact tests of the real support and averaged-secant pressure argument."""
from fractions import Fraction as F
from itertools import product
from math import prod
import sympy as sp

count = 0


def check(value):
    global count
    if not value:
        raise AssertionError(count)
    count += 1


def traces():
    # Real heights on both mass signs. The reference operator is kept
    # fixed while varying a nondiagonal Hermitian perturbation.
    m = sp.Symbol("m", real=True)
    gamma = sp.diag(1, -1)
    A = sp.Matrix([[m+1, 1], [1, -2-m]])
    K = A.inv()
    for j in range(-5, 6):
        B = A+sp.Matrix([[1, 2], [2, -1]])*sp.Rational(j, 41)
        G = B.inv()
        L = B*K-sp.eye(2)
        check((K-K.H*L+L.H*G*L-G).applyfunc(sp.cancel) == sp.zeros(2))
        check(sp.cancel(sp.trace(G*gamma)*B.det()-B.det().diff(m)) == 0)
        for i in range(-20, 21):
            x = sp.Rational(i, 73)
            check(B.subs(m, x).det() != 0)
            ell = L.subs(m, x)
            T = ell.T*G.subs(m, x)*ell
            check(T == T.T)


def interpolation():
    nodes = [F(j, 8) for j in range(5)]
    z = sp.Symbol('z')
    basis = [prod((z-y)/(x-y) for y in nodes if x != y) for x in nodes]
    for i in range(5):
        check(sp.expand(sum(h*x**i for h, x in zip(basis, nodes))-z**i) == 0)
    for i in range(4, 92):
        q, ell = F(1, 2**i), 3*i+1   # beta=2^(3i), algebraic log budget
        a, d = q/ell, q*q
        check(a*ell*q**3 == q**4)
        check(a**4 <= q**4)
        check(d+q**4/d == 2*q**2)
        check(sum(F(1, 2**(5*j))*((2**(j+1)*a)**4+q**4)
                  for j in range(21)) <= 34*q**4)
        if i >= 7:
            check(3*d < a)
            check(q**3*ell+q**4/a < q*q)
        if i >= 36:
            check(a*a > ell*ell*q**3)
        for s in (-1, 1):
            for j in range(-8, 9):
                x = s*a*(1+F(j, 32))
                check(abs(x-s*a) <= a/4)
                check(a/4096 <= abs(x)/2048)
                check(abs(x)-60*a/4096 >= a/4)


def averages():
    # Polynomial convex functions are integrated exactly.
    for t, h in product(range(-14, 15), range(1, 26)):
        y, d = F(t, 9), F(1, h)
        for k in (2, 4, 6, 8, 10):
            def primitive(x):
                return x**(k+1)/(k+1)
            for s in (-1, 1):
                sec = (primitive(y+s*2*d)-2*primitive(y+s*d)+primitive(y))/d**2
                check(s*(sec-k*y**(k-1)) >= 0)
                check(abs(sec-k*y**(k-1)) <= 2*d*k*(k-1)*(abs(y)+2*d)**(k-2))
    # Translate and rescale a single conjugate pair of logarithms.
    # The squared distance identities avoid floating point evaluation.
    for j, k, i in product(range(-24, 25), range(3), range(21)):
        s = F(i, 10)
        b, c = F(j, 4), F(1, 2**(50*k))
        h = b*b+c*c
        r = (s-b)**2+c*c
        if h >= 16:
            check(F(1, 4) <= r/h <= F(9, 4))
        else:
            check((s-b)**2 <= r <= 36)
        y, d = F(7, 31), F(1, 10**4)
        check((y+s*d-(y+b*d))**2+(c*d)**2 == d*d*r)
    x = sp.Symbol('x', positive=True)
    check(sp.integrate(-2*sp.log(x), (x, 0, 1)) == 2)


if __name__ == "__main__":
    traces()
    interpolation()
    averages()
    print("Wilson cap slopes:", count, "exact assertions passed")
