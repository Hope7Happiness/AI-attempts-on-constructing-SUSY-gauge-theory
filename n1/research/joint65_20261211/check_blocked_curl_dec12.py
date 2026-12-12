"""Exact tests for Fourier aliasing, plane currents and the two-loop obstruction."""
from collections import Counter, defaultdict
from fractions import Fraction as Q
from itertools import combinations, product
from math import comb


counts = Counter()
axes = range(4)
faces = list(combinations(axes, 2))


def check(label, ok):
    if not ok:
        raise AssertionError(label)
    counts[label] += 1


# Z[z] with z = exp(i pi/3), z^2 = z-1. Integers only before inversion.
zero, one = (0, 0), (1, 0)
roots = (one, (0, 1), (-1, 1), (-1, 0), (0, -1), (1, -1))


def add(v, w):
    return v[0]+w[0], v[1]+w[1]


def neg(v):
    return -v[0], -v[1]


def conj(v):
    return v[0]+v[1], -v[1]


def mul(v, w):
    a, b = v
    c, d = w
    return a*c-b*d, a*d+b*c+b*d


def sq(v):
    return mul(v, conj(v))[0]


def row(d, i, j):
    return [d[i] if a == j else neg(d[j]) if a == i else zero for a in axes]


def gram(x, y):
    v = zero
    for a, b in zip(x, y):
        v = add(v, mul(a, conj(b)))
    return v


def covariance(R):
    # Fine period six, coarse period 6/R. Compare two independent constructions.
    N, n = 6, 6//R
    raw = defaultdict(lambda: [Q(0) for _ in axes])
    gram_sum = defaultdict(lambda: [[Q(0), Q(0)] for _ in range(36)])
    for k in product(range(N), repeat=4):
        q = tuple(j % n for j in k)
        d = [add(roots[j], neg(one)) for j in k]
        denom = sum(sq(v) for v in d)
        if denom == 0:
            continue
        steps = []
        for power in k:
            a = zero
            for h in range(R):
                a = add(a, roots[power*h % N])
            steps.append(a)
        for i in axes:
            raw[q][i] += Q(sq(steps[i]), denom*R**5)
        # Pull back face phases using the complete R by R filling.
        B = [row(d, i, j) for i, j in faces]
        tile = []
        for i, j in faces:
            a = zero
            for u, v in product(range(R), repeat=2):
                a = add(a, roots[(u*k[i]+v*k[j]) % N])
            tile.append(a)
        for i, j in product(range(6), repeat=2):
            val = mul(mul(tile[i], conj(tile[j])), gram(B[i], B[j]))
            for idx in range(2):
                gram_sum[q][6*i+j][idx] += Q(val[idx], denom*R**5)

    for q in product(range(n), repeat=4):
        d = [add(roots[j*R], neg(one)) for j in q]
        B = [row(d, i, j) for i, j in faces]
        for i, j in product(range(6), repeat=2):
            rhs = zero
            for a in axes:
                rhs = add(rhs, mul((raw[q][a], 0), mul(B[i][a], conj(B[j][a]))))
            check("all_face_pairs", tuple(gram_sum[q][6*i+j]) == rhs)
        if not any(q):
            check("constant", all(a == b == 0 for a, b in gram_sum[q]))
    for j in range(n):
        val = 0
        for power in range(j, N, n):
            a = zero
            for h in range(R):
                a = add(a, roots[power*h % N])
            val += sq(a)
        check("longitudinal", val == R*R)


def shift(x, i, steps, n):
    return tuple((u+steps*int(i == j)) % n for j, u in enumerate(x))


def edge_current(n, base, i, j, l, t):
    pos, current = base, Counter()
    for axis, k, sign in ((i, l, 1), (j, t, 1), (i, l, -1), (j, t, -1)):
        for _ in range(k):
            dest = shift(pos, axis, sign, n)
            current[pos if sign == 1 else dest, axis] += sign
            pos = dest
    check("closed", pos == base)
    return current


def currents():
    for n, R in product((4, 5), (1, 3, 9)):
        for i, j in faces:
            for base in [(0,)*4, (n-1,)*4, tuple(range(4))]:
                for t in (1, 2):
                    c = edge_current(n, base, i, j, 1, t)
                    check("perimeter", sum(a*a for a in c.values()) == 2+2*t)
                    y = tuple(u*R for u in base)
                    fine = edge_current(n*R, y, i, j, R, t*R)
                    pulled, tiles = Counter(), Counter()
                    for (z, direction), s in c.items():
                        root = tuple(u*R for u in z)
                        for h in range(R):
                            pulled[shift(root, direction, h, n*R), direction] += s
                    for u, v in product(range(R), range(t*R)):
                        root = shift(shift(y, i, u, n*R), j, v, n*R)
                        tiles.update(edge_current(n*R, root, i, j, 1, 1))
                    check("chain", fine == pulled == tiles)


def inequality():
    a, b = [Q(comb(2*k, k), 4**k) for k in (1, 2)]
    lower = (a*a)**2/(2*a*b+2*a**3)
    check("moments", a == Q(1, 2) and b == Q(3, 8) and lower == Q(1, 10))
    check("mismatch", 16*lower-Q(6, 4) == Q(1, 10))
    # Include the omitted constant mode on the six-site grid explicitly.
    diag, neighbor = Q(0), Q(0)
    for k in product(roots, repeat=4):
        w = [sq(add(z, neg(one))) for z in k]
        if sum(w):
            p = Q(sum(w[:2]), sum(w))
            diag += p
            neighbor += (1-Q(w[0], 2))*p
    check("diagonal", diag == Q(6**4-1, 2))
    check("grid_mismatch", 2+2*neighbor/diag >= 16*lower)


if __name__ == "__main__":
    for side in (1, 2, 3):
        covariance(side)
    currents()
    inequality()
    print("blocked curl", dict(counts), "total", sum(counts.values()))
