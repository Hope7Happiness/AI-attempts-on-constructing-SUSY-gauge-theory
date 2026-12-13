"""Exact conditional means, parity improvements and separated mass scales."""
from fractions import Fraction as F
from itertools import product

count = 0


def check(ok):
    global count
    if not ok:
        raise AssertionError(count)
    count += 1


def slope():
    for R, i, j, k in product((4, 6, 8), range(1, 8), range(2, 12), range(6)):
        # A probability including an odd slot, an even slot and two unmarked slots.
        w = F(1, 2**(j+9))
        law = [(0, 0, 1-(i+1)*w-F(1, 7)), (2, 0, F(1, 7)),
               (R-1, 1, w*i), (2*(k % (R//2+1)), 2*(k+1), w)]
        check(sum(p for a, b, p in law) == 1)
        check(all(p >= 0 and (a+b) % 2 == 0 and a <= R for a, b, p in law))
        mean = sum(a*p for a, b, p in law)
        lam = sum(b*p for a, b, p in law)
        check(0 < lam <= F(1, 4*R))
        var = sum(b*b*p for a, b, p in law)-lam**2
        cov = sum(a*b*p for a, b, p in law)-lam*mean
        L = -cov/var
        check(-(R-mean) <= (1-lam)*L <= mean)
        check(-R <= L-(mean+lam*L) <= 0)


def equal_means():
    for R, y, B, h in product((4, 6, 8, 10), (2, 3, 4, 5), (1, 2), (1, 2, 3)):
        lam = F(1, 4*h*R)
        base = F(1, y)
        # B=0 polynomial 1+base*s^2 has ratio y under s -> y*s.
        # For B=2 use instead ratio ((1+y)/2)^2, also rational-square.
        q = F(y) if B == 1 else F(1+y, 2)**2
        base = (q-1)/(y*y-q)
        for a in range(B % 2, R+1, 2):
            marked = (1+base)*lam/(B-lam)
            v = q/F(y**a) if B == 1 else F(1+y, 2*y**(a//2))
            z1 = 1+base+marked
            z2 = 1+base*y*y+marked*y**a*v**B
            check(B*marked == lam*z1)
            check(B*marked*y**a*v**B == lam*z2)
            check(z2/z1 == q)
            check(q/y**R <= v <= q)
            check(v >= q/y**(R-1) or v*v >= q/y**R)
            check(q == y**a*v**B)


def change_of_measure():
    for R, y, u, j in product((6, 8, 10), (2, 4, 16), range(1, 10), range(1, 8)):
        p = F(1, 2**(u+3))
        v = F(1, 2**j)
        law = [(0, 0, 1-2*p-F(1, 4)), (0, 2, F(1, 4)),
               (R-1, 1, p), (R, 2*u, p)]
        total = sum(w*y**a*v**b for a, b, w in law)
        first = sum(w*b*y**a*v**b for a, b, w in law)
        lam = first/total
        check(first == lam*total)
        check(first <= 2*v*v+2*p*(y**(R-1)*v+2*y**R*v**2))
        check(u*2*v**(2*u) <= 2*v*v)
        check((R-1) % 2 and 3-R <= 1-F(R, 2))


def scales():
    for R, j, k, l in product((6, 8, 12), range(5, 15), range(1, 5), range(1, 5)):
        u, delta = F(1, 2**j), F(1, 2**k)
        sigma = min(F(1), u*2**l)
        lam = F(1, 4*R*l)
        A = lam*u**(R-1)/(delta*sigma**2)
        Bsquared = lam*u**R/(delta*sigma**2)
        check(A**2/lam <= (u**(R-3)/delta)**2)
        check(A**2/Bsquared <= u**(R-4)/delta)
        check(A**2 <= min(lam, Bsquared))
        check(A <= F(1, 2))
        check(u*A == lam*u**R/(delta*sigma**2))
        for s in (sigma, (1+sigma)/2, F(1)):
            y = s/u
            check(A <= lam/delta*(s/sigma)**2*y**(1-R))
            check(Bsquared <= lam/delta*(s/sigma)**2*y**(-R))


if __name__ == "__main__":
    slope()
    equal_means()
    change_of_measure()
    scales()
    print("Overlap calibration separation:", count, "exact assertions")
