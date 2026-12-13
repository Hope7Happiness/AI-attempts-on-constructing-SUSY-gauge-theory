"""Rational tests of the Wilson residual disk constants."""
from fractions import Fraction as F
from itertools import product
from math import factorial

count = 0


def check(ok):
    global count
    if not ok:
        raise AssertionError(count)
    count += 1


def centering():
    for i, j in product(range(1, 48), range(1, 17)):
        eps, delta = F(i, 2000), F(j, 128)
        eupper = F(11, 4)
        u = 20*eupper/2048
        check(2*eupper**2*(1+delta) < 20)
        on = 1/(1-eps)+u
        check(eps*(on+1/(1-eps)) <= 3*eps)
        check(1-u-3*eps >= F(7, 8))
        check((1+eps)*on*F(8, 7) <= 4)


def buffer():
    for j, i, k in product(range(1, 16), range(1, 13), range(13)):
        c = F(j, 32)
        cp = c+F(i, 40)
        g2 = F(1, 23)
        m = -c*g2+F(1, 10**(k+2))
        b = m+c*g2
        d = (cp-c)*g2
        check(m+(cp+c)*g2/2 == b+d/2 > d/2)
        check((cp-(cp+c)/2)*g2/4 == d/8)


def interval():
    for w, r, h in product(range(1, 33), range(1, 6), range(3)):
        curvature = {i: F((i*i+3*h*i+7) % 11, 12)
                     for i in range(-2*r, w+2*r)}
        # Counting intervals half open on the right.
        value = sum(2*r*sum(curvature[i] for i in range(j-2*r, j+2*r))
                    for j in range(w))
        check(value <= 8*r*r*sum(curvature.values()))
    for i, j, k in product(range(1, 21), repeat=3):
        a, w, v = F(i, 20), F(j, 101), F(k, 53)
        r2 = min(F(1, k), a*w/(w+v))
        check(r2*(w+v) <= a*w and k*r2 <= 1)


def growing():
    for n in range(4, 80):
        for j in range(n+1):
            check(factorial(j) <= n**j)
    for p, i, j in product((2, 4), range(1, 32), range(1, 32)):
        # A strict margin admits two fixed nested thresholds.
        alpha, xi, mu = F(3, 5), F(i, 64), F(j-16, 32)
        u = F(3, 4)*xi*(mu+alpha)/(p+1)
        c = alpha-(mu+alpha)/8
        cp = (alpha+c)/2
        check(0 < c < cp < alpha and xi*(mu+c) > (p+1)*u)


if __name__ == "__main__":
    centering()
    buffer()
    interval()
    growing()
    print("Wilson residual disks:", count, "exact checks")
