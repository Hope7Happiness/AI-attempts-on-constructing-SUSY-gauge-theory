"""Two-height determinant and signed anchor diagnostics, exact arithmetic."""
from fractions import Fraction as F
from itertools import product
from math import prod
import sympy as sp

count = 0


def check(ok):
    global count
    if not ok:
        raise AssertionError(count)
    count += 1


def trace():
    m, t = sp.symbols('m t', real=True)
    chir = sp.diag(1, -1)
    A = sp.Matrix([[m+1, 1+sp.I], [1-sp.I, -m-2]])
    det = (A*A+t*t*sp.eye(2)).det()
    G = (A-sp.I*t*sp.eye(2)).inv()
    real = (G+G.H)/2
    imag = (G-G.H)/(2*sp.I)
    check(sp.cancel(det.diff(m)-2*det*sp.trace(real*chir)) == 0)
    check(sp.cancel(det.diff(t)-2*det*sp.trace(imag)) == 0)
    for i, j in product(range(-10, 11), range(1, 12)):
        x, y = sp.Rational(i, 13), sp.Rational(1, 11*j)
        d = A.subs(m, x)
        g = (d-sp.I*y*sp.eye(2)).inv()
        check(sp.simplify((g-g.H)/(2*sp.I)-y*g*g.H) == sp.zeros(2))
        check(det.subs({m: x, t: y}) > 0)


def costs():
    for k in range(3, 103):
        q, beta = F(1, k), k**3
        for l in range(1, k):
            u = l*q
            check((q-1/F(beta))/beta <= u/beta)
            check(q**4 <= u/beta)
            check(q**4/q == F(1, beta))
            check(1/F(beta**2) <= u/beta)
            check(q**4/u**2 <= q**2)
            check(beta*(u/2048)**2 >= k*F(1, 2048**2))
            # At singular gap u/2, summing the lower bands has finite price.
            check(sum(q**4/(2**j*u/2)**2 for j in range(11)) <= 6*q**4/u**2)
    for n in range(9, 900):
        v = n**4
        b = 8*((n+7)//8)
        check(b % 8 == 0 and n <= b < n+8)
        check(F(n**3, v) == F(1, n))


def anchor():
    for weights in product(range(1, 5), repeat=3):
        mu = tuple(F(w, sum(weights)) for w in weights)
        for p in product((F(1, 3), F(1), F(2)), repeat=3):
            z = sum(w*x for w, x in zip(mu, p))
            pr = tuple(w*x/z for w, x in zip(mu, p))
            check(sum(pr) == 1)
            check(z*sum(w/x for w, x in zip(mu, p)) >= 1)
            # The set where the fixed-field sign can be negative is not
            # dropped in the unrestricted expectation.
            signed = (F(2), F(-1, 23), F(3, 5))
            cut = (F(1, 4), F(0), F(1, 3))
            ratio = sum(w*y for w, y in zip(mu, signed))/z
            check(ratio == sum(w*y/x for w, y, x in zip(pr, signed, p)))
            restricted = sum(w*y*t for w, y, t in zip(mu, signed, cut))/z
            check(restricted == sum(w*y*t/x for w, y, t, x in zip(pr, signed, cut, p)))
            check(restricted >= sum(w*t for w, t in zip(pr, cut))*min(
                y/x for y, x, t in zip(signed, p, cut) if t))
            for n in (0, 1, 2, 5):
                clipped = tuple(max(abs(y), F(1, 9)) for y in signed)
                check(sum(w*(c/x)**n for w, x, c in zip(pr, p, clipped))
                      == sum(w*x**(1-n)*c**n for w, x, c in zip(mu, p, clipped))/z)
    for x, y, j in product(range(10), range(12), range(1, 21)):
        sig = (F(x, 13), F(y, 17))
        floor = F(1, j)
        check(prod(max(z, floor)**2 for z in sig) <= prod(z*z+floor**2 for z in sig))
        if min(sig) >= floor:
            check(prod(max(z, floor) for z in sig) == prod(sig))


if __name__ == "__main__":
    trace()
    costs()
    anchor()
    print("Wilson opposite masses:", count, "exact assertions passed")
