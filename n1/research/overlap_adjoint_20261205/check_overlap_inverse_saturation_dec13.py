"""Exact mark, zero and row checks for the saturated inverse square."""
from fractions import Fraction as F
from itertools import combinations_with_replacement, product
from math import prod

checks = 0


def check(ok):
    global checks
    if not ok:
        raise AssertionError(checks)
    checks += 1


for n in range(1, 6):
    masks = list(product((0, 1), repeat=n))
    for v in combinations_with_replacement((0, 1, 2, 4, 8), n):
        # All factors in eighths.
        a = [prod(8-x if tag else x for x, tag in zip(v, s)) for s in masks]
        P = [sum(t for s, t in zip(masks, a) if sum(s) == j) for j in range(n+1)]
        for j in range(n):
            left = (j+1)*P[j+1]
            forced = low = high = 0
            for s, t in zip(masks, a):
                if sum(s) != j+1:
                    continue
                for x, mark in zip(v, s):
                    if not mark:
                        continue
                    if x == 0:
                        forced += t
                    elif x <= 2:
                        low += t
                    else:
                        high += t
            check(left == forced+low+high)
            for small in (False, True):
                right = sum(t*sum(8//x-1 for x, mark in zip(v, s)
                                  if not mark and x and (x <= 2) == small)
                            for s, t in zip(masks, a) if sum(s) == j)
                check(right == (low if small else high))
            if not j:
                check(forced == (0 if P[0] else P[1]))
        for m2 in (0, 1, 2, 4, 8):
            b = [8*x+m2*(8-x) for x in v]
            pf = prod(b)
            check(pf == sum(t*m2**j*8**(n-j) for j, t in enumerate(P)))
            adj = 64*sum(prod(b[:i]+b[i+1:]) for i in range(n))
            derivative = sum(j*t*m2**(j-1)*8**(n-j)
                             for j, t in enumerate(P) if j)
            check(adj == n*pf+(8-m2)*derivative)
            if not pf:
                check(adj == P[1]*8**n)
                check(all(x*prod(b[:i]+b[i+1:])**2 == 0 for i, x in enumerate(b)))
            else:
                check(adj == sum(64*pf//x for x in b))

# Trial matrix in a signed orthonormal eigenbasis. Off-diagonal
# and imaginary entries contribute to the last term of (5).
for d in range(1, 7):
    for k in range(-d, d+1):
        if not k:
            continue
        x = F(k, d)
        for a, b, c, e in product(range(-2, 3), repeat=4):
            direct = (1/x-x*a)**2+(x*b)**2+(x*c)**2+(x*e)**2
            square = 1/x**2-2*a+x**2*(a*a+b*b+c*c+e*e)
            check(direct == square >= 0)
            check((x*x)*direct == 1-2*x*x*a+x**4*(a*a+b*b+c*c+e*e))
print("Overlap inverse saturation:", checks, "exact checks")
