"""Issue #305. Exact length, deletion and pressure comparisons.
Li Botao, operator. OpenAI Codex GPT-6. No gauge sampling.
"""
from collections import Counter
from fractions import Fraction as R
from itertools import combinations_with_replacement, product
from math import comb, prod

hits = Counter()


def test(tag, truth):
    if not truth:
        raise AssertionError(tag)
    hits[tag] += 1


def scales():
    c1, c7 = 5, 9
    for i in range(6, 35):
        ns = [32*3**j for j in range(i+1)]
        n, tlog = ns[-1], 8+2*i
        for p in (1, 2, 5, 7, 19, 41):
            for v in ns:
                t = 2*c7*tlog*v*p
                if t <= 12*c1*c7*tlog**2:
                    continue
                d = max(a for a in ns if t >= 2*c7*tlog*a)
                test('width threshold', d >= 2*c1*tlog)
                test('one last scale', d == n or 6*c7*tlog*d > t)
                test('six-copy divides', all(a % 6 == 0 for a in ns if a > d))
                price = sum(R(tlog, j) for j in ns if j >= d)
                test('sum scales', price <= R(3*tlog, 2*d))
                test('two errors', price <= R(2*tlog, n)+R(10*c7*tlog**2, t))
        # Bounds at the matching height with perfect square side proxy.
        u = 6*3**i
        h = u*tlog
        test('joint height', R(h, u**2) == R(tlog**2, h) == R(tlog, u))
        test('one log surface', R(tlog, u**2) <= R(tlog, u))
    for d in range(1, 12):
        for k in range(1, 21):
            s = sum(R((d+j)**2, 2**j) for j in range(k))
            tail = R(2*(d+k)**2+4*(d+k)+6, 2**k)
            test('dyadic identity', s+tail == 2*d*d+4*d+6)
            test('summability', s+tail <= 12*d*d)


def ranks():
    for k in (1, 2, 3, 4, 6):
        for values in combinations_with_replacement((R(0), R(1, 97), R(1, 2), R(1)), k):
            for m, floor in product((R(0), R(1, 32), R(2, 3), R(1)),
                                    (R(1, 1000), R(1, 3))):
                n = max(m, floor)
                a = [m*m+(1-m*m)*v for v in values]
                b = [n*n+(1-n*n)*v for v in values]
                for r in range(k+1):
                    # Fourth powers remove the square root of a singular value.
                    test('ordered deletions', prod(a) <= prod(a[r:]))
                    test('mass monotonicity', prod(a) <= prod(b))
                    test('retained comparison', floor**(2*r)*prod(a[r:]) <= prod(b))
                    if r and not prod(a) and prod(a[r:]):
                        test('exact kernel retained', prod(b) > 0)
    for numerator in range(1, 33):
        for denominator in range(1, 13):
            x = R(numerator, denominator)
            if 12*x*x < 1:
                continue
            for h in (1, 3, 7, 32):
                t = max(1, x*h)
                test('rank height', t <= 4*x*h)
                test('bulk balance', x*x*h*h/t <= x*h)


def terminal():
    for b in (3, 9, 27, 81, 243):
        c = (1-R(1, b))/2
        for r in range(0, 42, 2):
            price = sum(comb(r, a)*c**(a//2)*R(1, b)**((r-a)//2)
                        for a in range(0, r+1, 2))
            test('all contact subsets', price <= 2**r)
            test('terminal lower', ((1+R(1, b))/2)**(r//2) >= R(1, 2)**(r//2))
        n = 32*b
        test('physical rank', 12*n**4//b**4 == 12*32**4)


if __name__ == '__main__':
    scales()
    ranks()
    terminal()
    print(dict(hits))
    print('PASS', sum(hits.values()))
