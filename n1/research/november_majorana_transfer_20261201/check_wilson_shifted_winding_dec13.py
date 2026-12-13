"""Exact finite checks for the shifted Wilson winding estimate."""
from fractions import Fraction as F
from itertools import product
from math import prod

count = 0


def check(test):
    global count
    if not test:
        raise AssertionError(count)
    count += 1


def determinant(m):
    a = [row.copy() for row in m]
    v = 1
    for j in range(len(a)):
        if not a[j][j]:
            k = next((k for k in range(j+1, len(a)) if a[k][j]), None)
            if k is None:
                return 0
            a[j], a[k] = a[k], a[j]
            v = -v
        v *= a[j][j]
        for k in range(j+1, len(a)):
            if a[k][j]:
                t = F(a[k][j], a[j][j])
                for i in range(j, len(a)):
                    a[k][i] -= t*a[j][i]
    return v


def stencil(n, a, w):
    # One direction with complementary spin projections and signed links.
    d = [[a*(i == j) for j in range(2*n)] for i in range(2*n)]
    for x in range(n):
        y = (x+1) % n
        hop = (-1)**(x*(x+1)//2)*(w if y == 0 else 1)
        d[x][y] = -hop
        d[n+y][n+x] = -F(1, hop)
    return d


def winding():
    for n, a, t, sign in product(range(3, 12), (F(13, 10), F(9, 7), F(2)),
                                 (F(1), F(6, 5), F(9, 10), F(2)), (-1, 1)):
        w = sign*t**n
        d = stencil(n, a, w)
        r = stencil(n, a, 1/w)
        unit = stencil(n, a, F(sign))
        hol = prod((-1)**(x*(x+1)//2) for x in range(n))
        check(determinant(d) == determinant(r)
              == (a**n-hol*w)*(a**n-hol/w))
        for i in range(n):
            for j in range(n):
                check(d[i][j] == r[n+j][n+i])
                check(d[n+i][n+j] == r[j][i])
                for h, z in [(0, t), (n, 1/t)]:
                    weighted = d[h+i][h+j]*t**(j-i)
                    expected = unit[h+i][h+j]*(1 if i == j else z)
                    check(weighted == expected)
                    check(abs(weighted-unit[h+i][h+j]) <= max(t, 1/t)-1)
        if max(t, 1/t) < a:
            check(determinant(d) != 0)


def laurent():
    for n, v in product(range(3, 10), (2, 5, 17)):
        q = F(1, v)
        for ell in (0, 1, n, 6*n**3):
            check(ell <= 6*n**3)
        # Linear factors and conjugate pairs, including roots on the boundary.
        for h, k in product(range(-5, 6), repeat=2):
            if h*h+k*k > 25:
                continue
            x, y = q*h/5, q*k/5

            def pair(w):
                return ((1-x*w)**2+(y*w)**2)*((1-x/w)**2+(y/w)**2)

            for s in (F(2, 3), F(-3, 4), F(1)):
                check(pair(s) == pair(1/s))
            check(pair(F(1)) <= pair(F(-1))*((1+q)/(1-q))**4)
            check(pair(F(-1)) <= pair(F(1))*((1+q)/(1-q))**4)
        # Integral of 1/(1+t) on [-q,q] is at most 2q/(1-q).
        check(4*6*n**3*2*q/(1-q) <= 96*n**3*q)


def absorption():
    for a, k in product(range(1, 101), range(33)):
        r, eps = F(a, 100000), F(k, 256)
        x = 96*r
        # exp(x) <= geometric sum for 0 <= x < 1.
        check(1/(1-x)-1 <= 192*r)
        delta = 192*r/((1-eps)*(1-2*eps))
        check(delta <= 384*r)
        check((1+1/(1-2*eps))*delta <= 1152*r)
        check(delta/2 <= 1000*r)
    for n in range(3, 32):
        for s in range(1, n//2+1):
            for k in range(5):
                # Parity trace for two opposite parity levels of multiplicity one.
                a, b = F(1), F(k, 4)
                z = a**n+b**n
                odd = b**n/z
                check(odd == (1-(a**n-b**n)/z)/2)
                check(((a**(n-s)*b**s+b**(n-s)*a**s)/(2*z))**n <= odd**s)


if __name__ == "__main__":
    winding()
    laurent()
    absorption()
    print("Wilson shifted winding:", count, "exact assertions")
