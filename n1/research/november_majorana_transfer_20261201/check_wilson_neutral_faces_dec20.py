"""Exact finite checks of the transported-face spectral comparison."""
from collections import Counter
from fractions import Fraction as Q
from itertools import product
from sympy import Matrix, I, eye, Rational as R, zeros

counts = Counter()


def check(key, ok):
    if not ok:
        raise AssertionError(key)
    counts[key] += 1


def faces():
    sigma = [Matrix([[0, 1], [1, 0]]), Matrix([[0, -I], [I, 0]]), Matrix.diag(1, -1)]
    T = [-I*x/2 for x in sigma]
    rotations = [R(3, 5)*eye(2)+R(8, 5)*t for t in T]
    rotations += [eye(2)]
    for k in range(4):
        matrices = rotations[k:]+rotations[:k]
        ordered = [matrices[0], matrices[1], matrices[2].H, matrices[3].H]
        def multiply(items):
            p = eye(2)
            for v in items:
                p = (p*v).expand()
            return p
        U = multiply(ordered)
        check("unitary", (U*U.H).expand() == eye(2))
        x = Matrix([(I*(a*U).trace()/2).expand() for a in sigma])
        for edge, s in enumerate((1, 1, -1, -1)):
            # Inverse step is differentiated at its right end.
            j = edge+int(s == -1)
            p = multiply(ordered[:j])
            for i, t in enumerate(T):
                d = s*multiply(ordered[:j]+[t]+ordered[j:])
                u = (p*t*p.H).expand()
                check("ordered incidence", (d-s*u*U).expand() == zeros(2))
                direction = Matrix([(I*(a*u).trace()).expand() for a in sigma])
                check("signed half trace", (d.trace()/2+s*(direction.T*x)[0]/2).expand() == 0)
                check("linearized face", all((I*(a*s*t).trace()/2).expand() ==
                       R(s*int(i == m), 2) for m, a in enumerate(sigma)))


def spectrum():
    for m, n in product(range(1, 36), range(1, 16)):
        q = Q(m, n)
        r = q*q
        a, t = (1-r)/(1+r), q/(1+r)
        z = r/(1-r+r*r)
        u = (1-r)**2/r
        check("bounded", abs(a) <= 1 and t <= Q(1, 2) and a*a+t*t >= Q(1, 4))
        check("elimination", z == t*t/(a*a+t*t) == 1/(1+u))
        check("roots", r*r-(u+2)*r+1 == 0 and r+1/r == 2+u)
        check("reciprocal", z == 1/(r+1/r-1))
        D = abs(1/r-r)
        check("branch", D*D == u*(u+4) and (2+u-D)/2 == min(r, 1/r))
        for x in [0, -3, 5]:
            c = (1-r)/q
            y = Q(-x, 2)
            check("paired signs", a*x == -2*t*c*y and a*y == -t*c*x/2)


def filters():
    for u in [Q(0), Q(1, 50000), Q(2, 7), Q(1), Q(5), Q(23, 2), Q(12)]:
        p = 1-u/12
        for k in range(1, 55):
            q = sum(p**j for j in range(k))/12
            check("residual", 1-u*q == p**k)
            check("regularized inverse", 0 <= q <= Q(k, 12) and q*u <= 1)
            check("decay", p**k*(1+k*u/12) <= 1)
    for n, k in product(range(1, 61), repeat=2):
        if k <= n:
            h50 = Q(1, n**5)
            check("residual covariance", h50*n**3 <= Q(1, k))
            check("filter covariance", h50*k*k*n**3 <= k)
            check("error squared", (n**7*k*k)**2*n*n <= n**125)
    theta = Q(1, 250)
    check("tree rate", Q(1, 4)-theta > Q(1, 50))
    check("kinetic rate", Q(1, 8) > Q(9, 2)*theta)
    check("coefficient rate", Q(1, 50) > 4*theta)


if __name__ == "__main__":
    faces()
    spectrum()
    filters()
    print(dict(counts))
    print("PASS", sum(counts.values()))
