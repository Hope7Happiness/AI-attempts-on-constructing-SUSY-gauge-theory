"""Exact diagnostics for overlap_relative_high_restoration_dec13.md.

OpenAI Codex GPT-6 /root under Li Botao. Weighted subset sums,
compressed budget exponents and normalized probability comparisons.
"""

from fractions import Fraction as Q
from itertools import combinations, product
from math import prod

checks = 0


def check(b):
    global checks
    if not b:
        raise AssertionError(checks)
    checks += 1


for n, k in product(range(1, 11), range(7)):
    d = [1+(j*k+4*j*j)%7 for j in range(n)]
    b = [(k+j*5)%11-5 for j in range(n)]
    for m in range(1, n+1):
        mass = 0
        vals = [0]*n
        for S in combinations(range(n), m):
            w = prod(d[i]**2 for i in S)
            mass += w
            for i in S:
                vals[i] += w
        p = [Q(t, mass) for t in vals]
        check(sum(p) == m)
        cost = sum(p[i]*abs(b[i])/d[i] for i in range(n))
        for u, z in zip(p, d):
            check(u*n <= z*z*m)
            check(u*u*n <= z*z*m)
        check(cost**2*n <= m*m*sum(t*t for t in b))
        check(cost**2*n <= m*sum(map(abs, b))**2)
        for r in (0, 2, 4, 8):
            a, R = m+r, n+r
            check(m*R <= a*n and m*m*R <= a*a*n)
            for theta in (Q(1), Q(1, 3), Q(1, 123)):
                h2 = min(theta*R, (theta*R)**2)
                change2 = min(a*a*theta, a*R*theta**2)
                check(m*h2 <= n*change2)
                check(change2 <= (R*theta)**2)

for R, r, k in product(range(1, 20), range(1, 20), range(1, 15)):
    if r <= R:
        f = Q(k, 7)
        theta = min(1, Q(R, r)*f)
        check(r*theta == min(r, R*min(1, f)))

# A two-point integral dominated at the original mass on both events.
for a, b, c, d, e, f in product(range(4), repeat=6):
    if a > e or b > e or c > f or d > f:
        continue
    check(abs(a-b)+abs(c-d) <= 2*(e+f))
    check(abs((a+c)-(b+d)) <= abs(a-b)+abs(c-d))
    check(min(a, b)+min(c, d) <= min(a+c, b+d))

s = Q(221, 220)
tau = (1+s)/5
bmin = Q(221, 440)
check(2*bmin == s and bmin+1 >= s and bmin > tau)
check(tau/5 == Q(441, 5500))
check(tau/6 == Q(441, 6600))
for k in range(-5, 16):
    gamma = Q(k, 100)
    check((5*gamma-tau < 0) == (gamma < Q(441, 5500)))
    check((6*gamma-tau < 0) == (gamma < Q(441, 6600)))

print(f"Overlap relative high restoration: {checks} exact checks passed")
