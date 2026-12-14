"""Rational and polynomial tests of Wilson covariance, walks and derivatives."""
from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import comb, factorial, prod

from sympy import symbols, exp, diff, simplify

counts = Counter()


def check(name, ok):
    if not ok:
        raise AssertionError((name, counts[name]))
    counts[name] += 1


for N in range(3, 25):
    for L in range(1, N//2+1):
        size = sum(min(i, N-i) <= L for i in range(N))
        check('neighborhood', size**3 == min(N, 2*L+1)**3)
for j in range(1, 11):
    b = 4*j+2
    for n in range(0, 81):
        check('power', (n+1)**b <= factorial(b)*comb(n+b, b))
        # Square both sides before using the overlap displacement count.
        check('walk factors', (1+n)**(4*j)*(n+16)**(2*j)*(4*n+9)**(2*j)
              *(4*n+17)**3 <= (16*9)**(2*j)*17**3*(n+1)**(2*b))
        check('Bessel error', (1+n)**8*(n+16)**2*(4*n+9)**2
              *(4*n+17)**3 <= (16*9)**2*17**3*(n+1)**16)
    for t in (F(1, 3), F(3, 4), F(7, 8)):
        for start in (1, 2, 8, 18):
            tail = sum((n+1)**b*t**(2*n) for n in range(start, start+10))
            check("geometric tail", tail <= t**start*factorial(b)/(1-t)**(b+1))

# Entry from input energy y to output energy x. Test exact Leibniz
# expansion for all powers including p=0, independently of the matrix.
for x, y, volume, p in product(range(6), range(6), (1, 3, 11), range(10)):
    qx, qy = F(1, 2**x), F(1, 2**y)
    direct = volume*((F(x, volume)**p)*qx-(F(y, volume)**p)*qy)
    shifted = volume*(qx-qy)*F(y, volume)**p
    shifted += sum(comb(p, j)*F(1, volume**(j-1))*qx*(x-y)**j
                   *F(y, volume)**(p-j) for j in range(1, p+1))
    check("commutators", direct == shifted)

u, tau = symbols('u tau', positive=True)
for p in range(13):
    f = -u*exp(-tau*u)
    check("derivative", simplify((-1)**p*diff(f, u, p)
          -exp(-tau*u)*(p*tau**(p-1)-u*tau**p)) == 0)
sq = u**2*exp(-2*tau*u)
check("stationary", diff(sq, u).subs(u, 1/tau) == 0)
check("curvature", simplify(diff(sq, u, 2).subs(u, 1/tau)+2*exp(-2)) == 0)
# The residual quadratic 2-8v+4v^2 is convex, hence bounded by
# the larger endpoint value on this closed neighborhood.
for v in (F(3, 4), F(5, 4)):
    check("strict concavity", 2-8*v+4*v*v < 0)

# Deleting a fixed set of links removes at most two plaquettes in
# one orientation per link, also on a periodic seam.
for N in range(4, 13):
    ring = range(N)
    for seed in range(17):
        sites = list(product(ring, repeat=3))
        links = [(p, i) for p in sites for i in range(3)]
        chosen = {links[(seed+37*i) % len(links)] for i in range(N**3//64)}
        for a, b in ((0, 1), (0, 2), (1, 2)):
            excluded = set()
            for y, i in chosen:
                if i not in (a, b):
                    continue
                excluded.add(y)
                z = list(y)
                z[b if i==a else a] -= 1
                excluded.add(tuple(u % N for u in z))
            check("fixed orientation", len(excluded) <= 2*len(chosen))
            check("five colors", 5*(N**3-len(excluded)) > 4*N**3)
for k in range(1, 15):
    for spins in product(range(6), repeat=4):
        removed = {i for i, t in enumerate(spins) if t >= k}
        total = sum(min(t, k) for t in spins)
        check("energy split", total == k*len(removed)+sum(
            t for i, t in enumerate(spins) if i not in removed))

print(dict(counts))
print("Wilson magnetic peak:", sum(counts.values()), "exact checks passed")
