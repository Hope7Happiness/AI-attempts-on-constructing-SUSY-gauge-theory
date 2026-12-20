"""Exact free spinor algebra and finite transfer row checks."""
from collections import Counter
from fractions import Fraction as F
from itertools import product

from sympy import I, Matrix, Rational, diag, eye, zeros

counts = Counter()


def check(key, flag):
    if not flag:
        raise AssertionError(key)
    counts[key] += 1


def spinors():
    pauli = (Matrix([[0, 1], [1, 0]]), Matrix([[0, -I], [I, 0]]), diag(1, -1))
    eps = I*pauli[1]
    pairs = ((1, 0), (0, -1), (-1, 0), (Rational(3, 5), Rational(4, 5)))
    for p in product(pairs, repeat=3):
        s = [j for _, j in p]
        cos = [j for j, _ in p]
        w = [1-j for j in cos]
        square = sum(j*j for j in s)
        pair = -eps*sum((x*y for x, y in zip(pauli, s)), zeros(2))
        check("joint pairing", (pair.H*pair - square*eye(2)).applyfunc(
            lambda x: x.expand()) == zeros(2))
        for m in (Rational(-1, 2), 0, Rational(1, 3)):
            h = Rational(4)+m-sum(cos)
            scalar = m*m+2*(1+m)*sum(w)+2*(w[0]*w[1]+w[1]*w[2]+w[2]*w[0])
            check("energy", scalar == (h-1)**2+square and h >= 1+m)
            check("zero slot", (scalar == 0) == (m == 0 and sum(w) == 0))
            g = Matrix.vstack(Matrix.hstack((h+square/h)*eye(2), pair.H/h),
                              Matrix.hstack(pair/h, eye(2)/h))
            check("Hermitian", g == g.H)
            check("reciprocal equation", (g*g+eye(4)-(2+scalar/h)*g).applyfunc(
                lambda x: x.expand()) == zeros(4))


def centers():
    # Independent positive factors in the two transfer sectors.
    o = Matrix([[3, 4], [-4, 3]])/5
    r = Matrix([[5, 12], [-12, 5]])/13
    a = Matrix([[2, 1], [-1, 3]])/4
    for i in range(1, 5):
        root_k = diag(i, 2)
        root_k_out = diag(3, i+1)
        root_b = o*diag(1, i+2)*o.T
        root_b_out = r*diag(i+3, 2)*r.T
        g = root_b*root_k
        h = root_b_out*root_k_out
        v = root_k_out.inv()*a*root_k
        w = root_k_out*a*root_k.inv()
        plus = root_b_out*a*root_b.inv()
        minus = root_b_out.inv()*a*root_b
        check("plus order", h*v == plus*g)
        check("minus order", w*g.T == h.T*minus)
        for n in (3, 4, 6):
            t, u = (g.T*g)**n, (h.T*h)**n
            ts, us = (g*g.T)**n, (h*h.T)**n
            check("cut traces", t.trace() == ts.trace() and u.trace() == us.trace())
            for x, y, left, middle, right in (
                    (w, minus, t, ts, us), (plus, v, ts, t, u)):
                q = (left*x.T*x).trace()
                p = (middle*y.T*y).trace()
                s = (right*y*y.T).trace()
                check("two center Holder", q**n <= p**(n-1)*s)


def rows():
    for size in range(3, 74):
        for t in range(size+1):
            line = sum(abs(2*j-size) <= t for j in range(size))
            check("grid count", line**3 <= (1+t)**3)
    for q in (36, 37, 40):
        power = 3 - q + F(2, 3)*(q+2)
        check("absolute tail", power <= -F(23, 3))
    for r, k in product(range(1, 27), range(1, 28)):
        z = F(k+1, k)
        w = [z**(-2*j) for j in range(r+1)]
        check("telescoping", sum(w[j]-w[j+1] for j in range(r)) == 1-w[-1])
        check("power split", w[-1]*z**(2*r) == 1)
        check("band count power", F(1, r)**2 + F(r, r**4) <= F(2, r**2))
        check("zero-free thermal margin", 1/(1+z**r) < z**(-r))


if __name__ == "__main__":
    spinors()
    centers()
    rows()
    print(dict(counts))
    print("PASS", sum(counts.values()))
