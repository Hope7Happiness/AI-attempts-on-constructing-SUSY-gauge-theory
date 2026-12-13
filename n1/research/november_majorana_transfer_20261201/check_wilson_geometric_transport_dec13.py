"""Exact finite diagnostics for wilson_geometric_transport_dec13.md.

Run with python3 -I -B check_wilson_geometric_transport_dec13.py.
No gauge integral or limiting assertion is tested.
"""

from collections import Counter
from fractions import Fraction as F
from functools import cache
from itertools import product
from math import isqrt, prod

checks = Counter()


def check(group, test):
    if not test:
        raise AssertionError(group)
    checks[group] += 1


# Signed quaternion basis elements 1, i, j, k encoded by 1 through 4.
TABLE = ((1, 2, 3, 4), (2, -1, 4, -3),
         (3, -4, -1, 2), (4, 3, -2, -1))


def times(a, b):
    c = TABLE[abs(a) - 1][abs(b) - 1]
    return -c if a * b < 0 else c


@cache
def path(end, start):
    """Ordered runs in two axes on a fixed noncommuting background."""
    u, point = 1, list(start)
    for axis in (0, 1):
        while point[axis] != end[axis]:
            sign = 1 if point[axis] < end[axis] else -1
            if sign < 0:
                point[axis] -= 1
            x, y = point
            edge = 2 + (x*y + 2*y + axis*(1+x)) % 3
            u = times(sign*edge, u)
            if sign > 0:
                point[axis] += 1
    return u


def word(points):
    u = 1
    for lhs, rhs in zip(points, points[1:]):
        u = times(u, path(lhs, rhs))
    return u


def widths(r, cutoff, depth):
    return [max(F(1), F(min(r, cutoff), 2**j))
            for j in reversed(range(depth))]


def tent(center, w):
    n, d = w.numerator, w.denominator
    t = (n - 1) // d
    masses = {(center[0] + x, center[1] + y):
              (n - abs(x)*d)*(n - abs(y)*d)
              for x, y in product(range(-t, t+1), repeat=2)}
    return masses, sum(masses.values())


def signed(lhs, rhs):
    u, a = lhs
    v, b = rhs
    change = {p: u.get(p, 0)*b - v.get(p, 0)*a for p in u.keys() | v.keys()}
    check("tent", sum(change.values()) == 0)
    return {p: c for p, c in change.items() if c}, a*b


def subtract(x, y):
    return tuple(i-j for i, j in zip(x, y))


def average(prefix, suffix, laws, omit=None):
    acc = [0]*4
    for choices in product(*(law.items() for law, _ in laws)):
        points = [p for p, c in choices]
        weight = prod(c for p, c in choices)
        if omit is not None:
            points.pop(omit)
        val = word(prefix + points + suffix)
        acc[abs(val)-1] += weight if val > 0 else -weight
    den = prod(d for _, d in laws)
    return tuple(F(c, den) for c in acc)


def check_paths():
    check("paths", times(2, 3) == -times(3, 2))
    origin = (0, 0)
    zero = (F(),)*4
    nontrivial = Counter()
    # Use actual unit tents, a transition between unit and moving tents,
    # a clipped outer width and an equal-width translated distribution.
    for cutoff, depth in [(F(4), 2), (F(9, 2), 3), (F(17, 2), 4)]:
        for end in [(0, 0), (1, 0), (2, 0), (-1, 1), (1, -2)]:
            for shift in [(1, 0), (0, -1)]:
                neighbor = tuple(i+j for i, j in zip(end, shift))
                r, t = (1 + abs(x) + abs(y) for x, y in (end, neighbor))
                w = widths(r, cutoff, depth)
                u = widths(t, cutoff, depth)
                new = [tent(end, h) for h in w]
                old = [tent(neighbor, h) for h in u]
                target = average([end], [origin], new)
                raw = average([end, neighbor], [origin], old)
                if end == origin:
                    check("paths", target == (1, 0, 0, 0))
                current = average([end], [origin], old)
                nontrivial["short"] += raw != current
                error = subtract(raw, current)
                for i in range(depth):
                    diff = signed(old[i], new[i])
                    check("tent", w[i]*sum(map(abs, diff[0].values())) <= 10*diff[1])
                    mixed = new[:i] + [diff] + old[i+1:]
                    bypass = average([end], [origin], mixed, i)
                    check("paths", bypass == zero)
                    term = subtract(average([end], [origin], mixed), bypass)
                    if i+1 < depth and max(w[i+1], u[i+1]) == 1:
                        check("inactive", term == zero)
                        for mid in diff[0]:
                            check("inactive", times(path(end, mid), path(mid, neighbor))
                                  == path(end, neighbor))
                    next_value = average([end], [origin], new[:i+1]+old[i+1:])
                    check("paths", term == subtract(current, next_value))
                    nontrivial["bypass"] += term != zero
                    current = next_value
                    error = tuple(a+b for a, b in zip(error, term))
                check("paths", error == subtract(raw, target))
    check("paths", min(nontrivial["short"], nontrivial["bypass"]) > 0)


def sqrt_upper(x):
    scale = 2**32
    return F(1 + isqrt(x.numerator*scale**2 // x.denominator), scale)


def check_widths():
    # Rational cutoff values bracketing transitions at powers of two.
    for depth in range(2, 33):
        for cutoff in [F(2**depth), F(2**(depth-1)) + F(1, 3)]:
            radii = {2**j + k for j in range(depth+1) for k in (-1, 0, 1)}
            radii |= {int(cutoff), int(cutoff*depth), int(3*cutoff*depth)}
            for r in sorted(radii - {0}):
                w = widths(r, cutoff, depth) + [F(r)]
                u = widths(r+1, cutoff, depth)
                active = [i for i in range(depth)
                          if i+1 == depth or u[i+1] > 1]
                check("widths", u[0] <= 2)
                check("widths", all(x <= y <= x+1 for x, y in zip(w, u)))
                check("widths", sum(w[i+1] for i in active) <= 5*r)
                check("widths", sum(sqrt_upper(w[i+1]/w[i]) for i in active)
                      <= 6*depth)
                check("widths", sum(w[i] for i in active) <= 5*w[-2])
                check("widths", sum(sqrt_upper(w[i]) for i in active)**2
                      <= 64*w[-2])


def check_scales():
    # T = 2^j, beta = T^2, j/T in place of 2*log(2)*j/T.
    for j in range(5, 40):
        t = 2**j
        beta = t*t
        q = F(j, t)
        a = q*q
        shells = [2**k for k in range(j+3)]
        trace = F(1, beta)
        for r in shells:
            trace += (F(r**2, beta) + r**4*a/beta + a + r**2*a/beta) / r**2
        check("trace", trace <= 32*a)
        check("scales", (1/q)**3 * t * j**3 == beta**2)
        check("scales", (1+a)/(1-a/4)-1 <= 3*a)
        check("scales", (1-a)*(1-a/4)-1 >= -3*a)
        for k in range(-2, j+1):
            v = max(q, F(2)**(-k))
            total = F()
            for r in shells:
                x = v*r
                if x < 1:
                    n = (x.denominator//x.numerator).bit_length()
                    # log(1/x) <= n. Check the low part after squaring.
                    check("threshold", x**4*(1+n) <= 3*x**3)
                total += q/r*min(1, sqrt_upper(x**3)) + q/t
            check("shells", total <= 12*q*v)


def check_disks():
    for x in range(-6, 7):
        for y in range(-6, 7):
            if x*x+y*y > 36:
                continue
            a, b = F(x, 4), F(y, 4)
            # The zero p=a+ib is strictly inside radius two.
            for s in range(-15, 16):
                u, v = F(25 - s*s, 25 + s*s), F(10*s, 25+s*s)
                left = 4*((2*u-a)**2 + (2*v-b)**2)
                right = (4-2*a*u-2*b*v)**2 + (2*b*u-2*a*v)**2
                check("disk", left == right and left > 0)
            check("disk", (a*a+b*b)/4 <= F(9, 16))
    check("disk", 2*F(1, 4)**2/(1-F(1, 4)) == F(1, 6))
    check("disk", (F(3, 2)+1)/(F(3, 2)-1) == 5)


if __name__ == "__main__":
    check_paths()
    check_widths()
    check_scales()
    check_disks()
    print("PASS", sum(checks.values()), dict(checks))
