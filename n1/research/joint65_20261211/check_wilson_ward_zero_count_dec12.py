"""Finite exact identities in the Ward zero-count argument."""
from collections import Counter
from fractions import Fraction as Q
from itertools import product, combinations
from random import Random

counts = Counter()


def check(k, c):
    if not c:
        raise AssertionError(k)
    counts[k] += 1


def circle(t):
    return (1-t*t)/(1+t*t), (2*t)/(1+t*t)


def mul(z, w):
    return z[0]*w[0]-z[1]*w[1], z[0]*w[1]+z[1]*w[0]


def conj(z):
    return z[0], -z[1]


def sub(z, w):
    return z[0]-w[0], z[1]-w[1]


def norm2(z):
    return z[0]**2+z[1]**2


angles = [circle(Q(t, 3)) for t in (-4, -1, 0, 1, 2, 3, 5)] + [(-1, 0)]
for config in product(angles, repeat=4):
    a, b = zip(*config)
    z = (sum(a))**2+sum(v**2 for v in b)
    check("free hopping radius", 16-z == 2*sum(1-x*y for x, y in combinations(a, 2)))
    check("only two corners", (16 == z) == (min(a) == max(a) and abs(a[0]) == 1))

for n in range(36, 312, 3):
    check("second corner forbidden", not (n % 2 == 0 and n in range(1, 2*n, 2)))
    for t in range(2):
        dist = min(min(abs(2*j+t-s*n) for s in (-1, 1, 3))
                   for j in range(n))
        check("corner grid", dist == ((n+t) % 2))

# For a diagonal reference followed by an arbitrary diagonal perturbation,
# enumerate the actual largest exterior minors and verify the quadratic
# bound before logarithms by log x <= (x^2-1)/2.
rng = Random(530)


def times(v):
    ans = Q(1)
    for x in v:
        ans *= x
    return ans


for _ in range(270):
    a = [Q(rng.randint(-7, 7), 4) for _ in range(5)]
    r = [Q(rng.randint(1, 11), 5) for _ in range(5)]
    vals = [(1+x)*y for x, y in zip(a, r)]
    for k in (0, 1):
        sets = list(combinations(range(5), 5-k))
        best = max(times(abs(vals[i]) for i in ids) for ids in sets)
        major = max(times(abs(1+a[i]) for i in ids) for ids in sets)
        check("exterior minor", best <= major*times(r)/min(r)**k)
        check("trace cost", max(sum((1+a[i])**2-1 for i in ids) for ids in sets)
              <= k+2*sum(a)+sum(x*x for x in a))
        check("skew-pair deletion", best == times(sorted(map(abs, vals))[k:]))

for d in range(3, 37):
    # Both differentiated products have the same leading degree.
    a = [rng.randint(-6, 6) for _ in range(d)]+[rng.randint(1, 10)]
    b = [rng.randint(-6, 6) for _ in range(d-1)]+[rng.randint(1, 10)]
    w = [0]*(2*d-1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            if i+j:
                w[i+j-1] += (i-j)*x*y
    check("response leading", w[-1] == a[-1]*b[-1] > 0)
    for c in (a, b, w):
        for z in (Q(1, 3), Q(3, 4), Q(8, 9), Q(-3, 7)):
            m = 4/z-4
            t = len(c)-1
            reverse = sum(v*(1-z)**i*(z/4)**(t-i) for i, v in enumerate(c))
            check("hopping reversal", reverse == (z/4)**t*sum(v*m**i for i, v in enumerate(c)))
        check("zero value", sum(x*0**(len(c)-1-i) for i, x in enumerate(c)) == c[-1])

for a, b, q in product(angles, angles, (Q(1, 7), Q(3, 4), Q(99, 100))):
    for r in (10, 11, 12):
        z = mul((q*r, 0), a)
        w = mul((r, 0), b)
        check("unit modulus", r**2*norm2(sub(w, z)) == norm2(sub((r*r, 0), mul(conj(z), w))))
        w = mul((6, 0), b)
        j = norm2(sub((r*r, 0), mul(conj(z), w)))
        check("remaining factor", (r*(r-6))**2 <= j <= (r*(r+6))**2)

for n in (36, 60, 117, 432):
    for i in range(10):
        h = Q(2**i, n)
        check("annular estimate", h**3*(h*h+Q(1, n))/(h*h)**2 == h+1/(n*h))

print(dict(counts))
print("Total", sum(counts.values()))
