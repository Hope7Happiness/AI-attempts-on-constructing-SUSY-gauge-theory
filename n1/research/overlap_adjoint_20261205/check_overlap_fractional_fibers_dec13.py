"""Exact arithmetic for the fractional fiber loss, in finite examples."""
from fractions import Fraction as F
from itertools import product
from math import factorial, prod
import sympy as sp

count = 0


def check(value):
    global count
    if not value:
        raise AssertionError(count)
    count += 1


def arcs():
    # Three-link products with root-fixed frames.
    def q(t):
        return F(1-t*t, 1+t*t), F(2*t, 1+t*t)

    def mul(x, y):
        return x[0]*y[0]-x[1]*y[1], x[1]*y[0]+x[0]*y[1]

    def inv(x):
        return x[0], -x[1]

    for i, j, k in product(range(-4, 5), repeat=3):
        a, b, c = q(i), q(j), q(k)
        z = mul(mul(a, b), c)
        check(mul(a, inv(a)) == q(0))
        check(mul(inv(c), c) == q(0))
        check(mul(inv(mul(a, b)), z) == c)
    for i, j in product(range(1, 60), range(101)):
        t = F(i, 2000)
        a, b = q(t), q(t*j/100)
        for v in (mul(inv(a), b), b):
            check(2-2*v[0] <= 2-2*a[0])
    check(2*sum(F(2*i+1, 120) for i in range(1, 5)) == F(2, 5))
    check((F(2, 5)+F(3, 10))**2 < F(1, 2))


def sublevels():
    for order in range(1, 21):
        for n in range(1, 27):
            nodes = [F(j*j+2*j-n, n*order**2) for j in range(order+1)]
            weights = [1/prod(x-y for y in nodes if x != y) for x in nodes]
            check(sum(weights) == 0)
            check(sum(w*x**order for w, x in zip(weights, nodes)) == 1)
            gap = min(y-x for x, y in zip(nodes, nodes[1:]))
            check(sum(abs(w) for w in weights)*gap**order <= order+1)
            check(factorial(order)*sum(w*(x+n)**order for x, w in zip(nodes, weights))
                  == factorial(order))


def moments():
    # delta=1/3. Set p_j/p_k to exact cubes.
    for weights in product(range(1, 5), repeat=3):
        for cubes in product(range(5), repeat=3):
            z = sum(w*t**3 for w, t in zip(weights, cubes))
            right = sum(w*t**4 for w, t in zip(weights, cubes))
            check(z**4 <= sum(weights)*right**3)
    for k, signs, j in product(range(4), product(range(3), repeat=3), range(1, 16)):
        r = F(1, j)
        B = sum(r**(2*i)*p for i, p in enumerate(signs, 1))
        check(B <= r*r*sum(signs))
        for z in (F(1, 2), F(5), F(1, 19)):
            loss = r**(2*k)*B**2/(z+B)
            check(loss**3*z <= r**(6*k)*B**4)
            check(loss**3*z <= r**(6*k+8)*sum(signs)**4)
    # On a two-atom model the integrated loss for z0=y^2, z1=1
    # has one-sided leading order m^3, compatible with delta=1/3.
    m, y = sp.symbols("m y", positive=True)
    primitive = m**3*sp.atan(y/m)
    check(sp.cancel(primitive.diff(y)-m**4/(y**2+m**2)) == 0)
    for l in range(6):
        ratio = primitive.subs(y, 1).diff(m, l)/m**(sp.Rational(8, 3)-l)
        check(sp.limit(ratio, m, 0, dir="+") == 0)


if __name__ == "__main__":
    arcs()
    sublevels()
    moments()
    print("Overlap fractional fibers:", count, "exact assertions passed")
