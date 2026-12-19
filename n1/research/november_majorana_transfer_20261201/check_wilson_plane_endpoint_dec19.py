"""Finite checks only. The pressure and restoration estimates are analytic."""
from collections import Counter, defaultdict
from fractions import Fraction as F
from itertools import product
from pathlib import Path
from runpy import run_path

lib = run_path(str(Path(__file__).with_name("check_wilson_plane_form_dec19.py")))
children, anchors = (lib[x] for x in ("children", "anchors"))
counts = Counter()


def check(label, proposition):
    if not proposition:
        raise AssertionError(label)
    counts[label] += 1


def classes():
    # Different final top lengths, mirror on a sublist, then grid subdivision.
    for w, h, s in product((8, 9, 10, 13), (8, 11, 13), (2, 3, 4)):
        def partition(n):
            return [(i*s, s if i+1 < n//s else n-i*s) for i in range(n//s)]
        level = [(i, j, d, e) for (i, d), (j, e)
                 in product(partition(w), partition(h))]
        while level:
            old = [x for box in level for x in anchors(box)]
            check("tree level", len(set(old)) == len(old))
            for offset in range(w):
                # A face on the mirror is cut out. The two interiors are disjoint.
                keep = [box for box in level if box[0]+box[2] <= offset]
                faces = [x for box in keep for x in anchors(box)]
                copies = faces + [(2*offset-1-i, j) for i, j in faces]
                check("interior", len(copies) == len(set(copies)))
                small = defaultdict(list)
                for i, j in copies:
                    small[i//4, j//4].append((i, j))
                check("assigned", sum(map(len, small.values())) == len(copies))
                check("shared links", all(len(v) <= 16 for v in small.values()))
            level = [c for b in level if b[2]*b[3] > 1 for c in children(b)]
    for n, d in product((2, 4, 6, 8), range(1, 9)):
        for parity in (0, 1):
            wall = [j % (n*d) for i in range(parity, n, 2)
                    for j in range(i*d, (i+1)*d+1)]
            check("closed parity", len(set(wall)) == len(wall))


def exponents():
    for b, l in ((-1, 6), (F(-1, 2), 0)):
        def power(i, j, k):
            return i+k*b, j+k*l
        check("s/r", power(F(-1, 2), 1, F(-1, 2)) < (0, 0))
        check("rectangle", power(-1, 5, -1) < (0, 0))
        check("energy", power(-1, 5, -1) < (0, 0))
        check("scalar", power(-1, 6, -1) <= (0, 0))
        check("phase", power(-1, 6, -1) <= (0, 0))
        check("clip", power(-1-F(221, 220), 3, -2) < (0, 0))
        check("pressure 1", power(-3, 12, -3) <= (0, -6))
        check("pressure 2", power(-4, 21, -4) <= (0, -3))
        check("spectral loss", power(-2, 16, -2) <= (0, 4))
    for l in range(2, 33):
        beta = l**60
        for k in (1, 2, 32, 100):
            u = F(k*l**6, beta)
            v = F(l**4, l**30)
            q0 = F(l**2, l**30)
            check("compression", l**4*(v+q0) <= 2*l**4*v)
            check("low trace", l**8*v*v/beta == v**4)
            check("phase constant", (l**3/u)/F(beta, l**3) == F(1, k))
            check("gap cost", v**4/u**2 == F(l**4, k*k))
            for a in (1, 4, 15):
                threshold = F(2*a*l, l**30)
                s = F(a*l, l**30*u)
                check("curvature constant", threshold**2*l**4/u == F(4*a*a, k))
                check("short pressure", s**4*(u*l**8/beta+F(l**17, beta**2)) ==
                      a**4*(F(1, k**3*l**6)+F(1, k**4*l**3)))


def lengths():
    # Each step is a residual or a last inverse, the final one an inverse.
    for s in (1, 2, 3):
        steps = [(True, dx) for dx in (-s-1, -1, 1, s+1)]
        ends = [(False, dx) for dx in (-s, 0, s)]
        for q in range(5):
            for word in product(*(q*[steps+ends]+[ends])):
                x = sum(dx for _, dx in word)
                if x <= 0:
                    continue
                v = 0
                levels = set(range(s+1, x+1, s+1))
                first = {}
                residuals = set()
                charged = set()
                for i, (residual, dx) in enumerate(word):
                    if residual:
                        residuals.add(i)
                    for value in sorted(levels):
                        if v < value <= v+dx:
                            first[value] = i
                            levels.remove(value)
                            check("level", value-s-1 <= v < value)
                    v += dx
                check("covered", not levels and len(first) == len(set(first.values())))
                charged |= residuals.intersection(first.values())
                charged.update(sorted(residuals-charged)[:2])
                charged.update(i for i, (r, _) in enumerate(word[:-1]) if not r)
                check("length", len(charged)*(s+1)+abs(word[-1][1]) >= x)
                check("extra", len(charged.intersection(residuals)-set(first.values())) <= 2)


def sectors():
    for i, j in product(range(3, 80), range(8)):
        x = F(1, i+1)
        thermal = 1-F(j, 7)*x
        periodic = 1-x
        odd = (1-periodic/thermal)/2
        check("parity", 0 <= 2*odd <= x/(1-x))
        check("balance", odd/(1-odd) <= x/(2-3*x) <= x)
    for i in range(3, 501):
        xi = F(1, i)
        tau = 1-8*xi/16
        check("spare", tau-1+xi == xi/2)
        check("rate", 2*(1-F(1, 4))*F(1, 2)*F(1, 3) == F(1, 4))
        check("short zero", 2*(1-xi)*F(21, 2)/3 == 7*(1-xi))


if __name__ == "__main__":
    classes()
    exponents()
    lengths()
    sectors()
    print(dict(counts))
    print(sum(counts.values()), "exact assertions passed")
