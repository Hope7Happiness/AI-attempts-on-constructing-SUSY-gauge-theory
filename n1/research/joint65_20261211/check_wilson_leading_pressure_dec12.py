"""Exact finite tests for the pure Wilson two-clover coefficient estimates."""
from collections import Counter
from fractions import Fraction as Q
from itertools import product, combinations
from random import Random

counts = Counter()


def check(k, c):
    if not c:
        raise AssertionError(k)
    counts[k] += 1


# Exact fourth roots of unity as Gaussian integers.
for roots in product((1, -1, 1j, -1j), repeat=4):
    d = [z-1 for z in roots]
    a = [round((z*z.conjugate()).real) for z in d]
    for i, j in combinations(range(4), 2):
        offsets = 1 + roots[i] + roots[j] + roots[i]*roots[j]
        check("clover square", offsets*offsets.conjugate() ==
              (4-a[i])*(4-a[j]))
        curl = [d[i]*(r == j)-d[j]*(r == i) for r in range(4)]
        check("curl diagonal", sum(z*z.conjugate() for z in curl) == a[i]+a[j])
        check("null longitudinal", sum(x*y for x, y in zip(curl, d)) == 0)
        if i == 0 and sum(a):
            check("electric complement", Q(a[i]+a[j], sum(a)) ==
                  1-Q(sum(a[1:])-a[j], sum(a)))


def mean(x, u):
    return (x[(u-1) % len(x)]+2*x[u]+x[(u+1) % len(x)])*Q(1, 4)


for n, r in product(range(9, 43), (Q(1, 3), Q(1, 2), Q(7, 9), Q(5, 6))):
    a = r+1/r-2
    h = 1/r-r
    check("dispersion", h*h == a*(a+4))
    # Sum periodic images independently of the cyclic difference equation.
    g = [(r**u+r**(n-u))/(h*(1-r**n)) for u in range(n)]
    delta = [int(u == 0) for u in range(n)]
    for u in range(n):
        check("periodic images", (a+2)*g[u]-g[u-1]-g[(u+1) % n] == delta[u])
        check("electric onsite support", mean(delta, u) ==
              Q(2*delta[u]+int(u == 1)+int(u == n-1), 4))
        if 2 <= u <= n-2:
            check("time clover", mean(g, u) == g[u]*(2+r+1/r)/4)
            for q in (0, a/4, a/2, a):
                e = [delta[j]-(a-q)*g[j] for j in range(n)]
                check("electric sign", -mean(e, u) == (a-q)*g[u]*(1+a/4))
                check("electric strict", (mean(e, u) < 0) == (q < a))

# Independent finite sectors with distinct spectra and several planes.
rng = Random(530)
for n in (36, 39, 42, 51):
    for count in range(12):
        x = [Q(rng.randint(1, 10), 11) for i in range(3)]
        y = [Q(rng.randint(1, 8), 9) for j in range(4)]
        w = [[sum(rng.randint(-5, 5)**2 for plane in range(3)) for j in y] for i in x]
        chosen = sum(x)
        check("positive", chosen > 0)
        h = {u: sum(x[i]**(n-u-2)*y[j]**(u-2)*w[i][j]
                    for i, j in product(range(len(x)), range(len(y))))
             for u in range(3, n-2)}
        for u in range(4, n-3):
            check("log convex", h[u]**2 <= h[u-1]*h[u+1])
        for R in (3, 4, 5):
            for u in (n//3-1, n//3, n-3):
                check("physical extension", h[u]**R*h[R]**(u-2*R) >= h[2*R]**(u-R))

for B, E, Bt, Et in product(range(1, 6), range(-5, 0), range(1, 6), range(-5, 0)):
    s1, s2, tau1, tau2 = -E-B, E-B, E, -E
    c1, c2 = 2*(Et+Bt), 2*(Bt-Et)
    check("highest numerator", s2*tau1-s1*tau2 == -2*B*E > 0)
    check("highest determinant", c1*tau2-c2*tau1 == -4*Bt*E > 0)

check("growing time", Q(4, 100) < Q(1, 24))
check("transport error", Q(1, 100)+Q(5, 24)-Q(1, 2) < -Q(1, 12))
print(dict(counts))
print("Total", sum(counts.values()))
