"""Rational finite checks for the complete Wilson skew-pair comparison."""
from collections import Counter
from fractions import Fraction as F
from functools import cache
from itertools import combinations, product
from math import prod
import sympy as sp

checks = Counter()


def ck(title, test):
    assert test, title
    checks[title] += 1


J = sp.Matrix([[0, 1], [-1, 0]])
I = sp.I


def pf(A):
    @cache
    def expand(indices):
        if not indices:
            return 1
        return sum((-1)**(j+1) * A[indices[0], indices[j]]
                   * expand(indices[1:j]+indices[j+1:])
                   for j in range(1, len(indices)))
    return sp.expand(expand(tuple(range(A.rows))))


def coefficients(A):
    n = A.rows
    return {s: pf(-A.extract(s, s))
            for k in range(0, n+1, 2)
            for s in combinations(range(n), k)}


# Full vacuum and every complementary principal coefficient in a rotated basis.
# The row ordering sign is fixed across all amplitudes and drops from the identity.
U = sp.eye(6)
for j, k in [(0, 4), (1, 3), (2, 5), (1, 4)]:
    U[:, j], U[:, k] = ((3*U[:, j]+4*U[:, k])/5,
                                         (-4*U[:, j]+3*U[:, k])/5)
U = sp.diag(1, I, I, -1, 1, I)*U
ck("unitary", U.H*U == sp.eye(6))


@cache
def skew(a):
    return U * sp.diag(*(x*J for x in a))*U.T


@cache
def full(a):
    return coefficients(skew(a))


u = 4
for a in product((0, 1, 3, 4, 7), repeat=3):
    A = skew(a)
    ck("skew", A == -A.T)
    ck("partners", all(A*U[:, 2*j+1].conjugate() == a[j]*U[:, 2*j]
                       and A*U[:, 2*j].conjugate() == -a[j]*U[:, 2*j+1]
                       for j in range(3)))
    c = prod(max(x, u) for x in a)
    probs = {s: F() for s in range(4)}
    mean = Counter()
    choices = [[(0, F(u-x, u)), (u, F(x, u))] if x < u
               else [(x, F(1))] for x in a]
    for outcome in product(*choices):
        b, weights = zip(*outcome)
        weight = prod(weights)
        M = b.count(0)
        probs[M] += weight
        for s, v in full(b).items():
            k = (6-len(s))//2
            if k < M:
                ck("saturation", v == 0)
            mean[s] += weight*v
    ck("probability", sum(probs.values()) == 1)
    for s, v in full(a).items():
        k = (6-len(s))//2
        prob = sum(probs[i] for i in range(k+1))
        ck("affine mean", mean[s] == v)
        ck("tail", prob <= 2**k*F(3, 4)**sum(2*x <= u for x in a))
        if k == 0:
            ck("vacuum", sp.expand(v*v.conjugate()) == (c*prob)**2)

for a in product((0, 4, 7), repeat=3):
    fillings = list(product(*[(-u, u) if x == 0 else (x,) for x in a]))
    for b in fillings:
        v = full(b)[tuple(range(6))]
        ck("filled modulus", sp.expand(v*v.conjugate()) ==
           prod(max(x, u) for x in a)**2)
    for s, v in full(a).items():
        ck("unbiased signs", v*len(fillings) == sum(full(b)[s] for b in fillings))


# Differentiate a genuinely moving congruence and compare with the two traces.
z = sp.Symbol("z", real=True)
Q = sp.eye(6)
Q[0, 0] = Q[3, 3] = (1-z*z)/(1+z*z)
Q[0, 3] = 2*z/(1+z*z)
Q[3, 0] = -Q[0, 3]
dQ = Q.diff(z).subs(z, 0)
for a in product((0, 1, 4, 5, 9), repeat=3):
    d = [0 if x in (0, u) else j+1 for j, x in enumerate(a)]
    A = skew(a)
    B = sp.diag(*(x*J for x in a))
    change = dQ*B+B*dQ.T+sp.diag(*(x*J for x in d))
    dA = U*change*U.T
    high = U.conjugate()*sp.diag(*(-J/x if x >= u else sp.zeros(2)
                                    for x in a))*U.H
    smooth = U.conjugate()*sp.diag(*(-J*x/(x*x+u*u) for x in a))*U.H
    ck("smooth inverse", (A.H*A+u*u*sp.eye(6))*smooth == A.H)
    ck("clipped variation", sp.expand(sp.trace(high*dA)/2) ==
       sum(F(y, x) for x, y in zip(a, d) if x >= u))
    ck("smooth variation", sp.expand(sp.trace(smooth*dA)/2) ==
       sum(F(x*y, x*x+u*u) for x, y in zip(a, d)))


# A real spin-scalar Wilson form with a noncommuting skew hopping part.
for b, w, v, t in product(range(4), range(5), range(4), range(4)):
    W = sp.diag(w, v)
    D = W-b*sp.eye(2)+t*J
    chir = sp.diag(1, -1)
    B = W+u*sp.eye(2)
    R = (D.T*D+u*u*sp.eye(2)).inv()*D.T
    G = (D+I*u*chir).inv()
    ck("Hermitian", D.T*chir == chir*D)
    ck("two shifts", (G+G.conjugate())/2 == R)
    H = (5+sp.Rational(b, u))**2*B.inv()-G.H*B*G
    ck("energy", all(sp.expand(x) >= 0 for x in (H[0, 0], H[1, 1], H.det())))

print(dict(checks))
print("Total", sum(checks.values()))
