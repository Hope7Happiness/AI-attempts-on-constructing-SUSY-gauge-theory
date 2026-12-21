"""Exact block identities and integer exponents for the two-sign comparison."""
from collections import Counter
from fractions import Fraction as F
from itertools import product
from pathlib import Path
from random import Random
from runpy import run_path

lib = run_path(str(Path(__file__).with_name("check_overlap_opposite_marks_dec21.py")))
add, det, diag, mat, mul, scale, star = (lib[x] for x in
    "add det diag mat mul scale star".split())
counts = Counter()


def check(label, value):
    if not value:
        raise AssertionError(label)
    counts[label] += 1


def eye(n):
    return diag(*([1]*n))


def zeros(n, p):
    return mat([[0]*p for i in range(n)])


def block(a, b, c, d):
    return tuple(i+j for i, j in zip(a, b)) + tuple(i+j for i, j in zip(c, d))


def inv(a):
    n = len(a)
    rows = [list(i+j) for i, j in zip(a, eye(n))]
    for i in range(n):
        j = next(j for j in range(i, n) if rows[j][i])
        rows[i], rows[j] = rows[j], rows[i]
        rows[i] = [x/rows[i][i] for x in rows[i]]
        for j in range(n):
            if i != j:
                rows[j] = [x-rows[j][i]*y for x, y in zip(rows[j], rows[i])]
    return tuple(tuple(row[n:]) for row in rows)


def reflector(n, seed):
    v = mat([[seed.randrange(1, 4)] for i in range(n)])
    return add(eye(n), mul(v, star(v)), -2/mul(star(v), v)[0][0])


def shears():
    # Real entries of quaternionic matrices with two identical complex
    # copies. The two residual singular directions need not commute.
    rng = Random(21305)
    for j, k, d in ((2, 0, 0), (3, 0, 1), (4, 0, 2), (2, 1, 0), (2, 1, 2), (1, 1, 1)):
        h, m, p = 2*k, j-d+k, 2*j+2*k
        z = 2*m
        for shift in (0, 1, 19, 10**5):
            rot = block(reflector(j+h, rng), zeros(j+h, j), zeros(j, j+h), reflector(j, rng))
            first = list(range(j+h-d)) + list(range(j+h, p-d))
            last = [i for i in range(p) if i not in first]
            basis = tuple(star(rot)[i] for i in first)
            # Unequal lengths and non-orthogonal columns in each chirality.
            triangular = mat([[int(a == b)*(a+1) + int(a < b and
                (a < j+h-d) == (b < j+h-d)) for b in range(z)] for a in range(z)])
            w = mul(star(basis), triangular)
            left = mul(inv(mul(star(w), w)), star(w))
            check("left inverse", mul(left, w) == eye(z))
            pi = add(eye(p), mul(w, left), -1)
            check("projection", mul(pi, pi) == pi and star(pi) == pi and mul(pi, w) == zeros(p, z))
            u = mat([[shift*rng.randint(-3, 4) for b in range(j)] for a in range(j+h)])
            t = block(zeros(j+h, j+h), u, scale(-1, star(u)), zeros(j, j))
            f = mat([[rng.randint(-2, 2) for b in range(p)] for a in range(p)])
            r = block(eye(p), mul(t, star(left)), zeros(z, p), eye(z))
            c = block(eye(p), zeros(p, z), mul(mul(left, t), pi), eye(z))
            check("unit triangular", det(r) == det(c) == 1)
            a = block(add(t, f), scale(-1, w), scale(-1, star(w)), zeros(z, z))
            actual = mul(mul(r, a), c)
            expected = block(add(mul(mul(pi, t), pi), f), scale(-1, w),
                             scale(-1, star(w)), zeros(z, z))
            check("two exact cancellations", actual == expected)
            check("full determinant", det(a) == det(expected))
            residual = tuple(star(rot)[i] for i in last)
            rem = det(mul(mul(residual, add(f, t)), star(residual))) if d else F(1)
            check("matched minor", det(a) == (-1)**z * det(triangular)**2 * rem)
            # A nonzero lower-right block cannot just be discarded.
            bottom = diag(*(F(i+1, 41) for i in range(z)))
            error = block(zeros(p, p), zeros(p, z), zeros(z, p), bottom)
            term = mul(mul(mul(t, star(left)), bottom), mul(mul(left, t), pi))
            true_error = mul(mul(r, error), c)
            check("quadratic error", tuple(row[:p] for row in true_error[:p]) == term)


def chiral_limit():
    # Cosine-sine data for R_0,T_0. Include an exactly singular R_0,
    # a noncommuting correction and unequal limiting singular values.
    for i, j, a, b in product(range(7), range(7), range(-4, 5), range(-3, 4)):
        r1, t1 = lib["circle"](F(i, 6))
        r2, t2 = lib["circle"](F(j, 6))
        r, t = diag(r1, r2), diag(t1, t2)
        phi = mat([[1, a], [b, 2]])
        forward = add(t, mul(phi, r))
        reverse = scale(-1, add(t, mul(star(phi), r)))
        check("reverse intertwining", mul(star(forward), r) == scale(-1, mul(r, reverse)))
        check("reverse invertibility", (det(reverse) == 0) == (det(forward) == 0))
        check("asymmetric normalization", add(mul(t, t), mul(r, r)) == eye(2))
        check("opposite product", det(block(zeros(2, 2), forward, reverse, zeros(2, 2)))
              == det(forward)**2)


def exponents():
    for q, k in product(range(15), range(5)):
        for j in range(q+1):
            for d in range(j % 2, j+1, 2):
                h, m = 2*k, j-d+k
                if not m:
                    continue
                first, second = (j+h-d)//2, (j-d)//2
                check("charge neutralization", 2*h-4*first+4*second == 0)
                check("kernel columns", 4*m+4*d == 4*j+2*h)
                check("complementary low factor", -(2*q+h)+2*(q-j) == -(2*j+h))
                check("net Haar gain", 4*(2*j+h-m) == 8*d+4*m)
                for delta in (F(1, 250), F(1, 21), F(1, 3)):
                    check("saturation saving", 8*d+(10-delta)*m-5*(2*j+h) == -2*d-delta*m)
    for a, b in product(range(1, 101), range(1, 51)):
        kappa = F(a, a+2*b)
        if kappa >= F(1, 2):
            continue
        check("elimination errors", max(-4+2*kappa, kappa-1, kappa-3*kappa,
                                         2*kappa-2, 2*kappa-3*kappa) < 0)
        for n in (32, 96, 288, 864):
            c = F(1, 100)
            large = 100
            sj = F(a, 100)*c/(n*n)
            next_value = large*(sj+F(1, n**4))
            r = 1/(n**4*next_value)
            check("wide gap Schur price", (F(1, n*n)+r)*(1+n**4*sj)
                  <= F(1, n*n)+c+F(1, large))


if __name__ == "__main__":
    shears()
    chiral_limit()
    exponents()
    for name, value in counts.items():
        print(name, value)
    print("PASS", sum(counts.values()), "exact assertions")
