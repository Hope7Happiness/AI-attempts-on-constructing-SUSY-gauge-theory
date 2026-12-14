"""Exact diagnostics for overlap_undilated_degrees_dec13.md.

OpenAI Codex GPT-6 /root, under Li Botao. All polynomials use ascending
powers. Comparisons are rational before the final exponential bounds.
"""

from fractions import Fraction as Q
from itertools import product
from math import comb, factorial

checks = 0


def check(b):
    global checks
    if not b:
        raise AssertionError(checks)
    checks += 1


def mul(p, u, v):
    return [x*u+y*v for x, y in zip(p+[0], [0]+p)]


def at(p, x):
    val = 0
    for t in reversed(p):
        val = t+x*val
    return val


def derivative(p):
    return [j*v for j, v in enumerate(p)][1:]


for n, k in product(range(0, 14), range(7)):
    odds = [(k*i+3*i*i+k)%9 for i in range(n)]
    g, e = [1], [1]
    for x in odds:
        e = mul(e, 1, x)
        g = mul(g, x, 1)
    for m in range(n, -1, -1):
        p = [comb(n-j, m-j)*e[j] for j in range(m+1)]
        check([x*factorial(n-m) for x in p] == g[::-1])
        g = derivative(g)
        M = Q(sum(derivative(p)), sum(p))
        check(0 <= M <= m)
        for d in (Q(1, 11), Q(1), Q(13, 3)):
            hi = at(p, 1+d)
            lo = at(p, 1/(1+d))
            check(lo*hi >= sum(p)**2)
            check(hi <= sum(p)*((1+d*M/m)**m if m else 1))
            check(hi >= sum(p)*(1+d*M))
            if M == 0:
                check(hi == lo == sum(p))

# Squared source with odd tags. r=2 times the number of forced zero
# quartets. Each nonzero quartet supplies two equal singular pairs.
for n, k, r in product(range(0, 15, 2), range(8), range(0, 9, 2)):
    R, u, e = n+r, [0]*(r//2)+[1], [1]
    for i in range(n//2):
        x = (k*(i+2)+i*i)%7
        u = mul(u, 1, x)
        e = mul(mul(e, 1, x), 1, x)
    for a in range(R+1):
        den = num = 0
        for i, v in enumerate(u):
            for j, w in enumerate(u):
                f = comb(R-i-j, a-i-j)*v*w if a >= i+j else 0
                den += f
                num += (i+j-r)*f
        if a < r:
            check(num == den == 0)
            continue
        m = a-r
        p = [comb(n-j, m-j)*e[j] for j in range(m+1)]
        check(den == sum(p) > 0)
        check(num == sum(derivative(p)))
        check(0 <= num <= m*den)
        if a == R:
            check(den == sum(u)**2)
        if a == r:
            check(den == 1 and num == 0)

# Finite series for 2X exp(2X) <= exp(4X)-1, each nonconstant order.
for j in range(1, 200):
    check(j*2**j <= 4**j)

print(f"Overlap undilated degrees: {checks} exact checks passed")
