"""Exact checks for simultaneous signed brackets and curvature selection."""
from fractions import Fraction as F
from itertools import product
import sympy as sp

count = 0


def check(value):
    global count
    if not value:
        raise AssertionError(count)
    count += 1


def dispersion():
    b, s2 = sp.symbols("b s2", positive=True)
    c = (b*b+1+s2)/(2*b)
    A = b-c
    check(sp.cancel(sp.diff(c, b)-A/b) == 0)
    check(sp.cancel(c*c-1-A*A-s2) == 0)
    check(sp.cancel(sp.diff(c, b, 2)-(1+s2)/b**3) == 0)
    for i, j in product(range(-25, 26), range(1, 51)):
        m, v = F(i, 200), F(j, 50)
        # A line in the spatial Brillouin zone with h_1=v.
        H = v*v
        bb = 1+m+H/2
        ss = H*(1-H/4)
        cc = (bb**2+1+ss)/(2*bb)
        aa = bb-cc
        check(aa**2 <= cc**2-1)
        check(2*bb*(cc-1) == m*m+(1+m)*H)
        check((abs(m)+v)**2/16 <= cc**2-1 <= 16*(abs(m)+v)**2)
        check(aa**2 <= 4*bb**2*(cc**2-1))
    # Differentiate the unscaled quotient through order two.
    n, d = sp.symbols("n d", cls=sp.Function)
    x = sp.Symbol("x")
    test = sp.diff(n(x)/d(x), x, 2)
    check(sp.cancel(test-(n(x).diff(x, 2)/d(x)-n(x)*d(x).diff(x, 2)/d(x)**2
                          -2*n(x).diff(x)*d(x).diff(x)/d(x)**2
                          +2*n(x)*d(x).diff(x)**2/d(x)**3)) == 0)
    for j in range(3):
        for k in range(j+1):
            check(k-4+j-k-5 == j-9)
            check(k-5+j-k-5 == j-10)
            check(3-j >= 1)  # radial power near zero
    check(4+1-2*4 == -3)


def bracket():
    check(F(9, 4)*F(21, 2)-F(1347, 8) == -F(579, 4))
    for i, j, k in product(range(1, 9), range(1, 9), range(1, 13)):
        d, e, cost = F(i, 64), F(j, 64), F(k, 3)
        w, K = d+e, 5*(1+cost)
        for pos, slope, s, err in product((0, F(1, 2), 1), (F(1, 2), 2),
                                          (-1, 1), (-1, 1)):
            delta = s*(K+pos)*w
            actual = slope*delta + err*cost*e
            check(w <= s*actual <= (2*(K+1)+cost)*w)
            check(2*cost*e < K*w)
    # Pointwise curvature and centered disk costs add on the same interval.
    for h, j in product(range(1, 101), range(1, 41)):
        length, w = F(1, j), F(2, j)
        C1, c_sq = 64*h, F(1, 256*h)
        bad = h*w/C1 + 4*c_sq*h*w
        check(bad <= w/16 <= length)
        check(w-2*bad-w/4 >= 5*w/8)


def scales():
    check(7*F(1, 12) == F(7, 12))
    check(7*F(25, 12) == F(175, 12))
    for j in range(1, 201):
        power = F(j, 100)
        r = min(F(1, 12), power/14)
        check(8*r < power)
        check(4*r < F(1, 2))
        check(5*r < 1)
        check(9*r < F(4, 3))
        if power > F(7, 12):
            t = (F(1, 12)+min(power/7, F(1, 6)))/2
            check(t > F(1, 12))
            check(7*t < power)
            check(4*t < F(2, 3))


if __name__ == "__main__":
    dispersion()
    bracket()
    scales()
    print("Wilson joint brackets:", count, "exact assertions passed")
