"""Exact tests of the isolated segment, smallest ternary cube and Ward powers."""
from collections import Counter
from fractions import Fraction as Q
from itertools import product
from math import isqrt
from random import Random

counts = Counter()


def check(kind, condition):
    if not condition:
        raise AssertionError(kind)
    counts[kind] += 1


def path(y, b):
    v = [0]*3
    d = b//3
    while d:
        for i in range(3):
            n = d*((y[i]//d) % 3)
            if n:
                yield tuple(v), i, n
                v[i] += n
        d //= 3
    check("endpoint", tuple(v) == y)


def choice(y, b, H, scale=64):
    d = 1
    while d <= b:
        if sum(int(x % d >= scale*H) for x in y) >= 2:
            return d, True
        d *= 3
    return b, False


def exhaustive():
    # Reduced threshold only for the partition and the exact counts.
    for b in (1, 3, 9, 27):
        for h in (1, 2, 4, 8):
            chosen = Counter()
            for y in product(range(b), repeat=3):
                d, ok = choice(y, b, h, 1)
                chosen[d] += 1
                if d > 1:
                    check("previous size failed", sum(i % (d//3) >= h for i in y) < 2)
                if ok:
                    check("valid suffix", sum(i % d >= h for i in y) >= 2)
                else:
                    check("all near", d == b)
            for d, n in chosen.items():
                check("fraction", n*d*d <= 27*b**3*h*h)
                u = min(h, d)
                # The exact number failing in one d-cube is u^3 + 3u^2(d-u).
                fail = u**3+3*u*u*(d-u)
                previous = d//3
                v = min(h, previous)
                last = 27*(v**3+3*v*v*(previous-v)) if previous else 1
                check("exact choice law", n == (b//d)**3*(last-(fail if d != b else 0)))
    for b in (9, 27):
        uses = {}
        for y in product(range(b), repeat=3):
            for w, i, n in path(y, b):
                for j in range(n):
                    v = tuple(w[k]+j*(k == i) for k in range(3))
                    uses.setdefault((v, i), []).append(y)
        for d in (3, 9):
            for (v, i), ends in uses.items():
                if sum(x % d > 0 for x in v) >= 2:
                    check("exclusive bonds", all(tuple(x//d for x in y) ==
                                                  tuple(x//d for x in v) for y in ends))


def segment():
    rng = Random(270)
    for H in (1, 2, 3, 4, 7, 9, 19, 48, 81, 101, 729, 1501, 4097):
        b = 1
        while b <= 80*H:
            b *= 3
        for side in (b, 3*b, 81*b):
            fixed = [(64*H, 64*H, 0), (side-1,)*3, (0, 64*H, 64*H)]
            for y in fixed+[tuple(rng.randrange(side) for _ in range(3)) for _ in range(512)]:
                d, ok = choice(y, side, H)
                if not ok:
                    check("fallback", d == side)
                    continue
                length = removed = largest = 0
                for v, i, n in path(y, side):
                    before = sum(y)-sum(v)
                    offset, stop = max(0, before-32*H), min(n, before-4*H)
                    if offset >= stop:
                        continue
                    size = stop-offset
                    length += size
                    if size < H:
                        removed += size
                    largest = max(largest, size)
                    for s in (offset, (offset+stop)//2, stop):
                        z = tuple(x+s*(k == i) for k, x in enumerate(v))
                        check("inside parent", all(x//d == t//d for x, t in zip(z, y)))
                        check("outside grid lines", sum(x % d > 0 for x in z) >= 2)
                        check("torus buffer", 4*H <= sum(min(t-x, side-(t-x))
                                                         for x, t in zip(z, y)) <= 32*H)
                check("total", length == 28*H)
                check("short expense", removed < 11*H)
                check("straight", largest >= H)


def powers():
    check("physical exponent", Q(-1, 2)+Q(3, 2)+5-3-3-1 == -1)
    for j in range(1, 29):
        for h in (1, 2, 3, 4, 9, 11, 64, 125, 400, 1501):
            # Upper bound each irrational square root by an exact integer majorant.
            near = sum(Q(d*(1+isqrt(d)))*min(1, Q(h*h, d*d))
                       for d in (3**i for i in range(j+1)))
            check("summed row norm", near**2 <= 144*h**3)
        for k in range(1, 16):
            a = Q(1, 36*3**j)
            c = Q(1, 4*k)
            for s in (0, j, k*j, (k+1)*j):
                N = 3**s/a
                check("log conversion", (a**-1)**k/N == 36**(k-1)*Q(3)**((k-1)*j-s))
                if 4*c*(j+s) > j:
                    check("joint threshold", (k-1)*j-s < 0)
    for f in range(2, 35):
        check("polynomial power", f*(f*f)**3 == f**7)


if __name__ == "__main__":
    exhaustive()
    segment()
    powers()
    print(dict(counts))
    print("PASS", sum(counts.values()), "exact assertions")
