"""Exact complex-pair substitution, including coefficients over zero vacua."""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations, product
from math import comb, factorial, prod

counts = Counter()


def check(s, value):
    if not value:
        raise ArithmeticError(s)
    counts[s] += 1


# Gaussian integers, ordered coefficients of the odd algebra.
zero = (0, 0)
one = (1, 0)


def add(x, y):
    return (x[0]+y[0], x[1]+y[1])


def mul(x, y):
    return (x[0]*y[0]-x[1]*y[1], x[0]*y[1]+x[1]*y[0])


def scale(n, x):
    return (n*x[0], n*x[1])


def pf(A, I):
    if not I:
        return one
    s = zero
    for j in range(1, len(I)):
        rest = I[1:j]+I[j+1:]
        s = add(s, scale((-1)**(j+1), mul(A[I[0]][I[j]], pf(A, rest))))
    return s


def wedge(p, q):
    r = {}
    for i, u in p.items():
        for j, v in q.items():
            if i & j:
                continue
            parity = sum((j & ((1 << x)-1)).bit_count()
                         for x in range(i.bit_length()) if (i >> x) & 1)
            r[i | j] = add(r.get(i | j, zero), scale((-1)**parity, mul(u, v)))
    return r


def gauss(x):
    z = {0: one}
    for i, j in combinations(range(len(x)), 2):
        z = wedge(z, {0: one, (1 << i) | (1 << j): x[i][j]})
    return z


def matrix(n, seed, twist):
    out = [[zero]*n for _ in range(n)]
    for i, j in combinations(range(n), 2):
        if twist and (i//4 != j//4 or (twist == 2 and i >= 4)):
            continue
        if not twist and seed % 3 == 0 and not i:
            continue
        v = ((seed+5*i*j+3*i+2*j+twist*(i+seed)) % 9-4,
             ((seed+2*i+5*j+twist*i*j) % 7-3) if twist else 0)
        out[i][j], out[j][i] = v, scale(-1, v)
    return out


for n, seed in product((2, 4, 6, 8), range(14)):
    A, X, Y = [matrix(n, seed, p) for p in range(3)]
    f = wedge(gauss(A), gauss(Y))
    g = wedge(f, gauss(X))
    extra = wedge(f, {i: v for i, v in gauss(X).items() if i})
    Z = [[add(A[i][j], Y[i][j]) for j in range(n)] for i in range(n)]
    U = [[add(Z[i][j], X[i][j]) for j in range(n)] for i in range(n)]
    for mask in range(1 << n):
        if mask.bit_count() % 2:
            continue
        I = tuple(i for i in range(n) if (mask >> i) & 1)
        H = tuple(i for i in range(n) if not (mask >> i) & 1)
        # Left ordered tags move across each other to reach all their
        # selected gluinos, followed by the complementary integration sign.
        sgn = (-1)**(len(H)//2+sum(i > j for i in H for j in I))
        tag = ((1 << n)-1) ^ mask
        actual = scale((-1)**(len(H)//2),
                       wedge({tag: one}, g).get((1 << n)-1, zero))
        check("left tags", actual == scale(sgn, pf(U, I)))
        check("bulk erased", f[mask] == pf(Z, I))
        check("difference", add(extra.get(mask, zero), f[mask]) == g[mask])
    if seed % 3 == 0:
        check("singular", pf(A, tuple(range(n))) == zero)
        check("saturation", g[0] == one)

for n in (2, 4, 6, 8):
    for seed in range(12):
        A = [[zero]*n for _ in range(n)]
        # Quadratic density A=-C D with canonical alternating C.
        weights = [1+(seed+3*i) % 5 for i in range(n//2)]
        for j, w in enumerate(weights):
            A[2*j][2*j+1] = (-w, 0)
            A[2*j+1][2*j] = (w, 0)
        X = matrix(n, seed, 1)
        B = gauss(A)
        order_one = wedge(B, {i: v for i, v in gauss(X).items() if i.bit_count() == 2})
        expected = zero
        for j, w in enumerate(weights):
            expected = add(expected, scale(-F(B[(1 << n)-1][0], w), X[2*j][2*j+1]))
        check("trace half", order_one[(1 << n)-1] == expected)

for n in range(1, 13):
    a = [(7*i+n) % 8 for i in range(n)]
    for h in range(n//2+1):
        z = sum(prod(v) for v in combinations(a, 2*h))
        check("exterior", factorial(2*h)*z <= sum(a)**(2*h))
for j, m, l in product(range(21), range(6), range(6)):
    check("factorial", factorial(2*j) >= factorial(j)**2)
    check("total orders", sum(comb(j, h)*m**h*l**(j-h) for h in range(j+1))
          == (m+l)**j)
    check("positive orders", sum(comb(j, h)*m**h*l**(j-h) for h in range(1, j+1))
          <= j*m*(m+l)**max(0, j-1))

print("Wilson complex sources:", sum(counts.values()), "exact checks passed")
