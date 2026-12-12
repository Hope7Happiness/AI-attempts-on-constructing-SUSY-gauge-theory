#!/usr/bin/env python3
"""Finite checks for the complete time estimates, using rational arithmetic."""
from fractions import Fraction as F
from math import comb
from itertools import product
from collections import Counter

counts = Counter()


def ok(name, result):
    if not result:
        raise AssertionError(name)
    counts[name] += 1


# Finite noncommuting operators: T^{1/2} R T^{1/2} =
# sum of the three placements, on a transfer eigenbasis.
for l, h in product((1, 2, 4, 7), repeat=2):
    pre, mid, post = F(l-2*h), F(l+1), F(h-4)
    x = pre*h*h+mid*l*h+post*l*l
    row = x/(l*h)
    for n in (12, 20, 40, 64):
        z = F(l**(2*n)+h**(2*n)+1)
        r = F(h*h, l*l)
        wi, wj = F(l**(2*n), z), F(h**(2*n), z)
        ok("HS weights", (wi+wj)*r**(n//2)/(1+r**n) == (l*h)**n/z)
        ok("mass factor", 2*r**(n//2) <= 1+r**n)
        for a in range(4, n//2):
            b = n//2-a
            left = row*l**a*h**b
            right = pre*l**(a-1)*h**(b+1) + mid*l**a*h**b + post*l**(a+1)*h**(b-1)
            ok("placement shift", left == right)
        for d in range(1, n):
            ok("two marks", F((l*l)**(n-1-d)*x*(h*h)**(d-1)*x, z)
               == (wi+wj)*r**d*row**2/(1+r**n))

for k in range(2, 9):
    r = k-1
    for p in (F(1), F(2), F(2*r, max(1, r-1))-F(1, 31)):
        alpha = p*(r-1)/(2*r)
        e = [F(0)]*r
        for i in range(1, r):
            e[i-1] += p*(r-i)/(2*r)
            e[i] += p*i/(2*r)
        ok("chain exponents", e == [alpha]*r and alpha < 1)
    for rep in range(41):
        gaps = [16+((rep+3)*(i+1)+3*i*i) % 85 for i in range(k)]
        n, d = sum(gaps), min(gaps)
        zz = [F((i+rep) % 3-1, 8)*d for i in range(k)]
        w = [gaps[i]+zz[(i+1) % k]-zz[i] for i in range(k)]
        ok("powers sum", sum(w) == n)
        for i in range(k):
            ok("disk", 3*gaps[i] <= 4*w[i] <= 5*gaps[i])
            a, b = w[i-1]/(2*n), w[i]/(2*n)
            ok("split", a+b <= F(1, 2) and min(a, b) >= F(2, n))
            for shift in (F(-1, 2*n), F(0), F(1, 2*n)):
                ok("terminal power", min(a+shift, b-shift) >= F(1, n))
            u = F(d, 4*n)
            ok("small norm", min(a, b) >= u and 0 < u <= F(1, 4))

for j in range(12):
    for ell in range(j, j+11):
        # Integral identity with j independent uniform shifts in [-1,1].
        f = [F(0)]*ell+[F(1)]
        for _ in range(j):
            g = [F(0)]*(len(f)-1)
            for n, a in enumerate(f):
                for h in range(1, n+1, 2):
                    g[n-h] += n*a*F(comb(n-1, h-1), h)
            f = g
        for x in (-3, 0, 5):
            lhs = sum(a*x**b for b, a in enumerate(f))
            rhs = sum(F((-1)**k*comb(j, k), 2**j)*(x+j-2*k)**ell for k in range(j+1))
            ok("time difference", lhs == rhs)
        for d in range(32*(j+1), 32*(j+1)+10):
            ok("Cauchy disk", j+F(d, 16) < F(d, 8))

for n in (5, 7, 11):
    for k in range(2, 5):
        close = 0
        for t in product(range(n), repeat=k):
            ts = sorted(t)
            gaps = [b-a for a, b in zip(ts, ts[1:]+[ts[0]+n])]
            ok("cyclic counting", sum(gaps) == n and k*max(gaps) >= n)
            close += min(gaps) < 2
        ok("collisions", 2*close <= n**(k-1)*k*(k-1)*3)

for a in range(1, 6):
    for radii in product((0, 1, 3, 7), repeat=a):
        y = 1
        for x in radii:
            y *= x*x
        ok("radius bound", a*y <= sum(x**(2*a) for x in radii))

print(dict(counts))
print("Total", sum(counts.values()))
