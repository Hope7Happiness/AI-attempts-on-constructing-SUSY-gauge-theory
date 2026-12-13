"""Quartet replacements at the vacuum and equal sea, with strict thresholds."""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations_with_replacement, product
from math import prod

checks = Counter()


def check(name, value):
    if not value:
        raise ArithmeticError(name)
    checks[name] += 1


for m in (F(0), F(1, 31), F(1, 7), F(1, 2)):
    for a in combinations_with_replacement((m, (1+3*m)/4, (1+m)/2, F(1)), 5):
        v = [(s*s-m*m)/(1-m*m) for s in a]
        u = [s*s for s in a]
        for threshold in (F(1, 32), F(1, 16), F(1, 4), F(1, 2)):
            zero, pos, high = F(0), F(0), F(0)
            left = Counter()
            for j, x in enumerate(v):
                mark = (1-x)*prod(u[:j]+u[j+1:])
                if x == 0:
                    zero += mark
                elif x <= threshold:
                    pos += mark
                else:
                    high += mark
                if x <= threshold and (m or x):
                    for p in range(1, 4):
                        left[p] += mark*a[j]**(2-p)/(1-x)
            for p in range(1, 4):
                right = prod(u)*sum(t**(-p) for t, x in zip(a, v)
                                    if x <= threshold and t)
                check("low", left[p] == right)
            if not m:
                check("high", high == prod(u)*sum((1-x)/x for x in v if x > threshold))
                check("trace", 5*prod(u)+pos+high == prod(u)*sum(1/x for x in v if x))
                check("forced", bool(zero) == (a.count(0) == 1))
            else:
                s = F(0)
                for bits in product(range(2), repeat=5):
                    z = prod(m*m*(1-x) if b else x for b, x in zip(bits, v))
                    s += z*sum(b for b, x in zip(bits, v) if x <= threshold)
                check("positive", s == m*m*(pos+zero))

# Upper power sum bound from blocks (j-1)^4 < i <= j^4.
# Rational upper bound for i^(-p/4) over each block except i=1.
for p in (1, 2, 3):
    lower_sum = upper_sum = F(1)
    for j in range(2, 50):
        n = j**4-(j-1)**4
        lower_sum += F(n, j**p)
        upper_sum += F(n, (j-1)**p)
        bound = F(4*j**(4-p), 4-p)
        check("power", lower_sum <= bound <= upper_sum+F(p, 4-p))
        check("dyadic slots", j**4 >= n > 0)
for j in range(2, 40):
    h = F(1, 2**j)
    beta = h**(-2)
    # Represent log beta by a square integer to test the exponents.
    l = (j+1)**2
    u, q = h*(j+1), h*l
    check("high odds", u**4/h**2 == q**2)
    check("smaller interval", u**4/(l*l*h**3) == h)
    check("square", u*u/h == q)
    for p in (1, 2, 3):
        a = [u**p*(2**k*u)**(4-2*p) for k in range(j+1)]
        check("first", a[0] == u**(4-p))
        if p == 2:
            check("sum squares", sum(a) == (j+1)*u*u)
        if p == 3:
            check("decrease", all(y*4 == x for x, y in zip(a, a[1:])))
            check("sum", sum(a) < F(4, 3)*a[0])
print("Overlap narrow first mark:", sum(checks.values()), "exact checks passed")
