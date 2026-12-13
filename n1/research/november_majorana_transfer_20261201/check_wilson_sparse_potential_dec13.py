"""Finite exact checks for the signed Wilson sparse potential."""
from fractions import Fraction as F
from itertools import product
from math import comb, factorial

checks = 0


def check(test):
    global checks
    if not test:
        raise AssertionError(checks)
    checks += 1


def majority(x, k):
    return sum(comb(k, j)*x**j*(1-x)**(k-j) for j in range(k//2+1, k+1))


for i in range(32, 4097):
    b = F(1, i)
    d = 1//(16*b)
    check(1/(32*b) <= d <= 1/(16*b))
    check(d*b <= F(1, 16))
    check(d*256*b >= 8)
check(sum(F(8**j, factorial(j)) for j in range(3)) > 16)
for k, j in product(range(1, 18, 2), range(1, 18)):
    x = F(1, 16*j)
    check(majority(x, k) <= F(1, 2**k))
    check(1-majority(1-x, k) == majority(x, k))
check(200*F(1, 2) > 40)

# Uneven intervals and simultaneous corner cover after projection.
for ell in (9, 10, 12, 17, 32, 53):
    for rem in (0, 1, ell//2, ell-1):
        n = 2*ell
        N = n*ell+rem
        corners = [u*ell+min(u, rem) for u in range(n)]
        lengths = [y-x for x, y in zip(corners, corners[1:]+[N])]
        check(set(lengths) <= {ell, ell+1})
        check(sum(lengths) == N)
        hits = [0]*N
        for corner in corners:
            for x in range(-ell-4, ell+5):
                hits[(corner+x) % N] += 1
        check(max(hits) <= 4)
        check(12*(max(hits)**4+9**4) <= 12*(4**4+9**4))
        for widths in product((ell, ell+1), repeat=4):
            check(sum(w-1 for w in widths) <= 4*ell)
            count = 1
            for w in widths:
                count *= w
            check(count <= 16*ell**4)
            check(6*(ell+9)**4 <= 96*ell**4)
            check((ell+9)**4 <= (2*ell)**4)

# The scalar inequality on each internal path, before the volume bound.
for n in range(1, 8):
    for path in product((0, 1, 3, 6), repeat=n):
        diff = sum((y-x)**2 for x, y in zip(path, path[1:]))
        check(path[-1]**2 <= 2*path[0]**2+2*(n-1)*diff)

check(512*97 <= 256**2)
check(256*2*2 == 1024)
check(256*36*2 == 18432)
check(16*4*2 == 128)
check(16*8*2*2 == 512)
check(30*(4+1)+F(30, 1000) <= 151)
check(F(3, 4*158*2) >= F(1, 512))
check(2*2+2+1 == 7)
check(F(9*512, 10000) < F(1, 2))
check(F(32*16*512, 10000) > 26)

omega = F(1, 1000)
for i in range(1, 50):
    sigma = F(i, 1000)
    for j in range(1, 128):
        u = F(1, 2592*j)
        e = sigma*u/1000
        check(30*e+30*omega*u <= u/4)
        check(2*(1-u)-60*omega >= 1)
        check((1-sigma/2)*u-(2+15*omega)*u*u > 0)
        check((3*sigma/2-sigma*sigma)*u*u-60*u*e-15*e*u*u
              >= sigma*u*u/2)
        for m in (-u, u):
            arg = 1+m
            cosh = (arg+1/arg)/2
            check(2*arg*(cosh-1) == u*u)
            check(cosh-1 <= u*u)
            check(u/2 <= u/(1+u) <= u/(1-u) <= 2*u)
print("Wilson sparse potential:", checks, "exact checks")
