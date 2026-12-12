"""Finite rational checks of the gauge displacement and strip estimates."""
from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import prod
from random import Random

counts = Counter()
rng = Random(641933)


def ck(key, value):
    if not value:
        raise AssertionError(key)
    counts[key] += 1


def dot(a, b):
    return sum(x*y for x, y in zip(a, b))


def sub(x, y):
    return tuple(a-b for a, b in zip(x, y))


def normsq(x):
    return dot(x, x)


def unit():
    v = [F(rng.randrange(-8, 9), 4) for _ in range(3)]
    a = normsq(v)
    return tuple([F(1-a, 1+a)]+[2*x/(1+a) for x in v])


for i in range(600):
    x, y = unit(), unit()
    t = tuple(F(rng.randrange(-30, 31), 3) for _ in x)
    beta = F(rng.randrange(5, 70), 5)
    a = tuple(c/beta for c in t)
    d = sub(x, y)
    z = tuple(F(rng.randrange(-5, 6), 3) for _ in x)
    c = tuple((w+v+u)/2 for w, v, u in zip(x, y, a))
    ck("face", normsq(d)/2 == 1-dot(x, y))
    ck("shift", dot(t, d)-beta*normsq(d)/2 ==
       normsq(t)/(2*beta)-beta*normsq(sub(d, a))/2)
    ck("Gram", normsq(sub(z, x))+normsq(sub(sub(z, a), y)) ==
       2*normsq(sub(z, c))+normsq(sub(d, a))/2)
    ck("four real coordinates", 2**2*F(1, 2)**(len(x)//2) == 1)

for n in range(4, 56):
    for r in range(1, n//2+1):
        kept = Counter()
        for seam in range(n):
            starts = [(seam+1+j) % n for j in range(n-r)]
            kept.update(starts)
            ck("seam", all((seam-i) % n >= r for i in starts))
        ck("all translates", set(kept) == set(range(n)) and
           set(kept.values()) == {n-r})
        ck("Jensen", F(n-r, 8*r*n) >= F(1, 32*r))
        for b in range(r):
            t = [rng.randrange(-7, 8) for _ in range(n)]
            v = [0]*(n-1)
            used = set()
            tests = []
            for start in range(b, n-r, r):
                a = rng.randrange(-5, 6)
                for j in range(start, start+r):
                    assert j not in used
                    used.add(j)
                    v[j] = a
                tests.append((start, a))
            ck("disjoint increments", len(used) == len(tests)*r)
            ck("telescoping", dot(v, sub(t, t[1:])) ==
               sum(a*(t[i]-t[i+r]) for i, a in tests))
            ck("joint tilt", normsq(v) == r*sum(a*a for i, a in tests))

for k in range(10):
    for q in (F(1), F(1, 2), F(1, 4), F(1, 10)):
        ck("Gaussian product", sum(prod((4*q)**j for j in subset)
                                   for subset in product((0, 1), repeat=k))
           == (1+4*q)**k)

for u in range(2, 26):
    beta, r0 = u**3, u**2
    for r in (1, u, r0, 2*r0, 5*beta+1):
        k = (r+r0-1)//r0
        ck("strips", k*F(r, beta) <= F(r, beta)+F(r*r, u**5))
        ck("threshold", F(1, r*beta**4) <= F(1, u*u))
        if r <= 2*u:
            ck("short strip", F(r*r, u**5) <= F(2*r, beta))

print(dict(counts))
print("Total", sum(counts.values()))
