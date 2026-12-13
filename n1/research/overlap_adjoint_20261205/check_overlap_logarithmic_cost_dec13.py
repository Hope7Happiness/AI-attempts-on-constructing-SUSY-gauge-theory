"""Exact polynomial, threshold and integration checks on the full list."""
from fractions import Fraction as F
from itertools import combinations_with_replacement, product
from math import comb, prod

checks = 0


def check(ok):
    global checks
    if not ok:
        raise AssertionError(checks)
    checks += 1


# Squared spectral values v/d, h^2 and m^2 = H/T and M/T.
d, T = 4, 16
for n in range(1, 6):
    for v in combinations_with_replacement(range(d+1), n):
        masks = list(product((0, 1), repeat=n))
        weights = [prod((d-x if tag else x) for x, tag in zip(v, S)) for S in masks]
        P = [sum(z for z, S in zip(weights, masks) if sum(S) == j) for j in range(n+1)]
        check(sum(P) == d**n)
        for H in (1, 4):
            grown = [prod(d-x if tag else T*x+H*(d-x)
                          for x, tag in zip(v, S)) for S in masks]
            for j in range(n+1):
                total = sum(z for z, S in zip(grown, masks) if sum(S) == j)
                active = sum(z for z, w, S in zip(grown, weights, masks)
                             if sum(S) == j and w > 0)
                check(total == sum(comb(l, j)*H**(l-j)*T**(n-l)*P[l]
                                   for l in range(j, n+1)))
                check(total >= active)
                if j == 0 and 0 in v:
                    check(total > active == 0)
            for M in (0, 1, 4, 9, 16):
                plus = sum(z*(M+H)**sum(S) for z, S in zip(grown, masks))
                check(plus == prod(T*x+(M+2*H)*(d-x) for x in v))
                if M > 4:
                    original = prod(T*x+M*(d-x) for x in v)
                    check(plus*T**n <= original*(T+8*H)**n)

for T in range(12, 32):
    for v, M, H in product(range(T+1), range(T+1), (1, 2, 3)):
        check(T*v+H*(T-v) >= max(T*v, T*H))
        if M:
            check((M+H)*max(v, M) >= M*max(H, v, M))
        check(T*v+M*(T-v) >= T*max(v, M))

# Singular values 2^{-r} or zero. Keep a forced marked label;
# logarithms in units of log 2. The integrated count is a finite
# sum on dyadic subintervals, including partial repeats at thresholds.
for r in combinations_with_replacement(range(5), 3):
    for marked in product((False, True), repeat=3):
        for mass in (1, 3, 5):
            tags = [min(x, mass) if a else x for x, a in zip(r, marked)]
            for h in range(6):
                value = max(0, mass-h)+sum(max(0, x-h) for x in tags)
                for u in range(h, 7):
                    smaller = max(0, mass-u)+sum(max(0, x-u) for x in tags)
                    integral = sum(1+sum(x > k for x in r) for k in range(h, u))
                    check(0 <= value-smaller <= integral)
                    actual = 1+sum(x >= u for x in r)
                    check((actual-1-sum(marked))*(u-h) <= value)
                    massive = (mass >= u)*actual
                    check(massive*(u-h) <= value)

# Integral of t^4 dt/t, log contribution and the fourth-power scale.
for i in range(1, 71):
    h = F(1, 2**i)
    for j in range(i, 86):
        u = F(1, 2**j)
        integral = sum(F(15, 64)*F(1, 16**k) for k in range(i, j))
        check(integral == (h**4-u**4)/4)
        check(integral <= h**4/4)
check(F(221, 220)+1 == F(441, 220))
check(F(221, 220) < 2)
check(F(1, 2)+F(1, 4)+F(1, 4) == 1)
print("Overlap logarithmic cost:", checks, "exact checks")
