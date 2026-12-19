"""Exact finite tests of the moving-frame derivative and entropy absorption."""
from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import prod
from pathlib import Path
from runpy import run_path

ref = run_path(str(Path(__file__).with_name("check_overlap_reflected_pressure_dec16.py")))
mul, inv, quat, one = (ref[k] for k in ("mul", "inv", "quat", "ONE"))
counts = Counter()


def check(label, test):
    if not test:
        raise AssertionError(label)
    counts[label] += 1


def add(*v):
    return tuple(sum(t) for t in zip(*v))


def neg(x):
    return tuple(-v for v in x)


def frames():
    generators = [tuple(int(j == i) for j in range(4)) for i in range(1, 4)]
    zero = (0, 0, 0, 0)
    for i, j, k in product(range(4), range(4, 10), range(10, 14)):
        g, h, u = quat(i), quat(j), quat(k)
        m = mul(mul(inv(g), u), h)
        for v in generators:
            y, z = generators[i % 3], generators[j % 3]
            dg, dh = mul(g, y), mul(h, z)
            for velocity in (zero, v):
                du = mul(mul(mul(g, velocity), inv(g)), u)
                dm = add(mul(mul(inv(dg), u), h), mul(mul(inv(g), du), h),
                         mul(mul(inv(g), u), dh))
                check("frame derivative", dm ==
                      add(neg(mul(y, m)), mul(velocity, m), mul(m, z)))
                check("new norm", mul(inv(m), m) == one)
                check("gradient", add(neg(mul(y, one)), mul(velocity, one),
                                      mul(one, z)) == add(neg(y), velocity, z))
                check("tangent", mul(dm, inv(m))[0] == 0)
    # At the unit face, the ordered two-insertion Hessian of the half-trace
    # deficit is the Euclidean curl pairing, including each reversed sign.
    for x, y in product(generators, repeat=2):
        for i, j in product(range(4), repeat=2):
            s = [1, 1, -1, -1]
            q = mul(x, y) if i <= j else mul(y, x)
            check("sign", -s[i]*s[j]*q[0] == s[i]*s[j]*int(x == y))


def haar():
    # Height x of uniform S^3.  Test the spherical integration by parts
    # against polynomials using its exact even moments.
    def moment(k):
        if k % 2:
            return 0
        return prod(F(j-1, j+2) for j in range(2, k+1, 2))
    for n in range(1, 201):
        check("Haar", n*(moment(n-1)-moment(n+1)) == 3*moment(n+1))
    # Weight (1+x/2)^b (1-x/3)^p. Product rule with the two log gradients.
    from math import comb
    for b, p, n in product(range(1, 5), range(1, 5), range(1, 8)):
        def integral(i, j, k):
            return sum(comb(i, u)*comb(j, v)*F(1, 2**u*(-3)**v)*moment(k+u+v)
                       for u in range(i+1) for v in range(j+1))
        def tangential(i, j, k):
            return integral(i, j, k)-integral(i, j, k+2)
        div = n*tangential(b, p, n-1)-3*integral(b, p, n+1)
        check("two tilts", div+F(b, 2)*tangential(b-1, p, n)
              -F(p, 3)*tangential(b, p-1, n) == 0)


def entropy():
    # Logarithms are compared by exponentiating and clearing all denominators.
    for x, y, a, b in product(range(1, 5), repeat=4):
        m = a+b
        for p in (-3, -2, -1, 1, 2, 3):
            v, w = F(x)**p, F(y)**p
            norm = (a*v+b*w)/m
            check("tangent at zero", norm**m >= v**a*w**b)
            check("two signs", p*(a*v/(m*norm)-F(a, m))*(x-y) >= 0)
            num = (a*v/(m*norm)).numerator
            den = (a*v/(m*norm)).denominator
            check("entropy nonnegative", v**num*w**(den-num) >= norm**den)
    for j in range(1, 24):
        eps = F(1, 2*j+1)
        h = F(2*j, 1-j*eps)
        check("absorption", j*(2+eps*h) == h <= 4*j)


def powers():
    for ell in range(2, 50):
        root = ell**32
        beta = root**2
        h = 1
        while (3*h)**4*ell**40 <= beta:
            h *= 3
        q, t = F(ell**4, root), F(ell**2, h)
        s = F(ell**33, root**3)
        check("round", h**4*ell**40 <= beta < (3*h)**4*ell**40)
        check("cost", F(h**4*ell**3, beta) <= F(1, ell**37))
        check("force", q**3*ell**2 <= s)
        check("wall", q**2*ell**2/h**2 <= 9*s)
        check("tail", q*ell**2/(beta*t*F(ell**4, beta)) == F(h, root))
        check("trace", t*t*ell*q*q <= 9*s)
        check("limit", t*t/beta <= 9*s)
    for a, b in product(range(1, 40), repeat=2):
        check("poles", 2*F(1, a*a*b*b) <= F(1, a**3*b)+F(1, a*b**3))


if __name__ == "__main__":
    frames()
    haar()
    entropy()
    powers()
    print(dict(counts))
    print(sum(counts.values()), "exact assertions passed")
