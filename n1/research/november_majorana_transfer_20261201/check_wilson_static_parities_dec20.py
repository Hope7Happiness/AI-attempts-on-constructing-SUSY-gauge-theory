"""Exact checks of the two-site parity comparison and selection arguments."""
from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import prod

checks = Counter()


def check(tag, value):
    if not value:
        raise AssertionError(tag)
    checks[tag] += 1


def pair(l):
    return (1, 1)+l[2:]


def fuse(l, t):
    return (0, t)+l[2:]


def weight(l, dim):
    return prod(i+1 for i in l) if dim else 1


def sector_tests():
    for dim in (False, True):
        parity = [l for l in product(range(5), repeat=5) if
                  all(t % 2 == 0 for t in l[2:])]
        even = {l for l in parity if l[0] % 2 == l[1] % 2 == 0}
        odds = {l for l in parity if l[:2] == (1, 1)}
        for x in (0, 2):
            src = {l for l in even if l[:2] == (0, x)}
            check("onto pair", {pair(l) for l in src} == odds)
            check("inverse", {fuse(l, x) for l in odds} == src)
            for l in src:
                k = pair(l)
                check("unchanged exterior", fuse(k, x) == l)
                check("weight ratio", F(1, 4) <= F(weight(k, dim), weight(l, dim)) <= 4)
        for n in range(1, 19):
            z = {l: F(1+((n+1)*sum((j+n)**2 for j in l)) % 91, 2+n)
                 for l in parity}
            e = sum(weight(l, dim)*z[l] for l in even)
            p = sum(weight(l, dim)*z[l] for l in odds)
            for x in (0, 2):
                h = sum(weight(fuse(l, x), dim)*z[fuse(l, x)] for l in odds)
                avg = sum(weight(l, dim)*z[l]/p*(z[fuse(l, x)]/z[l]) for l in odds)
                check("weighted comparison", avg <= 4*h/p and h <= e)
                for t in (1, 2, 3, 5, 10):
                    prob = sum(weight(l, dim)*z[l]/p for l in odds
                               if z[fuse(l, x)]/z[l] > t*h/p)
                    check("Markov", prob <= F(4, t))


def fusion():
    for r in (F(1, 3), F(2, 5), F(1, 2), F(8, 15)):
        for j in range(43):
            theta = F(j, 42)
            a = F(1, 4)-theta
            for i in range(81):
                w = -F(i, 30)
                bound = (1-theta)*w+2*a*r
                avg = theta*(-3*r/2)+(1-theta)*(r/2+w)
                check("both channels", bound == avg <= max(-3*r/2, r/2+w))
                clipped = max(w, -2*r-1)
                check("clipping", max(-3*r/2, r/2+w) == max(-3*r/2, r/2+clipped))
                check("distance to endpoint", r/2-max(-3*r/2, r/2+w) == min(2*r, -w))
                check("rigid endpoint", (bound == r/2) == (theta == 0 and w == 0))
    check("nearest neighbors", F(1, 3)*F(-3, 2) == -F(1, 2)
          and F(1, 3)*F(1, 2) == F(1, 6))


def bounds():
    for k in range(1, 6):
        for n in range(1, 7):
            labels = range(k+1)
            number = 0
            norm = 0
            for v in product(labels, repeat=n):
                number += 1
                norm += weight(v, True)
            check("local preimage", number == (k+1)**n)
            check("local dimension sum", norm <= (k+1)**(2*n))
    for n in range(3, 14):
        for r in range(1, 5):
            occupied = 0
            total = 0
            high = 0
            local = 0
            for mask in range(1 << n):
                subset = [i for i in range(n) if (mask >> i) & 1]
                mass = (3+len(subset))**2
                total += mass
                occupied += bool(subset)*mass
                free = [i for i in subset if all(min(abs(i-j), n-abs(i-j)) > r
                                                 for j in subset if i != j)]
                high += (len(free) < len(subset))*mass
                local += (0 in free)*mass
            check("translate union", n*local >= occupied-high)
            z = F(occupied, total-occupied)
            check("neutral ratio", F(occupied, total) >= min(z, 1)/2)


if __name__ == "__main__":
    sector_tests()
    fusion()
    bounds()
    print(dict(checks))
    print("PASS", sum(checks.values()))
