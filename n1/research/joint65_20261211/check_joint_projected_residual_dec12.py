"""Exact tests of projected residual bounds, with no cutoff inference."""
from collections import Counter
from fractions import Fraction as F
from itertools import product
from random import Random
import sympy as sp

counts = Counter()
rng = Random(22831)


def ck(tag, answer):
    if not answer:
        raise AssertionError(tag)
    counts[tag] += 1


def sq(A):
    return sp.trace(A.H*A).expand()


# Singular targets and arbitrary kernels K. The spectral projection at the
# target commutes with A, even though it need not commute with K.
U = sp.Matrix([[1, 1, 1, 1], [1, -1, 1, -1],
               [1, 1, -1, -1], [1, -1, -1, 1]])/2
for _ in range(72):
    e = [0]+[rng.randint(-7, 7) for j in range(3)]
    A = U*sp.diag(*e)*U.T
    K = sp.Matrix(4, 4, [rng.randint(-4, 4) for j in range(16)])
    L = A*K-sp.eye(4)
    for t in range(8):
        P = U*sp.diag(*[int(abs(j) <= t) for j in e])*U.T
        ck("projected identity", P*A*K-P*L == P)
        ck("kernel", P*A == A*P and P**2 == P and sp.trace(P) >= 1)
        ck("compression", sq(P*A*K) <= t**2*sq(P*K))
        ck("count", sp.trace(P) <= 2*(t*t*sq(P*K)+sq(P*L)))
        ck("Schur", sq(P*K) <= sp.trace(P)*max(sum(abs(x) for x in v)
           for v in K.tolist())*max(sum(abs(x) for x in v) for v in K.T.tolist()))

# Quaternion strip products do not commute. Check an appended single step
# passing three full runs, after arbitrary unitary conjugations.
def mul(x, y):
    a, b, c, d = x
    e, f, g, h = y
    return (a*e-b*f-c*g-d*h, a*f+b*e+c*h-d*g,
            a*g+c*e+d*f-b*h, a*h+d*e+b*g-c*f)


def inv(x):
    return (x[0], -x[1], -x[2], -x[3])


def chord2(x):
    return 2-2*x[0]


one = (1, 0, 0, 0)
units = [tuple(F(x, 2) for x in v) for v in product((-1, 1), repeat=4)]
for _ in range(750):
    L = one
    R = one
    v = rng.choice(units)
    e0 = v
    total = 0
    for j in range(3):
        a, b, w = [rng.choice(units) for k in range(3)]
        loop = mul(mul(a, w), inv(mul(v, b)))
        old = mul(mul(L, v), inv(mul(e0, R)))
        L, R = mul(L, a), mul(R, b)
        new = mul(mul(L, w), inv(mul(e0, R)))
        ck("translated chord", chord2(mul(new, inv(old))) == chord2(loop))
        total += chord2(loop)
        ck("strip sum", chord2(new) <= (j+1)*total)
        v = w

for i in range(19):
    v = F(1, 4**i)
    ck("free shell", sum(min(v*v*2**k, F(1, 2**k)) for k in range(64)) <= 3*v)
    for j in range(19):
        s = F(1, 4**j)
        total = F()
        for k in range(40):
            R = 4**k
            t = min(1, R*v)*min(1, R*s)
            ck("sign minimum", t <= min(1, R*min(v, s)))
            total += t*F(1, 2**k)
            if R*v < 1:
                # log(4) < 2
                ck("threshold", (v*R)**2*(1+32*(i-k)) <= 4)
        ck("sum", total <= 3*F(1, 2**max(i, j)))

for b in range(2, 27):
    beta = b**3
    for j in range(1, 2*b):
        v = F(j, b)
        for k in range(1, 9):
            t = F(k, 8)
            if (v*v-t*v) <= 0 or (v*v-t*v)**2 <= v/beta:
                ck("rank split", v <= 2*t or v**3 <= F(4, beta))

print(dict(counts))
print("Total", sum(counts.values()))
