"""Exact scale, phase and wall checks for wilson_moving_phase_dec21.md."""
from collections import Counter
from fractions import Fraction as F
from itertools import product

counts = Counter()


def verify(test, event):
    assert event, (test, counts)
    counts[test] += 1


def margin():
    e = F(1, 10**9)
    g = F(1, 100000)
    w = 1-F(1, 20000)
    # Gap, extra marks, clipping, degree, trace, phase and leaf costs.
    for test in (8001*e < g, 8*e < g, 4-2 > 1, 2000 > 8,
                 F(39, 40) < w, 2+F(1, 500)-F(221, 220) < w,
                 4*(1+g) < 5, 1+2*g-(1+g) == g, g < w,
                 1+2*g-F(1, 4000) < w, F(3, 2)+g < F(8, 5),
                 2*5 < 20 < 40):
        verify("powers", test)
    for alpha, t in product((F(1, 20), F(1), F(4)), (0, F(1, 4), 1)):
        for p in range(22, 35):
            eps = F(1, 2**p)
            rho = (64/eps)**2
            b = eps**4
            s = 31*eps/(32*(alpha+eps))
            verify("gap", 2*rho*b < s/2)
            verify("gap", (alpha+eps/32)/(alpha+eps) == 1-s)
            verify("gap", (s*b/2+t)/2 <= max(s*b/2, t))
            verify("threshold", 2*(eps/64)**2000 < b*b/480 and 4*eps**12000 < b*b/480)


def walls():
    # On the d-grid the center of a leaf may even be at a wall.
    # The translations available are multiples of 16 small cells.
    for side in (32, 64, 128, 256):
        for radius in range(0, side//2+1, 3):
            for x in range(side):
                hits = sum(min((x-j) % side, (j-x) % side) <= radius
                           for j in range(0, side, 16))
                verify("offsets", 16*hits <= 2*radius+16)
    for i in range(1, 300):
        p = 1 << ((i+3)//4)
        d = 1 << ((i+1)//2)
        verify("wall price", 4*d >= p*p)
        verify("wall price", (p+1)*(p+16) <= 136*d)


def phase():
    # Taylor polynomials for exp(-i*x) over Gaussian rational pairs.
    for q, num in product((1, 3, 5), range(-24, 25)):
        x = F(num, q)
        k = max(4, 6*abs(num)//q+4)
        a, b = F(1), F(0)
        u, v = a, b
        for j in range(1, k+1):
            a, b = b*x/j, -a*x/j
            u, v = u+a, v+b
        bound = (abs(a)+abs(b))*abs(x)/(k+1)
        verify("Taylor", bound <= F(1, 4))
        verify("Taylor norm", (1-bound)**2 <= u*u+v*v <= (1+bound)**2)
    # Exact check of the inverse-difference formula, reducing H,Q
    # to one charged eigenspace with real scalar H.
    for b, q in product(range(-15, 18), range(1, 20)):
        den = b*b+q*q
        re, im = F(b, den), -F(q, den)
        verify("phase", im == -q*(re*re+im*im))
        verify("phase norm", im*im <= re*re+im*im)


if __name__ == "__main__":
    margin()
    walls()
    phase()
    print(dict(counts))
    print(f"PASS {sum(counts.values())} exact assertions")
