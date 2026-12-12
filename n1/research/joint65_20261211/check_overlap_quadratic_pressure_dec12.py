"""Exact finite tests for the free quadratic coefficient and pressure costs."""
from fractions import Fraction as F
from collections import Counter
from itertools import product
from random import Random

counts = Counter()
gen = Random(3906)


def ok(key, test):
    if not test:
        raise AssertionError(key)
    counts[key] += 1


def shift(x, d):
    j, s = d
    return tuple(v+(j == i)*s for i, v in enumerate(x))


def edge(x, d):
    return (min(x, shift(x, d)), d[0]), d[1]


def path(x):
    return [(i, 1 if a > 0 else -1) for i, a in enumerate(x) for j in range(abs(a))]


def linear(steps, pt=(0,)*4):
    result = Counter()
    for step in steps:
        k, s = edge(pt, step)
        result[k] += s
        pt = shift(pt, step)
    return result


def filling():
    for x in product(range(-2, 3), repeat=4):
        for step in product(range(4), (-1, 1)):
            y = shift(x, step)
            if max(map(abs, y)) > 2:
                continue
            chain = path(x)+[step]
            result = linear(chain)
            result.subtract(linear(path(y)))
            faces = Counter()
            fill = Counter()
            for j in range(len(chain)-1, 0, -1):
                u, v = chain[j-1:j+1]
                if u[0] <= v[0]:
                    break
                pt = (0,)*4
                for a in chain[:j-1]:
                    pt = shift(pt, a)
                base = min(pt, shift(pt, u), shift(pt, v), shift(shift(pt, u), v))
                faces[base, v[0], u[0]] += 1
                fill.update(linear([u, v], pt))
                fill.subtract(linear([v, u], pt))
                chain[j-1:j+1] = [v, u]
            ok("internal filling", result == fill)
            ok("multiplicity", max(faces.values(), default=0) <= 1)
            ok("path length", sum(faces.values()) <= 6)
            ok("backtracking", linear(chain) == linear(path(y)))


def dot(x, y):
    return sum(i*j for i, j in zip(x, y))


def tr(a):
    return sum(v[i] for i, v in enumerate(a))


def transpose(a):
    return tuple(zip(*a))


def mul(a, b):
    return tuple(tuple(dot(x, y) for y in transpose(b)) for x in a)


def covariance():
    for k in product(range(-2, 3), repeat=4):
        norm = dot(k, k)
        if not norm:
            continue
        b = tuple(tuple(k[i]*(l == j)-k[j]*(l == i) for l in range(4))
                  for i in range(4) for j in range(i+1, 4))
        c = tuple(tuple(F(v, norm) for v in row) for row in transpose(b))
        p = mul(b, c)
        ok("curvature covariance", mul(p, p) == p == transpose(p))
        ok("curl rank", tr(p) == 3)
        ok("full image", mul(p, b) == b)
        ok("no gradient", all(dot(row, k) == 0 for row in b))


def color():
    # A(z) = a I + i z J + z^2 K, J the real adjoint cross product.
    # Compute the z^2 coefficient of log det(A^2+s^2 I) in two ways.
    nonzero = 0
    for _ in range(400):
        x, y, z = [gen.randint(-4, 4) for j in range(3)]
        j = ((0, -z, y), (z, 0, -x), (-y, x, 0))
        k = tuple(tuple(gen.randint(-3, 3) for i in range(3)) for l in range(3))
        k = tuple(tuple(k[i][l]+k[l][i] for l in range(3)) for i in range(3))
        a, s = gen.randint(-4, 4), gen.randint(1, 8)
        b = a*a+s*s
        j2 = mul(j, j)
        diag = b*b*sum(2*a*k[i][i]-j2[i][i] for i in range(3))
        off = 4*b*a*a*sum(j[i][l]*j[l][i] for i in range(3) for l in range(i))
        ok("linear color trace", tr(j) == 0)
        coefficient = F(diag+off, 4*b**3)
        derivative = F(a*tr(k), 2*b)+F((a*a-s*s)*tr(j2), 4*b*b)
        ok("oriented log Hessian", coefficient == derivative)
        ok("adjoint trace", tr(j2) == -2*(x*x+y*y+z*z))
        nonzero += coefficient != 0
    ok("nonzero fixture", nonzero > 180)


def powers():
    l, t, bad, h, e = F(1, 500), -F(1, 1000), F(99, 100), F(1, 20), F(1, 100000)
    ok("spatial localization", l+t > 0)
    ok("angle", l-F(19, 40) < t)
    ok("bad centers", 4*l-bad-h < -1-e)
    ok("quadratic bad centers", -1-bad+9*l-2*t < -1-e)
    ok("Taylor error", max(3*l-3*t, 4*l-2*t)-F(57, 40) < -1-e)
    ok("Gaussian error", 5*l-2*t-F(1, 24) < -e)
    ok("rough cost", F(1, 12) < bad < 1 < 1+e < F(51, 50))
    ok("two-sided bound needed", 5*l-2*t-1 > -bad)


if __name__ == "__main__":
    filling()
    covariance()
    color()
    powers()
    print(dict(counts))
    print("Total", sum(counts.values()))
