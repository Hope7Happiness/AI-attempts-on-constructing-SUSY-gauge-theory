"""Finite tests for the charged Wilson frame comparison. Standard library."""
from collections import Counter
from itertools import combinations, permutations, product
from fractions import Fraction as F
from math import prod

count = Counter()


def ok(name, condition):
    assert condition, name
    count[name] += 1


def adj(a):
    return tuple(zip(*a))


def dot(a, b):
    return sum(u*v for u, v in zip(a, b))


def mul(a, b):
    return tuple(tuple(dot(row, col) for col in adj(b)) for row in a)


def add(a, b, sign=1):
    return tuple(tuple(x+sign*y for x, y in zip(row, col)) for row, col in zip(a, b))


def diag(v):
    return tuple(tuple(x if i == j else 0 for j in range(len(v)))
                 for i, x in enumerate(v))


def power(a, n):
    out = diag([1]*len(a))
    for _ in range(n):
        out = mul(out, a)
    return out


def tr(a):
    return sum(x[i] for i, x in enumerate(a))


def comm(a, b):
    return add(mul(a, b), mul(b, a), -1)


def det(a):
    return sum((-1)**sum(i > j for i, j in combinations(p, 2))
               * prod(row[i] for i, row in zip(p, a))
               for p in permutations(range(len(a))))


def cross(a, b):
    return tuple(a[i-2]*b[i-1]-a[i-1]*b[i-2] for i in range(3))


def quaternion(a, b):
    r = (a[0]*b[0]-dot(a[1:], b[1:]),)
    return r+tuple(a[0]*v+b[0]*u+w for u, v, w in zip(a[1:], b[1:], cross(a[1:], b[1:])))


def star(a):
    return (a[0],)+tuple(-x for x in a[1:])


def rotate(a, b):
    return quaternion(quaternion(a, b), star(a))


def frames():
    q = [(F(1), F(0), F(0), F(0))]
    q += [tuple(F(x, 2) for x in y) for y in product([-1, 1], repeat=4)]
    q += [tuple(F(x, 5) for x in y) for y in permutations((0, 0, 3, 4))][:6]
    for x in q:
        ok('unitary', quaternion(x, star(x)) == q[0])
        basis = [(0,)+z for z in diag((1, 1, 1))]
        R = adj(tuple(rotate(x, y)[1:] for y in basis))
        ok('rotation', mul(R, adj(R)) == diag((1, 1, 1)) and det(R) == 1)
        for y in q:
            ok('conjugation', tuple(dot(row, y[1:]) for row in R) == rotate(x, y)[1:])
            for v in basis:
                d = quaternion(v, y)
                dd = quaternion(v, d)
                ok('sphere Hessian', dd == tuple(-c for c in y))
            for i in range(4):
                ok('sphere gradient', sum(quaternion(v, y)[i]**2 for v in basis) == 1-y[i]**2)
    for triple in combinations(q[1:], 3):
        rows = tuple(x[1:] for x in triple)
        d = det(rows)
        if not d:
            continue
        normals = tuple(cross(rows[i-2], rows[i-1]) for i in range(3))
        inv = tuple(tuple(x/d for x in b) for b in normals)
        ok('dual frame', mul(inv, adj(rows)) == diag((1, 1, 1)))
        h2 = min(d*d/dot(b, b) for b in normals)
        A = add(mul(adj(rows), rows), diag((h2/3,)*3), -1)
        for size in range(1, 4):
            for ix in combinations(range(3), size):
                ok('frame floor', det(tuple(tuple(A[i][j] for j in ix) for i in ix)) >= 0)
        rot = tuple(rotate(q[2], x)[1:] for x in triple)
        ok('covariance', mul(rot, adj(rot)) == mul(rows, adj(rows)))
    for n in (8, 9, 16):
        for base in product((n-1, 0), repeat=3):
            def shift(x, i):
                return tuple((z+(i == j)) % n for j, z in enumerate(x))
            loops = [{(base, i), (base, j), (shift(base, i), j), (shift(base, j), i)}
                     for i, j in ((0, 1), (1, 2), (2, 0))]
            for i in range(3):
                ok('private links', len(loops[i]-loops[i-1]-loops[i-2]) == 2)


def sectors():
    for legs in product(range(6), repeat=4):
        spectrum = {0}
        for r in legs:
            spectrum = {k for a in spectrum for k in range(abs(a-r), a+r+1, 2)}
        ok('parity', all(k % 2 == sum(legs) % 2 for k in spectrum))
        ok('maximal spin', max(spectrum) == sum(legs))
        if sum(legs) % 2 == 0:
            for k in spectrum:
                copies = {0}
                for _ in range(k//2):
                    copies = {i for a in copies for i in range(abs(a-2), a+3, 2)}
                ok('adjoint embedding', k in copies)
    for beta in (4, 7, 11, 17):
        for d in range(1, 8):
            for l in range(5*beta+1):
                for r in range(abs(l-d), l+d+1, 2):
                    ok('band', abs(r-l) <= d)
                    bounds = [1+F(2*(p+2), beta) for p in range(l, r)]
                    ok('ratio', prod(bounds) <= (1+F(2*(5*beta+d+2), beta))**d)


def transfers():
    # P commutes with T, while the insertion D mixes the two sectors.
    P = diag((1, 1, 0, 0))
    for z in (1, 2, 3):
        Kroot = diag((z, 1, z, 1))
        U = ((1, 2, 0, 0), (3, -1, 0, 0), (0, 0, 2, 3), (0, 0, 1, -1))
        B = mul(adj(U), U)
        T = mul(mul(Kroot, B), Kroot)
        for w in (1, 2, -1):
            D = ((0, 0, w, 0), (0, 0, 0, 2), (-w, 0, 0, 0), (0, -2, 0, 0))
            ok('colored intermediate', mul(D, P) != mul(P, D) and mul(D, Kroot) == mul(Kroot, D))
            for m in (3, 4, 9):
                scalar = lambda x: tr(mul(mul(P, power(T, m-1)), x))
                a = scalar(mul(mul(adj(D), T), D))
                d = scalar(mul(T, mul(adj(D), D)))
                ok('double commutator', 2*(a-d) == scalar(mul(mul(Kroot, comm(D, comm(D, B))), Kroot)))
                ok('positive terms', a > 0 and d > 0)
    # Positive nonscalar B, shared by the static and neutral components.
    for d, e in product((1, 2, 3), repeat=2):
        root = ((d+2, 1), (1, 2))
        kin = diag((e, 1))
        G = mul(root, kin)
        X = mul(G, adj(G))
        f = ((1, d), (-e, 2), (1, 1))
        out = mul(mul(f, X), adj(f))
        for m in (3, 4, 5, 9):
            mass = tr(power(X, m))
            marked = tr(mul(power(X, m), mul(adj(f), f)))
            ok('rectangular Holder', marked**m <= tr(power(out, m))*mass**(m-1))
            ok('kinetic centering', tr(power(mul(adj(G), G), m)) == mass)
            for proj in ((0, 0), (1, 0), (0, 1), (1, 1)):
                W = mul(f, G)
                x = mul(mul(W, diag(proj)), adj(W))
                y = mul(mul(W, diag(tuple(1-v for v in proj))), adj(W))
                ok('split', add(x, y) == out)
                QG = mul(G, diag(proj))
                ok('projected spectra', tr(power(mul(QG, adj(QG)), m))
                   == tr(power(mul(adj(QG), QG), m)))


if __name__ == '__main__':
    frames()
    sectors()
    transfers()
    print('Wilson static frames', dict(count), 'total', sum(count.values()))
