"""Exact tests for Wilson spectral cuts and the long full-cap time interval."""
from fractions import Fraction as F
from itertools import product

count = 0


def check(condition):
    global count
    if not condition:
        raise AssertionError(count)
    count += 1


def shifted_cut():
    for n in range(36, 157, 3):
        T = n//2
        for t in (4, n//3):
            for v in (F(1, 9), F(13, 17), F(1), F(101, 100), F(3)):
                ft = 1/(v**t+v**(t-n))
                fT = 1/(v**T+v**(T-n))
                check(ft == v**(T-t)*fT)
                if v < 1:
                    check((1+abs(v-1/v)/2)*ft <= 2*fT)
                if v >= 1:
                    check(0 <= v**(-t)-ft <= v**(-n-t))
                    check(1/(v**(-t)+v**(n-t)) <= v**(-(n-t)))
            for invx, gap in product((F(1, 100), F(1, 100000)), (4, 7, 11)):
                e = gap*invx
                a0 = e-4*invx
                check((T-t)*a0-T*(e-invx) == -t*a0-3*T*invx)
                check((n-t)*e-t*a0 >= F(n, 3)*e)
        for h, invx in product((F(1, 71), F(3, 121)), (F(1, 83), F(1, 5000))):
            t = n//3
            low = 12*(h+4*invx)
            check((T-t)*low-4*T*invx >= 4*t*h)


def products():
    # Determinants in the units A^2 D and A^2 D^2.
    for c1, c2, v1, v2 in product((F(-1), F(-1, 2), F(0), F(1, 2), F(1)), repeat=4):
        y = c2*v2-c1*v1
        for signs in product((-1, 1), repeat=4):
            q = F(1, 512)
            a, b, c, d = [x+u*q for x, u in zip((c1, c2, v1, v2), signs)]
            diff = b*d-a*c-y
            check(abs(diff) <= 4*q+2*q*q)
            if y >= F(1, 4):
                check(y+diff >= y/2)
                check(abs(1/(y+diff)-1/y) <= 2*abs(diff)/y**2)


def powers():
    check(4**4 * F(3, 128*16*512**4) > F(1, 2**40))
    check(F(40, 256) < 1)
    check(1-F(4, 8)-F(4, 32) == F(3, 8))
    check(1-F(7, 8) == F(1, 8))
    check(F(1, 8) > F(1, 256))
    for u in range(1, 160):
        # epsilon=2^(-256u), X >= 2^u/2, log(1/epsilon) <= 256u.
        check(2**(32*u) >= 2**u * (4*u))
        check(2**(64*u-10) >= (F(2**u, 2))**64)
    for m in (F(0), F(1, 2592), F(-1, 2592), F(-1, 10**7)):
        d = 1+m
        check(abs((d-1/d)/2) >= abs(m)/2)
        check((1+1/d**2)/2 > F(1, 2))


if __name__ == "__main__":
    shifted_cut()
    products()
    powers()
    print("Wilson power clocks:", count, "exact assertions")
