"""Finite exact tests for wide rectangles, smoothed transport and inner disks.

The infinite-volume bounds and the gauge integrals are analytic, not tests.
Run with python3 -I -B check_wilson_smoothed_transport_dec13.py.
"""
from fractions import Fraction as F
from itertools import product
from math import prod

counts = {}


def check(group, truth):
    if not truth:
        raise AssertionError(group)
    counts[group] = counts.get(group, 0) + 1


def plus(u, v):
    return tuple(a + b for a, b in zip(u, v))


def scale(s, u):
    return tuple(s * a for a in u)


def minus(u, v):
    return plus(u, scale(-1, v))


def dot(u, v):
    return sum(a * b for a, b in zip(u, v))


def norm2(u):
    return dot(u, u)


def times(p, q):
    a, b, c, d = p
    e, f, g, h = q
    return (a*e-b*f-c*g-d*h, a*f+b*e+c*h-d*g,
            a*g-b*h+c*e+d*f, a*h+b*g-c*f+d*e)


basis = [tuple(F(i == j) for j in range(4)) for i in range(4)]
units = [scale(F(1, 5), u) for u in
         [(3, 4, 0, 0), (0, 3, 4, 0), (0, 0, 3, 4), (4, 0, 0, -3)]]


def path(links):
    result = basis[0]
    for u in links:
        result = times(result, u)
    return result


def gradient(links, k):
    return [tuple(path(links[:i] + [v] + links[i+1:])[k]
                  for v in basis) for i in range(len(links))]


def matrix(a, b, c, d):
    return ((F(a), F(b)), (F(c), F(d)))


identity = matrix(1, 0, 0, 1)


def transpose(m):
    return tuple(zip(*m))


def mul(m, n):
    return tuple(tuple(dot(row, col) for col in transpose(n)) for row in m)


def sub(m, n):
    return tuple(map(minus, m, n))


def add(m, n):
    return tuple(map(plus, m, n))


def det(m):
    return m[0][0]*m[1][1] - m[1][0]*m[0][1]


def inv(m):
    (a, b), (c, d) = m
    return matrix(d/det(m), -b/det(m), -c/det(m), a/det(m))


def feature_checks():
    for d in range(1, 7):
        x = [units[i % 4] for i in range(d)]
        y = [units[(2*i+1) % 4] for i in range(d)]
        delta = list(map(minus, x, y))
        z = [scale(F(1, 3), plus(a, b)) for a, b in zip(x, y)]
        check('feature', norm2(path(x)) == norm2(path(y)) == 1)
        for k in range(4):
            g = gradient(z, k)
            for i in range(d):
                check('feature', norm2(g[i]) <= 1)
                replaced = z[:i]+[x[i]]+z[i+1:]
                check('feature', gradient(replaced, k)[i] == g[i])
                check('feature', dot(g[i], x[i]) == path(replaced)[k])
            for beta, t in [(13, F(1, 8)), (41, F(-2, 9)), (79, F(1, 2))]:
                lhs = rhs = F(0)
                for u, v, m, grad, step in zip(x, y, z, g, delta):
                    move = scale(t/(2*beta), grad)
                    difference = norm2(minus(plus(m, move), u))
                    difference += norm2(minus(minus(m, move), v))
                    difference -= norm2(minus(m, u)) + norm2(minus(m, v))
                    lhs -= beta*difference
                    rhs += t*dot(grad, step)-t*t*norm2(grad)/(2*beta)
                check('feature', lhs == rhs)
    for i, j in product(range(-5, 6), repeat=2):
        m = matrix(0, F(i, 16), F(j, 16), 0)
        a, b = det(add(identity, m)), det(sub(identity, m))
        check('jacobian', a > 0 and b > 0 and a*b == det(sub(identity, mul(m, m))))


def packing_checks():
    for n in range(4, 18):
        for d in range(1, n//2 + 1):
            occupied = [set() for _ in range(2*d)]
            for start in range(n):
                path_bonds = {(start+i) % n for i in range(d)}
                color = next(b for b in occupied if b.isdisjoint(path_bonds))
                color.update(path_bonds)
            check('packing', sum(map(len, occupied)) == n*d)
            for length in range(d, n//2 + 1):
                for residue in range(length):
                    starts = list(range(residue, n-length, length))
                    gaps = {i+j for i in starts for j in range(length)}
                    check('packing', len(gaps) == len(starts)*length and n-1 not in gaps)
                for y in range(n):
                    omitted = {(y+j) % n for j in range(length)}
                    check('packing', n-len(omitted) == n-length >= F(n, 2))


def weights(x, w):
    raw = {i: max(F(0), 1-F(abs(i-x))/w) for i in range(-9, 10)}
    return {i: z/sum(raw.values()) for i, z in raw.items()}


def transport_checks():
    # A spatial line of shifted endpoints. Each carries a noncommuting
    # long and short path, and the two averages use different widths.
    for i in range(4, 21):
        w = F(i, 4)
        p, r = weights(0, w), weights(1, w+F(1, 4))
        check('transport', sum(abs(p[j]-r[j]) for j in p) <= 4/w)
        for k in range(4):
            a, b, common, signed = [scale(0, basis[0]) for _ in range(4)]
            base = units[k]
            for j in p:
                long = units[j % 4]
                old = times(units[(j+k) % 4], long)
                new = times(units[1], times(units[(j+2*k) % 4], long))
                a = plus(a, scale(p[j], old))
                b = plus(b, scale(r[j], new))
                mass = min(p[j], r[j])
                common = plus(common, scale(mass, minus(new, old)))
                signed = plus(signed, minus(scale(r[j]-mass, minus(new, base)),
                                           scale(p[j]-mass, minus(old, base))))
                check('transport', 2*(1-dot(new, old)) == norm2(minus(new, old)))
            check('transport', minus(b, a) == plus(common, signed))
    for i, j in product(range(1, 7), repeat=2):
        h, f = matrix(i+2, 1, 1, j+3), matrix(j+4, -2, -2, i+3)
        q = matrix(F(1, 3), F(-1, 4), F(i, 13), F(j, 11))
        e = sub(mul(h, q), mul(q, f))
        s = matrix(-3, 0, 0, -3)
        r, rf = inv(sub(s, h)), inv(sub(s, f))
        check('intertwine', sub(mul(r, q), mul(q, rf)) == mul(mul(r, e), rf))
        check('intertwine', sub(mul(transpose(q), r), mul(rf, transpose(q))) ==
              mul(mul(rf, transpose(e)), r))
        k = mul(q, inv(f))
        defect = sub(mul(h, k), identity)
        check('intertwine', inv(h) == add(sub(k, mul(transpose(k), defect)),
              mul(mul(transpose(defect), inv(h)), defect)))


def scale_checks():
    # Express powers as exact rational exponents of beta.
    for j in range(81):
        radius = F(j, 100)
        width = min(radius/2, (1-radius)/3)
        check('scales', 3*width+radius <= 1 and width >= 0)
        check('scales', 2*width <= radius)
        check('scales', 2*width - F(9, 5) <= -1)
        if radius <= F(2, 5):
            check('scales', max(width, radius-width) == radius/2)
        else:
            check('scales', -2*radius+radius-width-1 <= F(-8, 5))
        for k in range(41):
            v = F(k, 100)  # one over v has exponent k/100
            use = max(width, radius-width)-1
            # Squared shell norm, bounded separately by the operator
            # estimate for vR<1 and the full square sum for vR>=1.
            exponent = min(use-2*radius, use+2*radius-4*v)
            check('scales', exponent <= -1-F(3, 2)*v)
    for j in range(50, 61):
        a = F(j, 100)
        b = min(F(8, 5), 1+a)
        check('scales', 4*a >= F(8, 5) and b/2 > a)
        check('scales', b/2 >= F(3, 4))
    check('scales', F(8, 5)-F(3, 5) == 1 and F(4, 5) > F(2, 3))


def pressure_checks():
    nodes = [F(j, 8) for j in range(5)]
    for x in [F(-33), F(31), F(1, 13), *nodes]:
        for k in range(5):
            y = sum(z**k * prod((x-t)/(z-t) for t in nodes if t != z) for z in nodes)
            check('pressure', y == x**k)
    # Squared disk-factor moduli at all rational circle directions below.
    for a, b in product(range(-6, 7), repeat=2):
        x, y = F(a, 4), F(b, 4)
        if x*x+y*y > F(9, 4):
            continue
        check('pressure', (x*x+y*y)/4 <= F(9, 16))
        for k in range(-8, 9):
            u, v = F(2*(1-k*k), 1+k*k), F(4*k, 1+k*k)
            numerator = 4*((u-x)**2+(v-y)**2)
            denominator = (4-x*u-y*v)**2+(x*v-y*u)**2
            check('pressure', numerator == denominator > 0)


if __name__ == '__main__':
    feature_checks()
    packing_checks()
    transport_checks()
    scale_checks()
    pressure_checks()
    print(counts)
    print(sum(counts.values()), 'exact assertions passed')
