"""Finite arithmetic for the signed overlap force. No numerical integration."""
from collections import Counter
from fractions import Fraction as Q
from itertools import combinations, permutations, product
from math import prod
from pathlib import Path
from runpy import run_path

lib = run_path(str(Path(__file__).with_name("check_overlap_collar_dec19.py")))
mul, unit, adj = (lib[k] for k in ("mul", "unit", "adj"))
checks = Counter()


def test(key, result):
    if not result:
        raise AssertionError(key)
    checks[key] += 1


def haar(a, b):
    # E[x^a y^b] for the scalar x and one imaginary component y on S^3.
    if min(a, b) < 0 or a % 2 or b % 2:
        return Q()
    return Q(prod(range(1, a, 2))*prod(range(1, b, 2)),
             prod(range(4, 4+a+b, 2)))


def transposition():
    # Left generator T_i takes x to -y/2 and y to x/2.
    # H=y^(2d+1) x^k, I=x^p, convolution monomial x^w.
    # Check the identity at each order j in exp(beta*x) times j!.
    for d, k, p, w, j in product(range(3), range(6), range(8), range(5), range(10)):
        a = k+p+w+j
        b = 2*d+1
        moment = haar(a-1, b+1) / 2
        div = b*haar(a+1, b-1)/2 - k*moment
        left = -p*moment - w*moment
        test("transposition", left == -div + j*moment)
        test("central", -p*moment == -div + (j+w)*moment)
    test("sphere", haar(2, 0) == haar(0, 2) == Q(1, 4))
    test("mixed", haar(2, 2) == Q(1, 24))


def plus(x, y):
    return tuple(a+b for a, b in zip(x, y))


def scale(t, x):
    return tuple(t*a for a in x)


def jacobian():
    # Quadratic jet of derivative of exp(tY(U))U, right translated.
    # Compare with Ad(exp(tY))h and the ordered derivative of exp.
    for n in range(1, 15):
        u = unit(n, -n+2, 3)
        y = (0, Q(n, 9), Q(-2, 7), Q(1, 5))
        h = (0, Q(1, 6), Q(n, 56), Q(-3, 7))
        dy = (0, Q(-1, 2), Q(n, 18), Q(3, 8))
        rot = [(1, 0, 0, 0), y, scale(Q(1, 2), mul(y, y))]
        diff = [(0, 0, 0, 0), dy, scale(Q(1, 2), plus(mul(dy, y), mul(y, dy)))]
        tangent = [plus(mul(v, mul(h, u)), mul(d, u)) for v, d in zip(rot, diff)]
        inv = [adj(mul(v, u)) for v in rot]

        def bracket(a, b):
            return plus(mul(a, b), scale(-1, mul(b, a)))

        expected = [h, plus(bracket(y, h), dy),
                    scale(Q(1, 2), plus(bracket(y, bracket(y, h)), bracket(y, dy)))]
        for j in range(3):
            val = (0, 0, 0, 0)
            for k in range(j+1):
                val = plus(val, mul(tangent[k], inv[j-k]))
            test("ordered derivative", val == expected[j])
        for dim in range(1, 6):
            a = [[Q((n*(i+3)+7*j*j+i*j) % 13-6, 17) for j in range(dim)]
                 for i in range(dim)]
            linear = 0
            quadratic = 0
            for p in permutations(range(dim)):
                sign = (-1)**sum(p[i] > p[j] for i, j in combinations(range(dim), 2))
                for k in range(dim):
                    if all(j == p[j] for j in range(dim) if j != k):
                        linear += sign*a[k][p[k]]
                for i, k in combinations(range(dim), 2):
                    if all(j == p[j] for j in range(dim) if j not in (i, k)):
                        quadratic += sign*a[k][p[k]]*a[i][p[i]]
            test("divergence", linear == sum(a[j][j] for j in range(dim)))
            test("log Jacobian", 2*quadratic-linear**2 ==
                 -sum(a[i][j]*a[j][i] for i, j in product(range(dim), repeat=2)))


def counts():
    for n in (3, 4, 6):
        incidence = Counter()
        for y in product(range(n), repeat=4):
            def shift(i):
                return tuple((v+(j == i)) % n for j, v in enumerate(y))
            for i, j in combinations(range(4), 2):
                bonds = {(y, i), (y, j), (shift(i), j), (shift(j), i)}
                test("face", len(bonds) == 4)
                incidence.update(bonds)
        test("directions", len(incidence) == 4*n**4)
        for count in incidence.values():
            test("cut support", count == 6)
    for sigma in (0, 1):
        power = (sigma - Q(3, 2))/2
        tilt = (-sigma - Q(3, 2))/2
        test("Chernoff", tilt + power == 2*tilt+sigma == -Q(3, 2))
        test("absolute core", -1 + Q(sigma, 2) < power < 0)
    for b in range(1, 60):
        test("incidence tilt", Q(6*b, 4)*3 == Q(9*b, 2))
        test("cut price", (1+b)*Q(1, b) <= 2)


if __name__ == "__main__":
    transposition()
    jacobian()
    counts()
    print(dict(checks))
    print("PASS", sum(checks.values()), "exact assertions")
