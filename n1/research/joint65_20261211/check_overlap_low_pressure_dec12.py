"""Exact finite tests for infrared pressure subtraction."""
from collections import Counter
from fractions import Fraction as F
from itertools import product
from random import Random

checks = Counter()
rng = Random(61160)


def ok(name, value):
    if not value:
        raise AssertionError(name)
    checks[name] += 1


def add(a, b, s=1):
    return tuple(tuple(x+s*y for x, y in zip(c, d)) for c, d in zip(a, b))


def transpose(a):
    return tuple(zip(*a))


def dot(x, y):
    return sum(u*v for u, v in zip(x, y))


def mul(a, b):
    return tuple(tuple(dot(row, col) for col in transpose(b)) for row in a)


def ident(n):
    return tuple(tuple(int(i == j) for j in range(n)) for i in range(n))


def trace(a):
    return sum(row[i] for i, row in enumerate(a))


def norm2(a):
    return sum(dot(row, row) for row in a)


def sample(m, n):
    return tuple(tuple(F(rng.randrange(-5, 6), 7) for _ in range(n)) for _ in range(m))


def gaussian():
    for n in range(3, 10):
        for _ in range(16):
            v = sample(1, n)[0]
            if not dot(v, v):
                continue
            p = add(ident(n), mul(transpose([v]), [v]), -1/dot(v, v))
            q = sample(n, n)
            q = add(q, transpose(q))
            a = mul(mul(p, q), p)
            ok("curl fixture projection", p == transpose(p) and mul(p, p) == p)
            ok("Gaussian mean", trace(a) == trace(mul(q, p)))
            ok("Frobenius", norm2(a) <= norm2(q))
            w = [rng.randrange(-1, 2) for _ in range(n)]
            ok("strip variance", 0 <= trace(mul(mul([w], p), transpose([w]))) <= dot(w, w))
    for n, d in product(range(5, 28), range(1, 5)):
        if d > n:
            continue
        for y in range(n):
            hits = [int(any((j-a) % n == y for a in range(d))) for j in range(n)]
            ok("translated multiplicity", sum(hits) == d)
            ok("translated centering", sum(F(a, d) for a in hits) == 1)


def quat(a, b):
    x, y, z, t = a
    u, v, w, r = b
    return (x*u-y*v-z*w-t*r, x*v+y*u+z*r-t*w,
            x*w-y*r+z*u+t*v, x*r+y*w-z*v+t*u)


def unit():
    x = tuple(rng.randrange(-6, 7) for _ in range(3))
    d = 1+dot(x, x)
    return (F(2, d)-1,)+tuple(F(2*j, d) for j in x)


def inv(a):
    return (a[0],)+tuple(-v for v in a[1:])


def strips():
    for d in range(1, 28):
        a, b, v = [[unit() for _ in range(d+1)] for _ in range(3)]
        lo = hi = total = (1, 0, 0, 0)
        face_error = F(0)
        based = []
        for i in range(d):
            u = quat(quat(a[i], v[i+1]), quat(inv(b[i]), inv(v[i])))
            z = quat(quat(lo, u), inv(lo))
            based.append(z)
            total = quat(z, total)
            lo, hi = quat(lo, a[i]), quat(hi, b[i])
            expected = quat(quat(lo, v[i+1]), quat(inv(hi), inv(v[0])))
            ok("noncommuting strip", total == expected)
            face_error += 2*(1-u[0])
            ok("chord squared", 2*(1-total[0]) <= (i+1)*face_error)
            err = (total[0]-1,)+tuple(total[j]-sum(w[j] for w in based)
                                      for j in range(1, 4))
            ok("linearized chord remainder", dot(err, err) <= 4*((i+1)*face_error)**2)
        for r in range(1, d+1):
            blocks = [based[i:i+r] for i in range(0, d, r)]
            product_all = (1, 0, 0, 0)
            error = F(0)
            for block in blocks:
                part = (1, 0, 0, 0)
                for z in block:
                    part = quat(z, part)
                product_all = quat(part, product_all)
                error += 2*(1-part[0])
            ok("strip cut", total == product_all)
            ok("piece count", 2*(1-total[0]) <= len(blocks)*error)


def residual():
    witness = 0
    for _ in range(80):
        a, b, c, d = [rng.randint(-5, 5) for _ in range(4)]
        det = a*d-b*c
        if not det:
            continue
        q = ((a, b), (c, d))
        g = ((F(d, det), F(-b, det)), (F(-c, det), F(a, det)))
        k = sample(2, 2)
        ell = add(mul(q, k), ident(2), -1)
        small = sample(2, 2)
        big = add(ell, small, -1)
        v = mul(ell, ell)
        ok("ordered inverse", add(add(k, mul(k, ell), -1), mul(g, v)) == g)
        ok("two norms", add(v, mul(small, small), -1) ==
           add(mul(big, ell), mul(small, big)))
        witness += mul(g, v) != mul(v, g)
        ok("trace estimate", trace(mul(mul(g, big), ell))**2 <= norm2(g)*norm2(big)*norm2(ell))
    ok("order sensitive", witness > 40)
    for u, s in product(range(1, 11), range(15)):
        ok("cap", 1 <= F(u*u+s*s, max(u*u, s*s)) <= 2)
        ok("cap difference", F(min(u*u, s*s), max(u*u, s*s)) <=
           (F(u*u, s*s) if s > u else 1))


def powers():
    r, t, e, b, a = F(1, 20000), -F(1, 1000), F(1, 12), F(1, 10000), F(1, 100000)
    ok("patch precision", F(2, 500) < e)
    ok("strip tilt", 5*r-e/2 < r)
    ok("strip remainder", 4*r-2+4*b <= r-1)
    ok("rough", 2*r-e <= r)
    ok("commutator", t+r < -a)
    ok("short residual", t+4*r+2*b < -a)
    ok("mixed and long", -r/2 < -a)
    ok("uncap", -e < -a)


if __name__ == "__main__":
    gaussian()
    strips()
    residual()
    powers()
    print(dict(checks))
    print("Total", sum(checks.values()))
