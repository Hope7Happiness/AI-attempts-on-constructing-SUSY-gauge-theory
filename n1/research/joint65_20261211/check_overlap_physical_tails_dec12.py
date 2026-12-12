"""Exact finite checks for pure and overlap tail comparisons."""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations, combinations_with_replacement, product
from math import comb, prod

checks = Counter()


def ok(key, passed):
    assert passed, key
    checks[key] += 1


def multiply(a, b):
    x, y, z, w = a
    p, q, r, s = b
    return x*p+y*r, x*q+y*s, z*p+w*r, z*q+w*s


def trace_power(seq):
    a = 1, 0, 0, 1
    for m in seq:
        a = multiply(a, m)
    return a[0]+a[-1]


def positive(m):
    x, y, z, w = m
    return x >= 0 and w >= 0 and y == z and x*w >= y*z


def transfer_tests():
    ordinary = 5, 2, 2, 4
    steps = [m for x, y, w in product(range(1, 7), range(5), range(1, 6))
             if positive(m := (x, y, y, w))
             and positive(tuple(t-q for t, q in zip(ordinary, m)))]
    sample = steps[::max(1, len(steps)//8)]
    assert any(multiply(a, b) != multiply(b, a) for a, b in combinations(sample, 2))
    for n in (3, 4, 5):
        norms = {m: trace_power([m]*n) for m in sample}
        base = trace_power([ordinary]*n)
        for seq in product(sample, repeat=n):
            v = trace_power(seq)
            ok('noncommuting trace', v >= 0 and v**n <=
               prod(norms[s] for s in seq) <= base**n)
    planes = list(combinations(range(4), 2))
    for shape in product(range(5), repeat=6):
        counts = [sum(n for n, ij in zip(shape, planes) if i in ij)
                  for i in range(4)]
        ok('orientation incidence', sum(counts) == 2*sum(shape))
        ok('fourfold Holder', sum(F(3*q, 8) for q in counts) == F(3*sum(shape), 4))
    for weights in product((1, 2, 4, 8), repeat=4):
        for h in (1, 2, 4, 8, 16):
            expanded = sum(prod((weights[i]**2-1)*int(weights[i] >= h) for i in sel)
                           for k in range(5) for sel in combinations(range(4), k))
            ok('subset expansion', expanded == prod(w*w for w in weights if w >= h))
            ok('excess bound', expanded <= prod(1+F(w**4, h*h) for w in weights))


def exterior_tests():
    for n in range(2, 10):
        for s in combinations_with_replacement((0, F(1, 16), F(1, 8), F(1, 2), 1), n):
            u = F(1, 4)
            cap = prod(max(v, u) for v in s)
            low = 2*sum(v <= F(1, 8) for v in s)
            clip, raw = [], []
            for k in range(n+1):
                w = prod(s[k:])
                c = prod(max(v, u) for v in s[k:])
                ok('kernel extension', c*u**k <= cap and w <= c)
                ok('multiplicity', w*u**k*2**max(0, low//2-k) <= cap)
                clip.append(u**k*c)
                raw.append(u**k*w)
            ok('exterior maximum', max(clip) == max(raw) == cap)
            t = F(1, 20)
            for rank in range(min(4, n)+1):
                top = sum(comb(rank, k)*(t/u)**k*raw[k] for k in range(rank+1))
                retained = prod(v/max(v, u) for v in s[rank:])
                ok('top on null fields', top <= retained*cap*(1+t/u)**rank)
                ok('common log mark', top*2**max(0, low//2-rank) <= cap*(1+t/u)**rank)


def moment_tests():
    for x in range(1, 42):
        # p=3/2 after setting X=x^2 and substituting h=t^2.
        partition = [F(x*j, 11) for j in range(12)]
        integral = sum((b-a)*x*x for a, b in zip(partition, partition[1:]))
        ok('truncated moment', integral == x**3)
    for n in range(1, 45):
        b = 3**n
        length = 32*b
        ok('row factor', F(length**4, b**4) == 32**4)
        ok('physical factor', F(2*length, b+1) < 64)
        for low in range(2, 150, 4):
            values = [F((j*j+3) % 7, 9) for j in range(low)]
            ok('one localized side', sum(values)**2 <= low*sum(x*x for x in values))
    for a, b in product(range(50), repeat=2):
        q = F(a*a, 1+a*a)
        t = F(b*b, 1+b*b)
        ok('degree coupling', abs(q-t) <= abs(a-b))
        ok('Lipschitz derivative', 2*a <= 1+a*a and 2*a <= (1+a*a)**2)


if __name__ == '__main__':
    transfer_tests()
    exterior_tests()
    moment_tests()
    print(dict(checks))
    print(sum(checks.values()), 'exact checks passed')
