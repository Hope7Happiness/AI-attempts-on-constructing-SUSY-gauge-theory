"""Exact all-period, random lift and two-channel contraction checks."""
from itertools import product
from math import isqrt, prod, comb
from fractions import Fraction as F
from sympy import Matrix, Rational as R, eye, zeros, diag, kronecker_product as kron

passed = 0


def check(condition):
    global passed
    assert condition
    passed += 1


for beta in range(9, 80):
    L = 1+isqrt(beta-1)
    for N in range(2*L*L+1, 2*L*L+80):
        n, r = divmod(N, L)
        sizes = [L+1]*r+[L]*(n-r)
        check(r <= n and sum(sizes) == N)
        check(all(beta <= d*d <= 4*beta for d in sizes))


# Tensor with one spin pair. D can be singular or indefinite, while
# D'+A/2 remains strictly accretive. The scalar lift is not taken diagonal
# in the eigenbasis of D.
J = Matrix([[0, 1], [-1, 0]])
A = diag(R(1, 4), 0)
t = R(1, 50)
E = Matrix.hstack(diag(R(1, 2), 0), eye(2)/5)
check(E*E.T == A+2*t*eye(2))
for x, y, z, lam in product((-2, 0, 1, 5), (-2, 0, 2, 4), (20, 40), (1, 2)):
    D = Matrix([[x, y], [y, z]])/100
    B = eye(2)+lam*D
    G = D*B.inv()+A
    H = (eye(2)+lam*A).inv()*A
    check(G*B == (eye(2)+lam*A)*(D+H))
    check((2*G-E*E.T).is_positive_definite)
    S = eye(4)-E.T*G.inv()*E
    check(eye(4)-S.T*S == E.T*G.inv()*(2*G-E*E.T)*G.inv()*E)
    check((eye(4)-S.T*S).is_positive_semidefinite)
    lift = B.det()*G.det()
    check(lift == (eye(2)+lam*A).det()*(D+H).det())
    check(lift >= abs(D.det()) and lift >= t**2)
    check(lift**2 >= t**2*(D.T*D).trace())
    physical = kron(D, J)
    check(physical.T == -physical and physical.det() == D.det()**2)
    if D.det():
        schur = S[2:, 2:]-S[2:, :2]*S[:2, :2].inv()*S[:2, 2:]
        check(schur == eye(2)-2*t*(D*B.inv()).inv())
        check((1-2*t*lam)*eye(2)-schur == 2*t*D.inv())
        check(abs(schur.det()*S[:2, :2].det()) <= 1)
    else:
        check(S[:2, :2].det() == 0 and lift > 0)

# Randomized scalar shifts, including a required mark on a singular site.
for p in range(1, 8):
    y = [F(1)]+[F((3*i) % 5, 5) for i in range(1, p)]
    d = [F(0)]+[F(1, i+2) for i in range(1, p)]
    H = F(3, 89)
    factor = 1+F(2, 83)
    z = [factor*(v+H) for v in d]
    weighted = [v*(1-u)+u*w for v, u, w in zip(d, y, z)]
    mean = 0
    required = [F(0)]*p
    for marks in product((0, 1), repeat=p):
        prob = prod(v if bit else 1-v for bit, v in zip(marks, y))
        val = prod(w if bit else v for bit, v, w in zip(marks, d, z))
        check(not prob or marks[0])
        mean += prob*val
        for j, bit in enumerate(marks):
            required[j] += bit*prob*val
    check(mean == prod(weighted))
    for j in range(p):
        check(required[j] == y[j]*z[j]*prod(weighted[:j]+weighted[j+1:]))
    for q in (F(1, 23), F(1, 81)):
        check(sum(comb(p, k)*2**k*q**k for k in range(1, p+1)) == (1+2*q)**p-1)
        check(sum(comb(p, k)*k*2**(k-1)*q**k for k in range(1, p+1))
              == p*q*(1+2*q)**(p-1))

# Real seam signs on a nonconstant lifted profile.
for N in range(3, 21):
    moments = []
    for sign in (-1, 1):
        D = diag(*(4+i % 3 for i in range(N)))
        for i in range(N):
            D[i, (i+1) % N] = -1 if i+1 < N else -sign
            D[i, (i-1) % N] = 1 if i else sign
        Q = D.T*D
        power = eye(N)
        seq = []
        for k in range(1+(N-1)//2):
            seq.append(power.trace())
            power *= Q
        moments.append(seq)
    check(moments[0] == moments[1])
print(f"{passed} finite assertions passed")
