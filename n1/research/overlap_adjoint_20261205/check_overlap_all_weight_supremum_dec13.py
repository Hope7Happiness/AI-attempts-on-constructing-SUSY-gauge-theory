"""Exact checks for overlap_all_weight_supremum_dec13.md.

OpenAI Codex GPT-6 /root under Li Botao. Gaussian integers on
the chirality blocks and rational scalars after Schur elimination.
"""

from fractions import Fraction as Q
from itertools import product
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

    def __add__(self, v):
        return Z(self.x+v.x, self.y+v.y)

    def __neg__(self):
        return Z(-self.x, -self.y)

    def __mul__(self, v):
        return Z(self.x*v.x-self.y*v.y, self.x*v.y+self.y*v.x)

    def bar(self):
        return Z(self.x, -self.y)


zero, one = Z(0), Z(1)


def det(A):
    if not A:
        return one
    s = zero
    for j, x in enumerate(A[0]):
        if x != zero:
            sub = [r[:j]+r[j+1:] for r in A[1:]]
            s = s+(-x if j%2 else x)*det(sub)
    return s


def gramdet(A):
    n = len(A)
    v = det([[sum((r[i].bar()*r[j] for r in A), Z(int(i == j)))
              for j in range(n)] for i in range(n)])
    check(v.y == 0 and v.x >= 1)
    return v.x


# A diagonalizes within each chirality without altering chirality.
# The two complex off-diagonal blocks below are independent.
for n, k in product(range(2, 6), range(20)):
    def entry(i, j):
        if (i < n//2) == (j < n//2):
            return zero
        return Z((i+3*j+k*(j+1))%7-3, (3*i*j+j+k*(i+2))%5-2)
    X = [[entry(i, j) for j in range(n)] for i in range(n)]
    ref = gramdet(X)
    for s in (0, 1, 2, 5, 11):
        w = [(i*i+s*(2*i+1))%11 for i in range(n)]
        T = [[Z(w[i]*w[j])*(X[i][j]+Z(int(i == j)))
              for j in range(n)] for i in range(n)]
        d = 1
        for t in w:
            d *= 1+t**4
        check(gramdet(T) <= d*ref)

# A one-dimensional forced block and two remaining coordinates.
# H=[[h,u,v],[u,a+u^2/h,uv/h],[v,uv/h,c+v^2/h]], Schur diag(a,c).
for h, a, c, u, v in product(range(1, 5), range(1, 4), range(1, 5),
                              range(-3, 4), range(-2, 3)):
    H = [[Z(h), Z(u), Z(v)],
         [Z(u), Z(a+Q(u*u, h)), Z(Q(u*v, h))],
         [Z(v), Z(Q(u*v, h)), Z(c+Q(v*v, h))]]
    def shifted(z):
        D = det([[H[i][j]+Z(0, (z if i == 0 else 1)*int(i == j))
                  for j in range(3)] for i in range(3)])
        return (D*D.bar()).x
    m = h*h*(1+a*a)*(1+c*c)
    check(shifted(0) == m)
    check(m <= shifted(1) == gramdet(H))
    if u == v == 0:
        check(shifted(1) == (1+h*h)*(1+a*a)*(1+c*c))

# Common positive squared tag level H=t on a centered chiral pair.
# Variable y=t^2/(1+t^2) increases to one, testing the top as well.
for k in range(11):
    prev = 1
    for t in range(14):
        v = Q(t*t, 1+t*t)
        T = [[Z(t), Z(k*t)], [Z(-k*t), Z(t)]]
        n = Q(gramdet(T), (1+t*t)**2)
        check(n == (1+k*k*v)**2 and prev <= n <= (1+k*k)**2)
        check((1+k*k)**2-n == (1-v)*k*k*(2+k*k*(1+v)))
        prev = n

print(f"Overlap all weight supremum: {checks} exact checks passed")
