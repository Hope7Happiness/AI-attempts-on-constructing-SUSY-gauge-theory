"""Rational finite checks for the original-denominator Wilson comparison."""
from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import comb
from random import Random
import sympy as sp

checks = Counter()
rng = Random(8743)


def ck(key, value):
    if not value:
        raise AssertionError(key)
    checks[key] += 1


def sq(M):
    return (M.H*M).trace().expand()


for v, w, k, t in product(range(3), range(3), range(4), range(1, 5)):
    a = sp.Rational(1, 2**t)
    m = rng.choice([-a, -a/2, a/2, a])
    D = sp.Matrix([[v+a, k], [-k, w+a]])
    G = D.inv()
    delta = sp.diag(*[(rng.randint(-2, 2)+sp.I*rng.randint(-2, 2))*a
                       for j in range(2)])
    E = sp.eye(2)
    H = (m-a)*E+delta
    T = D+H
    M = T.H*T+a*a*E
    B = (G.H*M*G).expand()
    ck("perturbed matrix", B == ((E+H*G).H*(E+H*G)+a*a*G.H*G).expand())
    ck("positive determinant", B.det().expand() > 0)
    ck("log ratio argument", B.det().expand() == M.det().expand()/D.det()**2)
    ck("log upper argument", B.trace()-2 ==
       2*sp.re((H*G).trace())+sq(H*G)+a*a*sq(G))
    ck("quadratic bound", sq(H*G) <= 25*a*a*sq(G))
    ck("linear trace", sp.re((H*G).trace()) == (m-a)*G.trace()+
       sum(sp.re(delta[j, j])*G[j, j] for j in range(2)))
    ck("signed double", sp.diag(T, T.T).det().expand() == (T.det()**2).expand())

# For the local-source norm use all complementary principal minors.
for v, w, k in product(range(4), repeat=3):
    D = sp.Matrix([[v+sp.I, k], [-k, w-sp.I]])
    A = sp.zeros(4)
    A[:2, 2:], A[2:, :2] = D, -D.T
    ck("skew", A == -A.T)
    for a in [sp.Rational(1, 3), sp.Rational(1, 4), sp.Rational(1, 16)]:
        y = (sp.expand(D.det()*D.det().conjugate())+
             a**2*sum(A[j, l]*A[j, l].conjugate()
                      for j in range(4) for l in range(j+1, 4))+a**4)
        ck("all degrees", sp.expand((A.H*A+a*a*sp.eye(4)).det()-y*y) == 0)

# The direction of the supporting line after x=1+m.
# The polynomial examples have positive commuting coefficients. Dividing
# by the anchor gives the corresponding rational power tests.
for i in range(1, 13):
    for j in range(1, 16):
        a = F(1, 2**(i+2))
        m = F(j-8, 8)*a
        r = (1+m)/(1+a)
        ck("mass order", F(1, 2) <= r <= 1)
        # 1-r <= -log r <= (1-r)/r
        ck("log remainder", 0 <= (1+a)*(1-r)**2/r <= 8*a*a)
        ck("tangent sign", -(1+a)*(1-r) == m-a)
        for k in range(7):
            ck("positive slope", 0 <= F(k, 1)/(1+a) <= 6)
            ck("power tangent", r**k >= 1+k*(r-1))
        for d in range(1, 6):
            Z = sum(comb(d, k)*(1+a)**k for k in range(d+1))
            slope = sum(k*comb(d, k)*(1+a)**k for k in range(d+1))/Z
            ck("positive transfer", Z == (2+a)**d and 0 <= slope <= d)
            ck("tangent in powers", (2+m)**d/Z >= 1+slope*(r-1))
            second = sum(k*k*comb(d, k)*(1+a)**k for k in range(d+1))/Z
            ck("convexity", second-slope*slope >= 0)

for j in range(1, 21):
    q, beta = F(1, 2**j), 8**j
    ck("signed exponent", (q*q/beta)**3 == F(1, beta**5))
    ck("hard shells", 1-q**4+q**4*(q**(-4)-1) == 2*(1-q**4))
    for k in range(31):
        a = q*q*F(1, 2**k)
        V = 2**(4*(2*j+k))
        ck("small shells", a*a*(1+k) <= 2*a*q*q)
        ck("all fields", a*a*(1+2*j+k) <= 2*a)
        ck("finite term", a**(-1) <= V*q*q)
        ck("cost one", V*a*q*q >= 1)
        ck("error scale", a <= q*q)

print(dict(checks))
print("Total", sum(checks.values()))
