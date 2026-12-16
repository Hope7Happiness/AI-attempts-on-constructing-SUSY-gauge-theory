"""Rational tests of (1), (2), commutator sign and repeated inverse identity.

Each displayed matrix coordinate is a pair. Charge is chirality times
[[0,1],[-1,0]], and every matrix entry acts as a scalar on that pair.
The fixtures test algebra only, with no sampling or spectral extrapolation.
"""
from fractions import Fraction as Q
from math import prod


def tr(a):
    return [list(col) for col in zip(*a)]


def add(*args):
    return [[sum(x) for x in zip(*rows)] for rows in zip(*args)]


def scale(c, a):
    return [[c*x for x in row] for row in a]


def mul(a, *args):
    for b in args:
        assert len(a[0]) == len(b)
        a = [[sum(x*y for x, y in zip(row, col)) for col in zip(*b)]
             for row in a]
    return a


def block(a, b, c, d):
    return [r+s for r, s in zip(a+c, b+d)]


def diag(v):
    return [[Q(x) if i == j else Q(0) for j in range(len(v))]
            for i, x in enumerate(v)]


def trace(a):
    return sum(row[i] for i, row in enumerate(a))


def inverse_and_det(a):
    rows = [r+s for r, s in zip(a, diag([1]*len(a)))]
    delta = Q(1)
    for i in range(len(a)):
        j = next((j for j in range(i, len(a)) if rows[j][i]), None)
        if j is None:
            return None, Q(0)
        if i != j:
            rows[i], rows[j] = rows[j], rows[i]
            delta *= -1
        pivot = rows[i][i]
        delta *= pivot
        rows[i] = [x/pivot for x in rows[i]]
        for j in range(len(a)):
            if i != j and rows[j][i]:
                rows[j] = [u-rows[j][i]*v for u, v in zip(rows[j], rows[i])]
    return [r[len(a):] for r in rows], delta


def inv(a):
    x, delta = inverse_and_det(a)
    assert delta
    return x


def pf_charge(a):
    # Direct skew elimination with Pf(C) divided out.
    n = len(a)
    signs = ([1]*3+[-1]*3)*(n//6)
    rows = [[(j % 2-i % 2)*signs[i//2]*a[i//2][j//2]
             for j in range(2*n)] for i in range(2*n)]
    assert rows == scale(-1, tr(rows))
    out = Q(prod(signs))
    for i in range(0, 2*n, 2):
        k = next((j for j in range(i+1, 2*n) if rows[i][j]), None)
        if k is None:
            return Q(0)
        if k != i+1:
            rows[i+1], rows[k] = rows[k], rows[i+1]
            for r in rows:
                r[i+1], r[k] = r[k], r[i+1]
            out *= -1
        w = rows[i][i+1]
        out *= w
        for j in range(i+2, 2*n):
            for k in range(j+1, 2*n):
                rows[j][k] += (rows[i][k]*rows[i+1][j]-rows[i][j]*rows[i+1][k])/w
                rows[k][j] = -rows[j][k]
    return out


def fixture(zero, repeated=False):
    c, s = Q(3, 5), Q(4, 5)
    u = [[c, -s, 0], [s, c, 0], [0, 0, 1]]
    w = [[1, 0, 0], [0, c, -s], [0, s, c]]
    z = diag([0]*3)
    frame = block(mul(u, w), z, z, mul(w, u))
    v = [Q(0) if zero else c*c, c*c if repeated else s*s, Q(1)]
    off = diag([0 if zero else c*s, c*s, 0])
    D = mul(frame, block(diag(v), off, scale(-1, off), diag(v)), tr(frame))
    assert add(D, tr(D)) == scale(2, mul(tr(D), D))
    assert pf_charge(D) == prod(v)
    return D


def positive_semidefinite(a):
    assert a == tr(a)
    while a:
        p, row = a[0][0], a[0][1:]
        if p < 0 or (not p and any(row)):
            return False
        a = [[x-(y*z/p if p else 0) for z, x in zip(row, col[1:])]
             for y, col in zip(row, a[1:])]
    return True


def check_contraction():
    # v = 9/25 or 1. At m=7/32, S=24/25 or 1. Thus sqrt(1-S)
    # and X=(1-D)*sqrt(1-S)/sqrt(1-v) are rational including X(1)=0.
    D = fixture(False, repeated=True)
    I = diag([1]*6)
    B = mul(tr(D), D)
    P = scale(Q(25, 16), add(B, scale(Q(-9, 25), I)))
    assert mul(P, P) == P
    X = scale(Q(1, 4), add(I, scale(-1, D)))
    S = add(I, scale(-1, mul(tr(X), X)))
    K = add(inv(D), scale(-1, I))
    m = Q(7, 32)
    Km = mul(K, inv(add(I, scale(-m*m, mul(K, K)))))
    assert mul(S, K, S) == Km
    for eps in [Q(1, 1024), Q(-1, 512), Q(1, 128)]:
        root = diag([1, 1+eps, 1-eps]*2)
        F = inv(mul(root, root))
        J = mul(inv(root), S, root)
        Y = mul(add(mul(X, F), scale(-1, mul(F, X))), P)
        E = scale(4, mul(root, tr(Y), Y, root))
        assert trace(E) > 0
        assert positive_semidefinite(add(I, E, scale(-1, mul(tr(J), J))))
        A = scale(Q(1, 64), mul(root, K, root))
        Am = scale(Q(1, 64), mul(root, Km, root))
        assert Am == mul(tr(J), A, J)
        physical = inverse_and_det(add(I, A))[1]
        screened = inverse_and_det(add(I, Am))[1]
        compressed = inverse_and_det(add(I, mul(Am, inv(add(I, E)))))[1]
        assert 1 <= compressed <= min(screened, physical)
    return 3


def check():
    ident, null = diag([1]*6), diag([0]*6)
    minus = scale(-1, ident)
    tests = tags = noncommuting = singular = 0
    for zero in (False, True):
        D = fixture(zero)
        B = mul(tr(D), D)
        W = add(ident, scale(-1, B))
        for m in (Q(1, 5), Q(3, 8)):
            R = inv(add(scale(m, ident), scale(1-m, D)))
            K = scale(1/(2*(1-m)), add(R, scale(-1, tr(R))))
            G = inv(add(ident, K))
            T = mul(W, inv(add(B, scale(m*m, W))))
            assert tr(K) == scale(-1, K)
            assert mul(tr(K), K) == add(T, scale(-m*m, mul(T, T)))
            assert mul(K, K, K, K) == add(mul(T, T), scale(-2*m*m, mul(T, T, T)),
                                         scale(m**4, mul(T, T, T, T)))
            for f in ([0, 0, 0], [1, 1, 1], [1, 0, 2], [2, 3, 1], [-1, 0, 2]):
                M = scale(Q(1, 32), diag(f*2))
                comm = add(mul(M, K), scale(-1, mul(K, M)))
                noncommuting += comm != null
                assert (-2*trace(mul(M, K, M, K))
                        == 2*trace(mul(M, M, tr(K), K))-trace(mul(tr(comm), comm)))
                for degree in (1, 3, 5):
                    assert trace(mul(*([M, K]*degree))) == 0
                # One determinant per pair, no square root of a rounded number.
                J, H = inverse_and_det(add(ident, mul(M, K)))
                assert H > 0
                h = mul(K, J)
                Ms = mul(J, M)
                assert Ms == add(M, scale(-1, mul(M, h, M)))
                A = block(add(D, M), M, M, add(M, minus))
                Ares = block(add(D, Ms), Ms, Ms, add(Ms, scale(-1, G)))
                physical = pf_charge(A)/pf_charge(minus)
                residual = pf_charge(Ares)/pf_charge(scale(-1, G))
                assert physical == H*residual
                expected = add(D, mul(add(ident, scale(-1, D)), M))
                assert physical == inverse_and_det(expected)[1]
                tests += 1
                if not physical:
                    singular += 1
                    continue
                # All normalized left-source pairs by the full inverse of A.
                left = scale(-1, mul(h, M))
                right = scale(-1, mul(M, h))
                L = block(ident, null, left, add(ident, left))
                dual = block(ident, right, null, add(ident, right))
                assert inv(A) == add(mul(L, inv(Ares), dual), block(null, null, null, h))
                tags += 1
    assert tests == 20 and tags + singular == tests and singular and noncommuting
    print(f"screened split passed {tests}, noncommuting {noncommuting}, "
          f"singular {singular}, full inverse tag checks {tags}, "
          f"contraction tests {check_contraction()}")


if __name__ == "__main__":
    check()
