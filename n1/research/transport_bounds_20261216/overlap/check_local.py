"""Exact doubled chiral shifts. All matrices here are algebraic fixtures."""
from fractions import Fraction as Q
from math import prod


def pf(a):
    a = [r[:] for r in a]
    n = len(a)
    assert all(a[i][j] == -a[j][i] for i in range(n) for j in range(n))
    out = Q(1)
    for i in range(0, n, 2):
        p = next((j for j in range(i+1, n) if a[i][j]), None)
        if p is None:
            return Q(0)
        if p != i+1:
            a[p], a[i+1] = a[i+1], a[p]
            for r in a:
                r[p], r[i+1] = r[i+1], r[p]
            out *= -1
        t = a[i][i+1]
        out *= t
        for k in range(i+2, n):
            for j in range(k+1, n):
                a[k][j] += (a[i][j]*a[i+1][k]-a[i][k]*a[i+1][j])/t
                a[j][k] = -a[k][j]
    return out


def times(a, b):
    return [[sum(x*y for x, y in zip(row, col)) for col in zip(*b)] for row in a]


def transpose(a):
    return list(zip(*a))


def doubled(D, M):
    # Charge is chirality times [[0,1],[-1,0]]. Both measures use
    # orientation Pf(C)=1 by swapping the first two integration slots.
    n = len(D)
    K = [[(D[i][j] if i < n and j < n else -Q(i == j and i >= n))
          + M[i % n]*(i % n == j % n) for j in range(2*n)] for i in range(2*n)]
    sign = [1]*n + [-1]*n
    return pf([[(j % 2 - i % 2)*sign[i % (2*n)]*K[i//2][j//2]
                for j in range(4*n)] for i in range(4*n)])


def det(A):
    if not A:
        return Q(1)
    return sum((-1)**j*t*det([r[:j]+r[j+1:] for r in A[1:]])
               for j, t in enumerate(A[0]))


def fixture(zero):
    # Three quaternionic lines per chirality, with independent frames.
    c, s = Q(3, 5), Q(4, 5)
    U = [[c, -s, 0], [s, c, 0], [0, 0, 1]]
    W = [[1, 0, 0], [0, c, -s], [0, s, c]]
    rot = times(W, U)
    rot2 = times(U, W)
    frame = [row+[0]*3 for row in rot]+[[0]*3+row for row in rot2]
    v = [Q(0) if zero else s*s, c*c, Q(1)]
    w = [Q(0) if zero else s*c, s*c, Q(0)]
    D = [[v[i % 3] if i == j else w[i % 3]*((j-i)//3) if i % 3 == j % 3
          else Q(0) for j in range(6)] for i in range(6)]
    D = times(times(frame, D), transpose(frame))
    B = times(transpose(D), D)
    assert all(2*B[i][j] == D[i][j] + D[j][i] for i in range(6) for j in range(6))
    assert doubled(D, [Q(0)]*6) == prod(v)
    return D, frame, v


def check():
    n = 0
    for zero in [False, True]:
        D, frame, v = fixture(zero)
        for m in (Q(1, 4), Q(2, 5)):
            ordinary = doubled(D, [m]*6)
            assert ordinary == prod(x+m*m*(1-x) for x in v)
            weights = [(1-x)/(x+m*m*(1-x)) for x in v]*2
            R = times([[x*y for x, y in zip(row, weights)] for row in frame],
                      transpose(frame))
            for a in (0, 3):
                for f in ([1, 1, 1], [0, -1, 2], [2, -3, 1]):
                    values = []
                    for k in (0, 1, 2, 3):
                        t = Q(k, 1024)
                        M = [m]*6
                        for j in range(3):
                            M[a+j] += t*f[j]/m
                        d = doubled(D, M)/ordinary
                        A = [[Q(i == j)+t*f[i]*R[a+i][a+j]
                              for j in range(3)] for i in range(3)]
                        assert d == det(A)
                        values.append(d)
                        n += 1
                    slope = sum(c*x for c, x in zip([-11, 18, -9, 2], values))*Q(1024, 6)
                    assert slope == sum(f[j]*R[a+j][a+j] for j in range(3))
    return n


if __name__ == "__main__":
    print("Exact doubled Pfaffian tests:", check())
