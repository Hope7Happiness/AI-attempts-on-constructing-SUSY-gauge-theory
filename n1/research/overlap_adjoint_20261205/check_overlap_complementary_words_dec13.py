"""Direct ordered fine and coarse Pfaffians and the complementary inverse."""
from collections import Counter
from fractions import Fraction as F
from functools import cache
from itertools import combinations, product

checks = Counter()


def check(key, ok):
    if not ok:
        raise ArithmeticError(key)
    checks[key] += 1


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


def diag(x, y):
    z = [[F(0)]*len(y) for row in x]
    return block(x, z, transpose(z), y)


def pfaffian(x):
    @cache
    def pf(i):
        if not i:
            return F(1)
        return sum((-1)**(j+1)*x[i[0]][i[j]]*pf(i[1:j]+i[j+1:])
                   for j in range(1, len(i)))
    return pf


def parity(i):
    return (-1)**sum(x > y for k, x in enumerate(i) for y in i[k+1:])


c = [[0, 1, 0, 0], [-1, 0, 0, 0], [0, 0, 0, 1], [0, 0, -1, 0]]
cf = diag(c, c)
j4 = [[0, 0, 1, 0], [0, 0, 0, -1], [-1, 0, 0, 0], [0, 1, 0, 0]]
u = eye(4)
zero = scale(u, 0)
check("skew", times(j4, j4) == scale(u, -1))
check("charge", times(transpose(j4), c) == times(c, j4))


def overlap(a):
    return zero if a is None else inverse(plus(u, scale(j4, a)))


for b, a, d, t in product((3, 9, 81), (None, -7, 1, 0), (0, 2, -3), (0, 1, 2)):
    m = diag(overlap(a), overlap(d))
    l, r = ((F(0), F(1)), (F(3, 5), F(4, 5)), (F(1), F(0)))[t]
    q = [x+y for x, y in zip(scale(u, l), scale(u, r))]
    qt = transpose(q)
    cb, sb = F(b-1, 2*b), F(b+1, 2*b)
    x = F(2, b+1)
    p = times(qt, q)
    z = plus(m, scale(p, 1/(b*cb)))
    top = cb**2*pfaffian(times(cf, z))(tuple(range(8)))
    # Use a rational congruence: multiply every fine coordinate by sqrt(b).
    # It changes the original integral coefficients by exactly b^4.
    cross = scale(times(cf, qt), -1/cb)
    big = block(scale(times(cf, z), b), cross, scale(transpose(cross), -1),
                scale(c, 1/cb))
    pf = pfaffian(big)
    if top:
        g = scale(plus(u, scale(times(times(q, inverse(z)), qt), -1/(b*cb))),
                  sb/cb)
        check("circle", times(transpose(g), g) == scale(plus(g, transpose(g)), F(1, 2)))
        check("adjoint", times(transpose(g), g) == times(g, transpose(g)))
        cg = times(c, g)
        check("skew block", cg == scale(transpose(cg), -1))
        comp = pfaffian(cg)
        if a is None:
            check("detected", g == zero)
        else:
            skew = scale(j4, x*(l*l*a+r*r*d))
            check("compression", g == inverse(plus(u, skew)))
        check("vacuum", top*comp(tuple(range(4))) ==
              sb**2*pfaffian(times(cf, m))(tuple(range(8))))
    else:
        check("invisible", a is None and not l)
    for k in (0, 2, 4):
        for selected in combinations(range(4), k):
            rest = tuple(i for i in range(4) if i not in selected)
            minor = tuple(range(8))+tuple(8+i for i in rest)
            for rows in (selected, selected[::-1]):
                direct = parity(rows+rest)*cb**2*pf(minor)/b**4
                expected = (parity(rows+rest)*top*comp(rest)/sb**(2-k//2)
                            if top else 0)
                check("ordered", direct == expected)
                check("bound", abs(direct)*sb**(2-k//2) <= top)
    pf.cache_clear()

for b, a, d in product((3, 9, 27), range(-5, 6), range(-3, 4)):
    x = F(2, b+1)
    g = inverse(plus(u, scale(j4, x*(a+d))))
    low = inverse(plus(u, scale(j4, x*a)))
    delta = plus(g, scale(low, -1))
    check("resolvent", delta == scale(times(times(g, j4), low), -x*d))
    check("norm", sum(t*t for t in delta[0]) <= x*x*d*d)
print("Overlap complementary words:", sum(checks.values()), "exact checks passed")
