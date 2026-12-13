"""Rational tests for the shrinking strip and polynomial step construction."""
from fractions import Fraction as F
from itertools import product

count = 0


def check(test):
    global count
    if not test:
        raise AssertionError(count)
    count += 1


def free_strip():
    for d in (F(2591, 2592), F(2593, 2592), F(11, 10), F(5, 6)):
        maxch = (d+1/d)/2
        for u1, u2, u3, c, t in product((F(0), F(1, 9), F(1), F(2)),
                                        (F(0), F(7, 5), F(2)),
                                        (F(0), F(3, 2), F(2)),
                                        (F(1), F(1, 3), F(-1)),
                                        (F(0), F(1, 7), F(1))):
            u = u1+u2+u3
            ch = 1+t*(maxch-1)
            ss = sum(x*(2-x) for x in (u1, u2, u3))
            left = (d+u)**2+1+ss-2*(d+u)*c*ch
            right = ((d+2-1/d)*u+2*(u1*u2+u1*u3+u2*u3)
                     +2*(d+u)*(maxch-ch+(1-c)*ch))
            check(left == right)
            check(left >= u+maxch-ch+1-c)
    for x, y in product(range(-20, 21), repeat=2):
        check(2*abs(x*y) <= x*x+y*y)


def cheb(n, z):
    a, b = F(1), z
    for _ in range(n):
        a, b = b, 2*z*b-a
    return a


def trap():
    for tau, n in product((F(1, 2), F(1, 8), F(1, 100)), (1, 2, 5, 9, 14)):
        den = cheb(n, (1+tau)/(1-tau))
        def g(x):
            return 1-(cheb(n, (1+tau-2*x)/(1-tau))/den)**2
        check(den > 1 and g(0) == 0)
        values = [g(j*tau/32) for j in range(33)]
        for j in range(1, 33):
            check(0 <= values[j-1] <= values[j] <= 1)
            check((j-1)*values[j] <= j*values[j-1])
            if j > 1:
                check(values[j]+values[j-2] <= 2*values[j-1])
        for j in range(31):
            x = tau+(1-tau)*j/30
            check(g(tau) <= g(x) <= 1)
            check(g(x) <= 8*n*n*x)
    for z in (F(1, 8), F(7, 5), F(5), F(25, 24)):
        for n in range(1, 31):
            check(2*cheb(n, (z+1/z)/2) == z**n+z**(-n))


def exponents():
    # Ordered pairs stand for exponents on X and log(X).
    def add(*powers):
        return tuple(map(sum, zip(*powers)))
    def scale(n, p):
        return tuple(x*n for x in p)
    beta = 64, 0
    M, W, T = (1, 2), (3, 6), (2, 2)
    r, tau = (-6, -8), (-18, -34)
    n, outer = (9, 19), (3, 4)
    radius, degree = (3, 9), (12, 25)
    check(add(r, scale(-4, W)) > tau)
    check(add(scale(2, n), tau) == (0, 4))
    check(add(scale(2, n), (-22, 0)) < (-3, 0))
    check(-3*4096 < -100*beta[0])
    check(add(M, scale(-1, W)) == (-2, -4))
    row = (2, 1)
    check(add(row, M, scale(F(1, 2), r)) == (0, -1))
    check(add(row, scale(-1, T)) == (0, -1))
    check(add(row, M, scale(-1, W)) == (0, -3))
    check(add(outer, scale(-1, T), (-1, 0)) == (0, 2))
    check(add(n, outer) < degree and add(W, (0, 2)) < radius)
    check(add(radius, degree) < (16, 0))
    check(add(beta, (-22, 0), scale(-4, radius)) > (0, 1))
    check(add(scale(F(-221, 220), beta), (64, 0)) < (0, 0))
    for step in (F(1, 101), F(1, 10**8), F(3, 2)):
        for x, y in product(range(11), repeat=2):
            if x <= (1+step)*y and y <= (1+step)*x:
                check(abs(x-y) <= step*x)


if __name__ == "__main__":
    free_strip()
    trap()
    exponents()
    print("Wilson power strip:", count, "exact assertions")
