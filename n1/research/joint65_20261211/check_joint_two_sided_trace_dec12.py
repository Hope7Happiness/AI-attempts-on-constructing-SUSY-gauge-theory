"""Exact finite checks of the two-sided inverse identities and mass bounds."""
from collections import Counter
from fractions import Fraction as F
from itertools import product
from random import Random
import sympy as sp

rng = Random(210390)
checks = Counter()


def ck(key, test):
    if not test:
        raise AssertionError(key)
    checks[key] += 1


def randmat(n):
    return sp.Matrix(n, n, [rng.randint(-2, 2)+sp.I*rng.randint(-2, 2)
                            for i in range(n*n)])


def zero(M):
    return all(sp.expand(a) == 0 for a in M)


for k in range(40):
    n = 3
    I = sp.eye(n)
    z = randmat(n)
    A = z+z.H
    if k % 4 == 0:
        A = sp.diag(1, 1, 0)*A*sp.diag(1, 1, 0)
    s = rng.randint(1, 6)
    G = (A-sp.I*s*I).inv()
    X, Y = randmat(n), randmat(n)
    U, W = (A-sp.I*s*I)*X-I, (A+sp.I*s*I)*Y-I
    ck("right", zero(X-G*(I+U)))
    ck("left", zero(Y.H-(I+W.H)*G))
    ck("two sides", zero(G-X+Y.H*U-W.H*G*U))
    ck("two signs", zero(G-G.H-2*sp.I*s*(A**2+s**2*I).inv()))
    ck("quadratic difference", zero(W.H*G*U-U.H*G.H*W -
       (W.H-U.H)*G*U-U.H*(G-G.H)*U-U.H*G.H*(U-W)))
    det = (A**2+s*s*I).det()
    ck("log derivative", sp.expand(sp.im(sp.trace(G))/2 -
       (A**2+s*s*I).adjugate().trace()*s/(2*det)) == 0)


for i in range(-10, 11):
    t = F(i, 3)
    c, s = (1-t*t)/(1+t*t), 2*t/(1+t*t)
    O = sp.Matrix([[c, s, 0], [-s, c, 0], [0, 0, 1]])
    E = O-sp.eye(3)
    ck("color", 2*E.trace() == -(E.T*E).trace())
    ck("rotation", O.T*O == sp.eye(3))


for n in range(1, 21):
    q = F(1, 4**n)
    beta = q**(-3)
    for j in range(2*n+1):
        s = F(1, 4**j)
        bands = [4**k*q for k in range(n+1)]
        ck("small sign", sum(v/s for v in bands if v <= s) <= F(4, 3))
        ck("large sign", sum(s/v for v in bands if v > s) <= F(1, 3))
        ck("root sum", sum(F(1, 2**(k-n+j)) for k, v in enumerate(bands)
                            if v > s) <= 1)
        ck("extra sum", sum(q*2**(n-k) for k in range(n+1)) <= F(2, 2**n))
        ck("low modes", q**4 == q/beta)
    for j in range(1, 41):
        a = q*q/2**j
        ck("constant mass", q**4*(1/(q*q)**2-1) <= 1)
        ck("log integral", sum(q*q*F(1+k, 2**k) for k in range(j+1))
           <= 4*q*q)
        ck("finite volume", 1/a-1/q**2 <= 1/a)
        ck("log gain", a*a*j <= q*q*a)


for a, b, c, k in product(range(1, 6), range(1, 6), range(1, 4), range(4)):
    W = sp.diag(a, b)
    D = W+c*sp.eye(2)+sp.Matrix([[0, k], [-k, 0]])
    G = D.inv()
    ck("energy", (G.T*G).trace() <= ((W+c*sp.eye(2))**(-2)).trace())
    ck("site traces", sum(abs((G*G)[i, i]) for i in range(2)) <= (G.T*G).trace())

print(dict(checks))
print("Total", sum(checks.values()))
