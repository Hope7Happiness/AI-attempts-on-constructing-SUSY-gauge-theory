"""Rational endpoint tests of the moving complementary threshold."""
from fractions import Fraction as F
from itertools import product
from random import Random

count = 0


def check(ok):
    global count
    if not ok:
        raise AssertionError(count)
    count += 1


def law(seed):
    rng = Random(seed)
    return {(i, j): F(rng.randrange(1, 99), 1+seed) for i in range(7)
            for j in range(8) if (i+j) % 2 == 0}


def diagnostics(h, s, t):
    p = {(i, j): w*s**i*t**j for (i, j), w in h.items()}
    z = sum(p.values())
    z0 = sum(w for (i, j), w in p.items() if j == 0)
    a0 = sum(i*w for (i, j), w in p.items() if j == 0)/z0
    a = sum(i*w for (i, j), w in p.items())/z
    c = sum(j*w for (i, j), w in p.items())/z
    ab = sum(i*j*w for (i, j), w in p.items())/z
    vb = sum((j-c)**2*w for (i, j), w in p.items())/z
    check(vb > 0)
    check(a+c >= 2*(1-h[0, 0]/z))
    check(c/(a+c) <= c/(2*(1-h[0, 0]/z)))
    check(1-z0/z <= c)
    if c <= 1:
        check(max(0, a*c-ab) <= a0*c*z0/z)
        check(ab-a*c+a0*c*z0/z == sum(i*(j-c)*w for (i, j), w in p.items() if j)/z)
        check(z*(1-c) <= z0)
    check(t*sum(j*w/t for (i, j), w in p.items())*z0/z**2 == c*z0/z)
    return z, z0, a, c, ab-a*c


def moving():
    signs = set()
    for seed in range(1, 17):
        h = law(seed)
        for s in (F(1, 31), F(1, 4), F(1, 2), F(1)):
            last = F()
            for t in (F(1, 81), F(1, 20), F(1, 5), F(1, 2), F(1)):
                z, z0, a, c, cov = diagnostics(h, s, t)
                check(last < c)
                if c <= 1:
                    signs.add(cov < 0)
                last = c
        # A rational homogeneous calibration of mean one by adjusting
        # the positive vacuum. All nonzero total degrees are even.
        u = F(1, 3+seed)
        h[0, 0] = sum((i+j-1)*w*u**(i+j) for (i, j), w in h.items() if i+j)
        z, _, a, c, _ = diagnostics(h, u, u)
        check(a+c == 1 and h[0, 0] <= z <= 2*h[0, 0])
        for lam, ratio in product((F(1, 5), F(1, 16), F(1, 4*6291456)),
                                  (F(1, 9), F(1, 2), F(1))):
            s, t = u*ratio, lam*u/8
            w, _, a, c, _ = diagnostics(h, s, t)
            check(c*w <= (t/u)*z <= lam*h[0, 0]/4)
    check(signs == {False, True})


def bounds():
    # Check the rational inequalities after using exp(x) >= 1+x,
    # including the tangent and antiderivatives in the area estimates.
    for j in range(1, 110):
        f = F(j, 11)
        check(1/((1-1/(1+f))*(1+f)**2) == 1/(f*(1+f)))
        check(1/f-1/(1+f) == 1/(f*(1+f)))
        check(2*(2+f)-(2+f)**2 == -f*(2+f) < 0)
        check(f/(1+f) == 1-1/(1+f) < 1)
        for k in range(1, 10):
            lam = F(k, 10)
            check(lam*f+lam*f/2 == 3*lam*f/2)
            check((1+2/lam)*lam/2 == 1+lam/2)
    # The count-one restriction is necessary. B=2 carries A=2,
    # B=6 carries A=0, so A vanishes on B=0 yet covariance is negative.
    _, _, _, c, cov = diagnostics({(0, 0): F(1), (2, 2): F(3), (0, 6): F(3)},
                                   F(1), F(1))
    check(c > 1 and cov < 0)


if __name__ == "__main__":
    moving()
    bounds()
    print("Overlap moving complement:", count, "exact assertions")
