"""Exact finite checks for the soft vacuum and curvature marks."""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations_with_replacement, product
from math import prod

checks = Counter()


def ok(name, valid):
    if not valid:
        raise AssertionError(name)
    checks[name] += 1


def marking():
    volume = 2
    mass2 = F(1, volume)
    h2 = F(1, 4)
    u2 = F(1, 9)
    scale = d0 = d1 = mean = den = F(0)
    excluded = 0
    for values in combinations_with_replacement(
            [F(0), F(1, 16), F(1, 9), F(1, 4), F(1, 2), F(1)], 3*volume):
        masked = [i for i, a in enumerate(values) if a <= h2]
        hard = [v for v in values if v > h2]
        at_mass = [v+mass2*(1-v) for v in values]
        pm, p0 = prod(at_mass), prod(values)
        clip = prod(max(v, u2) for v in values)
        h = prod(1+mass2*(1/v-1) for v in hard)
        b = sum((1/values[i]-1)/volume for i in masked) if p0 else 0
        vacuum = one = total = F(0)
        for bits in product((0, 1), repeat=len(values)):
            weight = prod((mass2*(1-v) if flag else v)/a for flag, a, v
                          in zip(bits, at_mass, values))
            total += weight
            soft = sum(bits[i] for i in masked)
            if not soft:
                vacuum += weight
            if soft == 1:
                if p0:
                    one += weight
                else:
                    excluded += weight > 0
        ok("conditional total", total == 1)
        ok("zero soft", pm*vacuum == p0*h)
        ok("one soft invertible", pm*one == p0*h*b)
        ok("positive hard", h >= 1)
        ok("deleted quartet", u2*p0*b <= 3*clip)
        if p0:
            full = sum(1/values[i] for i in masked)/volume
            ok("soft trace", (1-h2)*full <= b <= full)
            ok("complex multiplicity", 4*volume*b == sum(4*(1/values[i]-1) for i in masked))
        quadratic = sum((1-v)*prod(values[:i]+values[i+1:]) for i, v in enumerate(values))
        ok("saturations", (quadratic > 0) == (values.count(0) <= 1 and min(values) != 1))
        ok("nonnegative residue", quadratic >= p0*b*volume)
        w = 1+sum(values)
        d0 += w*pm*vacuum
        d1 += w*pm*one
        den += w*p0*h
        mean += w*p0*h*b
        scale += w*pm
    ok("conditioning", d1/d0 == mean/den and 0 < d0+d1 < scale)
    ok("excluded zero marks", excluded > 0)


def endpoints():
    for x, y, z, l in product(range(8), range(8), range(8), (F(0), F(1, 3), F(5), F(12))):
        a, b = 1+x+z, 1+y+z
        m = max(x, y, z)
        ok("shared maximum", a*b*l <= (1+2*m)**2*l)
        if m > 3:
            ok("rough domination", a*b*l <= 9*12*sum(i*i for i in (x, y, z) if i > 3))
        else:
            ok("small leaves", a*b*l <= 49*l)
    for u, v, w in product(range(1, 9), repeat=3):
        ok("weighted contraction", (u*v+w)**2 <= (u*u+1)*(v*v+w*w))
        ok("two sites", 4*u*v <= (u+v)**2)


def powers():
    eps = F(1, 100000)
    d = -1-eps
    ok("moment endpoint", 2+eps-1+d == 0)
    ok("quadratic tail", 2-1+d == -eps)
    ok("count gain", -1-F(1, 12) < d)
    ok("good leaves", -1-F(1, 12) < -eps)
    ok("mixed term", -eps/2+eps/2 == 0)
    for j in range(2, 18):
        h, x = j-1, 2*j+3
        for p in range(2, 6):
            ok("tail layer integral", h**(p-1)*x+x*(x**(p-1)-h**(p-1)) == x**p)


if __name__ == "__main__":
    marking()
    endpoints()
    powers()
    print(dict(checks))
    print("Total", sum(checks.values()))
