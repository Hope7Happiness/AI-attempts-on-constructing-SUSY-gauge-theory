"""Both auxiliary fields, the full contact and weighted exterior products."""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations, product
from math import comb, factorial

checks = Counter()


def check(k, ok):
    if not ok:
        raise ArithmeticError(k)
    checks[k] += 1


def eye(n):
    return [[F(i == j) for j in range(n)] for i in range(n)]


def scale(x, a):
    return [[a*v for v in row] for row in x]


def plus(x, y):
    return [[v+w for v, w in zip(a, b)] for a, b in zip(x, y)]


def transpose(x):
    return [list(row) for row in zip(*x)]


def times(x, y):
    return [[sum(v*w for v, w in zip(a, b)) for b in transpose(y)] for a in x]


def inverse(x):
    n = len(x)
    z = [a+b for a, b in zip(x, eye(n))]
    for k in range(n):
        i = next(i for i in range(k, n) if z[i][k])
        z[i], z[k] = z[k], z[i]
        z[k] = [x/z[k][k] for x in z[k]]
        for i in range(n):
            if i != k:
                z[i] = [x-z[i][k]*y for x, y in zip(z[i], z[k])]
    return [a[n:] for a in z]


def block(x, y, z, w):
    return [a+b for a, b in zip(x+z, y+w)]


c = [[0, 1, 0, 0], [-1, 0, 0, 0], [0, 0, 0, 1], [0, 0, -1, 0]]
ci = scale(c, -1)
u = eye(4)
# D is self-dual with respect to C. Include kernel and noncommuting examples.
for a, b, r in product((F(0), F(1, 5), F(1)), repeat=3):
    d = [[a, 0, r, 0], [0, a, 0, 0], [0, 0, b, 0], [0, r, 0, b]]
    check('charge', times(transpose(d), c) == times(c, d))
    for m in (F(1, 2), F(1, 3), F(1, 32), F(1, 217)):
        q = block(times(c, plus(d, scale(u, m))), scale(c, m), scale(c, m),
                  scale(c, m-1))
        g = times(inverse(plus(scale(u, m), scale(d, 1-m))), ci)
        x, y = scale(g, 1-m), scale(g, m)
        z = scale(plus(scale(g, m*m), c), 1/(1-m))
        mixed = block(x, y, y, z)
        check('both', times(q, mixed) == times(mixed, q) == eye(8))
        check('skew', transpose(mixed) == scale(mixed, -1))
        check('contact', plus(plus(x, z), scale(y, 2)) ==
              scale(plus(g, c), 1/(1-m)))
        check('physical', scale(x, 1/(1-m)) == g)
        check('auxiliary', plus(scale(z, 1-m), scale(g, -m*m)) == c)


def wedge(x, y):
    z = Counter()
    for i, a in x.items():
        for j, b in y.items():
            if not i.isdisjoint(j):
                continue
            s = sum(k > l for k in i for l in j)
            z[i | j] += (-1)**s*a*b
    return z


def norm2(x):
    return sum(t*t for t in x.values())


for n, seed in product(range(2, 10), range(8)):
    x, y = [Counter({frozenset((i, j)): (i*13+j*7+seed+i*j*h) % 9-4
                  for i, j in combinations(range(n), 2)}) for h in (1, 3)]
    a = b = Counter({frozenset(): 1})
    z = Counter()
    for k in range(1, n//2+1):
        a, b = wedge(a, x), wedge(b, y)
        d = a.copy()
        d.subtract(b)
        z = wedge(z, x)
        # Recurrence x^k-y^k=x(x^(k-1)-y^(k-1))+(x-y)y^(k-1).
        if k == 1:
            prev = Counter({frozenset(): 1})
        extra = x.copy()
        extra.subtract(y)
        z.update(wedge(extra, prev))
        prev = b
        check('orders', not any(d[i]-z[i] for i in d.keys() | z.keys()))
        check('factorial', all(t % factorial(k) == 0 for t in a.values()))
        check('homogeneous', norm2(wedge(x, b)) <= comb(2*k+2, 2)*norm2(x)*norm2(b))

for n, seed in product(range(1, 16), range(13)):
    w = [(j*seed+7*j+3) % 11-5 for j in range(n)]
    y = [[(13*i+7*j+i*seed) % 17-8 for j in range(n)] for i in range(n)]
    z = sum((w[i]*w[j]*y[i][j])**2 for i, j in product(range(n), repeat=2))
    fourth = sum(t**4 for t in w)
    check('fourth weight', fourth <= sum(t*t for t in w)**2)
    diag = [sum(a*a for a in row) for row in y+transpose(y)]
    check('arithmetic', 2*z <= sum(a**4*b for a, b in zip(w+w, diag)))
    for k in (1, 2, 3, 5):
        check('moment', 2*z**k <= fourth**(k-1)*sum(a**4*b**k for a, b in zip(w+w, diag)))
print('Overlap weighted exterior:', sum(checks.values()), 'exact checks passed')
