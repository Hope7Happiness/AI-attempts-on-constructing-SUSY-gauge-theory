"""Double cubic covariance, exact graph-band algebra and translation stencils."""
from collections import Counter
from itertools import product
from sympy import I, Matrix, diag, eye, zeros, Rational as Q

counts = Counter()


def check(tag, condition):
    if not condition:
        raise AssertionError((tag, counts[tag]))
    counts[tag] += 1


eps = Matrix([[0, 1], [-1, 0]])
sigma = [Matrix([[0, 1], [1, 0]]), -I*eps, diag(1, -1)]


def paired(x, y):
    return Matrix.vstack(Matrix.hstack(zeros(2), x), Matrix.hstack(y, zeros(2)))


gam = [diag(1, 1, -1, -1)] + [paired(I*s, -I*s) for s in sigma]
chir = gam[0]*gam[1]*gam[2]*gam[3]
C = paired(eps, eps)
M = C*gam[0]
images = Counter()
lifts = {}
for vec in product((-1, 0, 1), repeat=4):
    # Check homogeneous quaternion representatives. Their squared lengths
    # are kept explicitly so no floating-point trig identities enter.
    length = sum(v*v for v in vec)
    if length not in (1, 2, 4):
        continue
    q = vec[0]*eye(2) - I*sum((a*s for a, s in zip(vec[1:], sigma)), zeros(2))
    check("spin", (q.H*q).expand() == length*eye(2))
    rot = Matrix(3, 3, lambda i, j:
                 ((sigma[i]*q*sigma[j]*q.H).trace()/(2*length)).expand())
    check("spin", rot.T*rot == eye(3) and rot.det() == 1)
    check("spin", all(x in (-1, 0, 1) for x in rot))
    images[tuple(rot)] += 1
    lifts[vec] = rot
    S = diag(q, q)
    check("spin", (S.T*C*S).expand() == length*C)
    check("spin", M*S == S.conjugate()*M)
    check("spin", S*chir == chir*S)
    check("spin", eps*q.T == q.H*eps)
    rotated = [gam[0]]+[sum((rot[j, i]*gam[j+1] for j in range(3)), zeros(4))
                        for i in range(3)]
    for mu in range(4):
        check("spin", (S*gam[mu]-rotated[mu]*S).expand() == zeros(4))
        for rho in range(4):
            for nu in range(rho+1, 4):
                lhs = S*gam[rho]*gam[nu]*gam[mu]
                rhs = rotated[rho]*rotated[nu]*rotated[mu]*S
                check("clovers", (lhs-rhs).expand() == zeros(4))
check("group", len(lifts) == 48 and len(images) == 24 and set(images.values()) == {2})
for (t, x, y, z), A in lifts.items():
    for (s, p, q, r), B in lifts.items():
        prod = (t*s-x*p-y*q-z*r, t*p+s*x+y*r-z*q,
                t*q+s*y+z*p-x*r, t*r+s*z+x*q-y*p)
        d = max(abs(c) for c in prod)
        check("group", all(c % d == 0 for c in prod))
        check("group", lifts[tuple(c//d for c in prod)] == A*B)

# Discontinuous Arg on a four-point spectrum in units of pi/2.
T = diag(1, I, -1, -I)
P = diag(0, 1, 2, -1)
edge = diag(0, 0, 1, 0)
flip = eye(4)[[0, 3, 2, 1], :]
check("boundary", flip*P*flip.T == -P+4*edge)
check("boundary", flip*T*flip.T == T.H)
check("boundary", sum(((-T)**j for j in range(4)), zeros(4))/4 == edge)
for k in range(1, 8):
    X = Matrix(4, 4, lambda i, j: (k+i)**2 - 3*j + i*j)
    for m in range(-5, 6):
        check("boundary", ((T**m*X*T**(-m)-X)*T**m-T**m*X+X*T**m).expand() == zeros(4))
    K = (T-T.H)/(2*I)
    check("boundary", P*X-X*P == K*X-X*K+2*(edge*X-X*edge))
for j in range(5):
    # Coefficients after division by i, with w_m(x) = w(x-m).
    coeff = Q(-(8*((-1)**j-1)-((-2)**j-2**j)), 12)
    check("stencil", coeff == int(j == 1))
check("stencil", Q(16+64, 12*120) == Q(1, 18))
print(dict(counts))
print(sum(counts.values()), "exact checks")
