"""Finite tests of both orders of one Wilson equation contact."""
from collections import Counter
from fractions import Fraction as F
from itertools import product
from random import Random

checks = Counter()


def check(label, value):
    if not value:
        raise AssertionError(label)
    checks[label] += 1


def moves(side, site):
    pos = [0]*3
    place = side//3
    while place:
        for axis in range(3):
            steps = (site[axis]//place % 3)*place
            if steps:
                yield tuple(pos), axis, steps
                pos[axis] += steps
        place //= 3


def terminal(side, site, offset, H):
    end = sum(site)
    for start, axis, steps in moves(side, site):
        lo = max(0, end-80*H-sum(start))
        hi = min(steps, end-10*H-sum(start))
        u = lo+(-(start[axis]+lo+offset[axis])) % H
        if u+H <= hi:
            return tuple(v+(axis == i)*u for i, v in enumerate(start)), axis
    raise AssertionError("terminal block")


def geometry():
    rng = Random(21127020)
    for H in (1, 3, 9, 27, 81):
        for _ in range(2100):
            d = H*3**rng.randrange(7, 11)
            y = tuple(rng.randrange(d) for _ in range(3))
            offset = tuple(rng.randrange(3*d) for _ in range(3))
            if sum(u >= 1024*H for u in y) < 2:
                continue
            z, axis = terminal(d, y, offset, H)
            check("aligned", (z[axis]+offset[axis]) % H == 0)
            check("two residues", sum(u > 0 for u in z) >= 2)
            for delta in (0, H):
                diff = [y[i]-z[i]-delta*(axis == i) for i in range(3)]
                check("positive suffix", min(diff) >= 0 and 10*H <= sum(diff) <= 80*H)
                check("periodic margin", sum(min(t, d-t) for t in diff) >= 10*H)
            # Draw full-cube paths ending outside the lower d-subcube.
            for k in range(3):
                x = tuple(rng.randrange(d)+d*(i == k) for i in range(3))
                for v, j, n in moves(3*d, x):
                    if j != axis or any(v[i] != z[i] for i in range(3) if i != j):
                        continue
                    check("no exterior overlap", z[j]+H <= v[j] or v[j]+n <= z[j])
    for d in (3, 9, 27):
        for cut in range(1, d+1):
            count = sum(sum(i >= cut for i in v) < 2 for v in product(range(d), repeat=3))
            check("exceptional fraction", count == cut**3+3*(d-cut)*cut**2 <= 3*d*cut**2)


def mul(a, b):
    return [[sum(u*v for u, v in zip(r, c)) for c in zip(*b)] for r in a]


def transpose(a):
    return list(map(list, zip(*a)))


def adjunction():
    # Real finite model. A skew derivative delta acts on central coordinates.
    delta = [[0, -1, 2], [1, 0, 3], [-2, -3, 0]]
    for x, y, z in product(range(-3, 4), repeat=3):
        m = [[x, 0, 0], [0, y, 0], [0, 0, z]]
        q = [[2, x, 0], [0, -1, y], [z, 1, 3]]
        b = mul(transpose(q), m)
        op = mul(m, mul(q, delta))
        db, bd = mul(delta, b), mul(b, delta)
        comm = [[i-j for i, j in zip(row, col)] for row, col in zip(db, bd)]
        moved = [[-i-j for i, j in zip(row, col)] for row, col in zip(comm, bd)]
        check("ordered adjoint and product rule", moved == transpose(op))
        g = [[1, 2], [2, -3], [-2, 1]]
        check("rectangular lift", transpose(mul(transpose(g), mul(op, g))) ==
              mul(transpose(g), mul(moved, g)))
    for size in range(2, 12):
        fibers = [1+(k*k+size) % 7 for k in range(size)]
        for pattern in product((0, 1), repeat=size):
            weight = sum(u*v for u, v in zip(fibers, pattern))
            check("arbitrary left length", weight <= max(fibers)*sum(pattern))
    for q in range(4, 101):
        for left in range(q+1, 2*q):
            for diff in range(0, q//4+1):
                check("necessary remote count", 2*(left-diff-q//4) > q)


def powers():
    for N in range(8, 241):
        for w in (1, 2):
            for adjoint in (False, True):
                u = N-2*w if adjoint else N-2
                alpha = F(u, N-1)
                p = (1-alpha)/(2*N)+alpha/2
                outer = F(1+2*(w-1)*adjoint, 2*N)
                check("endpoint interpolation", 0 < alpha <= 1 and p == F(1+u, 2*N))
                check("two orders", p+outer == F(1, 2))
                check("error order", F(w, N)+F(N-2*w, 2*N) == F(1, 2))
    for steps in range(1, 7):
        p = F(0)
        for _ in range(steps):
            p = (1+p)/2
        check("Cauchy power", p == 1-F(1, 2**steps))
    for mesh in (F(1), F(1, 2)):  # power of N^-1 in a
        for eps in (F(1, 32), F(1, 16)):
            gains = (3*mesh/4, mesh, mesh/4, F(7, 16), (1-mesh/2)*F(7, 16))
            check("five positive gains", min(gains)-eps > 0)


if __name__ == "__main__":
    geometry()
    adjunction()
    powers()
    for name, count in sorted(checks.items()):
        print(f"{name}: {count}")
    print(f"PASS {sum(checks.values())} exact assertions")
