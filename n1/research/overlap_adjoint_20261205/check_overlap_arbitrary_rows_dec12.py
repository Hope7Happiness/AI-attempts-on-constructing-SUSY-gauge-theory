"""Finite checks of row splitting, skew contractions and independent signs."""
from fractions import Fraction as F
from itertools import product, combinations
from math import prod, factorial
from random import Random
from sympy import I, Matrix, eye, zeros, Rational

passed = 0
rng = Random(72239)


def check(condition):
    global passed
    assert condition
    passed += 1


for j in range(1, 9):
    for _ in range(17):
        x = [F(rng.randrange(-9, 10), 9) for _ in range(j)]
        rhs = sum(prod(sign)*sum(a*s for a, s in zip(x, sign))**j
                  for sign in product((-1, 1), repeat=j))
        check(rhs == prod(x)*factorial(j)*2**j)

# A two-array one-sign contraction, with arbitrary additive offsets.
for a, b, x, y in product(range(-3, 4), repeat=4):
    v, w = F(x, 3), F(y, 3)
    for j in (1, 2, 3, 6):
        orig = max(a+v**j, b+w**j)+max(a-v**j, b-w**j)
        check(orig <= max(a+j*v, b+j*w)+max(a-j*v, b-j*w))

# Rectangular matrix sums, all fair signs. Frobenius square is evaluated
# as the full ordered sum of rank-one inner products.
for p, r in product(range(1, 7), range(1, 6)):
    u = [[rng.choice((-1, 0, 1)) for _ in range(r)] for _ in range(p)]
    v = [[rng.choice((-1, 0, 1)) for _ in range(r)] for _ in range(p)]
    dot = lambda x, y: sum(a*b for a, b in zip(x, y))
    mean = 0
    for eps in product((-1, 1), repeat=p):
        gram = sum(eps[i]*eps[j]*dot(u[i], u[j])*dot(v[i], v[j])
                   for i, j in product(range(p), repeat=2))
        direct = sum(sum(eps[i]*v[i][x]*u[i][y] for i in range(p))**2
                     for x, y in product(range(r), repeat=2))
        check(direct == gram)
        mean += direct
    check(mean == 2**p*sum(dot(x, x)*dot(y, y) for x, y in zip(u, v)))


def pf(A, ix, colors=None):
    if not ix:
        return 1
    return sum((-1)**(j+1)*A[ix[0], ix[j]]*pf(A, ix[1:j]+ix[j+1:], colors)
               for j in range(1, len(ix)) if colors is None or colors[ix[0]] == colors[ix[j]])


# Shuffle and exclusion of crossed pairs, including both empty factors.
for size in (2, 4, 6, 8):
    K = Matrix(size, size, lambda i, j: rng.randrange(-5, 6))
    K = K-K.T
    ix = tuple(range(size))
    for c in product((0, 1), repeat=size):
        ids = [tuple(i for i in ix if c[i] == flag) for flag in (0, 1)]
        sign = (-1)**sum(c[i] > c[j] for i, j in combinations(ix, 2))
        check(pf(K, ix, c) == sign*pf(K, ids[0])*pf(K, ids[1]))

# Real spectral levels with a complex basis. A transpose, not an adjoint,
# is needed on the right of the covariance. The stack can repeat rows.
for p in (16, 32, 64):
    E = Matrix([[1, I], [I, 1]])/2
    E = Matrix.vstack(E, E)
    F0 = Matrix.vstack(E[:2, :], -E[:2, :])
    O = Matrix.hstack(E, F0)
    check(O.H*O == eye(4))
    U = zeros(p, 4)
    V = zeros(p, 4)
    for i in range(p):
        U[i, i % 2] = Rational(1, 4)
        V[i, 2+(i % 2)] = I**i
    U, V = U*O.H, V*O.H
    K = U.H*U+V.H*V
    check(O.H*K*O == Matrix.diag(*([Rational(p, 32)]*2+[Rational(p, 2)]*2)))
    B, M = 2, p//2
    check(U*E*E.H == U and U*F0 == zeros(p, 2))
    check(V*E == zeros(p, 2))
    for j in range(1, 4):
        R = zeros(4)
        R[0, j], R[j, 0] = I, -I
        T = F0.H*R*F0.conjugate()
        check(T == -T.T)
        check((V*F0)*T*(V*F0).T == V*R*V.T)
        A = U*R*V.T
        cost = sum(abs(A[i, i]) for i in range(p))
        hs = sum(abs(x)**2 for x in A)
        check(cost**2 <= 2*hs)
        check(hs <= B*p)
        check(M*cost**2 <= 2*B*p*p)

# Disjoint middle intervals including their endpoints.
for l in range(1, 28):
    for B in (2, 3, 10, 19):
        M = B**(2*l+2)
        check(B**(2*l)/F(M) == F(1, B**2))
        check(F(B, M) <= F(1, B**2))
        for v in (B, B+1, M-1, M, M+1):
            check(int(B < v < M)+int(M < v < M**(2*l+2)) <= 1)
check(F(1, 880)+F(1, 440) < F(1, 220))
check(F(1, 1760)-F(1, 7040) == F(3, 7040))
print(f"{passed} finite assertions passed")
