"""Exact tests for the adaptive color resolution."""
from collections import Counter
from fractions import Fraction as F
from itertools import product

checks = Counter()


def check(k, ok):
    if not ok:
        raise ArithmeticError(k)
    checks[k] += 1


def rotation(c, s):
    return [[c, -s, 0], [s, c, 0], [0, 0, 1]]


def scale(a, x):
    return [[a*v for v in row] for row in x]


def diff(x, y):
    return [[a-b for a, b in zip(u, v)] for u, v in zip(x, y)]


def inner(x, y):
    return sum(a*b for u, v in zip(x, y) for a, b in zip(u, v))


def gram(x):
    return [[sum(a*b for a, b in zip(u, v)) for v in x] for u in x]


def norm2(x):
    return inner(x, x)


def concat(c, u, s, v):
    return [a+b for a, b in zip(scale(c, u), scale(s, v))]


def action(g, x):
    return [[sum(a*b for a, b in zip(row, col))
             for col in zip(*x)] for row in g]


angles = [(F(p, r), F(q, r)) for p, q, r in
          ((1, 0, 1), (4, 3, 5), (3, 4, 5), (0, 1, 1))]
identity = rotation(1, 0)
# The composition identity is algebraic for arbitrary nonnegative
# cosine and sine pairs. The two endpoint pairs test the actual
# cutoff rule also on completely singular input rows.
for i, j, k in product(range(4), repeat=3):
    c, s = angles[i]
    d, t = angles[j]
    g = rotation(*angles[k])
    u, v = rotation(c, s), rotation(d, t)
    for a, b in product(range(4), repeat=2):
        x, y = rotation(*angles[a]), rotation(*angles[b])
        z = concat(c, u, s, x)
        w = concat(d, v, t, y)
        check('resolution', gram(z) == gram(w) == identity)
        ow = action(g, w)
        low = norm2(diff(x, action(g, y)))
        high = norm2(diff(scale(c, u), scale(d, action(g, v))))
        err = norm2(diff(z, ow))
        check('recursion', err == high+3*(s-t)**2+s*t*low)
        check('trace', 2*(inner(z, ow)-3) == -err)
        check('product bound', err <= high+3*(s-t)**2+low)
        if c == 0:
            check('singular', concat(c, u, s, x) == concat(c, identity, s, x))
        if s == 0 or t == 0:
            check('stop', err == high+3*(s-t)**2)

for a, b, i in product((F(0), F(1, 3), F(3, 4), F(15, 16), F(1)),
                       (F(0), F(1, 2), F(7, 8), F(1)), range(4)):
    x, y = scale(a, identity), scale(b, rotation(*angles[i]))
    loss_x, loss_y = 3-norm2(x), 3-norm2(y)
    check('loss', (loss_x-loss_y)**2 <= 12*norm2(diff(x, y)))
    if max(loss_x, loss_y) < F(1, 2):
        check('safe', min(a*a, b*b) > F(1, 2))
        check('normalize', norm2(diff(scale(1/a, x), scale(1/b, y))) <=
              2*norm2(diff(x, y)))
    if not a or not b:
        check('zero', max(loss_x, loss_y) == 3)

# Strongly correlated site tests in both orientations.
for n in (3, 5, 9, 32):
    for j, i, step in product(range(8), range(9), (-1, 1)):
        e = [F(((k+j)**2+5*i) % 13, 16) for k in range(n)]
        b2 = [(v+e[(k+step) % n])**2 for k, v in enumerate(e)]
        cost = sum(x for x, v in zip(b2, e) if v > F(1, 4))
        exceptional = sum(v > F(1, 4) for v in e)
        check('dependent', cost**2 <= exceptional*sum(x*x for x in b2))
        check('probability', exceptional <= 16*sum(v*v for v in e))
        check('reverse', sum(b2) == sum((v+e[(k-step) % n])**2
                                        for k, v in enumerate(e)))

for j, p in product(range(1, 21), range(1, 18)):
    h = 2**p
    terms = sum((1+F(2**(k+1), h))**2 for k in range(j))
    check('sum', terms <= 2*j+3*F(2**j, h)**2)
print('Overlap color resolution:', sum(checks.values()), 'exact checks passed')
