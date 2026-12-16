"""Exact tests for the two mass ranges and the physical separation."""
from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import ceil

counts = Counter()


def test(name, ok):
    if not ok:
        raise AssertionError(name)
    counts[name] += 1


def dyadic():
    # Check for all integer logarithms, keeping the logarithmic weight
    # as a rational input. No evaluation of fractional powers by floats.
    for j in range(90, 3600, 7):
        beta, ell = 2**j, 1+j
        H, La = 2**(j//9), 2**((j+2)//3)
        test('open', H**9 <= beta < (2*H)**9)
        test('anchor', La**3 >= beta > (La//2)**3 and La % H == 0)
        for a in (0, j//18, j//9):
            # beta*u^2=ell/2^a and K1=16
            s = 2**((a+4+3)//4)
            test('threshold', 16*2**a <= s**4 < 256*2**a)
            if j >= 640:
                test('dyadic fit', s**32 <= beta and H % (32*s) == 0)
            R = 2**((j+a+1)//2)
            L = 8*((R*ell**7+7)//8)
            raw = R*s**3*ell**7
            longer = La*((raw+La-1)//La)
            test('rounding', longer % La == 0 and
                 L <= longer and raw <= longer < raw+La <= 2*raw)
            test('log budget', R*s**3*ell**5 <= longer)
    for i in range(1, 1001):
        alpha = F(1, 2)+F(i, 18000)
        radius = (2*alpha-1)/4
        power = 4*(alpha+3*radius)-alpha-2-F(1, 2000)
        test('surface', power == 9*alpha-5-F(1, 2000) <= -F(1, 2000))
        test('steps', 4*alpha <= F(20, 9) < 3)
        test('chart', 4*radius <= F(1, 9) < F(1, 8))
    test('margin', power == -F(1, 2000) < 0 < power+4*radius)
    test('logs', 4*(1+7)+3-F(9, 2) == F(61, 2))


def inserted():
    for j in range(3, 144):
        sigma = F(1, 16*j)
        A = max(10**8, ceil(1000/sigma))
        tau = 1-8*sigma
        test('selected', 3-(1-3*sigma)*A+tau*A == 3-5*sigma*A <= -100)
        test('ordinary', 3-F(A, 50000)+F(A, 200000) <= -100)
        test('internal', 3+2*A-30*A <= -100)
        test('gain', tau > 1-F(1, j))
    for shifts in product((0, 1, 2), repeat=6):
        test('multiplicity', sum(shifts) <= 12)
    for B, R in ((3, 7), (5, 9), (8, 29), (10, 35)):
        for N in (9*R+1, 14*R, 20*R+3):
            counts = [0]*N
            for k in range(1, 1+N//B):
                for x in {i % N for i in range((k-1)*B-4*R, k*B+4*R)}:
                    counts[x] += 1
            test('cyclic projection', max(counts) <= 4+ceil(F(8*R, B)))


def parity():
    for n in range(4, 48):
        x = F(1, n)
        for i in range(9):
            for j in range(i+1):
                z = 1-x+i*x/8
                p = (1-(1-x+j*x/8)/z)/2
                test('minority', 0 <= 2*p <= x/(1-x))
                test('ratio', p/(1-p) <= x/(2-3*x) <= x)
    for N in (6, 9, 12):
        for a, b, v in product(range(1, 6), repeat=3):
            even, odd = a**N+5**N, b**N+1
            direct = F(v*v*a**N, even)
            backward = F(v*v*b**N, odd)
            test('reversal', direct == F(odd, even)*F(a, b)**N*backward)
            for den in range(1, 6):
                cut = F(4, den)
                test('cut', direct*(F(a, b) <= cut) <=
                     F(odd, even)*cut**N*backward)


def clocks():
    test('improved', F(5, 9)-F(1, 2) == F(1, 18))
    test('powers', 4*F(5, 36) == F(5, 9) and 4*F(1, 8) == F(1, 2))
    test('one loop', F(21, 2)/4 == F(21, 8))
    for t in range(1, 125):
        N = 3*t**6
        u = F(21, 2*t**4)
        test('product rate', F(t**4, N)*2*u*(N//3) == 7)
        test('parity rate', F(t**4, N)*u*N == F(21, 2))
        for m in (u, -u):
            if abs(m) <= F(1, 2592):
                test('log integral bounds', F(1, 2) <= 1/(1+m) <= 2)


if __name__ == "__main__":
    dyadic()
    inserted()
    parity()
    clocks()
    print(dict(counts))
    print(sum(counts.values()), "exact checks passed")
