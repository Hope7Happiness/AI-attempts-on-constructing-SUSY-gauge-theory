"""Exact coefficient recursion, probability and fourth-power tests."""
from fractions import Fraction as F
from itertools import combinations_with_replacement
from math import comb, factorial, prod

checks = 0


def check(ok):
    global checks
    if not ok:
        raise AssertionError(checks)
    checks += 1


def elementary(w):
    a = [1]+[0]*len(w)
    for x in w:
        for j in range(len(w), 0, -1):
            a[j] += x*a[j-1]
    return a


for n in range(2, 10):
    for w in combinations_with_replacement((0, 1, 2, 3, 6), n):
        if not max(w):
            continue
        s, y, z = [sum(x**l for x in w) for l in (1, 2, 3)]
        check(y*y <= s*z)
        a = elementary(w)
        b = [elementary(w[:i]+w[i+1:]) for i in range(n)]
        total = F(1)
        last = 0
        for r in range(n):
            if 2*r*max(w) > s:
                break
            check(a[r] > 0 and a[r+1] > 0)
            pi = [F(x*t[r-1], a[r]) if r else F(0) for x, t in zip(w, b)]
            check(sum(pi) == r)
            M = sum(p*x for p, x in zip(pi, w))
            check((r+1)*a[r+1] == (s-M)*a[r])
            check(M <= F(2*r*y, s) and 2*M <= s)
            if r:
                for p, x, u in zip(pi, w, prev):
                    check(p == r*x*(1-u)/(s-last))
                    check(p <= F(2*r*x, s))
            check(abs(M/s-F(r*y, s*s))+(M/s)**2 <= F(12*r*r*z, s**3))
            total *= F(s-M, s)
            check(total == F(factorial(r+1)*a[r+1], s**(r+1)))
            prev, last = pi, M

# Scalar polynomial bounds for -log(1-x)-x, pair counts,
# ordered choices, shell powers and the physical block constant.
for n in range(1, 32):
    for j in range(n+1):
        x = F(j, 2*n)
        check(sum(x**k/k for k in range(2, 40)) <= x*x/(2*(1-x)) <= x*x)
        check(comb(n, 2)-comb(n-j, 2) == j*(2*n-j-1)//2)
        check(prod(n-h for h in range(j))*factorial(n-j) == factorial(n))
    q = F(1, 2**n)
    check(sum(4**h for h in range(n)) <= F(1, 3)/q**2)
    check(sum(1 for h in range(n)) == n)
    N = 32*3**n
    b = 3**n
    check(N**4*F(2, b+1)**4 == F(64*b, b+1)**4)
check(12*F(2, 4) == 6)
check(F(6, 2) == 3)
print("Overlap distinct quartets:", checks, "exact checks")
