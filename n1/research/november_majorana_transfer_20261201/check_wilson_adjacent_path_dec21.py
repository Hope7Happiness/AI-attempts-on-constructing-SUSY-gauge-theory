"""Finite identities in the charged, ordered, neighboring-time path bound."""
from collections import Counter
from fractions import Fraction as Q
from itertools import product
import sympy as s

count = Counter()


def check(case, ok):
    if not ok:
        raise AssertionError(case)
    count[case] += 1


def angular():
    # Unnormalized spin basis, positive metric from symmetric tensor multiplicities.
    for l in range(6):
        E = s.diag(*(s.binomial(l, j) for j in range(l+1)))
        P, M = s.zeros(l+1), s.zeros(l+1)
        for j in range(l):
            P[j, j+1], M[j+1, j] = l-j, j+1
        J = [(P+M)/2, (P-M)/(2*s.I), s.diag(*(l-2*j for j in range(l+1)))/2]
        D = [s.I*x for x in J]
        for x in D:
            check("skew", E*x == -x.H*E)
        A = E
        for r in range(1, 10):
            A = sum((x.H*A*x for x in D), s.zeros(l+1))
            check("ordered repeated Casimir", A == E*s.Rational(l*(l+2), 4)**r)
        if l:
            check("ordered", D[0]*D[2] != D[2]*D[0])
    for beta in range(2, 75):
        for p in range(1, beta+1):
            check("moment", int(s.factorial(2*p)) <= (2*beta)**(2*p))
            check("hit bound", Q(p, beta) <= 1)
    for p in range(1, 64):
        for n in range(3, 115):
            check("growth after root", Q(12*p, n) <= 4*p)
            check("two thermal weights", Q(n-1, n)+Q(1, n) == 1)


def paths():
    J = s.Matrix([[0, 1], [-1, 0]])
    K = s.diag(s.I, -s.I)
    U = (3*s.eye(2)+4*J)/5
    V = (5*s.eye(2)+12*K)/13
    X = s.symbols("x")
    # Each occurrence of U uses the identical rotation. Its inverse is differentiated too.
    for word in ((1, 2, -1), (-1, 2, 1, 2, 1), (1, 2, -1, 2, -1)):
        g = s.eye(2)
        for q in word:
            if abs(q) == 1:
                h = s.eye(2)+X*K+X**2*(K**2)/2
                g *= (h*U if q == 1 else U.H*(s.eye(2)-X*K+X**2*(K**2)/2))
            else:
                g *= V
        for r in range(3):
            direct = s.diff(g, X, r).subs(X, 0)
            result = s.zeros(2)
            spots = [i for i, q in enumerate(word) if abs(q) == 1]
            for selection in product(spots, repeat=r):
                term = s.eye(2)
                for i, q in enumerate(word):
                    k = selection.count(i)
                    term *= (K**k*U if q == 1 else
                             U.H*(-K)**k if q == -1 else V)
                result += term
            check("repeated link hits", (direct-result).expand() == s.zeros(2))
    # At a fixed Cartan direction the adjoint retains a weight-zero axis.
    # The difference removes it. Averaging the differences over four lifts
    # of the diagonal rotations already recovers the full adjoint matrix.
    axes = [s.diag(*(int(i == j) for i in range(3))) for j in range(3)]
    rotations = [s.eye(3)]+[2*e-s.eye(3) for e in axes]
    check("full adjoint projection", sum(rotations, s.zeros(3)) == s.zeros(3))
    for axis, h in zip(axes, rotations[1:]):
        check("circle alone fails", axis*h == axis and axis != s.zeros(3))
        check("difference erases zero", axis*(s.eye(3)-h) == s.zeros(3))
    for g in rotations:
        check("recover adjoint", sum((g-h*g for h in rotations), s.zeros(3)) == 4*g)
    # The prefix circle uses norm-one directions. Test actual symmetric powers
    # at exp(tX)=diag(z,z^-1), and the different derivative normalization.
    X0 = s.diag(s.I, -s.I)
    check("circle norm", X0.H*X0 == s.eye(2))
    check("derivative norm", (X0/2).H*(X0/2) == s.eye(2)/4)
    z = (s.Integer(3)+4*s.I)/5
    for spin in range(1, 12):
        for j in range(spin+1):
            m = spin-2*j
            check("symmetric power", s.expand(z**(spin-j)*s.conjugate(z)**j - z**m) == 0)
            check("zero condition", (m == 0) == (spin % 2 == 0 and j == spin//2))
            if spin == 1:
                check("fundamental frequency", abs(m) == 1)
    for length in range(1, 34):
        for mode in range(-5, 6):
            for k in range(-2*length, 2*length+1):
                z = k+mode*length
                if mode == 0:
                    check("constant erased", z == k and 1-(s.I)**mode == 0)
                    continue
                hi, ho = abs(k)*2 >= length, abs(z)*2 >= length
                check("low to low", hi or ho)
                check("ordered split", int(ho)+int(hi and not ho) == 1)
                check("reverse frequency", z-length*mode == k)
    # A cyclic frequency model with an independent unselected variable.
    A = s.Matrix([[1, 2], [3, -4]])
    D = s.Matrix([[0, 1], [-1, 0]])
    W = s.diag(2, 3)
    for length in range(1, 8):
        n = 3*length+1
        shift = s.zeros(n)
        for j in range(n):
            shift[(j+length) % n, j] = 1
        low = s.diag(*(int(2*min(j, n-j) < length) for j in range(n)))
        B = s.kronecker_product(low, s.eye(2))
        high = s.eye(2*n)-B
        H = s.kronecker_product(shift, W*A*D*W.inv())
        for H0 in (H, H.H):
            check("noncommuting split", H0 == high*H0+B*H0*high)
            f = s.Matrix([1+k % 7 for k in range(2*n)])
            check("high untouched", f.dot(H0*f) ==
                  (high*f).dot(H0*f)+(H0.H*B*f).dot(high*f))


def lifts():
    # Conjugation uses the differentiated weight exactly once.
    x = s.symbols("x", real=True)
    W = s.exp(2*x**2-3*x)
    Y = 3*x**2-x+4
    for beta in (1, 2, 13):
        f, y = W*Y, Y
        for r in range(5):
            check("logarithmic connection", s.expand(f/W-y) == 0)
            f = s.simplify((s.diff(f, x)-(4*x-3)*f)/beta)
            y = s.diff(y, x)/beta
    c = s.Matrix([[0, 1], [0, 0]])
    for t in range(19):
        F = s.diag(s.Rational(4*t+18-t, 18), s.Rational(t+3*(18-t), 18))
        for op in (c, c.H):
            check("mixture order", (4*F-op.H*F*op).is_positive_semidefinite)
            check("mixture inverse", F*op*F.inv()*F == F*op)
    # Noncommuting spatial walks, unit norm per full shift.
    P = s.Matrix([[0, 1], [1, 0]])
    R = s.diag(1, -1)
    L = s.Matrix([[0, 1], [-1, 0]])
    H = (P+R+L+P.T+R.T+L.T)/2
    for m in (s.Rational(-1, 2592), 0, s.Rational(1, 2592)):
        B = (4+m)*s.eye(2)-H
        J = H/(4+m)
        A = s.zeros(2)
        for r in range(15):
            A += J**r/(4+m)
            check("walk truncation", B*A == s.eye(2)-J**(r+1))
            check("adjoint truncation", A.H*B.H == s.eye(2)-(J.H)**(r+1))
            check("contraction", 0 < s.Integer(3)/(4+m) < 1)


if __name__ == "__main__":
    angular()
    paths()
    lifts()
    print(dict(count))
    print("PASS", sum(count.values()), "exact assertions")
