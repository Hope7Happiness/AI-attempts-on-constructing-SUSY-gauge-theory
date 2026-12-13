"""Exact Laurent, divisor and arc tests for the Wilson residual edge."""
from fractions import Fraction as F
from itertools import product

count = 0


def check(ok):
    global count
    if not ok:
        raise AssertionError(count)
    count += 1


def annulus():
    for n in (2, 3, 4, 5, 6, 9, 10):
        q = F(1, 1000*n**3)
        for v in (q, q/2, -q):
            for r in (q, F(1), 1/q):
                def pair(w):
                    return (1-v*w)*(1-v/w)
                check(pair(r) == pair(1/r))
            check(pair(1)/pair(-1) == ((1-v)/(1+v))**2)
        check((1+48*n**3*q)**4 < 2)
        check(4*q/(1-q) < 5*q)
        # The disk selection needs 24*x small enough for exp(24*x)-1 <= 48*x.
        x = n**3*q
        check(24*x/(1-24*x) <= 48*x < 1)
    for u in (F(1, 7), F(1, 15), F(1, 5)):
        for v in range(1, 21):
            for sign in (-1, 1):
                d = {j: sign**j*u**abs(j) if j >= 0 else
                     sign**(-j)*u**abs(j) for j in range(-v, v+1)}
                val = sum(x*(1-(-1)**abs(j)) for j, x in d.items())
                check(abs(val) <= 4*u/(1-u))


def division():
    for t, z, f in product(range(-4, 5), range(1, 10), range(-3, 4)):
        x, y = F(1)+F(f, 256), F(1)
        a, b = x*(1-F(t, 2))*(1+F(t*z, 15)), y*(1-F(t, 2))*(1-F(t, 3))
        da, db = (a/x)**2, (b/y)**2
        gamma = (a+b)/(x+y)
        check((x+y)*gamma*(a-b) == (x*x-y*y)*da+y*y*(da-db))
        check((gamma*da**2*db**2 == 0) == (a+b == 0 or a*b == 0))
        if t == 0:
            check(gamma*da**2*db**2 == 1)
    for i, j in product(range(15), repeat=2):
        # log |Delta| in units M/4, bounded above by 4.
        x, y = 4-i, 4-j
        check(2*(x+y)+F(3, 2)*(8-x-y) <= 16)
        check(4+2*(x+y)+F(1, 2)*(4-x) <= 24)
        check(2+2+2*(x+y)+F(3, 2)*(8-x-y) <= 24)


def arc():
    for n in range(4, 105):
        for s in range(n-2):
            j = s+(n-s-1)//2
            def dist(x, y):
                return min((x-y) % n, (y-x) % n)
            d = min(dist(x, y) for x in (j, j+1) for y in range(s+1))
            check(d == (n-s-1)//2 and 2*d >= n-s-2)
            check(j > s and j+1 < n)


if __name__ == "__main__":
    annulus()
    division()
    arc()
    print("Wilson residual winding:", count, "exact checks")
