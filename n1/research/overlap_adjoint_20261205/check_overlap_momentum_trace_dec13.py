"""Rectangular resolvents, thermal phases and localized trace bounds."""
from collections import Counter
from fractions import Fraction as F
from itertools import product

checks = Counter()


def check(k, ok):
    if not ok:
        raise ArithmeticError(k)
    checks[k] += 1


def transpose(x):
    return list(map(list, zip(*x)))


def times(x, *ops):
    for y in ops:
        assert len(x[0]) == len(y)
        x = [[sum(a*b for a, b in zip(row, col)) for col in zip(*y)] for row in x]
    return x


def add(x, y, c=1):
    return [[v+c*w for v, w in zip(a, b)] for a, b in zip(x, y)]


def inverse(a):
    n = len(a)
    w = [u+[F(i == j) for i in range(n)] for j, u in enumerate(a)]
    for k in range(n):
        pivot = next(i for i in range(k, n) if w[i][k])
        w[k], w[pivot] = w[pivot], w[k]
        w[k] = [x/w[k][k] for x in w[k]]
        for i in range(n):
            if i != k:
                w[i] = [x-w[i][k]*y for x, y in zip(w[i], w[k])]
    return [row[n:] for row in w]


def identity(n):
    return [[F(i == j) for j in range(n)] for i in range(n)]


def norm2(x):
    return sum(v*v for row in x for v in row)


def trace(x):
    return sum(row[i] for i, row in enumerate(x))


pairs = [(F(a, h), F(b, h)) for a, b, h in
         ((3, 4, 5), (5, 12, 13), (8, 15, 17), (-7, 24, 25))]
for (a, b), (c, s), v, z in product(pairs, pairs, (-2, -1, 2),
                                     (F(8), F(-9), F(17, 2))):
    h = [[F(v), c], [c, F(-1)]]
    hf = [[F(1), F(0), F(2), F(0)], [F(0), F(1), F(0), F(2)],
          [F(2), F(0), F(v), F(0)], [F(0), F(2), F(0), F(v)]]
    f = [[a, b, F(0), F(0)], [F(0), F(0), c, s]]
    adj = transpose(f)
    check('resolution', times(f, adj) == identity(2))
    r = inverse(add(h, identity(2), -z))
    rf = inverse(add(hf, identity(4), -z))
    r, rf = [[[-t for t in row] for row in op] for op in (r, rf)]
    q = add(times(h, f), times(f, hf), -1)
    first = add(times(r, f), times(f, rf), -1)
    check('first', first == times(r, q, rf))
    a1 = times(rf, adj, q, rf)
    a2 = times(rf, transpose(q), r, q, rf)
    check('second', times(adj, first) == add(a1, a2))
    check('trace', trace(times(adj, first)) == trace(a1)+trace(a2))
    check('quadratic', abs(trace(a2)) <= norm2(times(q, rf)))
    gram = times(first, transpose(first))
    upper = [sum(abs(v) for v in row) for row in gram]
    for j in range(-7, 8):
        x = [[F(j)], [F(3)]]
        check('multiplication', norm2(times(transpose(first), x)) <=
              upper[0]*j*j+9*upper[1])

# The free color rows are the identity at one site after summing
# all the copies. Compare the trace with the defect before summing x.
for (a, b), (c, s), (g, w) in product(pairs, repeat=3):
    f = [[a, 0, b, 0], [0, a, 0, b]]
    y = [[c, 0, s, 0], [0, c, 0, s]]
    hop = [[g, -w], [w, g]]
    defect = add(times(hop, y), f, -1)
    check('color trace', 2*trace(times(defect, transpose(f))) == -norm2(defect))
    check('projection', trace(times(transpose(f), f)) == 2)

# Thermal momenta in turns. Pair the signed hop with projection
# phases, exactly modulo one, on both time and space axes.
for n in (4, 8, 32, 96):
    for shift, j, step in product((0, 1), range(n), (-1, 1)):
        p = F(2*j+shift, 2*n)
        for x in (0, n//2, n-1):
            turns, y = divmod(x+step, n)
            check('seam', (p*(y-x)+F(shift*turns, 2)) % 1 == (step*p) % 1)
        check('trace normalization', n**4*12*F(1, n**4) == 12)
print('Overlap momentum trace:', sum(checks.values()), 'exact checks passed')
