"""Finite frame identities at all segment lengths. No probability integration."""
from collections import Counter
from fractions import Fraction as F
from math import prod
from pathlib import Path
from runpy import run_path

ref = run_path(str(Path(__file__).with_name("check_overlap_corner_frames_dec19.py")))
chain, mul, quat, one = (ref[k] for k in ("chain", "mul", "quat", "one"))
counts = Counter()


def check(key, ok):
    if not ok:
        raise AssertionError(key)
    counts[key] += 1


def segments():
    for r in (1, 2, 3, 5, 9, 16, 27, 40):
        n = 6*r
        for local in (False, True):
            d = 1 << ((r-1).bit_length() if local else r.bit_length()-1)
            for x in (range(r) if local else (-n, -r-1, -1, 0, r-1, n-2)):
                a = [chain(x, z, r, local) for z in range(d)]
                if not local:
                    check("lift", sorted(tuple(y+n for y in w) for w in a) ==
                          sorted(tuple(chain(x+n, z, r, False)) for z in range(d)))
                for h in range(1, (r-x if local else r)+1):
                    cnt = Counter()
                    for z in range(d):
                        b = chain(x+h, z, r, local)
                        k = next((k for k in range(1, d.bit_length())
                                  if (x-z)//(1 << k) == (x+h-z)//(1 << k)), None)
                        cnt[k] += 1
                        if k is not None:
                            check("tail", a[z][k:] == b[k:] and h < 1 << k)
                        check("coarse", abs(a[z][-1]-b[-1]) <= 2*r)
                        if local:
                            check("clamped", all(0 <= v <= r for v in a[z]+b))
                            check("descending", all(t == sorted(t, reverse=True) for t in (a[z], b)))
                    check("miss", cnt[None] == min(d, h))
                    for k in range(1, d.bit_length()):
                        s = 1 << k
                        check("split", cnt[k]*s <= 2*h*d)


def plus(u, v):
    return tuple(x+y for x, y in zip(u, v))


def diff(u, v):
    return tuple(x-y for x, y in zip(u, v))


def ordered():
    def split(seq, depth):
        if len(seq) == 1:
            return seq[0], (0, 0, 0, 0)
        levels[depth] += len(seq)
        j = len(seq)//2
        p, a = split(seq[:j], depth+1)
        q, b = split(seq[j:], depth+1)
        cross = mul(diff(p, one), diff(q, one))
        check("product", diff(mul(p, q), one) == plus(plus(diff(p, one), diff(q, one)), cross))
        return mul(p, q), plus(plus(a, b), cross)

    for h in range(1, 45):
        seq = [quat(7*i+3) for i in range(h)]
        levels = Counter()
        p, rest = split(seq, 0)
        total = (0, 0, 0, 0)
        for q in seq:
            total = plus(total, diff(q, one))
        check("ordered", diff(p, one) == plus(total, rest))
        check("length", all(v <= h for v in levels.values()) and len(levels) == (h-1).bit_length())


def bounds():
    for j in range(2, 65):
        u = F(1, j)
        majorant = sum(u**i/i for i in range(2, 11))+u**11/(11*(1-u))
        check("series", majorant <= u*u)
        check("haar", prod([u**3]*16) == (u*u)**24)
        for t in range(1, 6):
            n = 32*(3**(j+t))
            r = 3**j
            check("slabs", n % (2*r) == 0 and (n//r)**4*r**4 == n**4)


if __name__ == "__main__":
    segments()
    ordered()
    bounds()
    print(dict(sorted(counts.items())), "total", sum(counts.values()))
