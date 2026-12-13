"""Exact finite Wilson sign and interval tests. Li Botao, OpenAI Codex GPT-6 /root."""
from fractions import Fraction as F
from itertools import product

checks = 0


def check(statement):
    global checks
    if not statement:
        raise AssertionError(checks)
    checks += 1


def reading(rho, q, plus):
    den = 1 + 2*q*rho + rho**2
    return ((1 if plus else rho**2) + q*rho) / den


check(F(99, 100)*F(59, 100) - F(41, 100)*F(141, 100) == F(6, 1000))
check(F(41, 100)**2 > F(1, 6) > F(1, 8) > F(9, 100))
check(F(4, 5)**4*1024 > 419)
check(419 - 32 - 1 == 386 and F(33, 386) < F(9, 100))
check(1 - F(33, 1024) > F(61, 64) and F(33, 1024) < F(3, 64))
check(F(3, 61) < F(1, 16))
ratios = [F(1, 4), F(41, 100), F(1, 2), F(3, 4), F(1), F(3, 2), F(2)]
qs = [F(-99, 100), F(-2, 3), F(0), F(1, 2), F(99, 100)]
for r in [F(207, 500), F(5, 12), F(3, 7)]:
    d = r*(1+r)/(1-r)
    check(F(49, 50) < d < 2)
    check(d/(1+r) == r/(1-r))
    check(d*reading(r, 1, True) + reading(r, -1, False) == 0)
    for u, v, q, p in product(ratios + [r], ratios + [r], qs, qs):
        rp, rm = 1+2*q*u+u*u, 1+2*p*v+v*v
        wp, wm = 1+q*u, v*v+p*v
        fp, fm = rp/d, rm
        plus, minus = reading(u, q, True), reading(v, p, False)
        num, det = rp*wm-rm*wp, fp*wm+fm*wp
        check(num == (minus-plus)*rp*rm)
        check(det == (d*plus+minus)*fp*fm)
        if max(u, v) <= r:
            check(plus > 1/(1+r) and -r/(1-r) < minus < r/(1+r))
            check(num < 0 < det)
        if num >= 0:
            check(max(u, v) >= 1)
        if det <= 0 and num >= 0:
            check(plus <= 0 and u > 1)
        if det <= 0 and num < 0:
            check(minus < 0 and v < 1 and p*v < -v*v)
        if det <= 0 and u < 1:
            K = d/(1+u)
            check(minus < -K and K/(1+K) < v < 1)
            check(p < 0 and p*p > 1-1/(1+2*K)**2)
for K, x in product([F(49, 100), F(1, 2), F(4, 5), F(2)],
                    [F(i, 100) for i in range(201)]):
    upper = -K-(1+K)*x*x+(1+2*K)*x
    check(upper == -(1-x)*(K-(1+K)*x))
    check((upper > 0) == (K/(1+K) < x < 1))
    if x <= F(3, 10):
        check(upper <= -F(7, 10)*F(43, 1000))
    check((K+(1+K)*x*x)**2 - 4*K*(1+K)*x*x == (K-(1+K)*x*x)**2)
# An atom at the upper cut is charged in full.
for weights in [(20, 13, 8, 6, 1), (30, 9, 7, 5, 2)]:
    for cumulative in product(range(-3, 5), range(-4, 6), range(-4, -1),
                              range(-5, -1), range(-4, -1)):
        delta = [cumulative[0]] + [cumulative[i]-cumulative[i-1] for i in range(1, 5)]
        integral = sum(x*y for x, y in zip(weights, delta))
        diffs = [weights[i]-weights[i+1] for i in range(4)] + [weights[-1]]
        check(integral == sum(x*y for x, y in zip(diffs, cumulative)))
        check(integral <= weights[0]*max(0, *cumulative[:2])-2*weights[2])
        if integral >= -weights[2]:
            check(weights[0]*max(cumulative[:2]) >= weights[2])
print("Wilson common diagonal and mixed reversal:", checks, "exact checks")
