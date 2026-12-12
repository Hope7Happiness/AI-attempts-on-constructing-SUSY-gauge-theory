"""Exact discrete checks for filter and transported block estimates."""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations, product
from math import prod
from random import Random
import sympy as sp

counts = Counter()
rng = Random(533)


def ck(tag, value):
    if not value:
        raise AssertionError(tag)
    counts[tag] += 1


for a in combinations(range(1, 8), 3):
    v = [j*j for j in a]
    c = [F(1, prod(w-u for w in v if w != u)) for u in v]
    ck("linear", sum(c) == 0)
    ck("cubic", sum(x*y for x, y in zip(c, v)) == 0)
    for j in range(-8, 9):
        for n in (1, 2, 3, 8):
            t = F(1, n)
            z = F(j, 5)
            exact = 1/prod(z*z/(t*t)+w for w in v)
            rational = sum((t*t*b)/(z*z+t*t*w) for b, w in zip(c, v))
            ck("resolvent", rational == exact)
            x = 1/(1+z*z/(t*t))
            ck("compactification", exact == x**3/prod(1+(w-1)*x for w in v))
    for _ in range(10):
        M, D, Y, Z = [sp.Matrix(2, 2, [rng.randint(-4, 4) for i in range(4)])
                      for j in range(4)]
        A = lambda s: (M-s*D).T*(Y+s*Z)
        term = sum((sp.Rational(b.numerator, b.denominator*k)*(A(k)-A(-k))
                    for b, k in zip(c, a)), sp.zeros(2))
        ck("two endpoint jets", term == sp.zeros(2))

for n in range(1, 32):
    t = F(1, 4**n)
    s1 = sum(min(1, t*t*16**j)*F(1, 8**j) for j in range(70))
    s2 = sum(min(1, t*t*16**j)*F(1, 4**j) for j in range(70))
    ck("first shell", s1 <= 3*F(1, 8**n))
    ck("second shell", s2 <= 2*t)
    ck("weight", sum(F(2**(4*j), 2**(6*j)) for j in range(n)) <= 2)
    for j in range(n+1):
        u = F(1, 4**j)
        ck("quadratic residual", (u*t**3+t**4)/u**4 <= 2*(t/u)**3)
        ck("first residual", F(1, 8**n)*u**2*F(1, 2**j)/u**4 == F(1, 8**(n-j)))

# Sum of block trace norms against one arbitrary signed block permutation.
for n in range(3, 9):
    for a in range(n):
        X = [rng.randint(-4, 4) for i in range(2*n)]
        Y = [rng.randint(-4, 4) for i in range(2*n)]
        U = sp.zeros(2*n)
        total = 0
        for j in range(n):
            k = (j+a) % n
            sign = rng.choice((-1, 1))
            U[2*j, 2*k+1], U[2*j+1, 2*k] = sign, -sign
            total += sign*(X[2*k+1]*Y[2*j]-X[2*k]*Y[2*j+1])
        A = sp.Matrix(X)*sp.Matrix(Y).T
        ck("block shift", U.T*U == sp.eye(2*n))
        ck("trace test", total == sp.trace(U*A))
        ck("rank one", total**2 <= sum(i*i for i in X)*sum(i*i for i in Y))

for n in (3, 4, 5, 6, 7, 8):
    points = list(product(range(n), repeat=4))
    dist = lambda x, y: 1+sum(min(abs(i-j), n-abs(i-j)) for i, j in zip(x, y))
    for _ in range(8):
        a = rng.choice(points)
        bins = Counter()
        for z in points:
            u, v = dist(z, a), dist(z, (0, 0, 0, 0))
            R = 2**(max(u, v).bit_length()-1)
            bins[R] += F(1, (u*v)**3)
        for R, total in bins.items():
            ck("shifted shells", R*R*total <= 64)

for c, coeff in [(F(1), F(3, 8)), (F(1, 4), F(6))]:
    ck("multiplicity", 12/(2*16*c*c) == coeff)

print(dict(counts))
print("Total", sum(counts.values()))
