"""Finite sign mixtures and noncommuting trace tests. No gauge simulation."""
from fractions import Fraction as F
from itertools import product
from math import comb, factorial, prod
from random import Random

import sympy as sp

count = 0


def check(test):
    global count
    assert test
    count += 1


def walsh(x, mask):
    return prod(z for j, z in enumerate(x) if mask & (1 << j))


rng = Random(30513)
for m in range(1, 7):
    cube = list(product((-1, 1), repeat=m))
    n = len(cube)
    W = [[walsh(x, j) for x in cube] for j in range(n)]
    for j, row in enumerate(W):
        for k, col in enumerate(W):
            check(sum(a*b for a, b in zip(row, col)) == n*(j == k))
    # Conditional links have a common exterior and are mixed before testing.
    for _ in range(4):
        weights = [rng.randrange(1, 10) for _ in range(5)]
        gs = [[F(rng.randint(-4, 4), 4) for _ in range(m)] for _ in weights]
        w = [sum(a*prod(1+t*h for t, h in zip(x, g))
                 for g, a in zip(gs, weights))/F(sum(weights)) for x in cube]
        check(min(w) >= 0 and sum(w) == n)
        coeff = [sum(a*walsh(g, j) for g, a in zip(gs, weights))/F(sum(weights))
                 for j in range(n)]
        for j, row in enumerate(W):
            check(sum(z*y for z, y in zip(w, row)) == n*coeff[j])
        for k in range(m+1):
            sel = [j for j in range(n) if j.bit_count() <= k]
            u = [sum(coeff[j]*W[j][i] for j in sel) for i in range(n)]
            v = [x-y for x, y in zip(w, u)]
            check(max(map(abs, v)) <= sum(abs(coeff[j]) for j in range(n) if j not in sel))
            check(sum(abs(x) for x in u) <= n*(1+max(map(abs, v))))
            for z in (u, [sum(((-1)**j)*(j+2)*W[j][i] for j in sel) for i in range(n)]):
                s1 = sum(map(abs, z))
                s2 = sum(t*t for t in z)
                s4 = sum(t**4 for t in z)
                check(n*s4 <= 9**k*s2*s2)
                check(n*s2 <= 9**k*s1*s1)
                check(s2**3 <= s1*s1*s4)
                # Each prefix in decreasing density is extremal at its size.
                for i in range(n+1):
                    check(sum(sorted(z, reverse=True)[:i])**2 <= i*s2)

# Integral representation of the derivative of each monomial in the series.
for i, j in product(range(31), repeat=2):
    moment = sum((-1)**t*comb(i, t)*F(1, j+t+1) for t in range(i+1))
    check(moment/(factorial(i)*factorial(j)) == F(1, factorial(i+j+1)))

# Trace Hessian for a truncated exponential, including noncommuting directions.
t = sp.Symbol("t")
for _ in range(12):
    h = sp.diag(*[rng.randrange(5) for _ in range(3)])
    u = sp.Matrix(3, 3, [rng.randint(-3, 3) for _ in range(9)])
    a = u+u.T
    p = sp.eye(3)
    for j in range(1, 9):
        p = (p*(h+t*a)).applyfunc(sp.expand)
        second = 2*sp.trace(p).coeff(t, 2)
        if j == 1:
            check(second == 0)
            continue
        direct = j*sum(sp.trace(a*h**k*a*h**(j-2-k)) for k in range(j-1))
        check(direct == second)
        check(0 <= second <= j*(j-1)*sp.trace(a*a*h**(j-2)))

# Direct symmetric-matrix order after averaging biased signs.
for _ in range(40):
    m = 4
    g = [sp.Rational(rng.randint(-4, 4), 4) for j in range(m)]
    marks = []
    for j in range(m):
        a = sp.Matrix(2, 2, [rng.randrange(-4, 5) for _ in range(4)])
        marks.append((a+a.T)/16)
    square = sum((a*a for a in marks), sp.zeros(2))
    mean = sum((z*a for z, a in zip(g, marks)), sp.zeros(2))
    for theta in (sp.Rational(1, 3), 2, 5):
        cost = 0
        total = sp.zeros(2)
        for signs in product((-1, 1), repeat=m):
            q = prod((1+t*z)/2 for t, z in zip(signs, g))
            y = sum((z*a for z, a in zip(signs, marks)), sp.zeros(2))-theta*square
            total += q*y
            # A rational upper bound on the positive part of the top eigenvalue.
            bound = max(0, y[0, 0]+abs(y[0, 1]), y[1, 1]+abs(y[0, 1]))
            cost += q*bound
            check((bound*sp.eye(2)-y).det() >= 0)
        check(total == mean-theta*square)
        z = cost*sp.eye(2)-total
        check(z[0, 0] >= 0 and z[1, 1] >= 0 and z.det() >= 0)
print(count, "exact assertions")
