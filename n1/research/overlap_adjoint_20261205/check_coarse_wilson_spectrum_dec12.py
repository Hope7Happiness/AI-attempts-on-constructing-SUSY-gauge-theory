"""Exact constant-link, plane-wave, support and volume tests for the coarse kernel."""
from fractions import Fraction as F
from itertools import product
from sympy import I, Matrix, Rational, eye, zeros, kronecker_product as kron, trace

passed = 0


def check(condition):
    global passed
    assert condition
    passed += 1


x, y, z = Matrix([[0, 1], [1, 0]]), Matrix([[0, -I], [I, 0]]), Matrix.diag(1, -1)
pauli = (x, y, z)
# YM/CF/Lattice/Cliff.lean at 986dd35e, gammaOp, grading and spinJ.
gamma = [kron(y, s) for s in pauli] + [kron(x, eye(2))]
chir = kron(z, eye(2))
spinJ = kron(eye(2), I*y)
check(gamma[0]*gamma[1]*gamma[2]*gamma[3] == chir)
for g in gamma:
    check(g * spinJ == spinJ * g.conjugate())
for j, k in product(range(4), repeat=2):
    check(gamma[j]*gamma[k]+gamma[k]*gamma[j] == 2*int(j == k)*eye(4))
    check(gamma[j]*chir+chir*gamma[j] == zeros(4))


def adjoint(g):
    return Matrix(3, 3, lambda i, j: (trace(pauli[i]*g*pauli[j]*g.H)/2).expand())


for t in [Rational(i, 8) for i in range(9)] + [Rational(1, 3), Rational(7, 13)]:
    a, b = (1-t*t)/(1+t*t), 2*t/(1+t*t)
    rotations = [adjoint(a*eye(2) - I*b*op) for op in (x, y)]
    rotations += [eye(3), eye(3)]
    check(all(r.T*r == eye(3) and r.det() == 1 for r in rotations))
    H = 3*eye(12)
    for g, r in zip(gamma, rotations):
        H -= kron(r, (eye(4)-g)/2)+kron(r.T, (eye(4)+g)/2)
    H = kron(eye(3), chir) * H
    check(H.H == H)
    for j in (0, 1):
        u = eye(4)[:, j]
        v = u.col_join(gamma[0]*gamma[1]*u).col_join(zeros(4, 1))
        check(H*v == -(a*a-b*b)*v)
        check((v.H*v)[0] == 2)

# Direct zero using the two quarter-turns, no trigonometric rounding.
R1 = Matrix([[1, 0, 0], [0, 0, -1], [0, 1, 0]])
R2 = Matrix([[0, 0, 1], [0, 1, 0], [-1, 0, 0]])
check(R1*R2 != R2*R1)
A = eye(12)
for g, r in zip(gamma, (R1, R2)):
    A -= kron(r, (eye(4)-g)/2)+kron(r.T, (eye(4)+g)/2)
check(len(A.nullspace()) == 4)
for k in range(-14, 15):
    t = Rational(k, 3)
    co, si = (1-t**2)/(1+t**2), 2*t/(1+t**2)
    K = chir * ((3-4*co)*eye(4)+I*si*sum(gamma, zeros(4)))
    check(K**2 == (1 + 12*(1-co)**2)*eye(4))
    check(trace(K) == 0 and K == K.H)

for n in range(8, 130):
    for length in range(2, n//2 - 1):
        m = n//(length+2)
        interiors = [list(range(1+i*(length+2), 1+i*(length+2)+length))
                     for i in range(m)]
        layers = [set(t+j for t in box for j in (-1, 0, 1)) for box in interiors]
        check(all(0 <= min(S) and max(S) < n for S in layers))
        check(len(set.union(*layers)) == sum(map(len, layers)))
        check(m**4*(length+2)**4 <= n**4)
        check(8*F(22, 7)/(length+1)+F(16, length) < F(48, length))
        check(F(m**4, 24*n**4) <= F(1, 24*(length+2)**4))

for M in range(1, 51):
    for p in (F(1, 17), F(2, 7), F(5, 11)):
        second = (M*p+M*(M-1)*p*p)/M**2
        check(second - p*p == p*(1-p)/M)
print(f"{passed} finite assertions passed")
