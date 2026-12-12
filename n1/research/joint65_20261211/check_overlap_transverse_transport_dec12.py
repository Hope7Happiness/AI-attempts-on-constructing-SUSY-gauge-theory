"""Exact tests for the endpoint transport and the two-step comparison."""
from collections import Counter
from fractions import Fraction as F
from itertools import product
from random import Random

tests = Counter()


def ok(what, result):
    if not result:
        raise AssertionError(what)
    tests[what] += 1


def path(start, stop):
    here = list(start)
    for j in range(3):
        while here[j] != stop[j]:
            s = 1 if here[j] < stop[j] else -1
            then = here[:]
            then[j] += s
            yield min(tuple(here), tuple(then)), j
            here = then


def cubes(x, d, signs):
    return list(product(*(range(a - (d-1)*s, a - (d-1)*s+d)
                          for a, s in zip(x, signs))))


def congestion():
    x = (0, 0, 0)
    for d in range(1, 5):
        for axis, signs in product(range(3), product(range(2), repeat=3)):
            y = tuple(d*int(axis == j) for j in range(3))
            a_set = cubes(x, d, signs)
            c_set = cubes(y, d, [1-v for v in signs])
            q, p = Counter(), Counter()
            for a, c in product(a_set, c_set):
                q.update(path(a, c))
            for a in a_set:
                p.update(path(x, a))
            for c in c_set:
                p.update(path(y, c))
            ok("three-dimensional product", len(a_set) == len(c_set) == d**3)
            ok("middle", max(q.values(), default=0) <= d**4)
            ok("middle squares", sum(v*v for v in q.values()) <= 7*d**11)
            ok("endpoint", max(p.values(), default=0) <= 2*d**3)
            ok("endpoint squares", sum(v*v for v in p.values()) <= 12*d**7)


def dot(x, y):
    return sum(a*b for a, b in zip(x, y))


def mul(x, y):
    a, b, c, d = x
    e, f, g, h = y
    return (a*e-b*f-c*g-d*h, a*f+b*e+c*h-d*g,
            a*g-b*h+c*e+d*f, a*h+b*g-c*f+d*e)


def inv(x):
    a, b, c, d = x
    return (a, -b, -c, -d)


def total(rows):
    return tuple(sum(v) for v in zip(*rows))


def scale(x, f):
    return tuple(f*r for r in x)


def sub(x, y):
    return total([x, scale(y, -1)])


def mean(rows):
    return scale(total(rows), F(1, len(rows)))


def jet(a, b):
    # Ordered coefficients through second order, without factorial rescaling.
    return (mul(a[0], b[0]),
            total([mul(a[0], b[1]), mul(a[1], b[0])]),
            total([mul(a[0], b[2]), mul(a[1], b[1]), mul(a[2], b[0])]))


def average(paths):
    return tuple(mean(list(v)) for v in zip(*paths))


def reverse(x):
    return tuple(map(inv, x))


basis = [tuple(int(i == k) for i in range(4)) for k in range(4)]
group = basis + [scale(q, -1) for q in basis]
zero = (0,)*4
rng = Random(310518)


def rotating():
    v = (0,) + tuple(rng.randint(-2, 2) for _ in range(3))
    q = rng.choice(group)
    return q, mul(v, q), scale(q, -F(dot(v, v), 2))


def endpoint(paths):
    # Normalize the mean of P(t) P(0)^* at the identity.
    m = average([jet(p, (inv(p[0]), zero, zero)) for p in paths])
    ok("coincident mean", m[0] == basis[0] and m[1][0] == 0)
    return m[0], m[1], sub(m[2], scale(m[0], m[2][0]+F(dot(m[1], m[1]), 2)))


def connection(paths):
    # Value and derivative of the logarithmic derivative.
    return (mean([mul(p[1], inv(p[0])) for p in paths]),
            mean([total([scale(mul(p[2], inv(p[0])), 2),
                         mul(p[1], inv(p[1]))]) for p in paths]))


def jets():
    changed, nonzero = 0, 0
    for _ in range(224):
        x, y = [[rotating() for j in range(2)] for i in range(2)]
        samples = [(a, rotating(), c) for a in x for c in y]
        f = average([jet(jet(a, b), reverse(c)) for a, b, c in samples])
        rx, ry = endpoint(x), endpoint(y)
        transported = jet(jet(rx, (f[0], zero, zero)), reverse(ry))
        diff = tuple(sub(w, z) for w, z in zip(f, transported))
        u, du = connection(x)
        v, dv = connection(y)
        g = total([f[1], scale(mul(u, f[0]), -1), mul(f[0], v)])
        dg = total([scale(f[2], 2), scale(mul(du, f[0]), -1),
                    scale(mul(u, f[1]), -1), mul(f[1], v), mul(f[0], dv)])
        ok("endpoint derivative", diff[0] == zero and diff[1] == g)
        changed += g != f[1]
        ok("mixed cubic term", 2*dot(diff[1], diff[2]) == dot(g, dg))
        nonzero += dot(g, dg) != 0
        parts = []
        for a, b, c in samples:
            z = mul(mul(a[0], b[0]), inv(c[0]))
            w = sub(z, f[0])
            parts.append(total([mul(mul(a[1], inv(a[0])), w),
                                mul(mul(a[0], b[1]), inv(c[0])),
                                scale(mul(w, mul(c[1], inv(c[0]))), -1)]))
        ok("centered endpoint sum", mean(parts) == g)
    ok("raw mismatch witnessed", changed > 100)
    ok("cubic sensitivity", nonzero > 50)


def cells():
    bins = [group[:1], group[1:4], group[4:6], group[6:]]
    owner = {q: j for j, cell in enumerate(bins) for q in cell}
    pairs = list(product(range(4), repeat=2))
    for x, y in product(group, repeat=2):
        t = Counter()
        rev = Counter()
        f1, f2 = rng.choice(group), rng.choice(group)
        for u in group:
            v = mul(mul(inv(x), u), y)
            t[owner[u], owner[v]] += 1
            w = mul(mul(x, u), inv(y))
            rev[owner[u], owner[w]] += 1
            ok("twisted projection", dot(u, f1)-dot(v, f2) ==
               dot(u, sub(f1, mul(mul(x, f2), inv(y)))))
            ok("rotation inverse", mul(mul(x, v), inv(y)) == u)
        for i, j in pairs:
            ok("cell reversal", t[i, j] == rev[j, i])
        for i in range(4):
            ok("cell probability", sum(t[i, j] for j in range(4)) == len(bins[i]))
        # A reversible two-slice kernel, with unequal cell masses.
        w = list(map(len, bins))*2
        f = [dot(r[0], z) for z in (f1, f2) for r in bins]
        base, s = Counter(), Counter()
        for i, j in pairs:
            base[i, j+4] = F(t[i, j], w[i])
            base[j+4, i] = F(rev[j, i], w[j+4])
        for i, j in product(range(8), repeat=2):
            s[i, j] = (f[i]-f[j])*base[i, j]
            ok("weighted adjoint", w[i]*base[i, j] == w[j]*base[j, i])
        first = Counter()
        for i, j in product(range(8), repeat=2):
            first[i, j] = sum(base[i, k]*s[k, j]+s[i, k]*base[k, j]
                              for k in range(8))
            ok("two-step difference", first[i, j] == (f[i]-f[j]) *
               sum(base[i, k]*base[k, j] for k in range(8)))
        for i, j in first:
            ok("two-step skew", w[i]*first[i, j] == -w[j]*first[j, i])
    for _ in range(192):
        x0, y0, f = rng.choices(group, k=3)
        us = [rng.choice(group) for _ in range(5)]
        u, left, right = us[0], basis[0], basis[0]
        for _ in range(5):
            a, b = rng.choices(group, k=2)
            u = mul(mul(inv(a), u), b)
            left, right = mul(left, a), mul(right, b)
            ok("long rotation", dot(u, f) == dot(us[0], mul(mul(left, f), inv(right))))
        a, c = rng.choices(group, k=2)
        links = [mul(mul(a, x0), inv(c)), mul(mul(c, y0), inv(a))]
        ok("sewing", mul(*links) == mul(mul(a, mul(x0, y0)), inv(a)))


def powers():
    d, r, l, t = F(1, 5), F(27, 100), F(103, 100), F(2, 25)
    h = (d-1)/2
    ok("endpoint power", 3*d+2*h == -d)
    ok("Gram remainder", 4*d-2 == -1-d)
    ok("tilt", d-F(7, 20)+t < 0)
    ok("tail", 1-2*F(7, 20) == F(3, 10))
    ok("long moment", l+2*t-1-d == -F(1, 100))
    ok("long drift", t-F(3, 40) == F(1, 200))
    ok("mesh", l-3 < -F(3, 40))
    ok("concatenation", r-d+max(-F(3, 40), d+h) == -F(1, 200))


if __name__ == "__main__":
    congestion()
    jets()
    cells()
    powers()
    print(dict(tests))
    print("Total", sum(tests.values()))
