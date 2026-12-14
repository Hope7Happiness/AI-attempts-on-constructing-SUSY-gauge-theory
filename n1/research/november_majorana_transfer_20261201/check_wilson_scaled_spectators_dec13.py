"""Trace localization at power 5/4 and mixed scalar moment tests."""
from collections import Counter
from fractions import Fraction as F
from itertools import product

counts = Counter()


def check(label, b):
    if not b:
        raise ArithmeticError(label)
    counts[label] += 1


def householder(x):
    s = sum(t*t for t in x)
    return [[(s*(i == j)-2*a*b) for j, b in enumerate(x)]
            for i, a in enumerate(x)], s


# Distinct left and right singular bases. The powers of the singular
# values are integers. The two fibers translate together at four sites.
n = 8
for seed in range(1, 9):
    u, a = householder([(i*i+seed*i+1) % 11-5 for i in range(n)])
    v, b = householder([(i+seed*i*i+2) % 7-3 for i in range(n)])
    for h, d in ((u, a), (v, b)):
        for i, j in product(range(n), repeat=2):
            check("unitary", sum(x*y for x, y in zip(h[i], h[j]))
                  == (i == j)*d**2)
    r = [(seed*i+i*i+1) % 5 for i in range(n)]
    y = [[sum(u[i][k]*v[j][k]*r[k]**4 for k in range(n))
          for j in range(n)] for i in range(n)]
    diag = [sum((u[i][k]**2*b*b+v[i][k]**2*a*a)*r[k]**5 for k in range(n))
            for i in range(n)]
    check("trace", sum(diag) == 2*a*a*b*b*sum(x**5 for x in r))
    for step in range(1, 12):
        w = [(i*i+step*i+seed) % step-step//2 for i in range(n)]
        if step == 2:
            w = [0, 0, seed, 0, 0, 0, 0, 0]
        L = sum(x*x for x in w)
        total = 0
        for start in range(0, n, 2):
            t = w[start:]+w[:start]
            rhs = sum(s*s*z for s, z in zip(t, diag))
            total += rhs
            for shift in range(n):
                # Signed cyclic permutation as a dual contraction.
                tr = abs(sum((-1)**i*t[i]*y[i][(i+shift) % n]*t[(i+shift) % n]
                             for i in range(n)))
                # (tr/(a*b))^5 <= L * (rhs/(2*a^2*b^2))^4.
                check("polar power", 16*(a*b)**3*tr**5 <= L*rhs**4)
        check("site trace", total <= L*sum(diag))

for seed in range(1, 32):
    signed = [F(5, 9), F(4, 9), F(1, seed+7), -F(1, seed+7)]
    check("vacuum", sum(signed) == 1)
    faces = [[F((i+j*seed+seed*seed) % 13, 5) for i in range(4)]
             for j in (1, 2, 7, 2)]
    for j in range(1, 9):
        for f in faces:
            moment = sum(abs(y)*x**(2*j) for x, y in zip(f, signed))
            expected = sum(y*x**(2*j) for x, y in zip(f, signed))
            check("signed subtraction", moment-expected == -2*signed[-1]*f[-1]**(2*j))
    # Write the error as x^4, then raise the Holder inequality
    # to the fifth power to clear the outer roots.
    for d in range(1, 5):
        x = [F((i*seed+3) % 9, 4) for i in range(4)]
        y = [abs(z) for z in signed]
        scalar = [1]*4
        for f in faces[:d]:
            scalar = [p*h for p, h in zip(scalar, f)]

        def moment(v, j):
            return sum(a*b**j for a, b in zip(y, v))

        product_bound = 1
        for f in faces[:d]:
            product_bound *= moment(f, 5*d)
        check("faces", moment(scalar, 5)**d <= product_bound)
        lhs = sum(a*b**4*c for a, b, c in zip(y, x, scalar))
        check("Holder", lhs**5 <= moment(x, 5)**4*moment(scalar, 5))

for k in range(1, 129):
    # beta=2^(8k), log 2 < 1. The low term q^(3/2)
    # costs at most a constant times beta^(-5/8).
    check("power", (8*k)**3 <= 1024*2**(2*k))
check("conjugate", F(4, 5)+F(1, 5) == 1)
print("Wilson scaled spectators:", sum(counts.values()), "exact checks passed")
