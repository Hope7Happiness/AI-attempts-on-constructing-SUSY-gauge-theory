"""Finite rational tests of the two physical determinant transformation."""
from fractions import Fraction as Q
from itertools import product
from math import isqrt

count = 0


def check(test):
    global count
    assert test
    count += 1


def multiply(a, b):
    out = [0]*(len(a)+len(b)-1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            out[i+j] += x*y
    return out


def subtract(a, b):
    return [x-y for x, y in zip(a, b, strict=True)]


# The center matrix is [[d1,-d2],[-c2,c1]]. Derivatives are independent.
for d1, d2, c1, c2 in product(range(-3, 4), repeat=4):
    W = d1*c1-d2*c2
    if W <= 0:
        continue
    for j in (0, 1, 2, 7):
        v, w = Q(1+c1**2, W), Q(d1-d2, 5)
        e1, e2 = [0]*j+[v, w, 3], [0]*j+[w, -v, 2]
        a, b = [d1, 2, -3], [d2, -2, 1]
        c, d = [c1, 3, -2], [c2, 1, 1]
        P = subtract(multiply(a, e1), multiply(b, e2))
        delta = subtract(multiply(c, e2), multiply(d, e1))
        disc = subtract(multiply(a, c), multiply(b, d))
        check(disc[0] == W)
        check(not any(P[:j]+delta[:j]) and (P[j] or delta[j]))
        check(multiply(disc, e1) == [x+y for x, y in
              zip(multiply(c, P), multiply(b, delta), strict=True)])
        check(multiply(disc, e2) == [x+y for x, y in
              zip(multiply(d, P), multiply(a, delta), strict=True)])
        norm2 = v**2+w**2
        ans = P[j]**2+delta[j]**2
        frob = sum(x*x for x in (c1, c2, d1, d2))
        check(W**2*norm2 <= ans*frob and ans <= frob*norm2)
        if delta[j]:
            check(delta[j]**2*(1+(P[j]/delta[j])**2) == ans)

for D in range(1, 301):
    r = Q(1, 100*D)
    delta = D*r/(1-r)
    check(delta <= Q(1, 99))
    check((3*delta+delta**2)/(1-delta)**2 < Q(1, 2))
    # Cauchy majorant and quotient on a complex disk, squared moduli.
    for i, j in product(range(-3, 4), repeat=2):
        if i*i+j*j > 9:
            continue
        a, b = i*delta/3, j*delta/3
        check((1+a)**2+b*b >= (1-delta)**2)
        re, im = 1+b-((1+a)**2-b*b), -a-2*(1+a)*b
        check(4*(re**2+im**2) < ((1+a)**2+b*b)**2)

# Real and imaginary parts after mapping rational points of the half disk.
for k in range(2, 31):
    for i in range(k+1):
        for j in range(-isqrt(k*k-i*i), isqrt(k*k-i*i)+1):
            x, y = Q(i, k), Q(j, k)
            if i == 0 and abs(j) == k:
                continue
            den = (1+y)**2+x*x
            re, im = ((1-y)*(1+y)-x*x)/den, ((1-y)*x+(1+y)*x)/den
            check(re >= 0 and im >= 0)
            check((re == 0) == (i*i+j*j == k*k))
            check((im == 0) == (i == 0))
            check(re*(1+y)+im*x == 1-y and -re*x+im*(1+y) == x)

print("Wilson analytic inverse rational checks passed:", count)
