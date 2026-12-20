"""Exact checks for the static trace and full Gauss projection."""
from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import comb, prod

checks = 0


def check(condition):
    global checks
    if not condition:
        raise AssertionError(checks)
    checks += 1


def character(l):
    return Counter(range(-l, l+1, 2))


def multiply(a, b):
    polynomial = Counter()
    for i, v in a.items():
        for j, w in b.items():
            polynomial[i+j] += v*w
    return polynomial


def haar(a):
    # Constant Laurent coefficient with the SU(2) Weyl density.
    return a[0]-F(a[-2]+a[2], 2)


def spins():
    for i, j in product(range(18), repeat=2):
        p = multiply(character(i), character(j))
        cg = sum((character(l) for l in range(abs(i-j), i+j+1, 2)), Counter())
        check(cg == p)
        check(haar(p) == int(i == j))
        check(sum(p.values()) == (i+1)*(j+1))
    check(haar(multiply(character(1), character(1))) == 1)
    for n in range(1, 6):
        lists = list(product(range(4), repeat=n))
        # Exponentiate a positive multiplicity operator before tracing.
        eigen = {j: (F(1, 2+sum(j)), F(1, 4+sum(i*i for i in j))) for j in lists}
        for period in (3, 4, 7):
            stat = {j: sum(x**period for x in eigen[j]) for j in lists}
            mass = {j: prod(i+1 for i in j)*stat[j] for j in lists}
            total = sum(mass.values())
            neutral = mass[(0,)*n]
            check(total >= neutral > 0)
            for signs in product((1, -1), repeat=n):
                value = sum(stat[j]*prod(sum(character(i).values())*s**i
                            for i, s in zip(j, signs)) for j in lists)
                check(abs(value-neutral) <= total-neutral)
            mean = sum(sum(j)*mass[j] for j in lists)/total
            for k in range(n+1):
                denom = sum(mass[j] for j in lists if not any(j[:k]))
                check(denom >= neutral)
                distance = sum(abs(w/total-(0 if any(j[:k]) else w/denom))
                               for j, w in mass.items())
                check(distance == 2*(1-denom/total))
                check(distance <= 2*k*mean/n)
            laplace = sum(3**sum(j)*w for j, w in mass.items() if any(j))
            for cutoff in range(3*n+1):
                tail = sum(w for j, w in mass.items() if sum(j) > cutoff)
                check(3**(cutoff+1)*tail <= laplace)


def counts():
    for n in range(1, 6):
        for k in range(1, 8):
            total, entries = 0, 0
            for j in product(range(k+1), repeat=n):
                if sum(j) > k:
                    continue
                d = prod(x+1 for x in j)
                check(d*d <= 4**sum(j))
                entries += d*d
                total += 1
            check(total == comb(n+k, k))
            check(entries <= 4**k*comb(n+k, k))
    for n in range(1, 8):
        for x in (F(1, 5), F(1, 9), F(1, 32)):
            # Independent expansion with dimension squared, degree 2 per site.
            entries = sum(x**sum(l)*prod((i+1)**2 for i in l)
                          for l in product(range(3), repeat=n) if any(l))
            check(entries == (1+4*x+9*x*x)**n-1)
    check(F(31, 32)-1 == -F(1, 32))


if __name__ == "__main__":
    spins()
    counts()
    print(checks, "exact checks")
