"""Exact scalar inequalities behind the weighted residual inverse."""
from fractions import Fraction as F
from itertools import product

count = 0


def check(ok):
    global count
    if not ok:
        raise AssertionError(count)
    count += 1


def gap():
    for j, rho, z in product(range(1, 8), (1, 20, 100, 500), (10**7, 10**9)):
        c, cp = F(j, 16), F(j+1, 16)
        g2 = F(1, z)
        h, d = cp*g2, (cp-c)*g2
        delta = c*g2+d/4
        t0 = h-4*rho*h*h
        check(t0 >= c*g2+3*d/4)
        check(t0+2*rho*t0*t0 <= h-2*rho*h*h <= h+2*rho*h*h)
        check(h-2*rho*h*h-6*rho*delta**2 >= d/2+delta)
        for m in (-c*g2+d/8, -c*g2/2, F(0), delta, min(F(1, 2592), F(1, 24*rho))):
            b = m+c*g2
            check(0 < b and 12*rho*(m+delta) <= 1)
            check(t0+m-(b+d/4) >= d/2)
            for l in (h, h+F(1, 13), F(2), F(7)):
                k = max(0, h-2*rho*(h*h+l*l))
                check(l >= k >= t0-2*rho*(l*l-t0*t0))
                if m >= 0:
                    check(m*m+2*m*k+l*l >=
                          (m+t0)**2 + (1-4*m*rho)*(l*l-t0*t0))
                else:
                    check(m*m+2*m*l+l*l >= (m+t0)**2)
            r = m+delta
            for x, y in product(range(-3, 4), repeat=2):
                if x*x+y*y > 9:
                    continue
                j0 = r*(1+F(x, 3))
                im = r*F(y, 3)
                check(0 <= j0 and j0*j0+im*im <= 2*r*j0)
                # A real 2d test with u=(1,0), D_S u=(h,1).
                f2 = (h-delta+j0)**2 + (1+im)**2
                check(h*h+1 <= 3*(f2+delta**2+2*r*j0))
                check(d/2 <= h-delta+j0+6*rho*f2)


def heat():
    for i, j in product(range(1, 80), repeat=2):
        a, b = F(i, 80), F(j, 32)
        check(2/(a*b) <= 1/(a*a)+1/(b*b))


if __name__ == "__main__":
    gap()
    heat()
    print("Wilson residual inverse:", count, "exact checks")
