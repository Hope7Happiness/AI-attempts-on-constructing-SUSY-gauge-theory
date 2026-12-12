"""Exact rational and Gaussian-integer checks of the Ward sheet estimates."""
from collections import Counter
from fractions import Fraction as Q
from itertools import product

checks = Counter()


def check(k, ok):
    assert ok, k
    checks[k] += 1


def adj(A):
    return tuple(tuple(v.conjugate() for v in col) for col in zip(*A))


def mm(A, B):
    return tuple(tuple(sum(x*y for x, y in zip(r, s)) for s in zip(*B)) for r in A)


def add(A, B):
    return tuple(tuple(x+y for x, y in zip(r, s)) for r, s in zip(A, B))


def scale(c, A):
    return tuple(tuple(c*x for x in r) for r in A)


def clover():
    # Directly sum all edge hits on each of the four leaves. Directions
    # 1,2,3,4 label x,y,z,time; no temporal link variable is introduced.
    def leaf(i, j, phase):
        total = Counter()
        for word in ((i, j, -i, -j), (j, -i, -j, i),
                     (-i, -j, i, j), (-j, i, j, -i)):
            z, t = 0, 0
            for v in word:
                if abs(v) == 1:
                    total[t] += v*phase**(z % 4)
                if abs(v) == 3:
                    z += (1 if v > 0 else -1)
                if abs(v) == 4:
                    t += (1 if v > 0 else -1)
            check("closed leaf", z == t == 0)
        return {k: v for k, v in total.items() if v}
    for ph in (1, 1j, -1, -1j):
        expected = 2*(ph-ph.conjugate())
        check("magnetic", leaf(3, 1, ph) == ({0: expected} if expected else {}))
        check("electric", leaf(4, 1, ph) == {1: 2, -1: -2})
        for i, j in ((4, 2), (4, 3), (2, 3), (1, 2)):
            check("other planes", not leaf(i, j, ph))

    # Exact trigonometric circle, including a vanishing magnetic row.
    for n in range(1, 201):
        u = Q(1, n)
        cos, sin = (1-u*u)/(1+u*u), 2*u/(1+u*u)
        a = 2-2*cos
        h2 = a*(a+4)
        check("strict margin", h2/4-sin**2 == a*a/2 > 0)


def spin():
    # Direct four-spinor test with Euclidean Clifford matrices.
    z = ((0, 0), (0, 0))
    i2 = ((1, 0), (0, 1))

    def block(A, B, C, D):
        return tuple(r+s for U, V in ((A, B), (C, D)) for r, s in zip(U, V))

    I = block(i2, z, z, i2)
    eps = ((0, 1), (-1, 0))
    charge = block(z, eps, eps, z)
    g = [block(i2, z, z, scale(-1, i2))]
    for s in (((0, 1), (1, 0)), ((0, -1j), (1j, 0)), ((1, 0), (0, -1))):
        g.append(block(z, scale(1j, s), scale(-1j, s), z))
    for i, j in product(range(4), repeat=2):
        check("Clifford", add(mm(g[i], g[j]), mm(g[j], g[i])) == scale(2*(i == j), I))
    for T in (charge, mm(charge, g[0]), mm(g[3], g[1]), mm(g[0], g[1])):
        check("unitary", mm(T, adj(T)) == I)
    # For arbitrary electric and magnetic magnitudes the eigenvalues
    # of the Gram matrix are (e +/- m)^2, each with multiplicity two.
    for e, m in product(range(1, 13), range(-7, 8)):
        V = add(scale(e, mm(g[0], g[1])), scale(1j*m, mm(g[3], g[1])))
        X = add(mm(adj(V), V), scale(-(e*e+m*m), I))
        check("spin margin", mm(X, X) == scale(4*e*e*m*m, I))
        check("trace", sum(X[i][i] for i in range(4)) == 0)
    # Rational two-spin blocks for a real pairing axis. The coherent
    # matrix uses the first two rows of S^(-1/2) and last two of S^(1/2).
    for v, b in product((Q(2), Q(3, 2), Q(5, 3)), (Q(0), Q(1, 3), Q(-2))):
        r = v*v
        H = (r+b*b/r)/(1+b*b)
        P = b*(H-1/r)
        d = H+P*P/H
        S = block(scale(d, i2), scale(P/H, i2), scale(P/H, i2), scale(1/H, i2))
        proj = scale(1/(r-1/r), add(S, scale(-1/r, I)))
        check("rank two", mm(proj, proj) == proj and sum(proj[i][i] for i in range(4)) == 2)
        root = scale(1/(v+1/v), add(S, I))
        inv = add(scale(v+1/v, I), scale(-1, root))
        check("square roots", mm(root, root) == S and mm(inv, root) == I)
        U = mm(eps, root[2:])+inv[:2]
        check("row Gram", mm(U, adj(U)) == scale(1/H, I))
        Y = mm(U, proj)
        check("projected probe", sum(x*x for row in Y for x in row) == 2/H)


def transfer():
    for n in (36, 39, 48, 75):
        t = n//3
        for a, b in product((Q(2), Q(4, 3), Q(1, 2), Q(7, 5)), repeat=2):
            r = b/a
            for s in range(t-3, t+4):
                check("two-step powers", a**(n-s-2)*b**(s-2)*(a*b)**2
                      == (a**n+b**n)*r**s/(1+r**n))
                check("tail", r**s/(1+r**n) <= min(r, 1/r)**s)
            for k in range(1, 6):
                check("relative difference", abs((r-1/r)/2)**k*r**t/(1+r**n)
                      <= min(r, 1/r)**(t-k))
    for n in (3, 4, 5):
        sites = list(product(range(n), repeat=3))
        ker = {x: (17*x[0]+7*x[1]**2-5*x[2]) % 11-4 for x in sites}
        double = sum(ker[tuple((a-b) % n for a, b in zip(x, y))]
                     for x, y in product(sites, repeat=2))
        check("sheet pairing", Q(double, n**3) == sum(ker.values()))
    for a, b, x, y, d, e in product(range(-2, 3), repeat=6):
        s1, s2 = e-2*x, d-2*y
        check("mixing cancellation", s2*x-s1*y == d*x-e*y)
        check("minor", abs(a*y-b*x) <= max(abs(a), abs(b))*(abs(x)+abs(y)))


if __name__ == "__main__":
    clover()
    spin()
    transfer()
    print(dict(checks))
    print("Total", sum(checks.values()))
