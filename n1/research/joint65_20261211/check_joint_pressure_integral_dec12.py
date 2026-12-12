"""Exact finite tests for Wilson vertices, Majorana Hessian and exponents."""
from collections import Counter
from fractions import Fraction as F
from itertools import product
from random import Random
import sympy as sp

counts = Counter()
rng = Random(305270)


def ck(key, condition):
    if not condition:
        raise AssertionError(key)
    counts[key] += 1


# Polarize at two independent Fourier inputs on a link, with the inverse
# backward hop. Use each spin projection and both imaginary color weights.
roots = (1, 1j, -1, -1j)
for n, seam in ((2, -1), (4, 1), (2, 1)):
    spin = [z for z in roots if z**n == seam]
    gauge = [z for z in roots if z**n == 1]
    for p, r, q, gamma, L in product(spin, spin, gauge, (-1, 1), (-2j, 0, 2j)):
        m, h = (1-gamma)//2, (1+gamma)//2
        first, second = 0, 0
        for x in range(n):
            fw = p**(x+1)
            bw = p**(x-1)
            first += r**(-x)*(-m*fw*L*q**x+h*bw*L*q**(x-1))
            second += r**(-x)*(-m*fw*L**2-h*bw*L**2)
        ck("vertex", first == n*(-m*p+h*r.conjugate())*L*(r == p*q))
        ck("contact", second == n*(-m*p-h*p.conjugate())*L**2*(r == p))
        ck("spin seam", (p*q)**n == seam)
        ck("adjoint", sum(x*x for x in (-2j, 0, 2j)) == -8)

# The quadratic coefficient of half log determinant on a noncommuting
# real ray equals one fourth of the contact minus the two first insertions.
z = sp.Symbol('z')
for j in range(64):
    def matrix():
        return sp.Matrix(3, 3, [rng.randint(-3, 3) for i in range(9)])
    A, B, C = matrix(), matrix(), matrix()
    A = A+A.T+sp.eye(3)*17
    B, C = B+B.T, C+C.T
    t = sp.Rational(j+1, 64)
    A = A-sp.I*t*sp.eye(3)
    G = A.inv()
    det = sp.Poly((A+z*B+z*z*C/2).det(), z)
    a, b, c = [det.nth(i) for i in range(3)]
    first = b/(2*a)
    second = c/(2*a)-b*b/(4*a*a)
    ck("first", sp.cancel(first-sp.trace(G*B)/2) == 0)
    ck("second", sp.cancel(second-sp.trace(G*C-G*B*G*B)/4) == 0)
    ck("trace", sp.cancel(sp.trace(G*C)-sp.trace(C*G)) == 0)

eps, l = F(1, 220), F(1, 200)
exponents = [
    F(4, 3), 2, F(57, 40)-3*eps-3*l, F(57, 40)-2*eps-4*l,
    F(99, 100)+F(1, 20)-4*l, F(199, 100)-9*l-2*eps,
    1+F(1, 24)-5*l-2*eps, F(51, 50), 4*(F(1, 4)+F(1, 440))
]
for e in exponents:
    ck("per site", e > 1+eps)
ck("exponential", l > eps)
ck("log chart", F(19, 40)-l > eps)
ck("incidence", 2*l < F(1, 12))
ck("exceptions", F(1, 12) < F(2, 3) < F(99, 100) < 1 < F(51, 50))

for n in range(1, 41):
    q, u = F(1, 2**n), F(1, 8**n)
    s = u
    tail = u**4+q**4
    while s < 1:
        tail += u*u*((2*s)**4+q**4)/(s*s)
        s *= 2
    ck("count sum", tail <= 10*(u*u+q**4))
    for x in range(1, 100):
        h, v = F(x, 53)*q, F(x, 53)*u
        for value in (0, h, v):
            ratio = (value*value+u*u)/max(value, u)**2
            ck("clip", 1 <= ratio <= 2)
            ck("difference", (ratio-1)*value**2 <= u*u)
print(dict(counts))
print("Total", sum(counts.values()))
