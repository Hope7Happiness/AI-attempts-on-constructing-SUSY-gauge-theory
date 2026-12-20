"""Issue #270. Exact finite electric and Schatten tangent identities.
Li Botao, operator. OpenAI Codex GPT-6. Uniform estimates in the proof.
"""
from collections import Counter
from fractions import Fraction as Q
from itertools import product

from sympy import Matrix, Rational, diag, eye, zeros

hits = Counter()


def check(label, condition):
    if not condition:
        raise AssertionError(label)
    hits[label] += 1


def tangent():
    for k in range(2, 6):
        s = Matrix(k, k, lambda i, j: (k+2)*(i == j)+1+abs(i-j))
        b = s*s
        r = diag(*range(1, k+1))
        g = s*r
        d = diag(*range(2, k+2))
        x = Matrix(k, k, lambda i, j: (i+j+2)**2)
        gp = (x*g-g*d)/2
        t = g.T*g
        ts = g*g.T
        dt = gp.T*g+g.T*gp
        for n in range(1, 8):
            deriv = sum((t**i*dt*t**(n-1-i) for i in range(n)), zeros(k))
            check("cycling", deriv.trace() == n*((ts**n*x).trace()
                                                  -(t**n*d).trace()))
            check("common trace", ts**n != t**n and (ts**n).trace() ==
                  (t**n).trace())
        for seed in range(1, 6):
            v = Matrix([seed+i for i in range(k)])
            u = eye(k)-2*v*v.T/(v.T*v)[0]
            check("orthogonal", u.T*u == eye(k))
            damp = diag(*[Rational(1, k+i) for i in range(k)])
            a = r.inv()*u*r*damp
            check("damped contraction", (eye(k)-a*a.T).is_positive_definite)
            check("congruence", u.T*r*(eye(k)-a*a.T)*r*u ==
                  u.T*r**2*u-r**2*damp**2)
            xp = s.inv()*u.T*b*u*s.inv()
            check("spatial", s*xp*s == u.T*b*u)
            check("product", damp*g.T*xp*g*damp ==
                  damp*r*u.T*b*u*r*damp)


def shifts():
    for width in range(1, 13):
        for left in range(0, 200):
            for right in range(max(0, left-width), left+width+1):
                check("energy bands", abs(left//width-right//width) <= 1)
    for a, d, h in product(range(1, 7), range(1, 6), range(1, 16)):
        for seed in range(10):
            inp = [(i+seed) % (h+1) for i in range(a)]
            out = [abs(j-d+2*((i+seed) % (d+1))) for i, j in enumerate(inp)]
            check("support", all(abs(x-y) <= d for x, y in zip(inp, out)))
            def upper_distance(x, y):
                return sum(2*(l+2) for l in range(min(x, y), max(x, y)))
            check("product width", sum(upper_distance(x, y)
                  for x, y in zip(inp, out)) <= 2*a*d*(h+d+2))
    for j in range(1, 50):
        for a, d in product(range(1, 9), repeat=2):
            check("tail", 2*a*(j+d+2)**2-4*a*(j+d+2)**2 <= -j*j)
    for ell in range(2, 42):
        beta = ell**32
        h = ell**16*ell
        delta = Q(2*ell**10*(h+ell**5+2), beta)
        check("small width", delta <= Q(4, ell**5))
        check("rate", Q(ell**10, ell**4*ell**16) == Q(1, ell**10))


if __name__ == "__main__":
    tangent()
    shifts()
    print(dict(hits))
    print(sum(hits.values()), "exact checks")
