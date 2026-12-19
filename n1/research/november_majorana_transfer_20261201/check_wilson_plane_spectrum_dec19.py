"""Rational tests of the dyadic columns and two Wilson pressure bounds."""
from collections import Counter
from fractions import Fraction as F
from itertools import product
from pathlib import Path
from runpy import run_path

lib = run_path(str(Path(__file__).with_name("check_wilson_plane_form_dec19.py")))
run, loop, mul, inv, conj, one = (lib[x] for x in
                                 ("run", "loop", "mul", "inv", "conj", "one"))
counts = Counter()


def check(label, test):
    if not test:
        raise AssertionError(label)
    counts[label] += 1


def weights(r):
    d = 1 << (r.bit_length()-1)
    return {d: F(2*d-r, d), 2*d: F(r-d, d)}


def anchor(x, z, d):
    return tuple(t-(t-j) % d for t, j in zip(x, z))


def coupling():
    for r in range(1, 4097):
        p, q = weights(r), weights(r+1)
        check("distribution", sum(p.values()) == 1 and min(p.values()) >= 0)
        common = sum(min(v, q.get(d, 0)) for d, v in p.items())
        check("unequal", 0 <= 1-common <= F(2, r))
        check("no meeting", sum(min(v, q.get(d, 0))/d for d, v in p.items())
              <= F(2, r))
    for x in range(-17, 18):
        for sign in (1, -1):
            active = set(range(128))
            for j in range(8):
                d = 1 << j
                new = {z for z in range(128)
                       if anchor((x,), (z,), d) != anchor((x+sign,), (z,), d)}
                check("nested", new <= active and len(new)*d == 128)
                check("first meeting", len(active-new)*d <= 256)
                active = new


def path(x, y, z, d):
    steps = []
    for j in range(1, d.bit_length()+1):
        dest = anchor(x, z, 1 << j) if 1 << j <= d else y
        steps.extend((mu, val-x[mu]) for mu, val in enumerate(dest) if val != x[mu])
        x = dest
    return steps


def transport(x, steps):
    p = one
    for mu, delta in steps:
        p = mul(p, run(*x, mu, delta))
        x = (x[0]+(1-mu)*delta, x[1]+mu*delta)
    return x, p


def paths():
    changed = 0
    for x, z, d in product(((-3, 1), (4, 3), (-2, -4), (0, 0)),
                           product(range(4), repeat=2), (1, 2, 4, 8)):
        y = (1, -1)
        other = (x[0]+1, x[1])
        first = path(x, y, z, d)
        second = [(0, 1)]+path(other, y, z, d)
        for i in range(1, d.bit_length()):
            step = 1 << i
            a, b = anchor(x, z, step), anchor(other, z, step)
            if a == b:
                left = path(x, a, z, step)
                right = [(0, 1)]+path(other, a, z, step)
                check("shared tail", first[len(left):] == second[len(right):])
                check("length", sum(abs(n) for _, n in left+right) <= 4*step)
                break
        for steps in (first, second):
            check("endpoint", transport(x, steps)[0] == y)
            for stop in range(len(steps), 0, -1):
                for i in range(stop-1):
                    if steps[i][0] <= steps[i+1][0]:
                        continue
                    v, prefix = transport(x, steps[:i])
                    delta, width = steps[i][1], steps[i+1][1]
                    old = transport(x, steps)[1]
                    steps[i], steps[i+1] = steps[i+1], steps[i]
                    new = transport(x, steps)[1]
                    check("loop order", mul(new, inv(old)) ==
                          conj(prefix, loop(*v, width, delta)))
                    changed += new != old
            fixed = [(i, y[i]-x[i]) for i in range(2)]
            check("backtracking", transport(x, steps) == transport(x, fixed))
    check("noncommuting", changed > 80)


def sums():
    for i in range(33):
        v = F(1, 2**i)
        total = 0
        for j in range(65):
            r = 2**j
            total += min(F(1, r), v*v*r)
            if v*r < 1:
                h = 1+i-j
                check("compressed", (v*r)**2*h <= 1)
                check("tail", F(1, 2**h) <= v*r)
        check("column", total <= 3*v)
        check("spectral", sum(2**j*v for j in range(i+1)) < 2)
    for ell in range(2, 41):
        beta = ell**200
        q0 = F(ell**2, ell**100)
        q = q0*ell**3
        t = F(ell**100, ell**4)
        check("height", 1/t**2 <= ell**4*q/ell**100)
        check("rank", ell**8*q**2/beta <= q**4)
        check("allowance", F(ell**2, beta) <= q0**2 / ell**2)
        for power in range(11, 101):
            u = F(ell**power, beta)
            s0 = F(ell**3, u*ell**100)
            rho = u*ell**8/beta + q**4*ell
            check("inverse", q**4/u**2 <= F(1, ell**2))
            check("small cells", s0**4*rho == ell**20/(beta*u)**3 +
                  ell**33/(beta*u)**4)
            check("powers", s0**4*rho <= F(2, ell**11))
            check("mass sign", 1/F(beta)**2 <= rho)


def derivatives():
    # Real symmetric two-dimensional height matrix with opposite spin signs.
    for a, b, c, t in product(range(-3, 4), range(-3, 4), range(-2, 3),
                               (F(1, 10), F(1, 2), F(1))):
        real, imag = a*b-c*c-t*t, -t*(a+b)
        den = real**2+imag**2
        check("regular", den > 0)
        dm = (b-a)*real/(2*den)
        dt = (-2*t*real-(a+b)*imag)/(2*den)
        check("chirality", dm == ((b*real-t*imag)-(a*real-t*imag))/(2*den))
        check("identity", dt == ((-t*real-b*imag)+(-t*real-a*imag))/(2*den))
        tr = a*a+b*b+2*c*c
        check("log determinant", den == (a*b-c*c)**2+t*t*tr+t**4)
        check("mass derivative", 4*den*dm ==
              2*(a*b-c*c)*(b-a)+2*t*t*(a-b))
        check("height derivative", 4*den*dt == 2*t*tr+4*t**3)
        check("floor", max(1, a*a/t**2) <= 1+a*a/t**2)


if __name__ == "__main__":
    coupling()
    paths()
    sums()
    derivatives()
    print(dict(counts))
    print(sum(counts.values()), "exact assertions passed")
