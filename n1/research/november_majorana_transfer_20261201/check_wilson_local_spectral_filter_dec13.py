"""Exact filter, compression, commutator and reflection diagnostics."""
from fractions import Fraction as F
from itertools import permutations, product
from math import comb
import sympy as s

count = 0


def check(value):
    global count
    assert value
    count += 1


# Two noncommuting signed shifts. The mixed pair uses only two axes.
pauli1 = s.Matrix([[0, 1], [1, 0]])
pauli2 = s.Matrix([[0, -s.I], [s.I, 0]])
I = s.eye(6)
g1, g2 = (s.kronecker_product(s.eye(3), g) for g in (pauli1, pauli2))


def perm(order, signs):
    M = s.zeros(3)
    for i, j in enumerate(order):
        M[i, j] = signs[i]
    return s.kronecker_product(M, s.eye(2))


def bracket(A, B):
    return A*B-B*A


for p, signs in product(permutations(range(3)), product([-1, 1], repeat=3)):
    T = perm((1, 2, 0), signs)
    S = perm(p, (signs[1], signs[0], signs[2]))
    L, K = I-(T+T.H)/2, I-(S+S.H)/2
    D, E = (T-T.H)/2, (S-S.H)/2
    X, Y = L+g1*D, K+g2*E
    check((X.H*X-2*L).expand() == s.zeros(6))
    check((Y.H*Y-2*K).expand() == s.zeros(6))
    A = I-T
    Z = A.H*bracket(A, K)/2
    check(L*K+K*L-A.H*K*A == Z+Z.H)
    mix = X.H*Y+Y.H*X
    check((mix-A.H*K*A-Z-Z.H-g2*bracket(L, E)
           -g1*bracket(K, D)+g1*g2*bracket(D, E)).expand() == s.zeros(6))
    check(((-I+X+Y).H*(-I+X+Y)-I-mix).expand() == s.zeros(6))

# Exact polynomial of the squared matrix, with one far kernel.
def cheb(n, x, identity):
    c, d = identity, x
    for _ in range(n):
        c, d = d, 2*x*d-c
    return c


def argument(x2, M, b, identity):
    return ((M*M+b*b)*identity-2*x2)/(M*M-b*b)


M = F(32)
for b in [F(1, 4), F(1, 16), F(1, 128)]:
    for n in range(1, 33):
        den = cheb(n, argument(0, M, b, 1), 1)
        a = (M+b)/(M-b)
        check(den == (a**n+a**(-n))/2)
        check(den >= (1+2*b/M)**n/2)
        for j in range(-20, 21):
            x = j*M/20
            p = cheb(n, argument(x*x, M, b, 1), 1)
            check(abs(p) <= den)
            check((not j and p == den) or (j and abs(p) <= 1))
            check(abs(x)+abs(2*b*p/den) >= 2*b)

H = s.diag(*([4]*17+[0]))
for j in range(16):
    H[j, j+1] = H[j+1, j] = (-1)**j
A = H**2
for n in range(1, 5):
    # Compress H^2 itself to graph distance 2n around site 8.
    cut = list(range(8-2*n, 9+2*n))
    Q = A.extract(cut, cut)
    whole = cheb(n, argument(A, 32, 1, s.eye(18)), s.eye(18))
    local = cheb(n, argument(Q, 32, 1, s.eye(len(cut))), s.eye(len(cut)))
    for i in range(18):
        check(whole[8, i] == (local[2*n, cut.index(i)] if i in cut else 0))
    check(whole[17, 17] == cheb(n, s.Rational(1025, 1023), 1))

# Nonlocal skew perturbations, also when there is a kernel.
J = s.kronecker_product(s.eye(3), s.Matrix([[0, 1], [-1, 0]]))
for i in range(-3, 4):
    U = s.Matrix([[0, 1, 0], [1, i, 0], [0, 0, 0]])
    H = s.kronecker_product(U, s.eye(2))
    check(H.det() == 0)
    for n in (1, 2, 3):
        q = cheb(n, argument(H**2, 32, 1, I), I)/cheb(n, s.Rational(1025, 1023), 1)
        check(q.T*J == J*q)
        for t in [s.Integer(0), s.Rational(2, 7), s.Integer(45)]:
            B = J*(H+s.I*(q+t*I))
            check(B.T == -B)
            check(B.det() != 0)
            P = (I+H**2)*J.inv()
            check((I-P*B).T*J == J*(I-P*B))

# Midpoints in doubled coordinates. A projected arc is enlarged once.
for N in range(9, 44):
    for d in range(N+1):
        for R in (0, 1, 2, 3):
            hits = sum((2*j <= 2*R or 2*j+d >= 2*N-2*R)
                       for j in range(N))
            check(2*hits <= d+4*R+2)
            check(hits <= d+2*R+2)

# Probability and scale accounting, including terminal square root.
for l in range(1, 25):
    z = F(1, 3)**200
    moment = sum(comb(l, j)*z**(l-j)*z**j for j in range(l+1))
    check(moment == (2*z)**l)
    check(moment <= F(1, 3)**(198*l))
r = F(1, 8)
L = F(441, 1760)
pressure = F(221, 220)
check(2*r-L == -F(1, 1760))
check(4*L-pressure == -F(1, 440))
check(1-2*r-4*r == F(1, 4))
check(4*r+r < F(3, 4))
check(4*r-80 < -79)
check(4*r-2 < -1)
print("Wilson local filter exact checks passed:", count)
