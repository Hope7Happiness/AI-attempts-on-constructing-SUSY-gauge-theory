"""Exact profile, contact, cycle and exponent checks for localized current sheets."""
from collections import Counter
from fractions import Fraction as F
from math import factorial as fact
from itertools import product, combinations_with_replacement

counts = Counter()


def check(name, ok):
    assert ok, name
    counts[name] += 1


def profiles():
    for N in range(8, 52):
        for b in range(2, min(N//2, 9)+1):
            boxes = [min(i//b, N//b-1) for i in range(N)]
            check("partition", all(b <= n <= 2*b for n in Counter(boxes).values()))
            for M in range(b, N+1):
                for x in (0, N//3, N-1):
                    q = len({boxes[(x+i) % N] for i in range(M)})
                    check("support", q*b <= M+3*b)
                    check("unit", q**3*b**3 <= 64*M**3)
            # Test the convex weights of a one-dimensional profile, constant on transverse axes.
            for k in (2, 3, 7):
                vals = [(x**2+2*x+4) % k for x in range(N)]
                maxima = [max(v for i, v in zip(boxes, vals) if i == t)
                          for t in range(N//b)]
                check("incidence", sum(vals) <= 2*b*sum(maxima))
                for t in range(N//b):
                    for x, c in enumerate(boxes):
                        if c == t:
                            check("piece", vals[x] <= maxima[t])
    for j in range(1, 213):
        q = 36*3**j
        N = 36*3**(2*j)
        check("diagonal", F(N*N, q**3) == F(3**j, 36))


def order():
    for r, v in product(range(36), repeat=2):
        x = (r*F(1, 4*r) if r else 0)+(v*F(1, 4*v) if v else 0)+F(1, 2)
        check("convex", x <= 1 and ((r == 0 or v == 0) or x == 1))
        check("factorial", r**r*v**v <= 3**(r+v)*fact(r)*fact(v))
    for k in range(28):
        for x, y, z in combinations_with_replacement(range(k+1), 3):
            check("split", fact(x)*fact(y-x)*fact(z-y)*fact(k-z) <= fact(k))
    for h in range(1, 225):
        check("pairs", fact(2*h) <= (2**h*fact(h))**2)


def matmul(x, y):
    return [[sum(a*b for a, b in zip(row, col)) for col in zip(*y)] for row in x]


def cycle():
    # Rational orthogonal edges, diagonal profiles of Hilbert-Schmidt norm one.
    for u, v in ((3, 4), (5, 12), (8, 15)):
        n = {(3, 4): 5, (5, 12): 13, (8, 15): 17}[u, v]
        edge = [[F(u, n), F(-v, n)], [F(v, n), F(u, n)]]
        out = [[1, 0], [0, 1]]
        for i in range(1, 35):
            profile = [F(u, n), (-1)**i*F(v, n)]
            out = matmul(out, [[p*t for t in row] for p, row in zip(profile, edge)])
            if i >= 2:
                check("cycle", abs(out[0][0]+out[1][1]) <= F(v, n)**(i-2))


def gaps():
    for N in range(24, 121):
        for k in range(2, 10):
            theta = F(1, 3*k)
            for s in range(1, 6):
                for gap in (1, N//6, N//3, N//2, N-2*s-1):
                    v = min(gap, N//3)
                    left = theta*(N-2*s-v)/2
                    right = theta*v/2
                    check("left", 0 <= left <= F(N, 2*k))
                    check("right", 0 < right <= gap)
                    check("powers", (left+right+s)/N == (1-theta)*s/N+theta/2)
                    check("sum", (left+right+s)/N+(N-left-right-s)/N == 1)


if __name__ == "__main__":
    profiles()
    order()
    cycle()
    gaps()
    print(dict(counts))
    print(sum(counts.values()), "exact checks passed")
