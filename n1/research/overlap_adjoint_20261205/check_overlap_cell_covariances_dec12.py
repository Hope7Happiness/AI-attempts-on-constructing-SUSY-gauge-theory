"""Exact finite checks for overlap_cell_covariances_dec12."""
from fractions import Fraction as F
from functools import cache
from itertools import permutations, product
from sympy import I, Matrix, Rational, diag, eye, zeros, kronecker_product as kron

passed = 0


def check(condition):
    global passed
    assert condition
    passed += 1


# Build the union of all physical ordered paths, retaining long-edge overlaps.
for k in (3, 9):
    root = (0,)*4
    incoming = {}
    for endpoint in product(range(k), repeat=4):
        y = list(root)
        step = k
        while step > 1:
            step //= 3
            for i in range(4):
                for _ in range(step*((endpoint[i]-y[i])//step)):
                    edge = (tuple(y), i)
                    y[i] += 1
                    check(incoming.setdefault(tuple(y), edge) == edge)
        check(tuple(y) == endpoint)
    check(len(incoming) == k**4-1 and root not in incoming)
    internal = set(incoming.values())
    for i in range(4):
        axis = [(tuple(t*int(j == i) for j in range(4)), i) for t in range(k)]
        check(all(e in internal for e in axis[:-1]) and axis[-1] not in internal)


# Finite rotation group gives the same first and color-conjugation moments.
rotations = []
for signs, perm in product(product((-1, 1), repeat=3), permutations(range(3))):
    g = Matrix(3, 3, lambda i, j: signs[i]*int(perm[i] == j))
    if g.det() == 1:
        rotations.append(g)
        check(g*g.T == eye(3))
check(len(rotations) == 24 and sum(rotations, zeros(3)) == zeros(3))
for i, j in product(range(3), repeat=2):
    e = eye(3)[:, i]*eye(3)[j, :]
    check(sum((g*e*g.T for g in rotations), zeros(3)) == 8*int(i == j)*eye(3))


def hs2(a):
    return sum(abs(t)**2 for t in a)


# One fixed root and two independent nonroots. H is a signed permutation
# contraction on the nine child colors. All off-diagonal terms retained.
H = Matrix(9, 9, lambda i, j: (-1)**i*int((4*i+1) % 9 == j))
check(H*H.T == eye(9))
M = 3
trace = sum(H[3*i:3*i+3, 3*i:3*i+3].trace() for i in range(M))
target = trace*eye(3)/(3*M)
root = H[:3, :3]
root_error = (root-root.trace()*eye(3)/3)/M
first = zeros(3)
second = off = 0
for g, h in product(rotations, repeat=2):
    Q = Matrix.hstack(eye(3), g, h)
    B = Q*H*Q.T/M
    check(Q*Q.T == M*eye(3))
    first += B
    second += hs2(B-target)
    off += hs2(g*H[3:6, 6:9]*h.T+h*H[6:9, 3:6]*g.T)
check(first == 24**2*(target+root_error))
check(second/24**2 <= Rational(12, M))
check(off <= 2*24**2*(hs2(H[3:6, 6:9])+hs2(H[6:9, 3:6])))


def pf(a):
    @cache
    def minor(indices):
        if not indices:
            return 1
        return sum((-1)**(i+1)*a[indices[0], indices[i]]
                   * minor(indices[1:i]+indices[i+1:])
                   for i in range(1, len(indices)) if a[indices[0], indices[i]] != 0)
    return minor(tuple(range(a.rows))).expand()


J = Matrix([[0, 1], [-1, 0]])
spinJ, chir = diag(J, J), diag(1, 1, -1, -1)
C = -spinJ*chir
check(C.det() == 1 and C.inv() == -C and pf(C) == -1)
for x, y in ((1+2*I, 3-I), (0, 1), (1, 0), (0, 0)):
    U = Matrix([[x, y], [-y.conjugate(), x.conjugate()]])/100
    A = Matrix.vstack(Matrix.hstack(eye(2)/2, U), Matrix.hstack(-U.H, eye(2)/3))
    check(A.H == chir*A*chir and A*spinJ == spinJ*A.conjugate())
    check(A.T*C == C*A)
    check(((A+A.H)/2-A.H*A).expand().is_positive_definite)
    for b, m in product((3, 27, 81), (Rational(1, 96), Rational(1, 12), 1)):
        B = (1-Rational(1, b))*eye(4)/2+A/(b*m)
        K = -kron(B*C.inv(), eye(3))
        check(K.T == -K)
        value = pf(K)
        check(value < 0 and value**2 == B.det()**3)
        # Even number of sites restores the positive top orientation.
        check(value**2 == pf(-B*C.inv())**6)

circle = [(F(0), F(0))]+[(F(1, 1+t*t), F(t, 1+t*t)) for t in range(-60, 61)]
for (x, y), m in product(circle, (F(1, 96), F(1, 2), F(3, 7), F(1))):
    s, t = m+(1-m)*x, (1-m)*y
    d = s*s+t*t
    check(x*x+y*y == x and d == m*m+(1-m*m)*x)
    u, v = m*s/d, -m*t/d
    check((1+m)*u == m+u*u+v*v and u*u+v*v <= 1)
for h in range(201):
    a = F(1, 4*h+12)
    check(2*a == F(1, 2*h+6) == F(1, 2)-(2*h+4)*a)
check(F(1, 880)+F(1, 440) == F(3, 880) < F(1, 220))
print(f"{passed} finite assertions passed")
