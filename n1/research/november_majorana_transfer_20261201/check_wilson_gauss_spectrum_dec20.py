"""Finite spectral recurrences for the Wilson static comparison."""
from collections import Counter
from fractions import Fraction as F
from itertools import product

from sympy import Matrix, Rational, eye, symbols

counts = Counter()


def check(key, yes):
    if not yes:
        raise AssertionError(key)
    counts[key] += 1


def recurrences():
    r, x, y, u, v, t = symbols("r x y u v t")
    # t is the square root of the ratio. Keep both residuals.
    first = (1-t*t)*x-t*y
    second = (1-t*t)*y-t*u
    check("elimination", ((1-t*t)*first+t*second-((1-t*t)**2*x-t*t*u)).expand() == 0)
    for j, k in product(range(1, 20), range(1, 14)):
        # A fraction near zero and one near one.
        for r in (F(j, j+1), F(1, j*j+3)):
            z = (1-r)**2/r
            b = F(24)
            if z <= b:
                check("low bounded inverse", r >= F(1, 27))
                check("low contraction", 0 <= 1-z*z/b**2 < 1)
                check("power step", (1-z*z/b**2)**k == (1-z*z/b**2)**(k-1)
                      - (1-z*z/b**2)**(k-1)*z*z/b**2)
            else:
                check("high contraction", 0 < b/z < 1)
                check("high bounded inverse", (1-r)**(-2) < 2)
                check("high reversal", (b/z)**k*(z/b)**k == 1)
    # Nonconstant coefficient components. Test both iteration directions
    # with a full symmetric matrix, eigenrows, and exact rational errors.
    a = Matrix([[1, 2, -2], [2, 1, 2], [-2, 2, 1]])
    vec = Matrix([7, 3, -5])
    for eig, columns in ((3, [Matrix([[1, 1, 0]]), Matrix([[0, 1, 1]])]),
                         (-3, [Matrix([[1, -1, 1]])])):
        for row in columns:
            check("left eigenrow", row*a == eig*row)
            for j in range(12):
                m = (eye(3)-a*a/Rational(24**2))**j
                check("polynomial", row*m*vec == (1-Rational(eig**2, 24**2))**j*row*vec)
                check("power", row*(a/24)**j*m*vec == Rational(eig, 24)**j*row*m*vec)


def signs():
    # Arbitrary raw derivatives include a skew piece. Test the product
    # rule before dropping the Lie-bracket and coefficient terms.
    a = Matrix([[1, 2, 4], [-2, 3, 0], [7, -1, -3]])
    h = -2*(a+a.T)
    p = Matrix([4, -2, 6])
    b = Matrix([1, 2, -5])
    for i, j in product(range(-4, 5), repeat=2):
        q = Matrix([1, i, j])
        dq = Matrix([[i, 0, 1], [j, 1, 2], [i+j, j, 0]])
        full = 4*(q.T*a+b.T*dq)*p
        error = (2*q.T*(a-a.T)+4*b.T*dq)*p
        check("Hessian sign", full == -(h*q).T*p+error)
        check("same-bond skew", q.T*(a-a.T)*q == Matrix([[0]]))


def scales():
    for j in range(1, 6):
        check("iteration power", j-2000 <= -1995)
    for c in (600, 900, 1000, 1300, 2000):
        check("error", c-F(24000, 6) <= -2000)
    for l in range(2, 45):
        n = l**5
        check("radius", 2*(n+2+2*n)+4 <= 12*n+20)
        check("iteration decay", F(n, l**4) == l)
        check("last division", l*n*l**1994 == l**2000)
        check("path degree", 2*l**90+4*(3*n+4) < l**100//2)


if __name__ == "__main__":
    recurrences()
    signs()
    scales()
    print(dict(counts))
    print("PASS", sum(counts.values()))
