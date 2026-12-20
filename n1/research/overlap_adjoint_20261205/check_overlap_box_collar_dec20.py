"""Exact finite checks for localized overlap pressure, with all orientation counts."""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations, product
from math import isqrt, prod
from random import Random

counts = Counter()


def check(label, ok):
    assert ok, label
    counts[label] += 1


def geometry():
    for j in range(6, 35):
        N = 32*3**j
        L = 3**j
        l = 1
        while 9*l*l <= N:
            l *= 3
        check("scale", l*l <= N < 9*l*l and N % (2*l) == 0)
        for R in sorted({1, 3, l-1, l, l+1, L-1} |
                        {3**z+x for z in range(1, j) for x in (-1, 0, 1)}):
            if R+1 > L:
                continue
            q1 = (R+1+l-1)//l
            r = N-q1*l
            outside = [L]*(r//L)
            r %= L
            length = l
            while r:
                outside += [length]*((r//length) % 3)
                r -= length*((r//length) % 3)
                length *= 3
            check("cover", R+1 <= q1*l < R+1+l)
            check("widths", all(N % (2*u) == 0 and u >= l for u in outside))
            check("prices", len(outside) <= 32+2*j)
            check("time pressure", sum(F(x, N) for x in outside)+F(q1*l, N) == 1)
            cells = Counter({L: 32**3})
            d = L
            while d//3 >= max(R+1, 4):
                cells[d] -= 1
                d //= 3
                cells[d] += 27
            A = sum(a**3*n for a, n in cells.items())
            area = sum(3*a*a*n for a, n in cells.items())
            check("volume", A == N**3 and d >= R+1 and d <= 12*R)
            check("seams", area <= 100*N*N)
            check("marked price", q1*l*d**3 <= 5000*(R**4+N**3))
            check("partition", len(outside)+q1 <= 40+2*j+3*F(R, isqrt(N)))
            check("thermal budget", F(A*l*q1, N**4)+sum(F(x, N) for x in outside) == 1)
            check("spatial price", l*l*area <= 100*N**3)
    for x, y, z, l in product(range(4, 12), repeat=4):
        A, area = x*y*z, x*y+y*z+z*x
        spatial = (x-1)*y*z+x*(y-1)*z+x*y*(z-1)
        check("faces", 3*l*A-(l-1)*spatial == 3*A+(l-1)*area)


def seam():
    # The angular penalty is counted once, including a crossing at a corner.
    for N in range(3, 12):
        for R in range(1, N+1):
            for start in (0, N-1, N//2):
                bases = [(start+i) % N for i in range(R)]
                reach = {(start+i) % N for i in range(R+1)}
                for axes in combinations(range(4), 2):
                    count = 1
                    for j in range(4):
                        count *= sum((i+int(j in axes)) % N in reach for i in bases)
                    check("planes", count == R**4)
                check("unique", len(set(bases)) == R)


def counts_and_masses():
    rng = Random(305021)
    for N in (32, 96, 288, 864):
        for a in (1, 3, 8):
            K = 2*a+13
            u, m = F(1, N**K), F(1, N**(K+8))
            check("threshold", 4*u*(128**2) < F(1, N**(2*a)))
            for _ in range(53):
                # Model of the real and imaginary commuting b_X parts.
                vals = sorted(F(1, N**rng.randrange(0, K+6)) for _ in range(16))
                inner = [v/2 for v in vals for _ in range(2)]
                n = sum(v <= 4*u for v in vals)
                check("double", sum(v <= 2*u for v in inner) == 2*n)
                h = sum(v <= F(1, N**(2*a)*128**2) for v in vals)
                check("minmax", 2*n <= 2*h)
                joined = sorted(inner+inner)
                rank = rng.randrange(12)
                cells = sorted([F(0)]*rank+joined[rank:])
                check("cell rank", sum(v <= u for v in cells) <=
                      2*sum(v <= 2*u for v in inner)+rank)
                for v in vals:
                    if v > 2*u:
                        check("mass error", 0 <= (m/v)**2-m*m <= F(1, 4*N**16))
    # Fourth powers of weighted products avoid square roots at every kernel.
    for n in range(1, 8):
        for v in product((F(0), F(1, 4), F(1)), repeat=n):
            v = sorted(v)
            m = F(1, 13)
            massive = prod(m*m+(1-m*m)*s*s for s in v)
            for r in range(n+1):
                left = prod(s*s for s in v[r:]) * m**(2*r)
                check("deleted", left <= massive)
                if v[0] == 0 and all(v[r:]):
                    check("saturation", left > 0 and prod(v) == 0)


def mixed_rows():
    # Two-dimensional exact skew blocks, positive Majorana exponent and noise.
    for b in (1, 3, 9, 27, 81):
        c = F(b-1, 2*b)
        for d in (F(0), F(1, 32), F(1, 2), F(1)):
            # C_12 = 1, (C^-1)_12 = -1. A saturated pair contributes 1.
            value = d*c+F(1, b)
            check("noise", d*c == -d*c*(-1))
            check("pair", 0 < value <= 1)
            if d == 0:
                check("full minor", value == F(1, b))
        for n in range(1, 6):
            for z in product((F(0), F(1, 2)), repeat=n):
                total = F(0)
                for mask in range(1 << n):
                    total += prod(F(1, b) if mask & (1 << i) else c*d
                                  for i, d in enumerate(z))
                check("contact assignments", total == prod(c*d+F(1, b) for d in z))


if __name__ == "__main__":
    geometry()
    seam()
    counts_and_masses()
    mixed_rows()
    print(dict(counts))
    print("PASS", sum(counts.values()), "exact checks")
