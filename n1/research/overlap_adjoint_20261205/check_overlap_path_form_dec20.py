"""Finite identities for the weighted estimate. No spectral sampling."""
from collections import Counter
from fractions import Fraction as F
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


def means():
    for n in (5, 9, 16, 21):
        a = [F(1-3*i+2*i*i, n*n) for i in range(n)]
        w = [F(2*i-3, n) for i in range(n)]

        def shift(v, h, seam):
            return [v[(i+h) % n]*(seam if ((i+h)//n) % 2 else 1) for i in range(n)]

        def op(h, v):
            return [x*sum(a[(i+j) % n] for j in range(h))/h for i, x in enumerate(v)]

        for seam in (-1, 1):
            for h in range(1, n):
                check("unitary", shift(shift(w, h, seam), -h, seam) == w)
                b = shift(op(h, shift(w, -h, seam)), h, seam)
                check("means", [2*x-y for x, y in zip(op(2*h, w), op(h, w))] == b)


def sub(x, y):
    return tuple(u-v for u, v in zip(x, y))


def adjoint():
    # Coefficient of t in (1+tX) q (1-tX) and reverse, also with the shifted base.
    for n in (5, 8, 13):
        x = [(0, F(i-3, 7), F(i*i-1, 4), F(i, 9)) for i in range(n)]
        q = [(0,)+quat(i+7)[1:] for i in range(n)]
        for direction in (-1, 1):
            for i in range(n):
                j = (i+direction) % n
                v = q[j]
                y = x[i] if direction > 0 else inv(x[j])
                forward = sub(mul(y, v), mul(v, y))
                h = x[(i+(direction-1)//2) % n]
                check("adjoint", forward == tuple(direction*z for z in sub(mul(h, v), mul(v, h))))
                check("base", y == (x[i] if direction > 0 else inv(x[(i-1) % n])))


def bands():
    for r in list(range(1, 130))+[3**i for i in range(1, 14)]:
        b = [F(1 << j, r) for j in range((8*r).bit_length())]
        check("reciprocal", sum(1/u for u in b) <= 2*r)
        check("blocks", sum(1/u for u in b)**2 <= 4*r*r)
        check("triangle", sum((len(b)-i)/u for i, u in enumerate(b)) <= 2*r*len(b))
        for u in b:
            h = 1
            previous = []
            while 2*h <= r and h*u < 1:
                previous.append(h)
                h *= 2
            check("last", 1 <= h <= r and h*u >= F(1, 2))
            check("constant", sum(previous)*u <= 2)
            # Upper-round sqrt lengths by dyadic rationals before summing.
            s = sum(isqrt(t << 32)+1 for t in previous)
            check("root", s*s*u <= 36*(1 << 32))


def blocks():
    for r in (1, 3, 9, 27, 81):
        for i in range(1, 121):
            p = F(i, 60)
            v = p+F(1, r)
            for t in (F(0), F(1, r), F(i, 241), F(i, 250)):
                if p > max(F(1, r), 4*t):
                    check("gap", p/v-F(1, 32) >= F(15, 32) and v*F(15, 32) > t)
                if p <= F(1, r):
                    check("low", v <= F(2, r))
                for sign in (1, -1):
                    # Exact scalar version of the lower bound on the compressed high part.
                    if p >= F(1, r):
                        check("high", abs(sign*p/v+F(1, 32)) >= F(15, 32))
    for j in range(10):
        a = F(1, 1 << j)
        for k in range(10):
            b = F(1, 1 << k)
            check("square", (a+b)**2 <= 2*(a*a+b*b))


if __name__ == "__main__":
    means()
    adjoint()
    bands()
    blocks()
    print(dict(sorted(counts.items())), "total", sum(counts.values()))
