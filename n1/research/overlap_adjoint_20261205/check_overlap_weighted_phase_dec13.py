"""Exact checks for overlap_weighted_phase_dec13.md.

OpenAI Codex GPT-6 /root, under Li Botao. Four unforced coordinates,
Gaussian integers throughout. The scalars multiplying the exterior and
the filled image tags cancel in the two tangent quotients.
"""

from itertools import combinations, product
from typing import NamedTuple

checks = 0


def check(b):
    global checks
    if not b:
        raise AssertionError(checks)
    checks += 1


class Z(NamedTuple):
    x: int
    y: int = 0

    def __add__(self, other):
        if type(other) is int:
            other = Z(other)
        return Z(self.x+other.x, self.y+other.y)

    __radd__ = __add__

    def __neg__(self):
        return Z(-self.x, -self.y)

    def __mul__(self, other):
        if type(other) is int:
            other = Z(other)
        return Z(self.x*other.x-self.y*other.y, self.x*other.y+self.y*other.x)

    __rmul__ = __mul__

    def bar(self):
        return Z(self.x, -self.y)


def matrix(f):
    return [[f(i, j) for j in range(4)] for i in range(4)]


def mul(A, B):
    return matrix(lambda i, j: sum(A[i][l]*B[l][j] for l in range(4)))


def adj(A):
    return matrix(lambda i, j: A[j][i].bar())


def plus(A, B):
    return matrix(lambda i, j: A[i][j]+B[i][j])


def trace(A):
    return sum(A[i][i] for i in range(4))


def minor(A, i, j):
    return [row[:j]+row[j+1:] for row in A[:i]+A[i+1:]]


def det(A):
    if not A:
        return Z(1)
    return sum((-1)**j*a*det(minor(A, 0, j)) for j, a in enumerate(A[0]))


def adjugate(A):
    return matrix(lambda i, j: (-1)**(i+j)*det(minor(A, j, i)))


def odd(v):
    a, b, c, d = v
    u = [[Z(a, c), Z(b, d)], [Z(b, -d), Z(-a, c)]]
    return matrix(lambda i, j: u[i][j-2] if i < 2 <= j else
                  -u[j][i-2].bar() if j < 2 <= i else Z(0))


def exterior(A):
    p = sum((-1)**(j+1)*A[0][j]*minor(minor(A, j, j), 0, 0)[0][1]
            for j in range(1, 4))
    return [Z(s*s)]+[s*A[i][j] for i, j in combinations(range(4), 2)]+[p]


def ip(v, w):
    return sum(x.bar()*y for x, y in zip(v, w))


C = matrix(lambda i, j: Z((-1)**i if j == (i^1) else 0))
s = 9
I = matrix(lambda i, j: Z(s*s*int(i == j)))
for k, (a, b) in product(range(16), ((1, 2), (2, 3), (3, 3), (1, 1), (6, 6),
                                      (0, 5), (8, 1), (3, 7), (1, 17))):
    x = [(k*(i+2)+i)%5-2 if k else 0 for i in range(4)]
    v = [(k*(i+1)+2*i+2)%7-3 for i in range(4)]
    K, E = odd(x), odd(v)
    H = matrix(lambda i, j: Z((a if i < 2 else b)**2*int(i == j)))
    T = plus(H, matrix(lambda i, j: a*b*K[i][j]))
    D = matrix(lambda i, j: a*b*E[i][j])
    A, B = mul(T, C), mul(D, C)
    for X in (A, B):
        check(X == matrix(lambda i, j: -X[j][i]))
    for Y in (T, adj(T)):
        F = matrix(lambda i, j: Z(s*int(i == j))+-Y[i][j])
        check(plus(I, mul(adj(Y), Y)) ==
              plus(matrix(lambda i, j: 2*s*H[i][j]), mul(adj(F), F)))
    u = exterior(A)
    plus1 = exterior(plus(A, B))
    neg1 = exterior(plus(A, matrix(lambda i, j: -B[i][j])))
    du2 = [y+-z for y, z in zip(plus1, neg1)]
    n = ip(u, u).x
    g = ip(u, du2)
    q = ip(du2, du2).x
    for sub in (slice(1), slice(1, 7), slice(7, 8)):
        check(ip(u[sub], du2[sub]).y == 0)
    M, P = plus(I, mul(adj(A), A)), plus(I, mul(A, adj(A)))
    check(det(M) == det(P) == Z(n*n))
    R, L = adjugate(M), adjugate(P)
    check(g*n == trace(mul(R, mul(adj(A), B))))
    z = q*n-g.x**2
    check(Z(z*n*n) == 2*s*s*trace(mul(mul(R, adj(B)), mul(L, B))))
    hs = trace(mul(adj(E), E)).x
    check(0 <= 2*z <= n*n*hs)
    if a == b:
        check(z*(s*s+a**4)**2 <= 2*s*s*a**4*hs*n*n)
    if not k and a == b == 3:
        check(2*z == n*n*hs and hs > 0)

print(f"Overlap weighted phase: {checks} exact checks passed")
