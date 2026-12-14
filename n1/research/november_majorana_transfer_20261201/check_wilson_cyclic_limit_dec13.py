"""Schatten padding, thermal integer periods and independent finite shifts."""
from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import prod

counts = Counter()


def check(label, b):
    if not b:
        raise ArithmeticError(label)
    counts[label] += 1


ids = range(3)


def multiply(a, b):
    return [[sum(x*y for x, y in zip(row, col))
             for col in zip(*b)] for row in a]


def trace(a):
    return sum(a[i][i] for i in ids)


def diagonal(x):
    return [[t*(i == j) for j in ids] for i, t in enumerate(x)]


def power(a, k):
    c = diagonal([1]*3)
    for _ in range(k):
        c = multiply(c, a)
    return c


for p, seed in product(range(3, 8), range(1, 6)):
    # Use eigenvalues r^(2p) so fractional powers remain exact,
    # including when N is odd and 2p does not divide it.
    r = [1, 2, 3]
    c = [[(i*seed+j*j+5*i*j+3) % 11-5 for j in ids] for i in ids]
    h = multiply(list(zip(*c)), c)
    theta = F(1, p-1)
    check("reciprocal", (1-theta)/(2*p)+theta/2 == F(1, p))
    for N in range(37, 57):
        for s in (1, 2):
            L = N-2*p*s
            left = theta*(F(N, 4)-F(s, 2))
            right = left+(1-theta)*F(L, 2*p)
            check("duration", left+right+s == F(N, p))
            check("padding", 0 < left <= right < F(N, p))
            y = diagonal([x**L for x in r])
            z = diagonal([x**(2*p*L) for x in r])
            lhs = trace(power(multiply(multiply(y, h), y), p))
            rhs = trace(multiply(z, power(h, p)))
            check("trace order", 0 <= lhs <= rhs)
            check("reflected length", L+2*p*s == N)

for seed in range(1, 10):
    m = [1, 2, 3]
    ops = [[[((i+1)*seed+j*k+3*i*j+2*k) % 9-4 for j in ids] for i in ids]
           for k in (1, 2, 3)]
    widths = [2, 5, 3]
    gaps = [12+seed, 11, 9+seed]
    N = sum(gaps)+sum(widths)
    Z = sum(x**N for x in m)
    means = [F(sum(m[i]**(N-s)*a[i][i] for i in ids), Z)
             for s, a in zip(widths, ops)]
    parts = []
    for s, a, u in zip(widths, ops, means):
        empty = diagonal([u*x**s for x in m])
        centered = [[a[i][j]-empty[i][j] for j in ids] for i in ids]
        check("centered", sum(m[i]**(N-s)*centered[i][i] for i in ids) == 0)
        parts.append([empty, centered])

    def word(blocks, z):
        b = [gaps[i]+z[(i+1) % 3]-z[i] for i in ids]
        check("length", sum(b) == sum(gaps))
        y = diagonal([1]*3)
        for i in ids:
            y = multiply(y, multiply(blocks[i], diagonal([x**b[i] for x in m])))
        return trace(y)/F(Z)

    for z in product(range(-1, 2), repeat=3):
        full = word(ops, z)
        check("product of means", word([a[0] for a in parts], z) == prod(means))
        check("full expansion", full == sum(word(t, z) for t in product(*parts)))
        check("common shift", full == word(ops, [j+1 for j in z]))
    mixed = sum((-1)**(3-sum(z))*word(ops, z) for z in product((0, 1), repeat=3))
    direct = 0
    for k in product(ids, repeat=3):
        term = 1
        for i in ids:
            left, right = k[i], k[(i+1) % 3]
            term *= ops[i][left][right]*m[right]**gaps[i]*(F(m[left], m[right])-1)
        direct += term
    check("mixed shifts", mixed == direct/Z)
print("Wilson cyclic limit:", sum(counts.values()), "exact checks passed")
