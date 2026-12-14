"""Exact heat tests on a four-dimensional periodic cube and sparse grids."""
from collections import Counter
from fractions import Fraction as F
from itertools import product

counts = Counter()


def check(label, b):
    if not b:
        raise ArithmeticError(label)
    counts[label] += 1


# Each axis has two sites. Use x=e^(-2s) for the periodic walk, so
# the singleton probabilities are (1+x)/2 and (1-x)/2.
def kernel(x):
    return [((1+x)/2)**(4-i.bit_count())*((1-x)/2)**i.bit_count()
            for i in range(16)]


def action(g, v):
    return [sum(g[i ^ j]*v[j] for j in range(16)) for i in range(16)]


group = range(16)
xs = [F(i, 8) for i in range(9)]
for seed in range(1, 8):
    u = [F((i*i+3*i*seed+seed) % 11, 11)**2 for i in group]
    D = action(u, u)
    last = F(-1)
    for a in xs:
        x = a*a
        p = kernel(x)
        val = sum(z*t for z, t in zip(D, p))
        check("convolution", val == sum(z*z for z in action(kernel(a), u)))
        check("smoothing", last <= val <= D[0])
        check("mass", sum(p) == 1)
        last = val
        for b in xs:
            if b > a:
                continue
            q = kernel(b*b)
            check("semigroup", action(p, q) == kernel(x*b*b))
            lhs = sum(z*t*r for z, t, r in zip(D, p, q))
            check("two times", lhs <= q[0]*val)
            check("maximum", max(q) == q[0])

    # Test trace of the square after weighting two ordered positive
    # operators, retaining signed eigenvectors and all off diagonals.
    for c in (F(1, 4), F(2, 3), F(5, 2), F(8)):
        gap = F(1, 4)
        mass = [gap+2*i.bit_count() for i in group]
        e = [1/t if t <= c else F(0) for t in mass]
        # A rational smoothing majorant 2/(t*(1+t/c)).
        f = [2/(t*(1+t/c)) for t in mass]
        check("order", all(0 <= a <= b for a, b in zip(e, f)))

        def squared(v):
            k = [sum(t*(-1)**((i & j).bit_count())
                     for j, t in enumerate(v))/16 for i in group]
            a = sum(u[i]*u[j]*k[i ^ j]**2 for i, j in product(group, repeat=2))
            check("autocorrelation", a == sum(z*t*t for z, t in zip(D, k)))
            return a

        check("trace", squared(e) <= squared(f))

for N in (8, 13, 21, 27):
    for spacing in range(1, 8):
        sites = [i*spacing for i in range(N//spacing)]
        for r in range(N+1):
            largest = max(sum(min((x-t) % N, (t-x) % N) <= r for x in sites)
                          for t in range(N))
            check("ball", largest**4 <= (1+2*r//spacing)**4)
        # Tensor product of the one-dimensional grid. Include wrap.
        d = [sum((x+z) % N in sites for x in sites) for z in range(N)]
        check("total", sum(d)**4 == len(sites)**8)
        check("stationary", max(d)**4 == len(sites)**4)

for k in range(4, 60):
    # Tail survival 2^(-j), exponential multiplier at most 2^(j/2).
    b = sum(F(1, 2**(j//2)) for j in range(k))
    check("summability", b < 4)
    # For beta=2^(12k), the last tail is beta^(-1/2) log(beta)^2.
    # Use log(2)<1, beta^(1/4) cost and keep a beta^(-1/12) gain.
    if k >= 8:
        check("last tail", (12*k)**2*2**(3*k) <= 2**(5*k))
print("Wilson heat weights:", sum(counts.values()), "exact checks passed")
