"""Exact finite checks for wilson_neutral_square_dec20.md. Python standard library."""
from collections import Counter
from fractions import Fraction as F
from math import comb, factorial
from random import Random

counts = Counter()


def check(name, condition):
    if not condition:
        raise AssertionError(name)
    counts[name] += 1


def add(*terms):
    out = Counter()
    for c, poly in terms:
        for p, a in poly.items():
            out[p] += c*a
    return {p: a for p, a in out.items() if a}


def step(poly, i, n):
    return {p[:i]+(p[i]+n,)+p[i+1:]: a*(p[i] if n < 0 else 1)
            for p, a in poly.items() if n > 0 or p[i]}


def radius(poly):
    return add(*[(1, step(poly, i, 2)) for i in range(4)])


def project(poly, l, i, sign):
    if not poly:
        return {}
    down = add((F(1, 2*(l+1)), step(poly, i, -1)))
    if sign < 0:
        return down
    return add((1, step(poly, i, 1)), (-1, radius(down)))


def laplacian(poly):
    return add(*[(1, step(step(poly, i, -1), i, -1)) for i in range(4)])


def angles():
    for l in range(11):
        for part in (0, 1):
            # A real or imaginary part of a harmonic with all four variables.
            n = l//2
            f = {(i, n-i, j, l-n-j): (-1)**((l-i-j)//2)*comb(n, i)*comb(l-n, j)
                 for i in range(n+1) for j in range(l-n+1) if (l-i-j) % 2 == part}
            if not f:
                continue
            check("harmonic", not laplacian(f))
            for i in range(4):
                for j in range(4):
                    def block(x, y, u, v):
                        return project(project(f, l, y, u), l+u, x, v)
                    plus, minus = block(i, j, 1, -1), block(i, j, -1, 1)
                    invp, invm = block(j, i, 1, -1), block(j, i, -1, 1)
                    xy = add((1, plus), (1, minus))
                    check("diagonal XY", xy == add((1, invp), (1, invm)))
                    check("angular", not add((2*(l+1), plus), (-2*(l+1), invm),
                                             (2, xy), (-(i == j), f)))
                    # r_n = 1 - (n+3/2)h at first order by the Riccati bounds.
                    z = F(2*l+3, 2)
                    check("diagonal coefficient", not add((z, plus), (1-z, minus),
                          (z, invp), (1-z, invm), (1, xy), (-(i == j), f)))
                    for u in (-1, 1):
                        if l+2*u < 0:
                            continue
                        term = block(i, j, u, u)
                        check("two shifts", term == block(j, i, u, u))
                        check("off diagonal harmonic", not laplacian(term))
                        # First log slope of lambda_n after removal of common scalar.
                        slope = lambda n: -F(n*(n+2), 2)
                        c = slope(l)+slope(l+2*u)-2*slope(l+u)
                        check("off diagonal coefficient", c == -1)


def bessel():
    def series(n):
        return {2*j+n: F(1, 2**(2*j+n)*factorial(j)*factorial(n+j))
                for j in range(12)}
    def product(p, q, power):
        return sum(a*q.get(power-k, 0) for k, a in p.items())
    def derivative(p):
        return {k-1: k*a for k, a in p.items() if k}
    for n in range(17):
        a, b = series(n+1), series(n)
        for i in range(2*n, 2*n+22):
            check("Riccati", product(derivative(a), b, i)-product(a, derivative(b), i)
                  == product(b, b, i)-product(a, a, i)-(2*n+1)*product(a, b, i+1))
        for j in range(1, 18):
            u = F(j+1, j)
            t = (u-1/u)/2
            R = 1/u
            check("root and damping", 1-R*R-2*t*R == 0 and R+2*t >= 1)


def squares():
    rng = Random(270)
    for n in range(2, 11):
        for _ in range(21):
            k = [F(rng.randrange(1, 18), rng.randrange(1, 18)) for _ in range(n)]
            x = [F(rng.randrange(-8, 9)) for _ in range(n)]
            mat = [[F(rng.randrange(-7, 8)) for _ in range(n)] for _ in range(n)]
            def apply(sign, vec):
                return [sum((k[i]/k[j])**sign*(mat[i][j]+mat[j][i])*vec[j]
                            for j in range(n)) for i in range(n)]
            def dot(a, b):
                return sum(u*v for u, v in zip(a, b))
            w, v = apply(1, x), apply(-1, x)
            diff = [a-b for a, b in zip(w, v)]
            comm = dot(x, apply(1, v))-dot(x, apply(-1, w))
            check("mixed square", 2*(dot(w, v)-dot(w, w)) == comm-dot(diff, diff))
            check("ordered bound", 2*(dot(w, v)-dot(w, w)) <= comm)
            for q in k:
                r = q*q
                check("paired entries", (q-1/q)**2 == (1-r)**2/r
                      and 2*(1-r) == 1/r-r-(q-1/q)**2)


if __name__ == "__main__":
    angles()
    bessel()
    squares()
    print(dict(counts))
    print("PASS", sum(counts.values()))
