"""Rational tests of overlap_row_band_dec21. No gauge sampling."""

from collections import Counter
from fractions import Fraction as F
from itertools import product
from pathlib import Path
from runpy import run_path

p = Path(__file__)
ops = run_path(str(p.with_name("check_overlap_row_resolvent_dec21.py")))
trees = run_path(str(p.with_name("check_overlap_row_spectrum_dec21.py")))
add, sub, scale, mul, tr, unit = (ops[k] for k in ("add", "sub", "scale", "mul", "transpose", "unit"))
hits = Counter()


def check(k, b):
    if not b:
        raise ArithmeticError(k)
    hits[k] += 1


def fourier():
    # chirality diag(1,-1), gamma_1 = sigma_2. Keep the real and
    # imaginary parts of the Fourier coefficient of a single link.
    eye = unit(2)
    gamma = ((1, 0), (0, -1))
    swap = ((0, 1), (1, 0))
    h0 = scale(-1, gamma)
    pi0 = scale(F(1, 2), add(eye, h0))
    for i, j in product(range(1, 22), repeat=2):
        x = F(i, j)
        c = (1-x*x)/(1+x*x)
        u = 2*x/(1+x*x)
        v = (1-c)/2
        check("interior", 0 < v < 1)
        for sign in (-1, 1):
            pair = scale(0, eye)
            for s in (u, -u):
                hp = add(scale(-c, gamma), scale(s, swap))
                pi = scale(F(1, 2), add(eye, hp))
                a = sub(pi, pi0)
                check("square", mul(hp, hp) == eye and mul(a, a) == scale(v, eye))
                test = pi if sign > 0 else sub(eye, pi)
                pair = add(pair, test)
                dre = scale(F(1, 2), sub(scale(c-1, gamma), scale(s, swap)))
                dim = scale(F(-1, 2), add(scale(s, gamma), scale(c+1, swap)))
                check("first variation", sub(scale(1-c, dre), scale(-s, dim)) == sub(h0, hp))
                check("imaginary cancellation", scale(1-c, dim) == scale(s, dre))
                for dh, z in ((dre, c-1), (dim, -s)):
                    check("off diagonal", mul(hp, dh) == scale(-1, mul(dh, h0)))
                    dpi = scale(F(1, 4), sub(dh, mul(hp, mul(dh, h0))))
                    # psi(x)=x*g(x), g(v)=1/v on this band.
                    response = scale(1/v, mul(test, mul(a, dpi)))
                    check("plane response", response == scale(z/(4*v), test))
                check("phase denominator", (c-1)**2 + s*s == 4*v)
            check("opposite modes", pair == sub(eye, scale(sign*c, gamma)))
            check("strict lower", min(pair[0][0], pair[1][1]) == 1-abs(c) > 0)
    cas = scale(0, unit(3))
    for k in range(3):
        a = [[0]*3 for _ in range(3)]
        i, j = (k+1) % 3, (k+2) % 3
        a[i][j], a[j][i] = -2, 2
        cas = add(cas, mul(tr(a), a))
    check("paired color strength", cas == scale(8, unit(3)))


def paths():
    for a in (3, 9, 27, 81):
        n = 32*a
        start = (n-2, 8, n-1, n-a//2)
        xs = (product(range(a), repeat=4) if a <= 9 else
              (tuple((k*(j+1)+j*j+k//(j+2)) % a for j in range(4)) for k in range(800)))
        for pos in xs:
            y = [0]*4
            for axis, h in trees["path"](pos, a):
                if axis == 0:
                    check("unused fourth offset", y[3] % 3 == 0)
                y[axis] += h
            check("all digits", tuple(y) == pos)
            for d in (3, 9, 27):
                if d > a:
                    continue
                corner = tuple(u//d*d for u in pos)
                anchor = tuple(x+y for x, y in zip(start, corner))
                full = trees["walk"](start, trees["path"](pos, a), n)[1]
                prefix = trees["walk"](start, trees["path"](corner, a), n)[1]
                tail = trees["walk"](anchor, trees["path"](pos, d), n)[1]
                check("shared frame and seam", full == trees["mul"](prefix, tail))
        for j in (0, n-1, n//2):
            x = (j + 1) % n
            check("residues on the lift", ((x-j) % n) % 3 == 1)
    for i in range(9, 20):
        n = 32*3**i
        for j in range(4, i-3):
            d = 3**j
            check("grid divisibility", n % (54*d) == 0)
            check("subcell interior", d//2-2 > d//4 and d//2+2 < 3*d//4)
            for a in (27*d, n//32):
                lo, hi = (a+3)//4, 3*a//4
                check("discarded distance", lo >= a//5 and a-hi >= a//5)
                origins = range(((lo+d-1)//d)*d, hi-d+2, d)
                check("disjoint density", len(origins) >= a//(4*d))


def locality():
    # Exact unit quaternions parameterized by three rational coordinates.
    def quad(v):
        t = sum(x*x for x in v)
        return ((1-t)/(1+t),) + tuple(2*x/(1+t) for x in v)
    def dot(x, y):
        return sum(i*j for i, j in zip(x, y))
    for a in range(1, 24):
        x = quad((F(a, 131), F(3-a, 167), F(2, 71)))
        for b in range(-12, 13):
            y = quad((F(2, 173), F(a-b, 193), F(b, 97)))
            check("Haar exponent", 6*(1-dot(x, y)) == 3*sum((i-j)**2 for i, j in zip(x, y)))
            check("chart projection", 2*(1-dot(x, y)) >= sum((i-j)**2 for i, j in zip(x[1:], y[1:])))
    for n in (2, 3, 5):
        for disp in product(range(-3, 4), repeat=n):
            i = max(range(n), key=lambda k: abs(disp[k]))
            u = 2*disp[i]+sum(F((-1)**k, n-1)*disp[k] for k in range(n) if k != i)
            check("maximum diameter", abs(u) >= abs(disp[i]))


if __name__ == "__main__":
    fourier()
    paths()
    locality()
    print(dict(sorted(hits.items())))
    print("PASS", sum(hits.values()), "exact assertions")
