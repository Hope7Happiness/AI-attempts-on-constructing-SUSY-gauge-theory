"""Exact finite algebra for pressure and marks on a prescribed fiber."""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations, combinations_with_replacement, product
from math import prod

checks = Counter()


def ok(label, claim):
    assert claim, label
    checks[label] += 1


def det(a):
    if not a:
        return 1
    return sum((-1)**i * val * det([row[:i]+row[i+1:] for row in a[1:]])
               for i, val in enumerate(a[0]) if val)


def diag(t):
    return [[x*int(i == j) for j in range(len(t))] for i, x in enumerate(t)]


def mm(a, b):
    return [[sum(x*y for x, y in zip(row, col)) for col in zip(*b)] for row in a]


def ttrace(a):
    # Tr(-Y+Y^2/2-Y^3/3) at Y=A-I
    y = [[x-int(i == j) for j, x in enumerate(row)] for i, row in enumerate(a)]
    z = mm(y, y)
    w = mm(z, y)
    return sum(-y[i][i]+F(z[i][i], 2)-F(w[i][i], 3) for i in range(len(y)))


def minors():
    left = [[F(3, 5), F(4, 5), 0, 0], [-F(4, 5), F(3, 5), 0, 0],
            [0, 0, 0, 1], [0, 0, -1, 0]]
    right = [[0, 1, 0, 0], [F(5, 13), 0, F(12, 13), 0],
             [-F(12, 13), 0, F(5, 13), 0], [0, 0, 0, 1]]
    for m in (left, right):
        ok('orthogonal', mm(m, list(zip(*m))) == diag([1]*4))

    def matrix(s):
        return mm(left, mm(diag(s), right))

    for s in combinations_with_replacement((0, F(1, 9), F(1, 2), 1, F(3, 2), 2), 4):
        a = matrix(s)
        ta = ttrace(a)
        for j in range(5):
            b = matrix((1,)*j+s[j:])
            ok('rank replacement', abs(det(b)) == prod(s[j:]))
            ok('trace cost', abs(ta-ttrace(b)) <= 39*j)
            for rows in combinations(range(4), 4-j):
                for cols in combinations(range(4), 4-j):
                    sub = [[a[i][l] for l in cols] for i in rows]
                    ok('exterior compression', abs(det(sub)) <= prod(s[j:]))
    # Direct skew Pfaffian expansion, with a singular one-pair direction.
    for x, y, z, t in product(range(-2, 3), repeat=4):
        a = [[0, x, z, 1], [-x, 0, t, 0], [-z, -t, 0, y], [-1, 0, -y, 0]]
        ok('squared complementary Pfaffian', det(a) == (x*y+t)**2)
        for i, j in combinations(range(4), 2):
            ok('deleted pair', det([[a[l][m] for m in (i, j)]
                                     for l in (i, j)]) == a[i][j]**2)


def spectral():
    u = F(1, 4)
    positive = (F(1, 1024), F(1, 13), u, F(3, 4), 1)
    for n in range(1, 8):
        for q in range(n+1):
            # Once per skew pair. Square the product to eliminate all radicals.
            for s in combinations_with_replacement(positive, n-q):
                clip = u**q * prod(max(y, u) for y in s)
                for x in (F(1, 16), u):
                    for l in range(q, n+1):
                        top2 = x**(2*q)*prod(y*y+x*x for y in s[:l-q])
                        top2 *= prod(y*y for y in s[l-q:])
                        loss = prod(max(1, u/y) for y in s[l-q:])
                        ok('detected volume removed', top2*loss**2 <=
                           2**(l-q)*clip**2)
                        count = q+sum(y <= F(1, 13) for y in s)
                        ok('bottom mark', loss >= (13*u)**max(0, count-l))
    for b in range(3, 94, 2):
        x = F(2, b+1)
        t = x/(1-x)
        for r in range(0, 21, 2):
            for q in range(0, r+1, 4):
                ok('chiral contact', (1-x)**(r//2)*t**(q//2)*(1+t)**((r-q)//2)
                   == x**(q//2))
        ok('quartic strength', 1 <= b*b*x*x <= 4)


def mul(p, q):
    a, b, c, d = p
    e, f, g, h = q
    return (a*e-b*f-c*g-d*h, a*f+b*e+c*h-d*g, a*g-b*h+c*e+d*f, a*h+b*g-c*f+d*e)


def adj(p):
    a, b, c, d = p
    return (a, -b, -c, -d)


def fibers():
    one = (1, 0, 0, 0)
    group = [tuple(a*int(i == j) for i in range(4)) for a in (-1, 1) for j in range(4)]
    for x, y, z, w in product(group, repeat=4):
        p = mul(mul(x, y), z)
        solved = mul(adj(p), w)
        ok('prefix order', mul(p, solved) == w and mul(adj(solved), adj(p)) == adj(w))
        ok('vertex covariance', mul(mul(x, mul(y, adj(z))), mul(z, adj(w)))
           == mul(mul(x, y), adj(w)))
    for w in group:
        ok('conditional last link', {mul(adj(x), w) for x in group} == set(group))
        ok('inverse', mul(adj(w), w) == one)
    for v, w, k in product(range(-3, 4), repeat=3):
        for s in (F(1, 1024), F(1, 729)):
            # Two interior coordinates and two crossings. Lower block unrestricted.
            a = [[1+s*v, -s*w], [s*k, 1+s*(v-w)]]
            jac = [a[0]+[0, 0], a[1]+[0, 0], [v, k, 1-s, 0], [-k, w, 0, 1-s]]
            ok('triangular Haar tangent', det(jac) == det(a)*(1-s)**2)
            ok('interior bound', (1-9*s)**2 <= det(a) <= (1+9*s)**2)


def scales():
    for j in range(20, 301):
        b = 3**j
        n = 32*b
        beta = 4*j
        ell = 1
        while 3*ell*beta.bit_length() <= beta:
            ell *= 3
        ok('alignment', b % ell == 0 and n % (2*ell) == 0)
        ok('reserved layers', beta**2*(n*ell**3+n**3*ell) < n**4)
        ok('last bond', b*n**3 <= n**4)
        ok('wrap count', 4*n**3*beta**2 <= n**4)
        ok('charge power', beta**2 <= b)
        ok('moving frame', beta**2*ell*(F(1, n)+F(1, beta**6)) < 1)


if __name__ == '__main__':
    minors()
    spectral()
    fibers()
    scales()
    print(dict(checks))
    print(sum(checks.values()), 'exact finite checks passed')
