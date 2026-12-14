"""Exact finite estimates for wilson_growing_sources_dec13.md.

OpenAI Codex GPT-6 /root, under Li Botao. Tests on finite auxiliary
blocks do not assert a gauge integral or asymptotic source bound.
"""

from fractions import Fraction as Q
from itertools import combinations, product
from math import factorial, prod

checks = 0


def check(b):
    global checks
    if not b:
        raise AssertionError(checks)
    checks += 1


for b in product(range(3), repeat=3):
    for u in product(range(3), repeat=3):
        ext = list(u)+[u[0]//2, u[1]//2, u[2]//2]
        w = [x+y for x, y in zip(b, u)]
        L, M, J = sum(b), sum(ext), sum(x*x for x in b)
        check(sum(w) <= L+M)
        check(sum(x*x for x in w) <= 2*(J+sum(x*x for x in u)))
        for h in range(4):
            e = sum(prod(t) for t in combinations(ext, 2*h))
            check(factorial(2*h)*e <= M**(2*h))
            check(factorial(h)**2 <= factorial(2*h))
        for seed in range(6):
            # Non-symmetric transport entries, antisymmetrization, and
            # a skew perturbation. The diagonal error below acts on sites.
            a = [[(i*i+4*j+seed*i-3*seed)%7-3 for j in range(3)] for i in range(3)]
            ids = list(product(range(3), repeat=2))
            both = sum(w[i]*w[j]*a[i][j]**2 for i, j in ids)
            skew4 = sum(w[i]*w[j]*(a[i][j]-a[j][i])**2 for i, j in ids)
            check(skew4 <= 4*both)
            lhs2 = sum((w[i]**2+w[j]**2)*a[i][j]**2 for i, j in ids)
            check(2*both <= lhs2)
            tau = max(sum(x*x for x in row) for row in a+list(zip(*a)))
            check(lhs2 <= 2*tau*sum(x*x for x in w))
            check(sum(b[i]*abs(a[i][i]) for i in range(3))**2 <=
                  L*sum(b[i]*a[i][i]**2 for i in range(3)))
            check(both <= (L+M)**2*max(x*x for row in a for x in row))
            check(sum(b[i]*w[j]*a[i][j]**2 for i, j in ids) <= both)

# Summation after deleting the unperturbed constant term.
for x, y, z in product((0, 1, 3, 8), repeat=3):
    for n in range(1, 11):
        value = sum(Q(x**i*y**j*z**(n-i-j), factorial(i)*factorial(j)*factorial(n-i-j))
                    for i in range(n+1) for j in range(n-i+1))
        check(value == Q((x+y+z)**n, factorial(n)))
        check(value <= Q((x+y+z)**n, factorial(n-1)))
        if x+y+z == 0:
            check(value == 0)

# Use beta between integers, q^2 treated as a positive scalar.
for root in range(2, 103):
    for eps in (Q(0), Q(1, 3), Q(2, 5)):
        r = root+eps
        beta = r*r
        n = int(beta)
        for z, s in product((Q(0), Q(1, 9), Q(2, 11)), repeat=2):
            check(n*z/r <= z*r and n*(z/r)**2 <= z**2)
            check(n*s/r <= s*r and n*(s/r)**2 <= s**2)
            V = (n+1)**4
            q2 = Q(4, beta)
            t = z/(V*q2)
            check(V*q2*t == z)
            check(n*(z+s)/r <= (z+s)*r)
            check((V*t+n*(z+s)/r)*min(q2, 1/r) <= V*q2*t+n*(z+s)/beta)

# Exponents for the three-factor integral and the square split.
check(Q(1, 2)+Q(1, 4)+Q(1, 4) == 1)
for a, y, R in product(range(1, 9), range(33), range(8)):
    check((a*y+R)**2 <= 2*(a*y)**2+2*R**2)
    check((R+y+1)**2 <= 2*(R+1)**2+2*y*y)
    check(2*y <= 1+y*y)

print(f"Wilson growing sources: {checks} exact checks passed")
