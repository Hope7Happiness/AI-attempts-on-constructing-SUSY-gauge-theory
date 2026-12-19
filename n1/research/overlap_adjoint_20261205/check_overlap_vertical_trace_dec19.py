"""Finite rational checks of the opposite-height argument. No ensemble extrapolation."""
from collections import Counter
from fractions import Fraction as F
from itertools import product
from pathlib import Path
from runpy import run_path
from sympy import I, Matrix, Rational, eye, zeros

lib = run_path(str(Path(__file__).with_name("check_overlap_reflected_pressure_dec16.py")))
mul, inv, quat = (lib[k] for k in ("mul", "inv", "quat"))
counts = Counter()


def check(key, test):
    if not test:
        raise AssertionError(key)
    counts[key] += 1


def norm2(x, y):
    return sum((a-b)**2 for a, b in zip(x, y))


def colors():
    arr = [quat(i) for i in range(-6, 7)]
    for a, b, c in product(arr, repeat=3):
        tr = mul(inv(a), c)[0]-mul(inv(a), b)[0]
        check("orthogonal", tr == (norm2(a, b)-norm2(a, c))/2)
        # Scalar parts give normalized traces in the real left representation.
        check("mixed", (tr+norm2(b, c)/2)**2 <= norm2(a, b)*norm2(b, c))
    for p in range(10):
        r = 1 << p
        total = 0
        for i in range(p+1):
            d = 1 << i
            cost = F(r*d+d*d, d)
            check("meeting", cost <= 2*r)
            total += cost
        check("all scales", total <= 2*r*(1+p))


def matrices():
    # Defining L directly permits nonunitary, noncommuting transported columns.
    y = eye(2)
    kernel = 0
    for j, k, t in product(range(-2, 3), range(-2, 3),
                           (Rational(1, 8), Rational(1, 3), Rational(1))):
        a = Matrix([[j, k+I*k], [k-I*k, 2*j]])
        if a.det() == 0:
            kernel += 1
        b = Matrix([[3, 1-I], [1+I, -2]])
        w = Matrix([[Rational(1, 2), I], [j, k]])
        g, h, l = {}, {}, {}
        for s in (-1, 1):
            g[s] = (a-s*I*t*y).inv()
            h[s] = w*(b-s*I*t*y).inv()
            l[s] = (a-s*I*t*y)*h[s]-y
        for s in (-1, 1):
            residual = h[s]-h[-s].H*l[s]+l[-s].H*g[s]*l[s]-g[s]
            check("ordered", residual.expand() == zeros(2))
        check("opposite", (g[1]-g[-1]-2*I*t*(a*a+t**2*y).inv()).expand() == zeros(2))
        fp = (g[1]-g[-1]).trace()/(4*I)
        check("half", (fp-t*(a*a+t**2*y).inv().trace()/2).expand() == 0)
        p = Matrix([[1, 0], [0, 0]])
        x, z = p*l[-1], p*l[1]
        diff = x.H*g[1]*z-z.H*g[-1]*x
        split = ((x-z).H*g[1]*z+z.H*(g[1]-g[-1])*z+z.H*g[-1]*(z-x))
        check("telescope", (diff-split).expand() == zeros(2))
    check("kernel", kernel > 6)


def bands():
    for j in range(1, 31):
        q = F(1, 2**j)
        for i in range(2*j+1):
            t = F(1, 2**i)
            total = 0
            for n in range(j+1):
                v = q*2**n
                check("first error", (t*q)*(v*q)/v == t*q*q)
                check("second error", (q*v)**2*t/v**2 == t*q*q)
                total += 3*t*q*q
            check("sum", total == 3*(j+1)*t*q*q)
            check("low", (q*q)**2/t == q**4/t)
            check("cut", t*(1/q)**4*(q**5)*q == t*q*q)
            u = q*q
            price = sum(u*u*(v**4+q**4)/v**2
                        for v in (u*2**k for k in range(2*j+1)))
            check("clip", price <= 2*(u*u+q**4))


if __name__ == "__main__":
    colors()
    matrices()
    bands()
    print(dict(counts))
    print(sum(counts.values()), "exact assertions passed")
