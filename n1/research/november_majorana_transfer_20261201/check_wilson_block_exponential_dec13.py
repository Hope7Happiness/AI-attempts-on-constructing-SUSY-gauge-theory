"""Finite tests for wilson_block_exponential_dec13.md, issue 270.

OpenAI Codex GPT-6 /root, under Li Botao. Exact real rational cases
include nonsymmetric perturbations and a temporal spin seam.
"""

from fractions import Fraction as Q
from itertools import product
from math import factorial, prod

checks = 0


def check(b):
    global checks
    if not b:
        raise AssertionError(checks)
    checks += 1


def tr(A):
    return list(zip(*A))


def mul(A, *mats):
    for B in mats:
        A = [[sum(x*y for x, y in zip(r, c)) for c in tr(B)] for r in A]
    return A


def add(A, B, sign=1):
    return [[v+sign*w for v, w in zip(r, s)] for r, s in zip(A, B)]


def eye(n):
    return [[Q(i == j) for j in range(n)] for i in range(n)]


def inverse(A):
    n = len(A)
    rows = [r+s for r, s in zip(A, eye(n))]
    for i in range(n):
        d = rows[i][i]
        rows[i] = [x/d for x in rows[i]]
        for j in range(n):
            if j != i:
                t = rows[j][i]
                rows[j] = [x-t*y for x, y in zip(rows[j], rows[i])]
    return [r[n:] for r in rows]


def hs2(A):
    return sum(x*x for r in A for x in r)


def pointwise(n, f):
    return [[f(i, j) for j in range(n)] for i in range(n)]


for n in (2, 3, 6):
    I = eye(n)
    for seed in range(11):
        B = pointwise(n, lambda i, j: 4*I[i][j]+Q((i*i+2*j+seed)%7-3, 16))
        K = pointwise(n, lambda i, j: Q((5*i+4*j*j+3*seed)%11-5, 7))
        D = inverse(B)
        check(mul(B, D) == I)
        L = add(mul(B, K), I, -1)
        R = add(mul(tr(B), K), I, -1)
        check(add(add(K, mul(tr(K), L), -1), mul(tr(R), D, L)) == D)
        # A diagonal energy metric, with different weights on both sides.
        S = pointwise(n, lambda i, j: (i+1)*I[i][j])
        J = inverse(S)
        check(mul(tr(R), D, L) == mul(tr(mul(J, R)), mul(S, D, S), mul(J, L)))
        X = add(D, K, -1)
        for b in product(range(3), repeat=n):
            a = [v*v for v in b]
            length = sum(a)
            W = pointwise(n, lambda i, j: b[i]*I[i][j])
            check(hs2(mul(W, X, W)) == sum(a[i]*a[j]*X[i][j]**2
                                             for i, j in product(range(n), repeat=2)))
            check(sum(w*abs(X[i][i]) for i, w in enumerate(a))**2 <=
                  length*sum(w*X[i][i]**2 for i, w in enumerate(a)))

# The comparison of adjacent Bessel ratios reduces to the positive
# radial weight. Check the power coefficients after normalization.
for nu in range(1, 14):
    for j in range(13):
        moment = prod(Q(2*k+1, 2*k+2*nu+2) for k in range(j))
        coeff = Q(factorial(nu), 4**j*factorial(j)*factorial(j+nu))
        check(moment/factorial(2*j) == coeff)
        next_coeff = Q(factorial(nu), 4**(j+1)*factorial(j+1)*factorial(j+nu+1))
        check((2*j+2)*next_coeff == coeff/(2*(j+nu+1)))
for factor in (Q(1), Q(3, 2), Q(2)):
    for k in range(15):
        v = Q(k, 7)/factor
        check(0 <= factor**2*(factor*v)*(2-factor*v) <= factor**3*v*(2-v))

# Sorting a single step through an ordered path on the lifted grid.
def path(z):
    return [(i, 1 if d > 0 else -1) for i, d in enumerate(z) for _ in range(abs(d))]


def spin(root, steps):
    t = root
    value = 1
    for axis, sign in steps:
        if axis == 3:
            value *= -1 if (t+sign)//13 != t//13 else 1
            t += sign
    return t, value


for z in product(range(-3, 4), repeat=4):
    if sum(map(abs, z)) > 6:
        continue
    for axis, step in product(range(4), (-1, 1)):
        src = path(z)+[(axis, step)]
        dst = list(z)
        dst[axis] += step
        order = src[:]
        r = len(order)-1
        while r and order[r-1][0] > axis:
            order[r-1], order[r] = order[r], order[r-1]
            r -= 1
        check(len(src)-1-r == sum(abs(d) for d in z[axis+1:]))
        if r and order[r-1] == (axis, -step):
            del order[r-1:r+1]
        check(order == path(dst))
        for root in (0, 6, 12):
            check(spin(root, src) == spin(root, order))
            check(spin(root, order) == (root+dst[3], 1 if 0 <= root+dst[3] < 13 else -1))

for r in range(1, 95):
    # Holder with exponents three and three halves bounds the cube
    # of the sum of j^(1/3) by (3r)^2 times the sum of j.
    check((3*r)**2*sum(range(1, 3*r+1)) <= (3*r)**4)
    check(sum(Q(1, j*j) for j in range(1, r+1)) <= 2)
    check(sum(j**3 for j in range(1, 3*r+1)) <= (3*r)**4)
    for p in (2, 3, 15, 29):
        beta = p*r**4
        check(r*r*Q(p, beta) == Q(1, r*r))
        check(Q(1, r**6) <= Q(p, beta))

print(f"Wilson block exponential: {checks} exact checks passed")
