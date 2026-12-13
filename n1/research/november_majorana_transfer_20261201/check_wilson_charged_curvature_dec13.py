"""Exact checks for the charged slice estimate. Li Botao and OpenAI Codex GPT-6 /root."""
from fractions import Fraction as F
from itertools import product
import random

checks = 0


def check(statement):
    global checks
    if not statement:
        raise AssertionError(checks)
    checks += 1


def inner(x, y):
    return sum(a*b for a, b in zip(x, y))


def adjprod(A, B):
    return [[inner(x, y) for y in B] for x in A]


def squared(A):
    return sum(inner(x, x) for x in A)


# Column lists. Half-line masks, including repeated thresholds.
rng = random.Random(570270)
for n in range(2, 13):
    for _ in range(37):
        A = [[rng.randrange(-5, 6) for i in range(n)] for j in range(n)]
        levels = [rng.randrange(-4, 5) for i in range(n)]
        thresholds = sorted(rng.randrange(-6, 7) for j in range(n))
        for closed in (False, True):
            D = [[x if e < t or (closed and e == t) else 0
                  for e, x in zip(levels, col)] for col, t in zip(A, thresholds)]
            dd, da, aa = adjprod(D, D), adjprod(D, A), adjprod(A, A)
            check(all(dd[i][j] == da[i][j] for j in range(n) for i in range(j+1)))
            check(squared(dd) <= 2*squared(da))
            check(squared(da)**2 <= squared(dd)*squared(aa))
            check(squared(dd) <= 4*squared(aa))
            check(squared(D) <= squared(A))

for N in (36, 39, 42, 51, 72, 81, 99):
    q = F(2*N, N-1)
    check(2 <= q <= 4 and 1/q + F(1, 2*N) == F(1, 2))
    for v in range(6, N-5):
        a = F(v-1, 2*N)
        b = F(N-v, 2*N)
        check(min(a, b) >= F(2, N))
        check(a+b == 1/q)
        for shift in (F(-1, 2*N), 0, F(1, 2*N)):
            check(min(a+shift, b-shift) >= F(1, N))
    for r in (F(1, 3), F(2, 5), F(1), F(8, 5), F(5, 2)):
        # r is the row-to-column eigenvalue ratio. Test the fourth power.
        check((r**N+1)**2 == (r**N)*(r**N+2+r**(-N)))
        for low, high in product((F(1, 3), F(1, 2), F(1)), (F(1), F(2), F(5, 2))):
            check((low <= r <= high) == (1/high <= 1/r <= 1/low))
            check((low < r <= high) == (1/high <= 1/r < 1/low))
            check((low <= r < high) == (1/high < 1/r <= 1/low))
            check((low < r < high) == (1/high < 1/r < 1/low))

# Periodic linear curl at corners of the momentum cube.
for p in product((0, 1), repeat=4):
    a = [4*i for i in p]
    total = sum(a)
    diag = {(i, j): F(a[i]+a[j], total) if total else F(0)
            for i in range(4) for j in range(i+1, 4)}
    check(sum(diag.values()) == (3 if total else 0))
    for (i, j), v in diag.items():
        clover = F((1+(-1)**p[i])*(1+(-1)**p[j]), 4)
        check(0 <= v*clover**2 <= v <= 1)
        check(clover**2 == (1-F(a[i], 4))*(1-F(a[j], 4)))
for N in (36, 39, 48, 72):
    V = N**4
    check(6*V*F(3*(V-1), 4*V) == F(3, 2)*3*(V-1))
    check(3*3*4*F(1, 4)**2 == F(9, 4))

print("Wilson charged curvature:", checks, "exact checks")
