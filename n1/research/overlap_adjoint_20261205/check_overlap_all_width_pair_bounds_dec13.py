"""Rational tests for the simultaneous-width mass and source inequalities."""
from fractions import Fraction as F
from itertools import combinations, product
from math import comb, prod

count = 0


def check(ok):
    global count
    if not ok:
        raise AssertionError(count)
    count += 1


def times(p, q):
    out = [F()] * (len(p)+len(q)-1)
    for j, v in enumerate(p):
        for k, w in enumerate(q):
            out[j+k] += v*w
    return out


def widths():
    # Restrict to nested transported constant rows. Multiply the field
    # at width e by sqrt(e) so even the mixed covariances are rational.
    for mask in range(1, 128):
        selected = [i for i in range(7) if mask & (1 << i)]
        d = 3**min(selected)
        x = F(2, d+1)
        check(sum(F(1, 3**i) for i in selected) <= F(3, 2*d))
        check(d*x >= 1)
        for i, j in product(selected, repeat=2):
            noise = sum(F(3**k, 3) for k in range(1, min(i, j)+1))
            e = 3**min(i, j)
            check(noise == F(e-1, 2))
            check(noise+1 == e*F(e+1, 2*e))
            for B in (F(-2, 7), F(0), F(5)):
                # Contribution of the nested response on the common row.
                check(noise+1+B == F(e+1, 2)+B)
        for s, frac in product((F(1, 13), F(1, 2), F(1)),
                                (F(0), F(1, 8), F(1, 2))):
            t = s*frac
            y = x*(s-t)
            cost = F(3, 2*d)*(1+x*t)
            check(16+(cost/y)**2 <= 49/s**2)
            for l in (F(0), F(1), F(2, 5), F(10**5)):
                check((4+cost*l)**2 <= (7/s)**2*(1+(y*l)**2))


def imaginary():
    # Each quartet has D/(1-D) = +/- i u with each sign twice.
    # Multiply p and all words by prod(1+u^2), independent of z.
    singular = 0
    for d in (1, 3, 9, 81):
        sd, x = F(d+1, 2*d), F(2, d+1)
        check(sd*x == F(1, d))
        for us in ((0,), (F(2, 3),), (0, 0), (0, 2, F(3, 5)),
                   (1, 1, 1, 1), (F(1, 5), 0, F(2, 5), F(2, 5))):
            spectrum = [a for u in us for a in (u, -u)]
            R = len(spectrum)
            for eps in (F(), F(1), F(-2), F(1, 5), F(-1, 13)):
                # Extract i^R from the shifted mass polynomial.
                # The coefficient of y^k carries (-i)^k.
                left, right, pure = [F(1)], [F(1)], [F(1)]
                choices = []
                for a in spectrum:
                    v = a+eps
                    left = times(left, [v, x])
                    right = times(right, [v*v, x*x])
                    word = sd**2*((v-eps*x)**2+x*x)
                    check(word >= (sd*x)**2)
                    if v == 0:
                        singular += 1
                    else:
                        eta = -1/v
                        check(word == sd**2*v*v*((1+eps*x*eta)**2+x*x*eta**2))
                    choices.append((v*v, word))
                for u in us:
                    pure = times(pure, [u*u, F(), x*x])
                paired = times(left, [(-1)**i*c for i, c in enumerate(left)])
                check(all(v == 0 for v in paired[1::2]))
                for h in range(R+1):
                    check((-1)**h*paired[2*h] == right[h])
                    # All coordinate charge-pair choices, including
                    # saturation where an unselected zero kills the word.
                    largest = max(prod(pair[int(i in selection)]
                                       for i, pair in enumerate(choices))
                                  for selection in combinations(range(R), h))
                    check(right[h]*sd**(2*h) <= comb(R, h)*largest)
                    if not eps:
                        check(times(pure, pure)[2*h] == right[h])
                        check(pure[h]**2 <= right[h])
                        check(pure[h]**2*sd**(2*h) <= comb(R, h)*largest)
    check(singular > 0)


def calibration():
    for R in range(2, 82, 2):
        for L in (1, 2, 9):
            s2 = F(1, L*L*(R-1))
            vals = [comb(R//2, k)*(L*L*s2)**k for k in range(R//2+1)]
            total = sum(vals)
            check(sum(2*k*v for k, v in enumerate(vals)) == total)
            check(total <= 2)
            check(36*R*s2*(1+L*L) > 1)
            check(R*s2*(1+L*L) <= 4)
        for h in range(R+1):
            check(comb(R, h) <= R**h)
        lam = F(1, 4*R)
        check(14/(1-lam) <= 16)
        check(1-R*lam >= F(3, 4))
        q = F(1, 3)
        check(sum(h*q**h for h in range(2, R+1, 2)) <
              2*q**2/(1-q*q)**2 == F(9, 32) < F(3, 4))


if __name__ == "__main__":
    widths()
    imaginary()
    calibration()
    print("Overlap all-width pair bounds:", count, "exact assertions")
