"""Exact finite checks for wilson_box_sign_dec13.md."""
from fractions import Fraction as F
from itertools import product, combinations
from math import prod

checks = 0


def check(condition):
    global checks
    if not condition:
        raise AssertionError(checks)
    checks += 1


# A finite line with open endpoints, no wrap.
for n in range(1, 6):
    for row in product(range(4), repeat=n):
        cubes = [i**3 for i in row]
        loss = sum(abs(x-y) for x, y in zip(cubes, cubes[1:]))
        check(n * max(cubes) <= sum(cubes) + n * loss)
        check(loss**2 <= 9 * sum(i**4 for i in row)
              * sum((x-y)**2 for x, y in zip(row, row[1:])))
        check(sum(cubes)**2 <= sum(i**4 for i in row) * sum(i*i for i in row))
for i, j in product(range(33), repeat=2):
    check(2*abs(i**3-j**3) <= 3*(i*i+j*j)*abs(i-j))
check(F(60, 4096) + F(1080, 10**6) < F(1, 32))
check(F(19440, 10**6) < F(1, 32))
check(6 * 5 * 18 * 36 == 19440)
check(max(F(1, 2592*4096), F(1, 10**6)) < F(1, 960))
for p in range(1, 2049):
    v = F(p, 2048)
    check((1-v/2)**2 <= 1-3*v/4 < 1-(v+3*v/2)/32)

# For the two terms Uz and [S_i,S_j]z, the positive face base
# differs from each indicated input by a fixed translation.
axes = range(4)
for i, j in combinations(axes, 2):
    for si, sj in product((-1, 1), repeat=2):
        shifts = [tuple(t*(q == a) for q in axes)
                  for a in axes for t in (-1, 1)] + [(0,)*4]
        shifts.append(tuple(si*(q == i)+sj*(q == j) for q in axes))
        base = tuple(min(0, si)*(q == i)+min(0, sj)*(q == j) for q in axes)
        for shift in shifts:
            offsets = [x-y for x, y in zip(base, shift)]
            for L in (8, 11, 19):
                N = 6 * L
                counts = []
                for d in offsets:
                    check(abs(d) <= 4)
                    check(len({(x+d) % N for x in range(N)}) == N)
                    counts.append(len({((x+d) % N)//L for x in range(L)}))
                check(prod(counts) <= 3**4)

# Count each closed face in one reflection, then in the periodic
# extension. A face running in an axis uses intervals, transverse
# coordinates are points with the two endpoints shared.
for L in (1, 2, 3, 8, 17, 32):
    for r in (2, 4, 8):
        def folded(x):
            j = (x % (2*L))
            return min(j, 2*L-j)
        for direction in (0, 1):
            def label(x):
                return min(folded(x), folded(x+direction))
            for k in range(r):
                vals = [label(x) for x in range(k*L, (k+1)*L+1-direction)]
                check(sorted(vals) == list(range(L+1-direction)))
                check(len(set(vals[:L])) == L)
            for y in range(L+1-direction):
                expected = r//2 if direction == 0 and y in (0, L) else r
                check(sum(label(x) == y for x in range(r*L)) == expected)
        for i, j in combinations(axes, 2):
            check(prod(L if q in (i, j) else L+1 for q in axes)
                  == L**2 * (L+1)**2)
            check(r**2*(r*(L-1)+2*(r//2))**2 * L**2 == (r*L)**4)
print("Wilson box sign:", checks, "exact checks")
