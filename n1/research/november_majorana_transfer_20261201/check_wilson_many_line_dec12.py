"""Exact finite checks for imaginary Wilson steps, interlacing and dyadic costs."""
from fractions import Fraction as F
from itertools import product
from math import prod
from random import Random

from sympy import I, Matrix, Rational, eye, zeros, kronecker_product as kron

passed = 0
rng = Random(628267)


def check(condition):
    global passed
    assert condition
    passed += 1


# Original Wilson temporal frame, not the donor's chiral frame.
x, y, z = Matrix([[0, 1], [1, 0]]), Matrix([[0, -I], [I, 0]]), Matrix.diag(1, -1)
gamma = [kron(z, eye(2))] + [-kron(y, q) for q in (x, y, z)]
C = kron(x, I*y)
J = C*gamma[0]*gamma[1]*gamma[2]*gamma[3]
check(J.H*J == eye(4))
for g in gamma:
    check(g.conjugate()*J == J*g)
    check(C*g == -g.T*C)


def rotation(i, j, s):
    R = eye(3)
    R[i, i] = R[j, j] = (1-s*s)/(1+s*s)
    R[i, j] = -2*s/(1+s*s)
    R[j, i] = -R[i, j]
    return R


def wilson(m, t, twist):
    # A finite stencil with noncommuting orthogonal complex hops.
    W = (4+m)*eye(12)
    for j, g in enumerate(gamma):
        r = rotation(0, 1, t)*rotation(1, 2, Rational(j, 4))
        a = twist if j == 0 else 1
        W -= a*(kron((eye(4)-g)/2, r)+kron((eye(4)+g)/2, r.T))
    return W.expand()


for m, q, twist in product((Rational(-1, 2592), 0, Rational(1, 7)), (16, 24), (-1, 1)):
    h = Rational(1, q)
    D = wilson(m, 0 * I, twist)
    plus = wilson(m, I*h, twist)
    minus = wilson(m, -I*h, twist)
    check((minus.conjugate()*kron(J, eye(3)) - kron(J, eye(3))*plus).expand() == zeros(12))
    skew = kron(C, eye(3))*plus
    check((skew + skew.T).expand() == zeros(12))
    B = (plus.H*plus+h*h*eye(12)).expand()
    A = (minus.H*minus+h*h*eye(12)).expand()
    avg = (A+B)/2
    check(A.conjugate()*kron(J, eye(3)) == kron(J, eye(3))*B)
    delta = (D.H*D+4096*h*h*eye(12)-avg).expand()
    for j in range(12):
        check(delta[j, j] > sum(abs(delta[j, k].as_real_imag()[0]) +
                                abs(delta[j, k].as_real_imag()[1])
                                for k in range(12) if k != j))

for n, rank, floor in product(range(2, 53), range(1, 9), (F(1, 3), F(1, 13))):
    source = [F(rng.randrange(38), 4) for _ in range(n)]
    other = source.copy()
    indices = rng.sample(range(n), min(n, rank))
    for i in indices:
        other[i] = F(rng.randrange(38), 4)
    for a, b in ((sorted(source), sorted(other)), (sorted(other), sorted(source))):
        check(all(a[i] <= b[i+rank] for i in range(n-rank)))
        check(prod(si*si+floor**2 for si in a) <=
              (1+100/floor**2)**rank * prod(si*si+floor**2 for si in b))

for l in range(1, 61):
    u = F(1, 2**l)
    for exponent in range(1, 7):
        q4 = F(1, 2**(exponent*l))
        total = sum(u**2*(16*r**4+q4)/r**2 for r in (u*2**j for j in range(l)))
        check(total <= 24*(u**2+q4))
check(F(4, 3) > F(221, 220) > 1 > F(2, 3))
print(f"{passed} finite assertions passed")
