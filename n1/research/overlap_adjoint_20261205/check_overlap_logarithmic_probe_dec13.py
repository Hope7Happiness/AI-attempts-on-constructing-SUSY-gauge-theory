"""Exact spectral inequalities and full polynomial checks for the probe bound."""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations, product

counts = Counter()


def check(label, statement):
    if not statement:
        raise ArithmeticError(label)
    counts[label] += 1


# Powers of two represent logarithmic positions in a common unit.
for base, k in product((2, 3), range(1, 13)):
    h = F(1, base**2)
    m = h/base**(2*k)
    for l in range(-2, 2*k+3):
        r = h*F(1, base)**l
        for v in (r*r, F(0)):
            slot = m*m/(v+m*m*(1-v))
            j = 2*k if not v else min(2*k, max(0, l))
            check("gap", slot <= m*m/max(m*m, v))
            check("chord", slot <= m*m/(h*h)+F(j, 2*k))
            for scale in (k, k+1, 2*k, 3*k):
                # The marked log at a sea <= sqrt(mh) clips at scale.
                cost = scale if not v else min(scale, max(0, l))
                check("marked", j <= 2*cost)
                if not v:
                    check("zero", slot == 1 and 2*cost >= 2*k)
            if v:
                check("unmarked", j <= max(0, l))

for n in range(1, 7):
    for j in range(n+1):
        labels = list(range(n))
        v = [F((5*i+j)%7, 6) for i in labels]
        z = F(1, 4)
        total = F(0)
        clipped = F(0)
        for subset in combinations(labels, j):
            weight = F(1)
            for i in labels:
                weight *= (1-v[i]) if i in subset else v[i]
            if any(v[i] == 0 and i not in subset for i in labels):
                check("forced", weight == 0)
            total += weight
            clipped += weight*sum(z*z/(x+z*z*(1-x)) for x in v)
        check("count", 0 <= clipped <= n*total)

for cap in (2, 4, 6, 10):
    for a, b in product(range(cap+1), range(11)):
        if (a+b) % 2:
            continue
        for t in (F(1, 17), F(2, 3), F(1), F(3, 2), F(7)):
            check("terminal", int(b == 0) <= max(1, 1/t)**cap*t**(a+b))

# Check the singular-value inequality with d^2 representing the summed excess.
for m, n in product((F(1, 4), F(1, 17)), range(1, 12)):
    v = [F((5*i+n) % 12, 11) for i in range(n)]
    diag = [1/(z+m*m*(1-z)) for z in v]
    for t in range(7):
        tau = F(t, 9)
        singular = [F((i*t+n) % 8, 9) for i in range(n)]
        excess = sum(max(0, x**4-tau**4) for x in singular)
        for shift in range(n):
            val = sum(x*x*singular[(i+shift) % n]**2*diag[i]
                      for i, x in enumerate(singular))
            check("singular", val <= tau**4*sum(diag)+excess/(m*m))

# A finite version of the concavity step for all rational powers a/b.
# Clear radicals using x_i = y_i^b.
for p in range(1, 16):
    for j, k, x in product(range(1, p+1), range(1, 5), range(2, 9)):
        q = F(k, 5)
        check("moment", (1-q+q*x**j)**p <= (1-q+q*x**p)**j)
check("scale", 2-F(3, 2)*F(221, 220) == F(217, 440))
check("physical", (1+F(221, 220))/2 == F(441, 440))
print("Overlap logarithmic probe:", sum(counts.values()), "exact checks passed")
