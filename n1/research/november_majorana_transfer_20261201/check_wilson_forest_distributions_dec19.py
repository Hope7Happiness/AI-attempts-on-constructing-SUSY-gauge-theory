"""Exact contact and support tests for the Wilson spatial-cylinder distributions."""
from collections import Counter
from fractions import Fraction as F
from itertools import permutations, product
from math import isqrt

counts = Counter()


def check(key, ok):
    assert ok, key
    counts[key] += 1


def sign(xs):
    parity = sum(x > y for i, x in enumerate(xs) for y in xs[i+1:])
    return (-1)**parity


def contacts():
    for l in range(8):
        for k in range(l+1):
            for hit in permutations(range(l), k):
                rest = tuple(j for j in range(l) if j not in hit)
                op = list(range(-k, l))
                exact = 1
                for i, j in enumerate(hit):
                    check("first", op.pop(0) == i-k)
                    pos = op.index(j)
                    exact *= (-1)**pos
                    op.pop(pos)
                check("injection", exact == sign(hit+rest)*(-1)**(k*(k-1)//2))
                check("order", op == list(rest))
    # Explicit undivided Gaussian exterior checks with a vacuum-null example.
    # A monomial is an integer mask in the order equations, ordinary, fields.
    def mul(a, b):
        v = Counter()
        for i, s in a.items():
            for j, t in b.items():
                if i & j:
                    continue
                minus = sum((j % (1 << k)).bit_count()
                            for k in range(i.bit_length()) if (i >> k) & 1)
                v[i | j] += (-1)**minus*s*t
        return {m: c for m, c in v.items() if c}
    def factors(xs):
        v = {0: 1}
        for i, j, w in xs:
            if i != j and w:
                v = mul(v, {0: 1, (1 << i) | (1 << j): w if i < j else -w})
        return v
    for m, n in product((0, 1, -2, 3), repeat=2):
        c = ((0, 1, 0, 0), (-1, 0, 0, 0), (0, 0, 0, 1), (0, 0, -1, 0))
        d = (m, m, n, n)
        action = [(8, 9, -m), (10, 11, -n)]
        ordinary = [(4+i, 8+i, 1) for i in range(4)]
        equation = [(i, 8+i, d[i]) for i in range(4)]
        remove = [(i, j, -d[i]*c[i][j]) for i in range(4) for j in range(i+1, 4)]
        mixed = [(i, 4+j, c[i][j]) for i, j in product(range(4), repeat=2)]
        left = factors(remove+action+equation+ordinary)
        right = factors(mixed+action+ordinary)
        for tags in range(256):
            key = tags | 0xf00
            check("undivided", left.get(key, 0) == right.get(key, 0))
        if m*n == 0:
            check("saturation", left.get(0xf00, 0) == 0 and left.get(0xff0, 0) != 0)


def rotations():
    # The signed coordinate rotations form a subgroup of SO(3) with
    # zero invariant triplet and the same quadratic average as Haar.
    group = [(p, s) for p in permutations(range(3)) for s in product((-1, 1), repeat=3)
             if sign(p)*s[0]*s[1]*s[2] == 1]
    check("group", len(group) == 24)
    def a(r, i, j):
        p, s = r
        return s[i]*(p[i] == j)
    for i, j in product(range(3), repeat=2):
        check("triplet", sum(a(r, i, j) for r in group) == 0)
        for l, m in product(range(3), repeat=2):
            check("metric", sum(a(r, i, j)*a(r, l, m) for r in group) ==
                  8*(i == l)*(j == m))


def clocks():
    for n in range(3, 47):
        for m in range(1, n+1):
            for x in range(n):
                ds = sorted(min((x-y) % n, (y-x) % n) for y in range(m) if x != y)
                check("distance", all(2*d >= j+1 for j, d in enumerate(ds)))
                check("ties", m-len(ds) == int(x < m))
                # The exact sum of the geometric majorant before the limit.
                z = F(n, n+1)
                if x == 0:
                    check("sum", sum((z**d for d in ds), F(0)) <= 2*z/(1-z))
    for j in range(1, 90):
        for s in range(j+1):
            r = 0
            while 3**(2*r+2) <= j:
                r += 1
            check("slow", 3**(2*r) <= j < 3**(2*r+2))
            b, L, ainv = 3**(j-s), 3**r, 36*3**j
            n, N = 36*3**(r+s), L*ainv
            check("mesh", n*b == N and b*36*3**s == ainv)
            check("volume", L <= isqrt(j))
            a = F(1, ainv)
            check("pair", a**3*a**5 == (a**4)**2)
            check("spatial", a**5*ainv**3 == a**2)
            check("time", a*N == L)


if __name__ == "__main__":
    contacts()
    rotations()
    clocks()
    print(dict(counts))
    print(sum(counts.values()), "exact checks passed")
