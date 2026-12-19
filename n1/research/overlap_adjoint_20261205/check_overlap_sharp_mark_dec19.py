"""Exact edge, cyclic and multiplicity checks in overlap_sharp_mark_dec19.md."""
from fractions import Fraction as F
from itertools import product
import sympy as sp

count = 0


def check(statement):
    global count
    assert statement
    count += 1


def edges():
    for a, b, c in product(range(1, 17), range(1, 17), range(18)):
        if b < a:
            continue
        u, top, sigma = F(a, 16), F(b, 16), F(c, 16)
        rhs = int(sigma <= top)/top**4 - int(sigma <= u)/u**4
        if sigma <= top:
            rhs += max(u, sigma)**(-4) - top**(-4)
        check(rhs == (sigma**(-4) if u < sigma <= top else 0))


def physical():
    for n, i in product((32, 96, 288, 864), range(1025)):
        s, v = F(1, 4*n*n), F(i, 1024)
        r = s*(1-v)/(v+s*(1-v))
        j4 = (1+v/s)**(-2)
        fs = s*s*(1-v)**2/((v+s*(1-v))*(v+4*s*(1-v)))
        check(fs == r*r/(1+3*r))
        if not v:
            check(3*fs == F(3, 4))
            check(4*j4 == 4)
            continue
        check(0 <= s**2/v**2-j4 <= 2*s**3/v**3)
        check(0 <= s**2/v**2-fs <= 2*s**2/v+5*s**3/v**3)


def cyclic():
    for i, j in product(range(257), range(1, 33)):
        v, a = F(i, 256), F(j, 32)
        # Compare the k=2 and k=3 mass lists by their rational squares.
        def m(r):
            return v+r*a*a*(1-v)
        r2 = m(2)**2/m(4)
        r3 = m(F(9, 4))**2*m(9)/m(F(27, 4))**2
        check(v <= r3 <= r2 <= m(1))
        if not v:
            check(r2 == r3 == a*a)
            continue
        x = a*a*(1-v)/v
        z = 4*x*x/(1+4*x)
        check(r2/v == 1+z)
        check(r3/v == 1 + x**3/(x+F(4, 27))**2)
        check(0 <= 4*x*x-z <= 16*x**3)
        check(4*x*x-z+z*z/2 <= 16*x**3+8*x**4)
        check(0 <= r3/v-1 <= F(27, 4)**2*x**3)
    # A kernel field retains its numerator but has zero vacuum weight.
    modes = [F(0), F(1, 16), F(1, 4), F(1)]
    u, a = F(1, 4), F(1, 8)
    def factor(v):
        return (v+2*a*a*(1-v))**2/(v+4*a*a*(1-v))
    low, whole, high, vacuum = (F(1),)*4
    for v in modes:
        low *= factor(v) if v <= u**2 else v
        whole *= factor(v)
        if v > u**2:
            high *= factor(v)/v
        vacuum *= v
    check(0 == vacuum < low < whole)
    check(low*high == whole)


def multiplicity():
    pi = sp.pi
    local = (pi**2/2)*2**4/(2*pi)**4
    fourth = local*4*12/16
    check(sp.simplify(local - 1/(2*pi**2)) == 0)
    check(sp.simplify(fourth - 3/(2*pi**2)) == 0)
    check(sp.simplify(fourth*3/4 - 9/(8*pi**2)) == 0)
    log_price = local*4*12
    check(sp.simplify(log_price - 24/pi**2) == 0)
    check(log_price*pi**2/18/2 == sp.Rational(2, 3))
    check(-4*log_price*pi**2/18 == -sp.Rational(16, 3))


if __name__ == "__main__":
    edges()
    physical()
    cyclic()
    multiplicity()
    print(f"Overlap hard mark and cyclic comparison: {count} exact checks passed.")
