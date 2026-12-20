"""Finite checks of the divergence-preserving Wilson trial and its rates."""
from collections import Counter
from fractions import Fraction as Q
from itertools import combinations, product

counts = Counter()


def check(label, statement):
    if not statement:
        raise AssertionError(label)
    counts[label] += 1


def clean(c):
    return Counter({k: v for k, v in c.items() if v})


def combine(a, s, b, t):
    return clean({k: s*a[k]+t*b[k] for k in a.keys() | b.keys()})


def step(p, i, d):
    return tuple(u+d*(i == j) for j, u in enumerate(p))


def flow(path, start=(0, 0, 0)):
    p, r = start, Counter()
    for k in path:
        q = step(p, abs(k)-1, 1 if k > 0 else -1)
        r[min(p, q), abs(k)-1] += 1 if k > 0 else -1
        p = q
    return clean(r), p


def reverse(path):
    return tuple(-k for k in path[::-1])


def boundary(faces):
    b = Counter()
    for (p, i, j), x in faces.items():
        b[p, i] += x
        b[step(p, i, 1), j] += x
        b[step(p, j, 1), i] -= x
        b[p, j] -= x
    return clean(b)


def curl(edges):
    y = Counter()
    for (p, i), x in edges.items():
        for j in range(3):
            if i != j:
                sign = 1 if i < j else -1
                d, e = sorted((i, j))
                y[p, d, e] += sign*x
                y[step(p, j, -1), d, e] -= sign*x
    return clean(y)


def div(edges):
    v = Counter()
    for (p, i), x in edges.items():
        v[p] += x
        v[step(p, i, 1)] -= x
    return clean(v)


def scalar(a, b):
    return sum(v*b[k] for k, v in a.items())


def finite():
    for path in [(1,), (2, 1, -2, 3), (1, -1, -2, 2), (3, 3, 2, -3, -2, -3),
                 (1, 2, -1, -2, 1, 3, 2)]:
        a, end = flow(path)
        for tail in [(), (3, -1, 2), (2, -1, 2, 1, 3), (1, 2, -1, -2, 1)]:
            p = flow(tail, end)[1]
            for i, j in combinations(range(3), 2):
                loop = (i+1, j+1, -i-1, -j-1)
                seq = path+tail+loop+reverse(tail)
                b, q = flow(seq)
                delta = boundary({(p, i, j): 1})
                check("detour", q == end and combine(b, 1, a, -1) == delta)
                check("outgoing", flow(reverse(seq), end)[0] == combine(a, -1, delta, -1))
        # Integer numerators with common denominator 12**n.
        d, y, c = 1, a, Counter()
        for n in range(7):
            h = curl(y)
            z = boundary(h)
            check("adjoint", scalar(y, z) == scalar(h, h))
            check("spectral norm", scalar(z, z) <= 12*scalar(h, h))
            check("divergence", not div(z) and div(y) == Counter({k: v*d for k, v in div(a).items()}))
            check("identity", y == combine(a, d, boundary(c), -1))
            check("compact support", all(max(map(abs, p)) <= n+len(path) for p, _, _ in c))
            c = combine(c, 12, h, 1)
            y = combine(y, 12, z, -1)
            d *= 12
    for i, j in combinations(range(3), 2):
        # The zero flow from a backtrack remains exactly zero.
        check("zero", not curl(flow((i+1, j+1, -1-j, -1-i))[0]))


def modes():
    for x, y, z in product(range(-3, 4), repeat=3):
        u = Q(x*x+y*y+z*z, 4)
        t = 1-u/12
        for n in (1, 2, 5, 8, 16, 32):
            c = sum(t**j for j in range(n))/12
            check("multiplier", 1-u*c == t**n)
            check("transverse", 0 <= t**(2*n) <= 1/(1+n*u/6))
            check("face multiplier", 0 <= c*u <= 1)
            if u == 0:
                check("zero mode", c == Q(n, 12) and t == 1)


def rates():
    theta, frame = Q(1, 250), Q(1, 4)
    L, M = theta, 3*theta/2
    delta = Q(3, 500)
    check("length", L < Q(1, 100))
    check("face l1", M == delta)
    check("transverse decay", 3*theta/2 == delta)
    check("tree", frame-2*(L+M)-theta == Q(113, 500) > delta)
    check("tree product", Q(1, 2)-frame-theta-M > 0)
    check("tree exception", frame-theta-2*M > 0)
    check("entrywise", Q(1, 50)-2*M == Q(1, 125) > delta)
    check("commutator", Q(1, 2)-(2*M+3*L) > delta)
    check("difference", 1-2*(M+2*L) > delta)


if __name__ == "__main__":
    finite()
    modes()
    rates()
    print(dict(counts))
    print("PASS", sum(counts.values()))
