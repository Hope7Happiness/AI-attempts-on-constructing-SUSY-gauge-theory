"""Finite exterior-space verification at the original positive contact sign."""
from collections import Counter
from itertools import combinations, product
from math import prod

from sympy import Matrix, Rational as F, diag, eye, kronecker_product, zeros

checks = Counter()


def check(label, ok):
    if not ok:
        raise AssertionError((label, checks[label]))
    checks[label] += 1


def creation(i):
    op = zeros(16)
    for a in range(16):
        if not a & (1 << i):
            op[a+(1 << i), a] = (-1)**((a % (1 << i)).bit_count())
    return op


def quadratic(K):
    return sum((K[i, j]*create[i]*create[j]
                for i, j in combinations(range(4), 2)), zeros(16))


def exponential(G):
    return eye(16)+G+G**2/2


def hs2(M):
    return sum(x*x for x in M)


J = Matrix([[0, 1], [-1, 0]])
C = diag(J, -J)
create = [creation(i) for i in range(4)]
vac = eye(16)[:, :1]
for z, s, t in product((F(-7), F(0), F(1, 5), F(3, 2)),
                       (F(0), F(1, 37), F(3, 4)),
                       (F(0), F(1, 8), F(2, 3), F(1))):
    K = z*kronecker_product(J, eye(2))
    M = s*(K+t*eye(4))*C.inv()
    G = quadratic(s*C.inv())
    norm = 1+s*s*(t*t+z*z)
    check('skew', M.T == -M)
    check('scalar metric', eye(4)+M*M.T == norm*eye(4))
    check('flow inverse', exponential(t*G)*exponential(-t*G) == eye(16))
    om0 = exponential(quadratic(s*K*C.inv()))*vac
    om = exponential(quadratic(M))*vac
    check('flow', om == exponential(t*G)*om0)
    check('vacuum determinant', hs2(om)**2 == (eye(4)+M.T*M).det())
    b = [create[i].T-sum((M[i, j]*create[j] for j in range(4)), zeros(16))
         for i in range(4)]
    for i in range(4):
        check('vacuum', b[i]*om == zeros(16, 1))
        for j in range(4):
            check('annihilators', b[i]*b[j]+b[j]*b[i] == zeros(16))
            check('Gram', b[i]*b[j].T+b[j].T*b[i] == int(i == j)*norm*eye(16))
    for degree, seed in product(range(5), range(3)):
        coeffs = [(i*3+i*i*seed+2*seed+1) % 7 - 3 for i in range(16)]
        terms = [a*prod((create[i] for i in range(4) if (idx >> i) & 1),
                        start=eye(16))
                 for idx, a in enumerate(coeffs) if idx.bit_count() <= degree]
        v = sum(terms, zeros(16))*om
        n = hs2(v)
        if not n:
            continue
        L = Matrix.hstack(*(op*v for op in b))
        R = Matrix.hstack(*(op.T*v for op in b))
        check('degree', hs2(L) <= degree*n*norm)
        check('anomalous', hs2(R.T*L) <= degree*(n*norm)**2)
        check('paired', R.T*R+L.T*L == n*norm*eye(4))
        delta = abs((v.T*G*v)[0]/n - (om.T*G*om)[0]/hs2(om))
        check('log derivative', delta <= s*degree or
              (delta-s*degree)**2 <= 4*degree*s*s)
print(dict(checks))
print('Overlap fine contact by degree:', sum(checks.values()), 'exact checks passed')
