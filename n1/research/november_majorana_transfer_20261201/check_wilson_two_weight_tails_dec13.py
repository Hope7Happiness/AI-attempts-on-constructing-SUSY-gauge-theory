"""Exact auxiliary checks for wilson_two_weight_tails_dec13.md.

OpenAI Codex GPT-6 /root, under Li Botao. Finite examples do not test
the full probability estimates.
"""

from fractions import Fraction as Q
from itertools import product

checks = 0


def check(b):
    global checks
    if not b:
        raise AssertionError(checks)
    checks += 1


for n in range(2, 7):
    pairs = list(product(range(n), repeat=2))
    for u in product(range(3), repeat=n):
        L = sum(u)
        J = sum(x*x for x in u)
        D = [sum(u[x]*u[(x+z)%n] for x in range(n)) for z in range(n)]
        check(max(D) <= J)
        check(sum(D) == L**2)
        check(sum(d*d for d in D) <= L**2*J)
        A = [[((i*j+j*j+L*i+J*j+n)%7-3)**2 for j in range(n)] for i in range(n)]
        s = sum(u[(x+t)%n]*u[(y+t)%n]*A[x][y] for x, y in pairs for t in range(n))
        check(s == sum(D[(x-y)%n]*A[x][y] for x, y in pairs))
        for y in range(n):
            v = sum(D[(x-y)%n]*A[x][y] for x in range(n))
            check(v*v <= L**2*J*sum(A[x][y]**2 for x in range(n)))
        # Dyadic shell bound squared, avoiding a square root of J.
        value = sum(min(J*4**j, Q(L**2, 4**j)) for j in range(13))
        check(9*value**2 <= 64*L**2*J)

# A projection diagonal increasing as v^2 on descending dyadic levels.
for n, a in product(range(3, 32), (1, 2, 4, 11)):
    q = Q(1, 2**n)
    grid = [q*q*2**j for j in range(-a, 2*n+1)]
    increments = [grid[0]**2]+[v**2-w**2 for w, v in zip(grid, grid[1:])]
    check(sum(increments) == 1)
    check(sum(p/v for p, v in zip(increments[:a+1], grid[:a+1])) <= 2*q*q)
    for k in range(2*n+1):
        high = sum(increments[j]/grid[j]**2 for j in range(a+1, a+k+1))
        check(high <= k)
        h = grid[a+k]
        if k <= n:
            check(q*q <= h <= q)
            check(q*q/h == Q(1, 2**k))
        else:
            check(2*n < 2*k)
    check(sum(x*x for x in increments[:a+1]) <= q**4)

# Squared fourth Schatten estimate for a dense real symmetric kernel.
for n in (2, 3, 4):
    A = [[Q(1, 1+(i-j)**2) for j in range(n)] for i in range(n)]
    for u in product(range(4), repeat=n):
        f = sum(u[i]*u[j]*A[i][j]**2 for i, j in product(range(n), repeat=2))
        check(f <= sum(u[i]**2*sum(v*v for v in A[i]) for i in range(n)))
        check(f <= sum(u)**2)

print(f"Wilson two weight tails: {checks} exact checks passed")
