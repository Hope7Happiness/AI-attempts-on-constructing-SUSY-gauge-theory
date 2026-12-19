"""Finite identities for the corner frame and low Schur block, no gauge quadrature."""
from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import prod
from pathlib import Path
from runpy import run_path

ref = run_path(str(Path(__file__).with_name("check_overlap_reflected_pressure_dec16.py")))
mul, inv, quat, one = (ref[k] for k in ("mul", "inv", "quat", "ONE"))
counts = Counter()


def check(key, truth):
    if not truth:
        raise AssertionError(key)
    counts[key] += 1


def chain(x, z, r, local):
    d = 1 << ((r-1).bit_length() if local else r.bit_length()-1)
    out = []
    for i in range(d.bit_length()):
        y = x-(x-z) % (1 << i)
        out.append(max(0, min(r, y)) if local else y)
    return out+[0 if local else (out[-1]//r)*r]


def offsets():
    for r in (1, 3, 9, 27, 81):
        for local in (True, False):
            n = 6*r
            d = 1 << ((r-1).bit_length() if local else r.bit_length()-1)
            for x in (range(r) if local else range(-r, 2*r)):
                meeting = Counter()
                endpoints = set()
                for z in range(d):
                    a = chain(x, z, r, local)
                    b = chain(x+1, z, r, local)
                    if not local:
                        check("period", [v+n for v in a] == chain(x+n, z+n, r, local))
                    else:
                        check("clamped", all(0 <= v <= r for v in a+b))
                    endpoints.add(a[-1])
                    k = next((i for i, (u, v) in enumerate(zip(a[:-1], b[:-1]))
                              if u == v), -1)
                    meeting[k] += 1
                    if k >= 0:
                        check("tail", a[k:] == b[k:])
                        check("prefix", max(abs(v-x) for v in a[:k+1]+b[:k+1])
                              <= (1 << k)+1)
                check("coarse", max(endpoints)-min(endpoints) <= r)
                check("miss", meeting[-1] <= 1)
                for k in range(1, d.bit_length()):
                    check("first", meeting[k]*(1 << k) <= 2*d)


def words():
    def walk(x, y):
        out = []
        for i in range(2):
            while x[i] != y[i]:
                step = 1 if x[i] < y[i] else -1
                z = tuple(v+step*(i == j) for j, v in enumerate(x))
                out.append((min(x, z), i, step))
                x = z
        return out

    def hol(word, rotate=False):
        h = one
        for x, i, sign in word:
            a = quat(3*x[0]+19*x[1]+i)
            if rotate:
                a = mul(mul(quat(x[0]+4*x[1]), a), inv(quat(x[0]+4*x[1]+1+3*i)))
            h = mul(h, a if sign == 1 else inv(a))
        return h

    for r in (3, 9):
        for x, z in product(((0, 0), (-1, 3), (5, 8)), product(range(4), repeat=2)):
            sites = list(zip(*(chain(v, w, r, False) for v, w in zip(x, z))))
            path = sum((walk(a, b) for a, b in zip(sites, sites[1:])), [])
            y = sites[-1]
            check("endpoint", hol(path, True) ==
                  mul(mul(quat(x[0]+4*x[1]), hol(path)), inv(quat(y[0]+4*y[1]))))
            check("reversal", hol([(v, i, -s) for v, i, s in path[::-1]]) ==
                  inv(hol(path)))
    for r in (1, 2, 3):
        # All straight coarse edges in the closed four-cube repeated twice per axis.
        use = Counter()
        for cell in product((0, 1), repeat=4):
            faces = set()
            for corner in product((0, 1), repeat=4):
                for i in range(4):
                    if corner[i]:
                        continue
                    start = tuple((a+b)*r % (2*r) for a, b in zip(cell, corner))
                    faces.add((start, i))
                    use[start, i] += 1
            check("edges", len(faces) == 32)
        check("shared", len(use) == 64 and set(use.values()) == {8})


def blocks():
    def mm(x, y):
        return tuple(tuple(sum(v*w for v, w in zip(a, b)) for b in zip(*y))
                     for a in x)

    for a, b, c, d in product(range(-5, 6), range(-1, 2),
                              range(-1, 2), (-7, -3, 3, 9)):
        s = a-F(b*c, d)
        x = ((1, F(b, d)), (0, 1))
        y = ((1, 0), (F(c, d), 1))
        check("Schur", mm(mm(x, ((s, 0), (0, d))), y) == ((a, b), (c, d)))
        check("zero", (s == 0) == (a*d == b*c))
        check("norm", abs(s) <= 6)
    for n in range(5):
        for slots in product((F(1, 100), F(1, 4), 2, 6), repeat=n):
            for u in (F(1, 20), F(1, 2), 1):
                vals = sorted(slots+(3, 9))
                ratio = prod(max(1, F(16, 9)*u/x) for x in vals)
                check("floor", ratio <= prod(F(6)/x for x in slots))
    for ell in range(2, 64):
        beta = ell**24
        d = F(ell**4, ell**12)
        r = 1
        while 3*r*d <= 1:
            r *= 3
        check("price", F(1, r**4) <= 81*F(ell**16, beta**2))
        check("disk", d**4*ell == F(ell**17, beta**2))
        check("Jacobian", r <= beta and F(r, beta**6) <= F(1, beta**5))


if __name__ == "__main__":
    offsets()
    words()
    blocks()
    print(dict(counts))
    print(sum(counts.values()), "exact assertions passed")
