"""Exact finite checks for the two-sided necessary mass window."""
from fractions import Fraction as F
from itertools import product
from math import factorial

checks = 0


def check(test):
    global checks
    if not test:
        raise AssertionError(checks)
    checks += 1


# Line starts move by at most one level spacing. Work cyclically
# near both ends of the lift. Include the last three extra cubes.
for N, S, r in product((127, 192, 233), (1, 3, 8), (2, 3, 5)):
    R = r*S
    for x in range(N):
        count = 0
        for y in range(S+1, N+1, S+1):
            if any((x-v) % N <= 3*R or (v-x) % N <= 3*R
                   for v in (y-S-1, y-1)) or y-S-1 <= x < y:
                count += 1
        check(count+3 <= 7+2*((6*R+S+1)//(S+1)))

for b, S, D in product(range(1, 11), range(1, 10), range(0, 301)):
    full = max(0, D//(S+1)-b)+2+b-1
    check(full*(S+1) >= D)
    check((D//(S+1)-b+2+b-1)*(S+1) > D)

# After summing unmarked cycles only occupied pairs receive
# a second potential. The ordered marked series has the same
# multiplicities as the product of two exponential series.
for state in product(range(3), repeat=6):
    check(sum(state) <= 12)
for l in range(1, 16):
    marked = sum(F(l, factorial(i)*factorial(l-i)) for i in range(l+1))
    check(marked == F(2**l, factorial(l-1)))

for k in range(1, 99):
    sigma = F(k, 3200)
    A = max(10**8, 1000/sigma)
    xi = 16*sigma
    check(1-8*sigma == 1-xi/2)
    check((1-3*sigma)*A-(1-8*sigma)*A == 5*sigma*A)
    check(5*sigma*A-3 > 100)
    check(A*(F(1, 50000)-F(1, 200000))-3 > 100)
    check(2*A-30*A == -28*A)
    check(2*A+2 < 3*A)
    check(F(1, 2)*xi == 8*sigma)

# Real normalized partitions in a common interval.
for n in range(2, 51):
    err = F(1, n)
    for j in range(21):
        thermal = 1-F(j, 20)*err
        check(1/thermal <= 2)
        for k in range(j, 21):
            periodic = 1-F(k, 20)*err
            check(0 <= (1-periodic/thermal)/2 <= err)

# Floors in the mass hypotheses, g / 2 = 1/sqrt(beta).
for j in range(4, 200):
    beta = F(j)**4
    g = F(2, j**2)
    check(beta*g*g == 4)
    for c0 in (F(1, 2), F(1, 3), F(1, 11), F(1, 32)):
        d = int(c0*j)
        if d == 0:
            continue
        check(d >= c0*j/2)
        check(F(1, d*d) <= 4/c0**2*g/2)
        check(4*g/2 > g*g)
    check(F(3, 4)*g/4/g**2 == F(3*j*j, 32))
print("Wilson coupling window:", checks, "exact checks")
