"""Exact tests for ordered singular values and power sums."""
from fractions import Fraction as F
from itertools import combinations_with_replacement, permutations, product

checks = 0


def check(ok):
    global checks
    if not ok:
        raise AssertionError(checks)
    checks += 1


# Rank inequalities including kernels and degenerate spectra.
# L a weighted permutation, X diagonal. Product singular values
# computed from the actions on the original unit vectors.
for n in range(1, 6):
    for x in combinations_with_replacement((0, 1, 3), n):
        for y in combinations_with_replacement((0, 1, 4), n):
            for pi in permutations(range(n)):
                z = sorted(x[pi[k]]*y[k] for k in range(n))
                for i in range(1, (n+1)//2+1):
                    check(z[-(2*i-1)] <= x[-i]*y[-i])
            for i in range(1, n+1):
                check(sum(t*t for t in y[-i:]) >= i*y[-i]**2)

# A is a conjugated signed diagonal, K need not commute.
def mul(x, y):
    return [[sum(i*j for i, j in zip(row, col)) for col in zip(*y)]
            for row in x]


def sub(x, y):
    return [[a-b for a, b in zip(r, s)] for r, s in zip(x, y)]


def rotated(x, y):
    return mul(mul([[F(3, 5), F(-4, 5)], [F(4, 5), F(3, 5)]],
                   [[x, 0], [0, y]]),
               [[F(3, 5), F(4, 5)], [F(-4, 5), F(3, 5)]])


for a, b in product(range(-3, 4), repeat=2):
    A = rotated(a, b)
    X = rotated(F(1, a) if abs(a) > 1 else 0, F(1, b) if abs(b) > 1 else 0)
    P = rotated(int(abs(a) > 1), int(abs(b) > 1))
    check(mul(X, A) == P)
    for r, s in product(range(-2, 3), repeat=2):
        K = [[r, 2], [-1, s]]
        L = sub(mul(A, K), [[1, 0], [0, 1]])
        check(mul(X, L) == sub(mul(P, K), X))

# Dyadic envelope for arbitrary q=2^(-n) after taking out the prefactor, log(2+1/v) replaced by its
# dyadic upper bound j+2. Check the constants for integer p.
for n in range(3, 33):
    q = F(1, 2**n)
    for k in range(n+1):
        m = F(1, 2**k)
        for p in (1, 2, 3, 4, 5, 8):
            terms = []
            for j in range(n+1):
                v = F(1, 2**j)
                terms.append(v**(4-p)*(j+2)**p/max(v, m)**p)
            if p == 1:
                check(sum(terms) <= 4)
            elif p == 2:
                check(sum(terms) <= 2*(k+2)**3)
            elif p == 3:
                check(sum(terms) <= 64*(k+2)**3/m**2)
            elif p == 4:
                check(sum(terms) <= 2*(n+2)**4*(1+n-k)/m**4)
            else:
                check(sum(terms) <= 4*(n+2)**p*q**(4-p)/m**p)
            if p >= 4:
                check(q**p*m**(4-2*p) <= q**4/m**p)
                check(q**p*q**(4-2*p) <= q**4/(m*q)**p)
    for k in range(n+1):
        # Even dyadic R and v exponents give rational 3/2 powers.
        v = F(1, 4**k)
        cost = sum(F(2*j+1, 4**j)*min(1, F(8**j, 8**k)) for j in range(n+1))
        check(cost <= 6*v*(2*k+1))
print("Overlap ordered inverse:", checks, "exact checks")
