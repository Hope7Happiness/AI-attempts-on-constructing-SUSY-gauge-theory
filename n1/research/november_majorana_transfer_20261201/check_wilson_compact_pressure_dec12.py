"""Exact comparisons of the two seam changes and normalized exceptions."""
from collections import Counter
from fractions import Fraction as F
from itertools import product
from random import Random


checks = Counter()
rng = Random(8861)


def ck(key, value):
    if not value:
        raise AssertionError(key)
    checks[key] += 1


b = F(1, 4)+F(1, 440)
r = 1+F(1, 220)
ck('mass threshold', b == F(111, 440))
ck('cut tail', 1-2*b == F(109, 220))
ck('gap', 0 < b < 1)
ck('short interval', 4*b > r)
ck('secants', r/2 == F(221, 440) < 1)
ck('event scale', F(2, 3) < F(99, 100) < 1 < r)
for N in range(8, 600):
    n = (N+7)//8*8
    ck('period', N <= n < N+8 and n % 8 == 0)
    ck('surface', F(1, n)+F(1, N) <= F(2, N))
    ck('seams', 3*24*n**3 == 72*n**3)
    ck('root', 6*n**4 == 1536*(n//4)**4)

for j in range(500):
    # Costs in log units. p_4 bounds the restricted log integral from
    # above, while p_1 at full weight is bounded below by p_4 minus S.
    source, free, pure = [F(rng.randint(-120, 120), 19) for _ in range(3)]
    E, S, twist, cap = [F(rng.randint(1, 60), 100) for _ in range(4)]
    low = pure+free+source-E-twist-cap
    p4 = low+F(rng.randint(0, 90), 31)
    p1 = p4+F(rng.randint(-100, 100), 100)*S
    ck('true partition', p1 >= low-S)
    for p in range(1, 8):
        clip = p*(source+free)+E
        ck('normalized', clip+p*(pure-p1) <= E+p*(E+S+twist+cap))

for i in range(2, 240):
    a = F(1, i)
    e = a*a
    for s in (-1, 1):
        for left, right in product((-e, 0, e), repeat=2):
            f = lambda x: (4*x+3)*x
            slope = (f(s*a)+right-f(0)-left)/(s*a)
            ck('secant error', abs(slope-3) <= 4*a+2*e/a)
            ck('balanced', e/a == a)
    # The good set is compared to its weighted mass before logging.
    for mass in [F(1, i), F(1, i*i), F(i-1, i)]:
        P = mass/2
        for retention in (0, F(1, 2), 1):
            ck('intersection', mass-P*retention >= mass/2)
    t = F(i, i+1)
    gauge = [1-t, t]
    for sign in (-1, 1):
        signed = [-a, 2*sign*a]
        if sum(w*x for w, x in zip(gauge, signed)) > 0:
            majorant = [abs(x)+a for x in signed]
            for event in product((0, 1), repeat=2):
                left = sum(w*x*y for w, x, y in zip(gauge, event, majorant))
                right = sum(w*x for w, x in zip(gauge, event))*sum(
                    w*x*x for w, x in zip(gauge, majorant))
                ck("change of measure", left*left <= right)
print(dict(checks))
print("Total", sum(checks.values()))
