"""Arithmetic checks for the holonomy-tube bound at all mark orders."""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations, product
from math import prod

import sympy as s

counts = Counter()


def test(name, ok):
    if not ok:
        raise AssertionError(name)
    counts[name] += 1


def compressed():
    # One soft line. The squared Frobenius norm on exterior degree two
    # bounds its operator norm and permits a rational all-minors test.
    U = s.Matrix([[1, 2, -1], [0, 1, 0], [0, 0, 1]])
    W = s.Matrix([[1, 0, 0], [-1, 1, 0], [3, 0, 1]])
    pairs = list(combinations(range(3), 2))

    def square(X):
        return sum(X.extract(I, J).det()**2 for I, J in product(pairs, repeat=2))

    for h, k, v in product(range(1, 8), range(1, 8), range(5)):
        D = s.diag(v, h, k)
        T = U*D*W
        test("compression", T[1:, 1:] == s.diag(h, k))
        test("Schur", T.det() == v*h*k)
        test("exterior", square(T) <= square(U)*square(D)*square(W))
        test("replacements", square(D) <= 33*(h*k)**2)


def coefficients(V, A):
    return [sum(prod(A[i] if i in I else v for i, v in enumerate(V))
                for I in combinations(range(len(V)), j)) for j in range(len(V)+1)]


def spectra():
    for N in (96, 288, 864):
        x = F(64, N+32)
        test("physical", x == F(2, N//32+1))
        for z in (F(0), F(1, 17), F(1, 2), F(1)):
            V = [(z/N)**2, (z/N)**2, F(1, N**2), F(1, 2)]
            A = [x*x*(1-v)/(1+N**4*v*v) for v in V]
            P = coefficients(V, A)
            test("resonance order", (P[0] == P[1] == 0) == (z == 0))
            test("second survives", P[2] > 0)
            for R in (0, 1, 3, 7):
                a = sum(p*R**j for j, p in enumerate(P))
                test("undivided", a == prod(v+R*t for v, t in zip(V, A)))
                test("soft bound", a <= ((1+R*64**2)*F(1, N*N))**2*
                     prod(v+R*t for v, t in zip(V[2:], A[2:])))
    for delta in (F(1, 16), F(1, 32), F(1, 96)):
        x = [F(1, 2)**j for j in range(1, 7)]
        y = [v+(-1)**j*v*delta for j, v in enumerate(x)]
        p, q = [coefficients([1]*len(a), a) for a in (x, y)]
        for R in (1, 2, 4):
            test("telescope", sum(R**j*abs(t-u) for j, (t, u) in enumerate(zip(p, q))) <=
                 R*sum(abs(a-b) for a, b in zip(x, y))*prod(1+R*t for t in x+y))


def limiting():
    for j in range(1, 50):
        test("thermal trace", 3*sum((1+k)**2*F(1, 4**k) for k in range(j, j+80)) <=
             9*(1+j)**2*F(1, 4**j))
        test("symbol error", sum((1+k)**2 for k in range(j)) <= j**3)
    # Radial change v=xy, w=xz in the rescaled ordered singular squares.
    x, p, q = s.symbols("x p q", positive=True)
    y, z = p/x, q/x
    jac = s.Matrix([y, z]).jacobian([p, q]).det()
    test("radial Jacobian", s.cancel((x-y)*(x-z)*(y-z)*jac-
         (1-p/x**2)*(1-q/x**2)*(p-q)/x) == 0)
    test("quartic action", s.cancel(x*y+x*z+y*z-p-q-p*q/x**2) == 0)
    for h, v, w in product(range(2, 18), range(4, 9), range(3)):
        a, b = F(v, 4), F(w, 4)
        test("radial density", (1-a/h**2)*(1-b/h**2)*(a-b) >= F(7, 32))
        test("radial action", a+b+a*b/h**2 <= F(11, 4))
        test("inner domain", h+a/h+b/h <= 3*h)


if __name__ == "__main__":
    compressed()
    spectra()
    limiting()
    print(dict(counts))
    print(sum(counts.values()), "exact checks passed")
