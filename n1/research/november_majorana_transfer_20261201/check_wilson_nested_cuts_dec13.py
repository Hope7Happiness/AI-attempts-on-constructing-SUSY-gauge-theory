"""Exact finite tests of nested cuts, polynomial expansion and gluing."""
from collections import Counter
from fractions import Fraction as F
from functools import lru_cache
from itertools import product

count = 0


def check(value):
    global count
    assert value
    count += 1


@lru_cache(None)
def split(d, depth):
    if d == 0:
        return (((), 1),)
    if d == 1 or not depth:
        return (((d,), 1),)
    j = d//2
    terms = Counter()
    for a, x in split(j, depth-1):
        for b, y in split(d-j, depth-1):
            terms[a+b] += 2*x*y
    terms[(1,) if d % 2 else ()] -= 1
    return tuple((k, v) for k, v in terms.items() if v)


def mult(a, b):
    return tuple(sum(a[2*i+l]*b[2*l+j] for l in range(2))
                 for i, j in product(range(2), repeat=2))


I = (1, 0, 0, 1)
for i in range(1, 5):
    A = (F(1, 3), F(1, 2*i), F(1, 2*i), F(-1, 3))
    T = [I, A]
    for d in range(2, 66):
        T.append(tuple(2*x-y for x, y in zip(mult(A, T[-1]), T[-2])))
        for depth in range(1, 4):
            M = 2**depth
            val = [0]*4
            for degrees, c in split(d, depth):
                check(len(degrees) <= M and sum(degrees) <= d)
                check(all(1 <= x <= (d+M-1)//M for x in degrees))
                check(sum(x**2 for x in degrees) <= d*d)
                v = I
                for x in degrees:
                    v = mult(v, T[x])
                for j in range(4):
                    val[j] += c*v[j]
            check(tuple(val) == T[d])


# Doubled positions handle midpoint and shared-slice mirrors together.
def distance(x, y, mod):
    return min((x-y) % mod, (y-x) % mod)


def hit(N, t, center, radius):
    return any(distance(2*center, 2*t+1+offset, 2*N) <= 2*radius
               for offset in (0, N))


for N in (257, 258, 389, 390):
    for M, W in ((2, 8), (4, 16), (8, 64), (16, 16), (64, 64)):
        U = W//M
        distribution = Counter((i+j*U) % N for i in range(N) for j in range(M))
        check(len(distribution) == N and set(distribution.values()) == {M})
        for r, r0 in ((1, 2), (2, 5)):
            for d in {1, U, U+1, W-1, W}:
                hits = [hit(N, t, 0, r*d+r0) for t in range(N)]
                check(sum(hits) <= 2*(2*(r*d+r0)+2))
                if U < d <= W:
                    first = sum(any(hits[(t+j) % N] for j in range(W))
                                for t in range(N))
                    check(first <= 2*(W+2*(r*d+r0)+4))
                if d > U:
                    continue
                # Every possible child start after the first maximization
                # is covered by integer translations of this calculation.
                for t in range(N):
                    successes = sum(any(hits[(t+j*U+k) % N] for k in range(U))
                                    for j in range(M))
                    check(successes <= 32*(1+r+r0))
                    check(successes <= 2*(2*r+2*r0+5))
                    if not any(hits[(t+j) % N] for j in range(W)):
                        check(not successes)

# Tensor powers of the real two-coordinate rotation subgroup.
# Rejoined variables are products with an inverse on one side.
def rotations():
    for t in range(-5, 6):
        u, v = F(1-t*t, 1+t*t), F(2*t, 1+t*t)
        yield (u, -v, v, u)


def inv(g):
    return (g[0], g[2], g[1], g[3])


def tensor(g, n):
    words = list(product(range(2), repeat=n))
    result = {}
    for i, j in product(words, repeat=2):
        z = F(1)
        for a, b in zip(i, j):
            z *= g[2*a+b]
        result[i, j] = z
    return words, result


for g, h in product(rotations(), repeat=2):
    z = mult(g, inv(h))
    check(mult(z, h) == g and mult(inv(g), z) == inv(h))
    check(mult(inv(z), z) == I)
    for n in (1, 2, 3):
        words, G = tensor(g, n)
        _, H = tensor(h, n)
        _, Z = tensor(z, n)
        for i in words:
            j = tuple(reversed(i))
            check(Z[i, j] == sum(G[i, k]*H[j, k] for k in words))
            check(G[i, j] == sum(Z[i, k]*H[k, j] for k in words))

# Fair-side accounting for a single degree-one expansion with up to
# B0 noncrossing or crossing entries, including changes in multiplicity.
for B0 in range(1, 22):
    for a in range(B0+1):
        for b in range(B0-a+1):
            for c in range(B0-a-b+1):
                check(F((2*a+c)+(2*b+c), 2*B0) <= 1)
check(F(1, 4)*(1+F(1, 1000)) < F(441, 1760) < F(221, 880))
print(count, "exact assertions")
