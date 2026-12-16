"""Finite exact diagnostics for the irregular signed Wilson grids."""
from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import prod

counts = Counter()


def test(name, ok):
    if not ok:
        raise AssertionError(name)
    counts[name] += 1


def slabs():
    for L in (8, 16, 24, 32):
        for N in range(16*L, 23*L):
            j, v = divmod(N, L)
            if v:
                j -= 1
            lengths = [L]*j + ([L+v] if v else [])
            n = [2*(N//(2*b)) for b in lengths]
            r = sum(F(1, t) for t in n)
            good = F(j, n[0])
            test("holder", sum(F(b, N) for b in lengths) == 1)
            test("even", all(t % 2 == 0 and N-2*b < t*b <= N
                             for b, t in zip(lengths, n)))
            test("rounded", 1 <= r <= 1+F(8*L, N))
            test("regular", abs(good-1) <= F(4*L, N) and n[0]*L % 8 == 0)
            test("exceptional", 0 <= r**4-good**4 <= 64*F(L, N))
            test("volume", abs(good**4*(n[0]*L)**4-N**4) <= 8*L*N**3)
            cuts = [(t % 7, (t*N) % 5) for t in range(len(n))]
            inner = [(N+t) % 5 for t in range(len(n))]
            expected = sum(sum(c) for c in cuts)+sum(inner)
            charge = [n[i]*(cuts[i][1]+inner[i]+cuts[(i+1) % len(n)][0])
                      for i in range(len(n))]
            test("rows", sum(F(a, b) for a, b in zip(charge, n)) == expected)


def bands():
    # Translation test on the circle at the short and the long interval.
    r1, r0, B = 2, 3, 71
    for level in range(1, 10):
        W = B*(level+1)*2**level
        w = B*level*2**(level-1)
        test("margin", W-2*w == B*2**level)
        child = r1*2**(level-1)+r0
        L = 5*W
        for extra in (0, 1, L//2, L-1):
            N = 3*L+extra
            for d in (1, 2**(level-1)):
                a = r1*d+r0
                for x in (0, L+1, L-w, N-w, N-1):
                    for y in (-child, 0, w-1, w+child, W-child-1, W-1):
                        # A band starts at x. The cube center is x+y.
                        def hits(start, end):
                            return any(start-a <= (x+y)-p <= end+a
                                       for p in (-N, -N+L, -N+2*L, 0, L,
                                                 2*L, N, N+L, N+2*L, 2*N))
                        test("child", int(hits(x, x+w-1)) +
                             int(hits(x+W-w, x+W-1)) <= 1)
    for d in range(2, 67):
        for left in range(1, d):
            right = d-left
            for shift in (-left*r1, -1, 0, 1, left*r1):
                test("nested", abs(shift)+right*r1+r0 <= r1*d+r0)


def surface():
    for L, h, k, p, length in product((16, 64, 256), (0, 6), (0, 17),
                                      (0, 3), (0, 73, 1200)):
        N = L**7+3
        q = k+h+p+F(length, L)
        hit = q*F(L**4, N**4)
        test("payment", hit*N**3*L == q*F(L**5, N))
        test("vanish", q*F(L**5, N) <= q*F(1, L*L))
    for lengths in product(range(1, 5), repeat=4):
        n = [2*(19//(2*b)) for b in lengths]
        test("mixed", prod(n)*prod(F(1, v) for v in n) == 1)


if __name__ == "__main__":
    slabs()
    bands()
    surface()
    print(dict(counts))
    print(sum(counts.values()), "exact checks passed")
