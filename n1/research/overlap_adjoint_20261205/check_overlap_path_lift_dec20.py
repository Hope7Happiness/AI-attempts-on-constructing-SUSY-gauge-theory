"""Exact finite identities for overlap_path_lift_dec20. No gauge quadrature."""
from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import factorial as fac

counts = Counter()


def check(key, ok):
    if not ok:
        raise AssertionError(key)
    counts[key] += 1


def transpose(a):
    return tuple(zip(*a))


def unit(n):
    return tuple(tuple(int(i == j) for j in range(n)) for i in range(n))


def add(*args):
    return tuple(tuple(sum(col) for col in zip(*row)) for row in zip(*args))


def scale(c, a):
    return tuple(tuple(c*x for x in row) for row in a)


def sub(a, b):
    return add(a, scale(-1, b))


def mul(a, b, *rest):
    v = tuple(tuple(sum(x*y for x, y in zip(row, col)) for col in transpose(b)) for row in a)
    return mul(v, *rest) if rest else v


def trace(a):
    return sum(a[i][i] for i in range(len(a)))


def norm2(a):
    return trace(mul(transpose(a), a))


def projection(v):
    return mul(transpose(v), v)


def rotation(t):
    a, b = F(1-t*t, 1+t*t), F(2*t, 1+t*t)
    return ((a, b), (-b, a))


def row(k):
    v = (k, 1, -k-1, 2)
    u = F(-2, sum(x*x for x in v))
    return add(unit(4), scale(u, mul(transpose((v,)), (v,))))[:2]


def hop(x, y, a):
    return add(mul(transpose(x), a, y),
               mul(sub(unit(4), projection(x)), sub(unit(4), projection(y))))


def defect(x, y, a):
    return sub(mul(transpose(x), a), transpose(y))


def segments():
    for i, j, k in product(range(3), repeat=3):
        x, z, y = map(row, (i, j, k))
        a, b = rotation(i+1), rotation(j+2)
        ab = mul(a, b)
        p, q, r = map(projection, (x, z, y))
        direct = hop(x, y, ab)
        check("isometry", mul(x, transpose(x)) == unit(2) and mul(p, p) == p)
        check("reverse", transpose(direct) == hop(y, x, transpose(ab)))
        check("transport", mul(direct, transpose(y)) == mul(transpose(x), ab))
        check("complement", mul(direct, sub(unit(4), r)) == mul(sub(unit(4), p), direct))
        check("single", sub(direct, unit(4)) ==
              sub(mul(defect(x, y, ab), y), mul(sub(p, r), sub(unit(4), r))))
        cross = sub(direct, sub(add(hop(x, z, a), hop(z, y, b)), unit(4)))
        check("ordered", cross == add(mul(defect(x, z, a), sub(mul(b, y), z)),
                                      mul(sub(p, q), sub(r, q))))
        check("quadratic", norm2(cross) <= 25*norm2(defect(x, z, a))*norm2(defect(z, y, b)))


def powers():
    for i, j in product(range(4), repeat=2):
        x, y = projection(row(i)), projection(row(j))
        a, b = mul(x, y), mul(x, x, y, y)
        vals = [trace(mul(a, a, a, a)), norm2(mul(a, a)), trace(mul(b, b)), norm2(b)]
        check("fourth", vals == sorted(vals))
    h, g = ((1, 1), (1, 2)), ((-1, 2), (2, 1))
    j = sub(g, h)
    u, v = [unit(2)], [unit(2)]
    for n in range(1, 13):
        u.append(mul(u[-1], h))
        v.append(mul(v[-1], g))
        # After simplex integration all words at a fixed degree have factor 1/n!.
        linear = add(*(mul(u[i], j, u[n-1-i]) for i in range(n)))
        second = add(scale(0, h), *(mul(u[a], j, v[b], j, u[n-2-a-b])
                                    for a in range(n-1) for b in range(n-1-a)))
        check("duhamel", sub(v[n], u[n]) == add(linear, second))
        check("simplex", all(F(fac(i)*fac(n-i), fac(n+1))*F(1, fac(i)*fac(n-i))
                             == F(1, fac(n+1)) for i in range(n+1)))


def copies():
    for m in (2, 3, 5, 9):
        for n in (4, 10, 18):
            weights = [tuple(F(i+j, n*m) if j < 2 else 0 for j in range(m)) for i in range(n)]
            # A rank-two scalar Fourier projection onto constant and alternating modes.
            p = tuple(tuple(F(1+(-1)**(i+j), n) for j in range(n)) for i in range(n))
            check("frequency", mul(p, p) == p)
            for h in range(n):
                actual = sum(sum(z*z for z in weights[i])*sum(y*y for y in p[(i+h) % n])
                             for i in range(n))
                check("diagonal", actual == F(2, n)*sum(z*z for w in weights for z in w))
                check("seam", all(((i+h)//n+((i+h) % n-h)//n) == 0 for i in range(n)))


if __name__ == "__main__":
    segments()
    powers()
    copies()
    print(dict(sorted(counts.items())), "total", sum(counts.values()))
