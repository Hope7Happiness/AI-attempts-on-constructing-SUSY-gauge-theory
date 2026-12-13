"""Exact finite algebra for the one-link angular estimate."""
from fractions import Fraction as F
from itertools import product
from math import comb, factorial
import sympy as sp

count = 0


def check(value):
    global count
    if not value:
        raise AssertionError(count)
    count += 1


def hermite():
    x, y = sp.symbols("x y")
    diagonal = sp.expand(sum(sp.hermite(i, x)**2*sp.hermite(j, y)**2 /
                             (2**(i+j)*factorial(i)*factorial(j))
                             for i in range(9) for j in range(9-i)))
    coeff = [F(5), F(0), F(20), F(-80, 3), F(20), F(-112, 15),
             F(68, 45), F(-16, 105), F(2, 315)]
    check(sp.expand(diagonal-sum(c*(x*x+y*y)**i for i, c in enumerate(coeff))) == 0)
    poly = [F(5, factorial(i))-(coeff[i] if i < len(coeff) else 0)
            for i in range(13)]
    check(poly.pop(0) == 0 and len(poly) == 12)

    def shift(a):
        return [sum(poly[k]*comb(k, j)*a**(k-j) for k in range(j, 12))
                for j in range(12)]

    for a, low in zip((0, 2, 4, 6), (F(49, 99), F(251672, 93555),
                                     F(1671037, 93555), F(42698, 385))):
        c = shift(a)
        b = [sum(c[j]*2**j*comb(i, j)/comb(11, j) for j in range(i+1))
             for i in range(12)]
        check(min(b) == low and low > 0)
        for j in range(12):
            check(sum(b[i]*comb(11, i)*comb(11-i, j-i)*(-1)**(j-i)
                      for i in range(j+1)) == c[j]*2**j)
    for c in shift(8):
        check(c > 0)


def chart():
    # R^2 tangent disk, y0 the third axis.
    t = sp.Symbol("t")
    chord2 = 16*t*t/(1+t*t)**2
    check(sp.cancel(sp.diff(chord2/4, t)-8*t*(1-t*t)/(1+t*t)**3) == 0)
    check(sp.integrate(8*t*(1-t*t)/(1+t*t)**3, (t, 0, 1)) == 1)
    for i, j, n in product(range(-7, 8), range(-7, 8), range(10, 24)):
        x, y = F(i, n), F(j, n)
        r = x*x+y*y
        w, a, b = (1-r)/(1+r), 2*x/(1+r), 2*y/(1+r)
        check(w*w+a*a+b*b == 1)
        axis = (2*b*w, -2*a*w, 1-2*(a*a+b*b))
        check(sum(q*q for q in axis) == 1)
        check(2-2*axis[2] == 16*r/(1+r)**2)
        g = F(1, n)
        check((11*(w-1)+3*a-7*b)/g**2 ==
              (2*(3*i-7*j)/g-22*(i*i+j*j))/(1+r))
        check((1-r)/(1+r)**3/(1+r)**4 == (1-r)/(1+r)**7)
    check(F(4, 2*48*5) == F(1, 120))
    check(F(1, 30)-F(15, 30**2) == F(1, 60))


if __name__ == "__main__":
    hermite()
    chart()
    print("Wilson angular moment:", count, "exact assertions passed")
