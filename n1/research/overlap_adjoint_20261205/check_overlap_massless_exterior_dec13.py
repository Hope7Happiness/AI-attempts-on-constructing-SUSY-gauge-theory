"""Exact undivided coefficients in charge-compatible low and high subspaces."""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations, product
from math import prod

counts = Counter()


def check(label, b):
    if not b:
        raise ArithmeticError(label)
    counts[label] += 1


def tr(a):
    return list(zip(*a))


def mul(a, b):
    return [[sum(x*y for x, y in zip(u, v)) for v in tr(b)] for u in a]


def scale(a, k):
    return [[k*x for x in row] for row in a]


def block(a, b, c, d):
    return [list(s)+list(t) for s, t in zip(a+c, b+d)]


def eye(n):
    return [[F(i == j) for j in range(n)] for i in range(n)]


def pf(a, ids):
    if not ids:
        return F(1)
    return sum((-1)**(i+1)*a[ids[0]][ids[i]]*pf(a, ids[1:i]+ids[i+1:])
               for i in range(1, len(ids)) if a[ids[0]][ids[i]])


def transfer(a, u):
    return mul(mul(u, a), tr(u))


def doubled_pair(v):
    # v = 1/(1+t^2). The return has D^T D = v and D+D^T = 2v.
    x, y = v
    d = [[x*F(i == j)+y*spin[i][j] for j in range(4)] for i in range(4)]
    check("circle", mul(tr(d), d) == scale(one, x))
    check("charge", mul(tr(d), c) == mul(c, d))
    return d


def principal(a):
    # The sign of moving the left tags of the source to the front,
    # followed by sorting J and its complement into integration order.
    z = {}
    for j in sets:
        rest = tuple(i for i in range(8) if i not in j)
        p = len(j)*(len(j)-1)//2+sum(x > y for x in j for y in rest)
        z[j] = (-1)**p*pf(a, rest)
    return z


def dot(a, b, w):
    return sum(a[j]*b[j]*w**(2*len(j)) for j in sets)


one = eye(4)
zero = scale(one, 0)
c = [[0, 1, 0, 0], [-1, 0, 0, 0], [0, 0, 0, 1], [0, 0, -1, 0]]
spin = [[0, 0, 1, 0], [0, 0, 0, -1], [-1, 0, 0, 0], [0, 1, 0, 0]]
charge = block(c, zero, zero, c)
sets = [a for k in range(0, 9, 2) for a in combinations(range(8), k)]
aux = principal(scale(charge, -1))
check("orientation", aux[()] == 1)
values = [(F(0), F(0)), (F(1, 10), F(-3, 10)),
          (F(1, 5), F(2, 5)), (F(1, 2), F(-1, 2)), (F(1), F(0))]
for p, q in ((F(1), F(0)), (F(3, 5), F(4, 5)), (F(-5, 13), F(12, 13))):
    u = block(scale(one, p), scale(one, q), scale(one, -q), scale(one, p))
    check("rotation", mul(u, tr(u)) == eye(8))
    for pair in product(values, repeat=2):
        d = list(map(doubled_pair, pair))
        v = [r[0] for r in pair]
        a = mul(charge, transfer(block(d[0], zero, zero, d[1]), u))
        check("skew", list(map(list, tr(a))) == scale(a, -1))
        phi = principal(a)
        check("vacuum", phi[()] == prod(v))
        for h2 in (F(0), F(1, 5), F(1)):
            low = [i for i in range(2) if v[i] <= h2]
            g = [zero if i in low else scale(tr(d[i]), 1/v[i]) for i in range(2)]
            b = mul(transfer(block(g[0], zero, zero, g[1]), u), scale(charge, -1))
            high = {j: prod(v)*pf(b, j) for j in sets}
            rem = {j: phi[j]-high[j] for j in sets}
            for w in (F(0), F(1, 7), F(1, 2), F(1), F(2)):
                t2 = w**4/(1+w**4)
                y = [x+t2*(1-x) for x in v]
                rho = prod(v[i]/y[i] for i in low) if w else F(1)
                contact = dot(aux, aux, w)
                norm = dot(phi, phi, w)*contact
                part = dot(high, high, w)*contact
                check("auxiliary", contact == (1+w**4)**4)
                check("whole", norm == ((1+w**4)**4*prod(y))**2)
                check("orthogonal", dot(high, rem, w) == 0)
                check("separation", dot(rem, rem, w)*contact == norm-part)
                check("no low", part == norm*(rho/(1+w**4)**len(low))**2)
                check("odds", prod(y)*rho ==
                      prod(x if i in low else y[i] for i, x in enumerate(v)))
                check("root", (1-rho)**2 <= 1-rho**2 <= 2*(1-rho))
                check("cost", 1-(1+w**4)**(-2*len(low)) <= 2*len(low)*w**4)
                if w and not prod(v):
                    check("saturation", norm > 0 and part == 0 and rho == 0)
print("Overlap massless exterior:", sum(counts.values()), "exact checks passed")
