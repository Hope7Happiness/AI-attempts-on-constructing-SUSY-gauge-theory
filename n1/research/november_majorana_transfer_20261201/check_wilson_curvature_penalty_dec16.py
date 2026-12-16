"""Rational diagnostics for the Wilson compressed-curvature shift."""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations, product

counts = Counter()


def test(name, ok):
    if not ok:
        raise AssertionError(name)
    counts[name] += 1


def supports():
    for s in (8, 16, 32):
        for N in range(12*s, 13*s):
            starts = list(range(0, (N//s)*s, s))
            covered, listed = Counter(), Counter()
            for i, x in enumerate(starts):
                end = starts[i+1] if i+1 < len(starts) else N
                lo, hi = x-6, end-1+6
                test('radius', x-3*s <= lo <= x <= hi <= x+3*s)
                test('side', s <= hi-lo+1 <= 8*s)
                test('anchor', 4*max(x-lo, hi-x) <= 32*s)
                for y in range(x, end):
                    test('ends', lo <= y-3 and y+3 <= hi)
                    test('faces', lo <= y-5 and y+5 <= hi)
                    covered[y] += 1
                for z in range(x-3*s, x+3*s+1):
                    listed[z % N] += 1
            test('partition', covered == Counter(range(N)))
            for y in range(N):
                test('overlap', listed[y]**4 <= 7**4)


def endpoints():
    # A common hop can precede or follow either of the interchanged steps.
    def plus(x, y):
        return tuple(a+b for a, b in zip(x, y))
    zero = (0,)*4
    shifts = [tuple(d*int(i == j) for j in range(4))
              for i in range(4) for d in (-1, 1)]
    for i, j in product(shifts, repeat=2):
        if sum(x*y for x, y in zip(i, j)):
            continue
        for extra in [zero, *shifts]:
            for front in (False, True):
                start = extra if front else zero
                face = [start, plus(start, i), plus(start, j),
                        plus(start, plus(i, j))]
                for end in (zero, plus(plus(i, j), extra)):
                    ds = [[abs(a-b) for a, b in zip(x, end)] for x in face]
                    test('near', min(map(sum, ds)) <= 4)
                    test('included', max(map(max, ds)) <= 5)
                    test('radius', sum(map(abs, end)) <= 3)
    # Translation bijectivity gives a single debit on each end, even
    # when neighboring boxes have different choices of exceptional set.
    N = 27
    for step in range(-3, 4):
        for mask in product((False, True), repeat=3):
            debit = Counter()
            for x in range(N):
                if mask[x//9]:
                    debit[x] += 1
                    debit[(x+step) % N] += 1
            test('debit', max(debit.values(), default=0) <= 2)


def filters():
    from math import ceil, comb, prod
    for beta in (F(12), F(35, 2), F(181, 7)):
        for v in (1, 4, 5, 11):
            for bound in (2, 12*v, 43200*v):
                n = ceil(beta*bound/2)
                for y in (F(0), F(1, 4), F(3, 2), F(bound)):
                    test('mean', beta*y/2 <= n*y/bound <= 11*beta*y/20)
            n = ceil(beta*v)
            for p in (F(0), F(1, 7), F(2, 5), F(1)):
                mass = [comb(n, k)*p**k*(1-p)**(n-k) for k in range(n+1)]
                test('normalized', sum(mass) == 1 and min(mass) >= 0)
                for l in (F(4), F(11, 7), F(n, 3)):
                    low, high = (sum(mass[ceil(3*h*l/4):]) for h in (1, 2))
                    test('threshold', 0 <= high <= low <= 1)
    for q in product((F(0), F(1, 17), F(3, 4), F(1)), repeat=4):
        total = 1-prod(1-x for x in q)
        test('union', max(q) <= total <= min(1, sum(q)))
        test('majorant', 8*total <= prod(1+16*x for x in q))
    test('upper tail', F(11, 60)-F(3, 4)*F(5, 18) < -F(1, 100))
    test('lower tail', -F(1, 4)+F(3, 4)*(F(5, 18)+F(1, 81)) < -F(1, 100))


def tilted():
    test('norm', 12*60**2 == 43200)
    test('coercivity', F(3, 8*129) > F(1, 512))
    for sigma in (F(1, 21), F(1, 111), F(1, 10**7)):
        lam = sigma/(2000*7**4)
        test('overlap charge', 4*7**4*lam < sigma/100)
        for u in (F(1, 2592), F(1, 10000), F(1, 10**19)):
            for m in (u, -u):
                for j in range(33):
                    K = F(j, 4)
                    loss = (K+u)*sigma/100
                    full = (1-u)*(u*u-u*loss)+u*(u*u+2*(1+m)*K-loss)
                    test('combined', full >= (1-sigma/50)*u*u+u*K)
                    e = sigma*j/(32*60)
                    used = (1-sigma/2)*full-((1-sigma)**2+2*K+15*e)*u*u
                    test('reserve', used >= sigma*u*u/2)
                    test('rate', (1-sigma/2)*u-2*u*u > 0)
    for s in range(1, 33):
        alpha = F(s, 32*32)
        test('charges', 5*alpha < F(1, 2))
        test('kinetic loss', 4*alpha-1 < -F(13, 24))
        test('degree', 1+5*alpha < 2)
    test('volume', 4*F(13, 24) < 3)


if __name__ == '__main__':
    supports()
    endpoints()
    filters()
    tilted()
    print(dict(counts))
    print(sum(counts.values()), "exact checks passed")
