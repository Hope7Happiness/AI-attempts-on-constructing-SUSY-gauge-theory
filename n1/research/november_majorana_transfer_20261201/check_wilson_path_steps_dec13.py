"""Rational diagnostics for both Wilson transfer cuts and finite paths."""
from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import prod

counts = Counter()


def check(s, b):
    if not b:
        raise ArithmeticError(s)
    counts[s] += 1


def mm(x, y):
    return [[sum(t*u for t, u in zip(r, c)) for c in zip(*y)] for r in x]


def sub(x, y):
    return [[a-b for a, b in zip(r, s)] for r, s in zip(x, y)]


def diag(d):
    return [[a*(i == j) for j in range(len(d))] for i, a in enumerate(d)]


def chain(*terms):
    x, *tail = terms
    for y in tail:
        x = mm(x, y)
    return x


for u in range(2, 12):
    l = diag([F(u+2, u+2+j) for j in range(3)])
    inv = diag([F(u+2+j, u+2) for j in range(3)])
    k = mm(l, l)
    b = [[6, 2, 1], [2, 4, -1], [1, -1, 8]]
    t = chain(l, b, l)
    for j in range(1, 9):
        # Include a rectangular right static index at the middle cut.
        x = [[i*i+j*r-4*i*r+1 for r in range(6)] for i in range(3)]
        c = [[i+j*r-2*i*r+5 for r in range(3)] for i in range(6)]
        lr = diag([l[i % 3][i % 3] for i in range(6)])
        ir = diag([inv[i % 3][i % 3] for i in range(6)])
        e = sub(chain(inv, x, lr), chain(l, x, ir))
        raw = chain(l, b, x, lr, lr, c, l)
        leading = chain(t, l, x, c, l)
        correction = chain(t, e, lr, c, l)
        check("rectangular identity", sub(raw, leading) == correction)
        check("orientation", any(a for r in correction for a in r))
        check("inverse cancellation", mm(lr, lr) == diag([k[i % 3][i % 3]
                                                           for i in range(6)]))

for N in range(36, 98):
    for a in range(N//4, N-1):
        s = F(2*a+1, 2*N)
        check("one slice", s+F(1, 2*N) == F(a+1, N))
        check("replacement", F(a+1, N)+F(1, N)+F(N-2-a, N) == 1)
        check("interpolation", 0 < min(2*s, 1) <= 1)
        if s >= F(1, 2):
            check("second edge", s-F(1, 2)+F(1, 2*N) == F(a+1, N)-F(1, 2))

# Test the Jensen step at every reciprocal even integer, on
# noncommuting, rank-deficient contractions including both gauges.
for p, x, y, r in product(range(1, 11), range(1, 5), range(1, 5), range(6)):
    # H = column times row, row of norm one, column of norm at most one.
    z = F(r, 5)
    w = F(1)-z
    den = x**p+y**p
    lhs = (z*z*x+w*w*y)**p
    rhs = z*z*x**p+w*w*y**p
    check("Jensen", lhs <= rhs <= den)

for h in range(1, 65):
    beta = h**16
    u = h**10
    check("small exponent", h*u*h**5 == beta)
    check("upper range", u*h == h**11)
    for start in (0, u//2, u):
        # Reversal of a step and repeated traversals on one link.
        labels = [start]
        for j in range(h):
            labels.append(labels[-1]+(1 if j % 3 != 1 else -1))
        # Positive rational adjacent roots satisfying (3).
        roots = [1+F(min(i, j)+2, 2*beta)
                 for i, j in zip(labels, labels[1:])]
        A = 1+F(u+2*h+2, beta)
        for sign in (-1, 1):
            d = [v**(sign*(j-i)) for i, j, v in zip(labels, labels[1:], roots)]
            check("adjacent", all(abs(v-1) <= A-1 for v in d))
            check("telescoped", abs(prod(d)-1) <= A**h-1)
            check("telescoping identity",
                  prod(d)-1 == sum((x-1)*prod(d[:j]) for j, x in enumerate(d)))

print("Wilson path steps:", sum(counts.values()), "exact checks passed")
