"""Finite rational diagnostics for the physical Wilson polynomial estimates."""
from fractions import Fraction as F
from itertools import combinations, combinations_with_replacement, product
from math import prod
import sympy as sp

count = 0


def check(ok):
    global count
    if not ok:
        raise AssertionError(count)
    count += 1


def counts():
    # Third finite difference of log at the four regularized heights.
    for i, j in product(range(68), range(1, 44)):
        x = F(i, j)
        ratio = (x+4)*(x+2)**3/((x+3)**3*(x+1))
        check(ratio-1 == (2*x+5)/((x+3)**3*(x+1)))
        check(F(1, 32)/(x+1)**3 <= (ratio-1)/ratio)
        check(ratio-1 <= 2/(x+1)**3)
        if x <= 1:
            check(1/(x+1)**3 >= F(1, 8))
        a = F(2)**i
        h = F(j, 17)
        check(((2*a*h)**4+1)/a**5 == 16*h**4/a+1/a**5)
    for j in range(1, 80):
        check(sum(F(1, 2**k) for k in range(j)) <= 2)
        check(sum(F(1, 2**(5*k)) for k in range(j)) <= F(32, 31))


def filling():
    # Unit skew blocks. Check all complementary degrees, including kernels.
    for sig in combinations_with_replacement(
            (F(0), F(1, 9), F(1, 7), F(1), F(5, 4)), 6):
        for a in (F(1, 8), F(1, 5), F(1, 2)):
            cap = prod(max(x, a) for x in sig)
            for k in range(7):
                minor = max(prod(t) for t in combinations(sig, 6-k))
                check(minor*a**k <= cap)
                check(minor == prod(sig[k:]))
            check(max(prod(sig[k:])*a**k for k in range(7)) == cap)
    # Filling in a nonnormal skew congruence and the charged determinant ratio.
    J = sp.Matrix([[0, 1], [-1, 0]])
    U = sp.eye(4)
    U[0, 0], U[0, 3] = sp.Rational(3, 5), 4*sp.I/5
    U[3, 0], U[3, 3] = 4*sp.I/5, sp.Rational(3, 5)
    check(U.H*U == sp.eye(4))
    C = sp.diag(J, J)
    for i, j in product(range(4), repeat=2):
        x, y, a = sp.Rational(i, 5), sp.Rational(j, 4), sp.Rational(1, 3)
        A = U*sp.diag(x*J, y*J)*U.T
        B = U*sp.diag(max(a, x)*J, max(a, y)*J)*U.T
        check(A.T == -A and B.T == -B)
        check((B-A).rank() == 2*sum(1 for t in (x, y) if t < a))
        D = C.H*A
        delta = 1+sp.I
        G = (D-delta*sp.eye(4)).inv()
        Y = (delta*sp.eye(4)+C.H*(B-A))*G
        check(sp.simplify((sp.eye(4)+Y).det()/G.det()) == (max(a, x)*max(a, y))**2)


def interpolation():
    nodes = [F(i, 8) for i in range(5)]
    for t in (F(k, 7) for k in range(-231, 232)):
        weights = [prod((t-y)/(x-y) for y in nodes if y != x) for x in nodes]
        for j in range(5):
            check(sum(w*x**j for w, x in zip(weights, nodes)) == t**j)
        check(sum(map(abs, weights)) <= 5*272**4)
    for n in range(36, 1501, 3):
        v, t = n**4, n//3
        p, d = 12*v-2*t, 12*v-2*t-1
        check(p-d == 1 and p+d-1 == 24*v-4*t-2)
        check(24*v-(p+d-1) <= 2*n)
    for i, k in product(range(1, 59), range(1, 80)):
        s = F(1, i)
        beta = i**5*k
        check(1/(beta*s) <= s**4)
        check(s**4 <= 1)
        d = F(1, 4*k)
        check(2*d/(1-d) <= 3*d)
        check((3*d+d*d)/(1-d)**2 <= 9*d)
        # Ordered distances for the simultaneous product covering.
        h = F(1, 32*i)
        check(h < F(1, 8) and 2*h == F(1, 16*i))
        check(sum(F(1, j*j) for j in range(1, k+1)) < 2)


if __name__ == "__main__":
    counts()
    filling()
    interpolation()
    print("Wilson physical zeros:", count, "exact assertions passed")
