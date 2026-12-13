"""Exact endpoint coefficients, signed time placements and derivative Gram tests."""
from fractions import Fraction as F
from functools import lru_cache
from itertools import product
from math import factorial, prod

count = 0


def check(condition):
    global count
    if not condition:
        raise AssertionError(count)
    count += 1


def radial():
    d = F(2591, 2592)
    s, c = (1/d-d)/2, (1/d+d)/2
    check(s > 0 and c*c-s*s == 1)
    big = 6*factorial(3)
    small = 3*factorial(5)/(2*s*s)
    cross = 3*factorial(4)/s
    check(big*s/(2*d) == 18*s/d)
    check(small/big == 5/s**2)
    check(cross/big == 2/s)
    check(cross**2/(small*big) == F(4, 5))
    check(6*c*factorial(4)/big == 4*c)
    check(F(6*factorial(4), big) == 4)
    # Linear Taylor coefficients of the two factors in (7), at 1/k=0.
    for l1 in (F(0), F(4, 3), F(-25)):
        w1, w2 = l1+2/s, 2/s
        r1 = l1+4/s
        p1, p2 = w1-r1, w2
        check(p1 == -2/s and p2 == 2/s)
        denominator = s*(p2+p1)+4*c
        numerator = s*s*(p2-p1)-8*c*s
        check(denominator == 4*c)
        check(numerator/s+denominator == 4*(1-c))
    check(1-F(7, 8)-F(4, 32) == 0)


def gram():
    vals = tuple(F(i, 8) for i in range(-7, 8))
    for r in (F(1, 200), F(1, 4), F(2, 5), F(5, 12), F(1, 2), F(19, 20)):
        for rho, q in product((r/10, 2*r/3, r), vals):
            x = 1+2*q*rho+rho**2
            check(x > 0)
            a, b = (1+q*rho)/x, (rho**2+q*rho)/x
            check(a+b == 1)
            check(1/(1+r) <= a <= 1/(1-r))
            check(-r/(1-r) <= b <= r/(1+r))
            check(a > b)
        low = 1/(1+r)-r/(1-r)
        check(low == (1-2*r-r*r)/(1-r*r))
        check((low > 0) == ((1+r)**2 < 2))
        for q1, q2 in product(vals, repeat=2):
            x, y = r, 2*r/3
            f1, f2 = F(5, 3), F(13, 7)
            r1, r2 = 1+2*q1*x+x*x, 1+2*q2*y+y*y
            w1, w2 = 1+q1*x, y*y+q2*y
            p1, p2 = w1/r1, w2/r2
            d1, d2 = r1/f1, r2/f2
            full1, full2 = f1-f2, f1+f2
            diff1, diff2 = r2-r1, -r1-r2
            # Electric readouts with the original derivative orientation.
            tau1, tau2 = -w1-w2, w2-w1
            det = full1*tau2-full2*tau1
            num = diff1*tau1-diff2*tau2
            check(num == 2*r1*r2*(p2-p1))
            check(det == 2*f1*f2*(d1*p1+d2*p2))
            check(num < 0)
            check(p1+p2 >= low)
            check(det >= 2*f1*f2*(d1/(1+r)-d2*r/(1-r)))
    check((1+F(2, 5))**2 < 2 < (1+F(5, 12))**2)


def spectral():
    # z = exp(E). A positive measure on both signed energy sheets.
    grid = (F(2, 3), F(5, 4), F(4, 3), F(3, 2), F(5, 3))
    for n, k in product(range(42, 100, 3), (4, 7, 9)):
        T = n//2
        for w in ((1, 2, 4, 2, 1), (3, 6, 3, 1, 2)):
            def f(v, z):
                return z**(-v)/(1+z**(-n))

            def mass(v, derivative, subset):
                return sum(w[i]*f(v, z)*((z-1/z)/2 if derivative else 1)
                           for i, z in enumerate(grid) if subset(z))

            def all_z(z):
                return True

            def pos(z):
                return z > 1

            @lru_cache(None)
            def large(v):
                return mass(v, True, pos)

            @lru_cache(None)
            def small(v):
                return mass(v, True, all_z)

            cut = F(4, 3)
            for v in range(k, n//3+1):
                j = v-k
                check(small(v) > 0)
                check(small(v+1)*mass(v, False, all_z)
                      <= small(v)*mass(v+1, False, all_z))
                check(large(v)/large(k) >= (large(k+1)/large(k))**j)
                negative = large(v)-small(v)
                check(0 <= negative <= mass(T, False, all_z))
                high = mass(v, True, lambda z: z >= cut)
                low = mass(v, True, lambda z: 1 < z < cut)
                check(high <= cut**(-j)*large(k))
                check(low <= cut**(T-v)*mass(T, False, all_z))
                ratios = prod(large(i)*small(i+1)/(large(i+1)*small(i))
                              for i in range(k,v))
                check(ratios == large(k)*small(v)/(large(v)*small(k)))
                check(16*T > 17*v)


if __name__ == "__main__":
    radial()
    gram()
    spectral()
    print("Wilson polarized energy order:", count, "exact assertions")
