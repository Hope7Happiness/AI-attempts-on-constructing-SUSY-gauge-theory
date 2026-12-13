"""Quartet identities. All comparisons use exact rational arithmetic."""
from fractions import Fraction as F
from itertools import combinations_with_replacement
from math import prod

checks = 0


def check(ok):
    global checks
    if not ok:
        raise AssertionError(checks)
    checks += 1


# Accumulate a finite positive gauge mixture. The states with
# one zero contribute to P2 and do not contribute to (4).
for n in range(1, 6):
    amounts = {(p, t): [0, 0] for p in (1, 2) for t in range(1, 5)}
    P0 = P2 = sat = trace = odds = 0
    for index, roots in enumerate(combinations_with_replacement(range(6), n)):
        r = [F(x, 5) for x in roots]
        v = [x*x for x in r]
        w = 1+index % 7
        p0 = w*prod(v)
        marked = [w*(1-x)*prod(v[:i]+v[i+1:]) for i, x in enumerate(v)]
        P0 += p0
        P2 += sum(marked)
        sat += sum(a for a, x in zip(marked, v) if not x)
        if p0:
            trace += p0*sum(1/x for x in v)
            odds += p0*sum((1-x)/x for x in v)
        else:
            check(all(a == 0 or x == 0 for a, x in zip(marked, v)))
        for (p, t), totals in amounts.items():
            lo = sum(p0/x**p for x in r if 0 < x <= F(t, 5))
            mark = sum(a*x**(2-p)/(1-x*x) for a, x in zip(marked, r)
                       if 0 < x <= F(t, 5))
            check(lo == mark)
            totals[0] += lo
            totals[1] += mark
            high = sum(a for a, x in zip(marked, r) if x > F(t, 5))
            check(high == p0*sum((1-x*x)/(x*x) for x in r if x > F(t, 5)))
    check(0 < sat < P2)
    check(trace == n*P0+P2-sat)
    check(odds == P2-sat)
    for (p, t), (lo, mark) in amounts.items():
        check(lo/P0 == (P2/P0)*(mark/P2))
        if p == 1:
            check(lo**2 <= n*P0*trace)

# Massive mark formula at individual slots. For p=1 square the
# nonnegative expressions to avoid representing irrational roots.
for n in range(2, 31):
    for i in range(n+1):
        v = F(i, n)
        for j in range(1, n+1):
            m = F(j, n)
            b = v+m*m*(1-v)
            prob = m*m*(1-v)/b
            check(1/b == 1+(1-m*m)*prob/(m*m))
            check(0 <= prob <= 1 and b >= v)
            if i < n:
                check((prob/(m*m*(1-v)))**2*b == 1/b)
                check(prob/(m*m*(1-v)) == 1/b)
            if not i:
                check(prob == 1)
            q2 = F(1, n+1)
            if v:
                a = (1-v)/v
                x = q2*(1-v)
                w = 2*(1-v)/(v+x)-(1-v)/(v+2*x)
                check(a-w == 2*a*x*x/((v+x)*(v+2*x)))
                check(0 <= a-w <= 2*q2*q2/v**3)
                check(0 <= w <= 2/q2)
for k in range(1, 41):
    scale = 2**(4*k)
    log_unit = k*k
    q = F(log_unit, scale)
    check(q**4*scale == F(log_unit**4, scale**3))
    check(q**2/F(k**3, scale) == F(k, scale))
print("Overlap first mark inverse:", checks, "exact checks")
