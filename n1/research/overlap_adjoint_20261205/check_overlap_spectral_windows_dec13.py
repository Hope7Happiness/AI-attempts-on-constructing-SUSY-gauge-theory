"""Finite algebra for overlap_spectral_windows_dec13.md, issue 305.

OpenAI Codex GPT-6 /root under Li Botao.  Standard library only.
The coisometries and spectral lists are tests, not sampled gauge links.
"""

from fractions import Fraction as Q
from itertools import product
from math import isqrt

checks = 0


def check(ok):
    global checks
    if not ok:
        raise AssertionError(checks)
    checks += 1


def columns(rows):
    return list(zip(*rows))


def mul(a, b):
    return [[sum(x*y for x, y in zip(row, col)) for col in columns(b)]
            for row in a]


def check_leakage(z, free, energies, t, width, test):
    # First two rows of a rational reflection, with eight input slots.
    r = sum(x*x for x in z)
    f = [[int(i == j)-Q(2*z[i]*z[j], r) for j in range(len(z))]
         for i in range(2)]
    check(mul(f, columns(f)) == [[1, 0], [0, 1]])
    residual = [[x*(energies[i]-free[j]) for j, x in enumerate(row)]
                for i, row in enumerate(f)]

    def selected(v):
        return abs(v) <= t if width == 0 else t < test(v) <= t+width

    keep = list(map(selected, energies))
    marked = list(map(selected, free))
    rank = sum(keep)
    compressed = [[sum(x*y for x, y, m in zip(a, b, marked) if m)
                   for b in f] for a in f]
    difference = [[int(i == k and keep[i])-compressed[i][k]
                   for k in range(2)] for i in range(2)]
    directed = [[0, 0], [0, 0]]
    trace = 0
    parts = {}
    for j, v in enumerate(free):
        gap = (abs(abs(v)-t) if width == 0 else
               min(abs(test(v)-t), abs(test(v)-t-width)))
        far = abs(v) > (4 if width else 2)*t
        if far:
            check(not marked[j])
        d = 0 if gap == 0 else 1 << (gap.bit_length()-1)
        parts.setdefault((far, marked[j], d), []).append(j)

    for (far, lower, d), js in parts.items():
        active = [i for i in range(2) if keep[i] != lower]
        sign = -1 if lower else 1
        cost = sum(f[i][j]**2 for i in active for j in js)
        size = sum(f[i][j]**2 for i in range(2) for j in js)
        if far:
            check(cost <= 4*sum((residual[i][j]/free[j])**2
                                for i in active for j in js))
        elif d:
            check(all(d <= abs(energies[i]-free[j]) for i in active for j in js))
            check(cost*d*d <= sum(row[j]**2 for row in residual for j in js))
        else:
            check(cost <= size)
        block = [[sum(f[i][j]*f[k][j] for j in js) if i in active else 0
                  for k in range(2)] for i in range(2)]
        # Two singular values give the trace norm squared without radicals.
        nuclear2 = sum(x*x for row in block for x in row) + 2*abs(
            block[0][0]*block[1][1]-block[0][1]*block[1][0])
        check(nuclear2 <= cost*size)
        check(nuclear2 <= cost*len(active))
        if width and d > width:
            check(not lower and nuclear2 <= cost*rank)
        for i, k in product(range(2), repeat=2):
            directed[i][k] += sign*block[i][k]
        trace += sign*cost
    check(directed == difference)
    check(trace == rank-compressed[0][0]-compressed[1][1])


for seed in range(3):
    reflection = [((seed+1)*i*i+3*i+seed) % 11-5 for i in range(8)]
    for t in (2, 3, 5):
        for width in (0, 1, t):
            values = [1, t, t+width, 4*t+1]
            free = [-v for v in values]+values
            for pair in ((0, 0), (0, t), (t, t+1), (-t-1, t+width),
                         (-t-width, 2*t+1), (4*t, -t)):
                for test in ((abs,) if width == 0 else (abs, int, int.__neg__)):
                    check_leakage(reflection, free, pair, t, width, test)

# The tail from the square-root rank gain is summable independently
# of the last band.  Use the rational majorant in pairs of bands.
for last in range(32):
    check(sum(Q(1, 2**j) for j in range(last+1)) <= 2)
    for width in (1, 2, 3, 13, 35):
        first = width.bit_length()
        tail = Q(0)
        for j in range(first, last+1):
            bound = Q(1, 2**((j-first)//2))
            check(bound**2 >= Q(width, 2**j))
            tail += bound
        check(tail <= 4)

# Realification of the two-dimensional complex quaternion block.
# The trace of a realified projection is twice its complex rank.
for a, b, c, d in product(range(-2, 3), repeat=4):
    q = [[a, -b, -c, -d], [b, a, -d, c], [c, d, a, -b], [d, -c, b, a]]
    n = a*a+b*b+c*c+d*d
    # Integer stereographic parametrization gives radius n+1.
    A = [[(1-n)*int(i == j) for j in range(4)]+[2*v for v in q[i]]
         for i in range(4)]
    A += [[2*v for v in row]+[(n-1)*int(i == j) for j in range(4)]
          for i, row in enumerate(columns(q))]
    eye = [[int(i == j) for j in range(8)] for i in range(8)]
    check(mul(A, A) == [[(1+n)**2*x for x in row] for row in eye])
    for sign in (-1, 1):
        twice = [[(1+n)*eye[i][j]+sign*A[i][j] for j in range(8)]
                 for i in range(8)]
        check(mul(twice, twice) == [[2*(1+n)*x for x in row] for row in twice])
        check(3*sum(twice[i][i] for i in range(8)) == 6*4*(1+n))

# Thermal momentum grid in half-cell units.  The circumradius in
# four dimensions is two.  Test radial upper and lower cube bounds.
for side in (4, 6, 8):
    grid = range(-side, side, 2)
    cells = set()
    for a, b, c, d in product(grid, repeat=4):
        center = (a, b, c, d+1)
        cells.add(center)
        n = sum(v*v for v in center)
        check(n > 0 and center[-1] % 2 == 1)
        for offset in product((-1, 1), repeat=4):
            m = sum((u+v)**2 for u, v in zip(center, offset))
            check((m-n-4)**2 <= 16*n)
            check(abs(isqrt(m)-isqrt(n)) <= 2)
    check(len(cells) == side**4)

print(f"Overlap spectral windows: {checks} exact checks passed")
