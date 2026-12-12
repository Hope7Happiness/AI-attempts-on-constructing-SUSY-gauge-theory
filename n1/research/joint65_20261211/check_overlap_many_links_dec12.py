"""Finite rational tests only. Run with python3 -I -B and SymPy."""
from collections import Counter
from sympy import Matrix, Rational as F, diag, eye, zeros, kronecker_product

checks = Counter()


def check(name, value):
    assert value, name
    checks[name] += 1


def rotation(t):
    return Matrix([[1-t*t, -2*t], [2*t, 1-t*t]]) / (1+t*t)


def block(x):
    # One real component on each quaternionic line.
    return Matrix([[x*x, -x], [x, x*x]]) / (1+x*x)


def schur(d):
    return d[:2, :2]-d[:2, 2:]*d[2:, 2:].inv()*d[2:, :2]


I = eye(4)
c = diag(1, -1, 1, -1)
P = diag(1, 1, 0, 0)
Q = I-P
for u in range(-3, 4):
    for b in [F(-1, 2), F(1, 3), F(1)]:
        d = diag(block(F(u, 120)), block(b))
        A = c*d
        R = diag(zeros(2), A[2:, 2:].inv())
        for j in range(-2, 3):
            x = F(j, 33)
            U = eye(4)
            for i, z in enumerate((x, -2*x)):
                for r in range(2):
                    for s in range(2):
                        U[i+2*r, i+2*s] = rotation(z)[r, s]
            d1 = U*diag(block(F(u+j, 120)), block(b+x))*U.T
            A1 = c*d1
            P1 = U*P*U.T
            R1 = U*diag(zeros(2), (U.T*A1*U)[2:, 2:].inv())*U.T
            B = diag(zeros(2), A1[2:, 2:].inv())
            H = A1-A
            J = (I+H*R).inv()*H
            check("GW", d1+d1.T == 2*d1.T*d1)
            check("chirality", A1 == A1.T and P1*c == c*P1)
            check("hard inverse", B == R-R*J*R)
            check("graph", B*A1*P == R*J*P)
            check("Schur", P*A1*P-P*A1*B*A1*P == P*(A+J)*P)
            check("moving projection", Q*P1 == -B*A1*P*P1+B*P1*A1*P1)
            check("moving inverse", R1-B == P*R1-B*P1-B*A1*P*R1)
            s = schur(d1)
            check("low circle", s+s.T == 2*s.T*s)
            check("low singular values", s.T*s == eye(2)*s.det())
            check("quaternionic determinant",
                  kronecker_product(s, eye(2)).det() == s.det()**2)
            check("full determinant", d1.det() == s.det()*d1[2:, 2:].det())
            check("kernel", (s.det() == 0) == (u+j == 0))
            check("hard determinant",
                  (I+H*R).det()*A[2:, 2:].det() == A1[2:, 2:].det())

for j in range(1, 13):
    K = Matrix([[1, F(j, 50), F(1, j+3)], [0, 1, F(1, j+5)],
                [F(1, j+2), 0, 1], [1, 0, -1]])
    R = diag(F(1, 7), F(-1, 5), F(1, 3), F(-1, 2))
    T = K.T*R*K
    Td = diag(*T.diagonal())
    for b in range(-8, 9):
        H = diag(F(b, 100), F(1, 40), F(-1, 60))
        Jd = (eye(3)+H*Td).inv()*H
        J = (eye(3)+H*T).inv()*H
        E = Jd*(T-Td)
        check("zero linear trace", E.trace() == 0)
        check("off-diagonal", all(E[i, i] == 0 for i in range(3)))
        check("factor", (eye(3)+H*Td)*(eye(3)+E) == eye(3)+H*T)
        check("inverse difference", J-Jd == -E*J)
        check("rectangular determinant", (I+R*K*H*K.T).det() == (eye(3)+H*T).det())
        check("rectangular inverse", (R.inv()+K*H*K.T).inv() == R-R*K*J*K.T*R)
        check("trace to degree three",
              (eye(3)+E).det() == 1-(E**2).trace()/2+(E**3).trace()/3)
        check("quadratic cost", abs((eye(3)+E).det()-1) <= (E.T*E).trace())

for j in range(1, 121):
    V = 2**(16*j)
    L = 2**(2*j)
    check("off-diagonal norm", L**6 <= V)
    check("selection cost", L**6 <= V and L**4 <= V)
    check("low additive error", L**2 <= V)
    check("low separation", L**3 <= V)
    check("pair count", L**4 <= V)
    check("hard rotation", L**2 * 2**(4*j) <= V)
print(dict(checks))
print("Total", sum(checks.values()))
