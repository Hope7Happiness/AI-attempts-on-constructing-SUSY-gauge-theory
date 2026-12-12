#!/usr/bin/env python3
"""Finite operator identities and rational exponent checks, no sampling."""
from fractions import Fraction as F
from collections import Counter
from itertools import product

counts = Counter()


def check(name, condition):
    if not condition:
        raise AssertionError(name)
    counts[name] += 1


def mat(n, m, fn):
    return [[F(fn(i, j)) for j in range(m)] for i in range(n)]


def diag(numbers):
    return mat(len(numbers), len(numbers), lambda i, j: numbers[i] if i == j else 0)


def dot(a, *args):
    for b in args:
        assert len(a[0]) == len(b)
        cols = list(zip(*b))
        a = [[sum(x*y for x, y in zip(row, col)) for col in cols] for row in a]
    return a


def plus(a, b, c=1):
    return mat(len(a), len(a[0]), lambda i, j: a[i][j]+c*b[i][j])


def tr(a):
    return sum(a[i][i] for i in range(len(a)))


def transpose(a):
    return list(map(list, zip(*a)))


def inverse(a):
    n = len(a)
    m = [r+s for r, s in zip(a, diag([1]*n))]
    for i in range(n):
        q = m[i][i]
        m[i] = [z/q for z in m[i]]
        for j in range(n):
            if j != i:
                m[j] = [x-m[j][i]*y for x, y in zip(m[j], m[i])]
    return [r[n:] for r in m]


def power(a, n):
    return dot(diag([1]*len(a)), *([a]*n))


def eq(name, a, b):
    check(name+" size", (len(a), len(a[0])) == (len(b), len(b[0])))
    for r, s in zip(a, b):
        for x, y in zip(r, s):
            check(name, x == y)


def coefficients(y, order, beta, weights):
    n = len(order)
    vand = mat(n, n, lambda i, j: (F(order[i]**2-y*y, beta))**j)
    rhs = mat(n, 1, lambda i, j: weights[order[i]]**2/weights[y]**2)
    return [a[0] for a in dot(inverse(vand), rhs)]


def test(order, other, trial):
    n, m = len(order), len(other)
    beta = 4+trial
    weights = {y: F(1, y+1+trial) for y in set(order+other)}
    li = diag([weights[y] for y in order])
    lo = diag([weights[y] for y in other])
    ti = diag([F(y*y, beta) for y in order])
    to = diag([F(y*y, beta) for y in other])
    ci = mat(n, n, lambda i, j: int(i == j)*(3+trial)+int(abs(i-j) == 1))
    co = mat(m, m, lambda i, j: int(i == j)*(6+trial)+int(abs(i-j) == 1))
    bi, bo = dot(ci, ci), dot(co, co)
    go = dot(co, lo)
    gi = dot(ci, li)
    hi = dot(gi, transpose(gi))
    x0 = mat(m, n, lambda i, j: (i+1)*(j-2)+trial+1)
    coeff = [coefficients(y, order, beta, weights) for y in other]
    hh = [diag(list(col)) for col in zip(*coeff)]
    check("order sensitivity", dot(lo, co) != dot(co, lo))

    def move(x, depth):
        if depth == 0:
            z = dot(inverse(lo), x, li)
            eq("final half", dot(go, z), dot(co, x, li))
            return dot(go, z)
        out = mat(m, n, lambda i, j: 0)
        cur = x
        for h in hh:
            left = dot(go, h, transpose(go))
            nxt = dot(inverse(bo), cur, bi)
            out = plus(out, dot(left, move(nxt, depth-1)))
            cur = plus(dot(cur, ti), dot(to, cur), -1)
        expected = dot(co, x, power(dot(li, li, bi), depth), li)
        eq("transported word", out, expected)
        return out

    y = move(x0, 3)
    f = dot(co, x0, inverse(ci))
    eq("spatial product", y, dot(f, power(hi, 3), gi))
    eq("spatial trace block", dot(y, transpose(y)),
       dot(f, power(hi, 7), transpose(f)))
    for period in range(7, 12):
        check("remaining powers", tr(dot(transpose(f), f, power(hi, period))) ==
              tr(dot(transpose(y), f, power(hi, period-7),
                     power(hi, 3), gi)))


for labels in (([1, 2, 4], [2, 4]), ([1, 3], [1, 2, 3]), ([2, 3], [1, 2])):
    for seed in range(3):
        test(*labels, seed)

# Gauge averaging represented by a finite reflection exchanging paired blocks.
for n in range(2, 8):
    p = mat(2*n, 2*n, lambda i, j: F(int(i % n == j % n), 2))
    a = diag([i+1 for i in range(n)]*2)
    x = mat(2*n, 2*n, lambda i, j: i+3*j+int(i//n != j//n))
    eq("projection", dot(p, p), p)
    eq("projection commutes", dot(a, p), dot(p, a))
    xp = dot(p, x, p)
    eq("project derivative", plus(dot(xp, a), dot(a, xp), -1),
       dot(p, plus(dot(x, a), dot(a, x), -1), p))
    check("no intermediate projection", dot(p, x, x, p) != dot(xp, xp))

# A multiplication form on a finite Fourier interval. On monomials the
# first derivative of exp(beta V) is beta times the derivative of V.
for beta, p, q in product((4, 19, 600), range(-9, 10), range(-9, 10)):
    check("scalar conjugation", F(p+beta*q, beta) == F(p, beta)+q)
    check("Casimir Leibniz", F((p+q)**2-p*p, beta)
          == F(q*q, beta)+2*q*F(p, beta))

for period in range(3, 111):
    for k in range((period-1)//2+1):
        check("Schatten exponents", k*F(1, period)+F(1, 2*period)
              == F(2*k+1, 2*period))
        check("terminal exponent", F(2*k+1, period)+F(period-2*k-1, period) == 1)
        check("indices", 2*period >= 2*(2*k+1) and period-2*k-1 >= 0)
for k in range(65):
    check("degree", (12**k+2*12**k)*4 == 12**(k+1))
    check("iteration cost", sum(12**j*(j+1) for j in range(k+1)) <= 24**(k+1))
    check("local cuts", (2*k+1)*(1+k)**3 <= 16**(k+1))

print(dict(counts))
print("Total", sum(counts.values()))
