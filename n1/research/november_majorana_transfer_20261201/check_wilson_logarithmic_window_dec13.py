"""Exact finite checks for wilson_logarithmic_window_dec13.md."""
from fractions import Fraction as F
from itertools import product
from math import comb, factorial

checks = 0


def check(value):
    global checks
    if not value:
        raise AssertionError(checks)
    checks += 1


def majority(p, k):
    return sum(comb(k, j)*p**j*(1-p)**(k-j) for j in range(k//2+1, k+1))


for k in range(1, 38, 2):
    for j in range(17):
        p = F(j, 256)
        q = majority(p, k)
        check(0 <= q <= F(1, 2)**k)
        check(majority(1-p, k) == 1-q)
        check(majority(F(1, 2), k) == F(1, 2))
x = F(10**6, 4*240**2)
check(sum(x**i/factorial(i) for i in range(7)) > 16)
check(200*F(1, 2) > 40)
for j in range(1, 51):
    sigma = F(j, 1600)
    xi = 16*sigma
    tau = 1-8*sigma
    check(tau == 1-xi/2)
    check((10**6+1)*sigma**2/(4*2000**2) < F(1, 16))
    A = max(10**8, 1000/sigma)
    check(5*sigma*A >= 5000)
    check(3*A*F(1, 200000) >= 1500)
    check(A*(F(1, 40000)-F(1, 50000)) > 4)
    check(F(1, 50000)-F(1, 200000) == F(3, 200000))
    for i in range(1, 81):
        u = F(1, i*2592)
        e = sigma*u/1000
        check(e/2 <= u/4096)
        check((3*sigma/2-sigma**2)*u*u-60*u*e-15*e*u*u >= sigma*u*u/2)
        check((1-sigma/2)*u-2*u*u > 0)
        for m in (-u, u):
            d = 1+m
            # cosh and sinh of log(d), without evaluating a logarithm.
            check(2*d*((d+1/d)/2-1) == m*m)
            check((d+1/d)/2-1 <= u*u)
            check(u/2 <= u/(1+u) <= u/(1-u) <= 2*u)

# Minimum number of full charges if an unselected residual remains.
for S, b, distance in product((1, 4, 16, 31), range(1, 21), range(241)):
    first = distance//(S+1)
    full = first-b+2+b-1
    check(full*(S+1) > distance)
    check((max(0, first-b)+2+b-1)*(S+1) >= distance)

# The signed partition divided only after the shared vacuum estimate.
for i in range(2, 40):
    loss = F(1, i)
    for j in range(12):
        a = 1-loss*j/11
        for k in range(j, 12):
            b = 1-loss*k/11
            check(0 <= 1-b/a <= 2*loss)
            check(F(1, a) <= 2)
ell = F(1, 2)+F(1, 1760)
check(ell > F(1, 2))
check(ell*4 - F(221, 220) == 1-F(1, 440))
for k in range(3, 103):
    check(F(k-2, 2*k) < F(1, 2))
    check(F(k-2, 2*k)/4 < F(1, 8))
print("Wilson logarithmic window:", checks, "exact checks")
