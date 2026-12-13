"""Finite exact tests of sign determination, box sections and response powers."""
from fractions import Fraction as F
from itertools import product
import sympy as sp

count = 0


def check(value):
    global count
    if not value:
        raise AssertionError(count)
    count += 1


def signs():
    # Quotient by (x+2)x(x-1)(x^2+1), three real roots and one complex pair.
    x = sp.Symbol("x")
    p = sp.Poly((x+2)*x*(x-1)*(x*x+1), x)
    X = sp.zeros(5)
    for j in range(4):
        X[j+1, j] = 1
    X[:, 4] = sp.Matrix([-p.nth(i) for i in range(5)])
    I = sp.eye(5)
    powers = [X**i for i in range(9)]
    E = sp.Matrix([[s**j for s in (-1, 0, 1)] for j in range(3)])
    patterns = list(product((-1, 0, 1), repeat=2))
    for b in range(-3, 4):
        moments = []
        states = [(sp.sign(a-b), sp.sign(a*a-1)) for a in (-2, 0, 1)]
        for j, k in product(range(3), repeat=2):
            q = (X-b*I)**j*(X*X-I)**k
            trace = [sp.trace(q*A) for A in powers]
            form = sp.Matrix(5, 5, lambda u, v: trace[u+v])
            # Congruence to the two complex coordinate slots and three reals.
            roots = [-2, 0, 1, sp.I, -sp.I]
            evaluation = sp.Matrix([[r**u for u in range(5)] for r in roots])
            change = sp.diag(1, 1, 1, sp.Matrix([[1, sp.I], [1, -sp.I]]))
            basis = evaluation.inv()*change
            D = (basis.T*form*basis).applyfunc(sp.expand)
            check(D[:3, 3:] == sp.zeros(3, 2))
            check(D[:3, :3].is_diagonal())
            check(D[3:, 3:].det() <= 0 and D[3, 3]+D[4, 4] == 0)
            moments.append(sum(sp.sign(D[i, i]) for i in range(3)))
        check(sp.kronecker_product(E, E).inv()*sp.Matrix(moments)
              == sp.Matrix([states.count(s) for s in patterns]))


def volumes():
    # Unit-square unions of 4 by 4 grid boxes. Last sections have lengths k/4.
    for rows in product(range(5), repeat=4):
        area = F(sum(rows), 16)
        M = max(F(k*sum(n >= k for n in rows), 16) for k in range(1, 5))
        check(M <= area)
        check(area*area <= 4*M)  # exponent 1/2 in the section step
    # For x in (0,1), F=x^(-u/v). M({F>=t})=t^(-v/u).
    for u, v in product(range(1, 25), repeat=2):
        check((F(v, u) > 1) == (1-F(u, v) > 0))
        if u < v:
            q = (1+F(v, u))/2
            check(q > 1 and 1-q*F(u, v) > 0)
    # J0=x^a, J1=x^b. Boosted quotient may require extra control when b>0.
    for a, b in product(range(1, 21), range(21)):
        q = F(3, 2)
        lam = F(1, 2*a)
        g = F(1, 10*a)
        if q*(2*b-a) > -1:
            check((1+g/2)/q+g/(2*lam) < 1)
            check((2+g)*b-(1+g)*a > -1)
            check((1+g/2)*(2*b-a)-a*g/2 == (2+g)*b-(1+g)*a)
    check(F(3, 2)*(2*6-12) > -1 and (2+F(1, 2))*6-(1+F(1, 2))*12 < -1)


def response():
    for j, k, n in product(range(20), range(20), range(1, 18)):
        s = F(1, n)
        B = s**4*k
        Z = 1+s*s*j+B
        check((B*B/Z)**3 <= B**4)  # delta=1/3
        check(0 <= 1-1/Z <= min(1, s*s*(j+k)))
        check((s*s*j+B)**2/Z == (s**4*j*j+2*s*s*j*B+B*B)/Z)
        check((s*s*j*B/Z)**2 <= s**4*j*j*B*B/Z)
    for i, j in product(range(1, 81), repeat=2):
        gamma, delta = F(1, i), F(1, j+2)
        theta = gamma*(1+delta)/(2*(2+gamma))
        check(0 < theta < 1 and 2/(2+gamma)+theta/(1+delta) < 1)
        check(min(theta, delta) < min(1, 2*theta, 2*delta))


if __name__ == "__main__":
    signs()
    volumes()
    response()
    print("Overlap majorant test:", count, "exact assertions passed")
