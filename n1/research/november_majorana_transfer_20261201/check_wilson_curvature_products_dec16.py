"""Rational diagnostics for the last-level cut and the support count."""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations, product

counts = Counter()


def test(name, ok):
    if not ok:
        raise AssertionError(name)
    counts[name] += 1


def bands():
    for js in range(6):
        s = 2**js
        for r1, C0 in ((2, 3), (7, 11)):
            r0 = C0*s+2
            B = 10*(r1+C0+5)
            for j in range(js+1, js+7):
                span = B*(j-js+1)*2**j
                half = B*(j-js)*2**(j-1)
                h = r1*2**(j-1)+r0
                test('margin', 2*h+2 < span-2*half == B*2**j)
                # Include the even and odd locations of the other plane.
                for parity in (0, 1):
                    N = 24*span+parity
                    for t in (0, half-1, half, half+h, span-half,
                              span-half-h, span-1, N//2, N//2+half):
                        for phase in (0, N):
                            x = (2*t+phase) % (2*N)
                            # Doubled locations of possible translations.
                            hits = 0
                            for lo in (0, span-half):
                                hi = lo+half-1
                                seen = False
                                for m in range(-2, 4):
                                    a, b = 1+2*lo+m*N, 1+2*hi+m*N
                                    seen |= a-2*h <= x <= b+2*h
                                hits += seen
                            test('child', hits <= 1)
            test('last', B*s > 2*r1*s+2*r0+2)


def translation():
    # Uniform final law of singleton and the intermediate translations.
    from collections import defaultdict
    for n in (307, 308):
        weights = {i: F(1, n) for i in range(n)}
        for parent, child in ((120, 40), (40, 10)):
            new = defaultdict(F)
            for x, mass in weights.items():
                new[x] += mass/2
                new[(x+parent-child) % n] += mass/2
            test('marginal', new == weights)
            weights = new
        new = defaultdict(F)
        for x, mass in weights.items():
            for k in range(10):
                new[(x+k) % n] += mass/10
        test('uniform', new == weights)
        for pos in range(2*n):
            assigned = sum(1 for i in range(n)
                           if (pos-(2*i+1)) % n == 0)
            test('bisect', assigned <= 2)


def count():
    inflated = 0
    for s in (1, 2, 4, 8, 16, 32):
        for d in range(s+1, 4*s+1):
            lim = 1 << ((d-1).bit_length()-1)
            for k in range(max(0, d-lim), min(lim, d)+1):
                for l in (0, d-k):
                    charge = max(k, s)+max(l, s)
                    test('grow', charge <= d+2*s)
                    test('nest', 2*k+(2*l+7*s) <= 2*d+7*s)
                    test('half', k <= lim and l <= lim)
                    inflated += int(charge > d)
        B0 = (8*s+1)**4*4
        for links in (1, B0//4, B0):
            for crossing in (0, 1, links):
                for left in (0, links-crossing):
                    right = links-crossing-left
                    mean = F(s, 2*B0)*((2*left+crossing)+(2*right+crossing))
                    test('gluing', mean == F(s*links, B0) <= s)
    test('rounding necessary', inflated > 0)


def slabs():
    for L in (8, 16, 32, 64):
        for n in (20, 21, 44, 45, 92, 109):
            for x in range(L):
                N = n*L+x
                widths = [L]*(n-1)+[L+x]
                weight = [F(1, 2*(N//(2*b))) for b in widths]
                test('rounded', all(N-2*b < b/w <= N for b, w in zip(widths, weight)))
                a = sum(weight)
                test('surface', 1 <= a <= 1+F(6*L, N))
                j = n-int(x > 0)
                reg = j*weight[0]
                test('long', 0 <= a**4-reg**4 <= F(25*L, N))


def budget():
    cap = F(441, 880)
    test('sign', 4*cap-F(221, 220) == 1)
    test('short', 5*F(1, 32) < F(1, 5) and F(4, 5) < F(221, 220))
    for i in range(1, 200):
        e = F(i, 200*2640)
        r = F(1, 2)+e
        a = (e/2+(cap-r)/4)/2
        test('support', e/2 < a < F(1, 32))
        test('length', r+4*a < cap)
        test('thermodynamic', 4*a-2*e > 0 and F(1, 12)-2*e > 0)
    test('border', F(1, 2)+F(1, 2640)+4*F(1, 5280) == cap)


if __name__ == '__main__':
    bands()
    translation()
    count()
    slabs()
    budget()
    print(dict(counts))
    print(sum(counts.values()), "exact checks passed")
