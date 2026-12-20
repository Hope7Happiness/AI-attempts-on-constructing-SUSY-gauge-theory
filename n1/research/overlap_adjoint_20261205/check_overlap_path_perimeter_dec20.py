"""Exact combinatorial and SU(2) tests for overlap_path_perimeter_dec20."""
from collections import Counter, defaultdict
from fractions import Fraction as F
from itertools import product
from math import isqrt
from pathlib import Path
from runpy import run_path

ref = run_path(str(Path(__file__).with_name("check_overlap_reflected_pressure_dec16.py")))
mul, inv, quat, one = (ref[k] for k in ("mul", "inv", "quat", "ONE"))
counts = Counter()


def check(key, ok):
    if not ok:
        raise AssertionError(key)
    counts[key] += 1


def walk(loc, runs):
    bonds = []
    for axis, length in runs:
        for _ in range(abs(length)):
            new = list(loc)
            new[axis] += 1 if length > 0 else -1
            new = tuple(new)
            bonds.append((min(loc, new), axis, length > 0))
            loc = new
    return bonds, loc


def reverse(runs):
    return [(a, -l) for a, l in runs[::-1]]


def value(bonds):
    v = one
    for (x, y, z), a, sign in bonds:
        q = quat(5*x+31*y+11*z+3*a)
        v = mul(v, q if sign else inv(q))
    return v


def norm2(q):
    return sum(x*x for x in q)


def chord2(u, v):
    return norm2(tuple(a-b for a, b in zip(u, v)))


def swap(loc, runs, idx):
    start = walk(loc, runs[:idx])[1]
    old = runs[idx:idx+2]
    fresh = old[::-1]
    a, x = walk(start, old)
    b, y = walk(start, fresh)
    check("endpoint", x == y)
    loop = walk(start, old+reverse(fresh))
    check("swap", loop[1] == start and chord2(value(a), value(b)) == chord2(one, value(loop[0])))
    runs[idx:idx+2] = fresh


def sorting(d, left, right, j, k, r):
    for endpoint, piece in ((0, left), (d, right)):
        order = {1: 0, 2: 1, 0: 2}
        runs = [(a, l) for a, l in piece if l]
        old = walk((endpoint, 0, 0), runs)[1]
        swaps = 0
        for end in range(len(runs)-1, 0, -1):
            for idx in range(end):
                if order[runs[idx][0]] > order[runs[idx+1][0]]:
                    swap((endpoint, 0, 0), runs, idx)
                    swaps += 1
        check("swaps", swaps <= 9*(r.bit_length()-1)**2)
        check("connector", walk((endpoint, 0, 0), runs) ==
              walk((endpoint, 0, 0), [(1, j), (2, k), (0, old[0]-endpoint)]))
    loc = (0, 0, 0)
    runs = [(1, j), (2, k), (0, d), (2, -k), (1, -j)]
    swap(loc, runs, 1)
    swap(loc, runs, 0)
    check("return", value(walk(loc, runs)[0]) == value(walk(loc, [(0, d)])[0]))


def fans():
    for d in (16, 19, 23, 31, 63, 64, 69, 81):
        r = 1 << (isqrt(d).bit_length()-1)
        m = r**3
        hist = Counter()
        records = defaultdict(Counter)
        allsets = []
        for i, j, k in product(range(r), repeat=3):
            left = []
            for level in range(1, r.bit_length()):
                s = 1 << level
                for a, h in enumerate((i, j, k)):
                    left.append((a, s*h//r-(s//2)*h//r))
            right = [(a, l if a else -l) for a, l in left]
            middle = [(0, d-2*i)]
            bonds, last = walk((0, 0, 0), left+middle+reverse(right))
            edges = {(x, a) for x, a, _ in bonds}
            check("simple", last == (d, 0, 0) and len(edges) == len(bonds) == d+2*j+2*k)
            check("padding", all(0 <= x <= d and max(y, z) < r
                                 and min(y, z) >= 0 for (x, y, z), _ in edges))
            hist.update(edges)
            allsets.append(edges)
            for n, (a, l) in enumerate(left):
                origin = walk((0, 0, 0), left[:n])[1]
                records[n].update((x, b) for x, b, _ in walk(origin, [(a, l)])[0])
            records[-1].update((x, b) for x, b, _ in walk((i, j, k), middle)[0])
            if i in (0, r-1) and j in (1, r-1) and k in (0, r-1) and d in (16, 64):
                sorting(d, left, right, j, k, r)
        for n, h in records.items():
            s = 1 << (1+n//3) if n >= 0 else r
            check("peak", max(h.values(), default=0)*s*s <= (4 if n >= 0 else 1)*m)
            check("length", sum(h.values()) <= (s if n >= 0 else d)*m)
        h2 = sum(v*v for v in hist.values())
        check("common", h2 == sum(len(a & b) for a in allsets for b in allsets))
        check("energy", h2 <= 64*m*m)


def recursion():
    for d in list(range(16, 6000))+[2**i-1 for i in range(20, 101, 4)]:
        s = 1 << (isqrt(d).bit_length()-1)
        check("two_steps", 2*s <= d and s*s <= d < 4*s*s)
        for l in (d, 2*d+1, d*d):
            check("ratio", F(d, l)*F(s, d) == F(s, l) and F(s, l)**2 <= F(1, d))


if __name__ == "__main__":
    fans()
    recursion()
    print(dict(sorted(counts.items())), "total", sum(counts.values()))
