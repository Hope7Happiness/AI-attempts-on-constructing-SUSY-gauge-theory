"""Finite combinatorics behind the translated perimeter estimates."""
from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import isqrt, prod

counts = Counter()


def check(key, ok):
    if not ok:
        raise AssertionError(key)
    counts[key] += 1


def support():
    for l in range(1, 102):
        n = 4*l+4
        h = isqrt(l)
        lengths = (l+1, l+1, h+1, h+1)
        count = prod(len({(i-j) % n for i in range(m) for j in range(m)}) for m in lengths)
        check("difference", count == prod(2*m-1 for m in lengths))
        check("cubic", count <= 81*l**3)
        for x in range(n):
            used = {(x+k) % n for k in range(l)}
            check("gap", 0 not in used or n//2 not in used)
    for n in (8, 9):
        size = (3, 2, 2, 1)
        box = set(product(*(range(m) for m in size)))
        differences = {tuple((x-y) % n for x, y in zip(a, b)) for a in box for b in box}
        colors = {}
        for x in product(range(n), repeat=4):
            bad = {colors[y] for z in differences if (y := tuple((i+j) % n for i, j in zip(x, z))) in colors}
            c = next(i for i in range(len(differences)) if i not in bad)
            colors[x] = c
        check("colors", len(set(colors.values())) <= len(differences))
        occupancy = set()
        for x, c in colors.items():
            for offset in box:
                site = tuple((i+j) % n for i, j in zip(x, offset))
                if (site, c) in occupancy:
                    raise AssertionError("collision")
                occupancy.add((site, c))
        check("disjoint", len(occupancy) == n**4*len(box))


def thresholds():
    for a, u, v in product(range(15), range(12), range(12)):
        for t in (F(0), F(1, 3), F(4, 5), F(1)):
            y = t*u+(1-t)*v
            x = F(2, 3)*y
            right = 2*(t*max(0, u-F(a, 2))+(1-t)*max(0, v-F(a, 2)))
            check("jensen", x*(x >= a) <= 2*max(0, x-F(a, 2)) <= right)
    for x in range(81):
        v = F(x, 40)
        check("fourth", v**4 <= 4*v*v)


def slots():
    for u in (F(1, 9), F(1, 4)):
        for s in product((0, u/2, u, F(1, 2), 1), repeat=3):
            clip = prod(max(u, v) for v in s)
            for k in range(4):
                drop = prod(sorted(s)[k:])
                check("delete", u**k*drop <= clip)
                for b in (F(0), F(1, 8), F(1)):
                    for mask in product((False, True), repeat=3):
                        if sum(mask) == k:
                            actual = prod(x+b*i for x, i in zip(s, mask))
                            check("update", actual <= (1+b)**k*drop)


if __name__ == "__main__":
    support()
    thresholds()
    slots()
    print(dict(sorted(counts.items())), "total", sum(counts.values()))
