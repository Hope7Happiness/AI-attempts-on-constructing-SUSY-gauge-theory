"""Exact finite identities. No estimate on an interacting integral is tested."""
from collections import Counter
from fractions import Fraction as Q
from itertools import product
from math import comb, factorial

counts = Counter()


def check(key, ok):
    if not ok:
        raise AssertionError(key)
    counts[key] += 1


def shift(t, i, h):
    return tuple(x + (h if k == i else 0) for k, x in enumerate(t))


def value(t, n):
    quot, rem = zip(*(divmod(x, n) for x in t))
    a, b, c = rem
    return (-1 if sum(quot) % 2 else 1)*((a+5)*(b+2)**2 + 13*c + a*b*c + (a == b))


def delta(t, n, orders, h):
    ans = 0
    for offsets in product(*(range(a+1) for a in orders)):
        w = 1
        for a, i in zip(orders, offsets):
            w *= comb(a, i)*(-1)**(a-i)
        ans += w*value(tuple(x+i*h for x, i in zip(t, offsets)), n)
    return Q(ans, h**sum(orders))


def central(t, n, steps):
    if not steps:
        return value(t, n)
    i = steps[-1]
    return Q(central(shift(t, i, 1), n, steps[:-1])
             - central(shift(t, i, -1), n, steps[:-1]), 2)


for n, orders in product((7, 8, 15, 36), product(range(3), repeat=3)):
    steps = [i for i, a in enumerate(orders) for _ in range(a)]
    for t in ((-1, n, 3), (0, 0, 0), (n-1, 0, 1), (3, 5, 2*n-1)):
        u = tuple(x-a for x, a in zip(t, orders))
        check("centered and seam", central(t, n, steps) == delta(u, n, orders, 2))
        for h in (1, 2, 4, 8):
            # Telescoping the j translation averages, in row order.
            pts = [u]
            extra = Q(0)
            for i in steps:
                higher = shift(orders, i, 1)
                extra += Q(h, 2*len(pts))*sum(delta(v, n, higher, h) for v in pts)
                pts += [shift(v, i, h) for v in pts]
            check("difference telescope", delta(u, n, orders, 2*h)
                  - delta(u, n, orders, h) == extra)

for j in range(17):
    for d in (128*(j+1), 129*(j+1), 257*(j+1), 10**5, 10**9):
        H = 1 << ((d//(64*(j+1))).bit_length()-1)
        check("largest step", 2 <= H and 64*(j+1)*H <= d < 128*(j+1)*H)
        h = 1
        while h <= H:
            check("disk", 32*(j+j*h) <= d and 64*(j+1)*h <= d)
            h *= 2

# Ordinary Taylor coefficients. The scale parameter is the additive increment.
degree = 9


def mul(x, y):
    return [sum(x[i]*y[j-i] for i in range(j+1)) for j in range(degree+1)]


def det(x, y, u, v):
    return [a-b for a, b in zip(mul(x, y), mul(u, v))]


def ratio(x, z):
    y = []
    for k in range(degree+1):
        y.append(Q(x[k]-sum(z[k-i]*y[i] for i in range(k)), z[0]))
    return y


def deriv(x, k):
    return factorial(k)*x[k]


def product_rule(x, y, k):
    return sum(comb(k, i)*deriv(x, i)*deriv(y, k-i) for i in range(k+1))


for seed in range(1, 48):
    def series(a):
        return [(seed*(i+1)**a + 3*a*i+2) % 19-9 for i in range(degree+1)]
    z = [seed+1] + series(3)[1:]
    c1, c2, t1, t2, dc1, dc2 = (series(a) for a in (1, 2, 4, 5, 6, 7))
    s1 = [a-2*b for a, b in zip(dc2, t1)]
    s2 = [a-2*b for a, b in zip(dc1, t2)]
    check("Ward cancellation", det(s2, t1, s1, t2) == det(dc1, t1, dc2, t2))
    for x, y, u, v in ((s2, t1, s1, t2), (c1, t2, c2, t1)):
        direct = ratio(det(x, y, u, v), mul(z, z))
        a, b, c, d = (ratio(w, z) for w in (x, y, u, v))
        for k in range(degree+1):
            check("normalized determinant", deriv(direct, k) ==
                  product_rule(a, b, k)-product_rule(c, d, k))

    # Compose a logarithmic exponential with log(1+u/(1+m)).
    v = Q(seed+1, 13)
    logseries = [0] + [Q((-1)**(i+1), i)/v**i for i in range(1, degree+1)]
    power = [1]+[0]*degree
    composed = [0]*(degree+1)
    for i in range(degree+1):
        composed = [x + y*Q(seed**i, factorial(i)) for x, y in zip(composed, power)]
        power = mul(power, logseries)
    for k in range(degree+1):
        check("mass chain", composed[k] == comb(seed, k)/v**k)

print(dict(counts))
print(sum(counts.values()), "exact checks")
