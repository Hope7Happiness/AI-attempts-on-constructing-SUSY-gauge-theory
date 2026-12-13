"""Exact checks of charged dimensions, images, floors, and mass prices."""
from fractions import Fraction as F
from itertools import product
from math import comb, prod
from random import Random

passed = 0
rng = Random(361275)


def check(condition):
    global passed
    assert condition
    passed += 1


# Arc meet count for translated image arcs. All coordinates are doubled.
for N in range(5, 27):
    for l, d, parity in product(range(1, N//2+1), range(N+1), range(2)):
        interval = set(range(2*l-1))
        hits = sum(any((2*t+parity+i) % (2*N) in interval for i in range(d+1))
                   for t in range(N))
        check(F(hits, N) <= F(d+2*l+4, 2*N))
        check(F(hits, N) <= 1)

# Explicit crossings of a single paid matrix entry. Subsequent duplicated
# traces never use more expected dimension powers than length/N.
for N in range(3, 65):
    for length in range(1, 4*N):
        cut = rng.randint(0, 2*length)
        new_lengths = (cut, 2*length-cut)
        check(sum(new_lengths) == 2*length)
        check(sum(x//N for x in new_lengths) <= F(2*length, N))
        if length == 1:
            check(sum(F(x, N)-1 for x in new_lengths) <= 0)

# Each original Majorana skew pair has two identical singular slots.
for beta, M in product((31, 101, 730, 4097), (1, 7, 23)):
    t = F(M, beta)
    for n in range(1, 31):
        sigmas = sorted(F(rng.randrange(2*beta), beta) for _ in range(n))
        sigmas[0] = F(0)
        floor = prod(max(x, t) for x in sigmas)
        delta = prod(x*x+t*t for x in sigmas)
        check(floor*floor <= delta)
        for k in range(n+1):
            check(t**k * prod(sigmas[k:]) <= floor)
        check(max(x*x+t*t for x in sigmas) <= 5)

# Full even-pair expansion with a negative exponent. Every insertion
# contributes two rows, including a top term saturating all zero modes.
for beta, M, c, a0 in product((256, 4096), (64, 1024), (1, 3), (1, 7)):
    lam = 2
    H = F(a0, beta+lam*a0)
    for sites in (1, 2, 5, 9):
        n = 6*sites
        exact = sum(comb(n, j)*(-H)**j for j in range(n+1))
        check(exact == (1-H)**n)
        cost = sum(comb(n, j)*H**j*F(c*c*beta, M)**j for j in range(n+1))
        check(cost == (1+F(c*c*beta, M)*H)**n)
        check(cost <= (1+F(c*c*a0, M))**n)
        check((1+F(lam*a0, beta))**n*(1-lam*H)**n == 1)

# In units with log(beta)=t, an upper envelope e^-t <= 2^-t.
for t in range(128, 400):
    check(F(t**8, 2**t) < F(1, t))
    check(F(t, t*t) == F(1, t))
print(f"{passed} finite assertions passed")
