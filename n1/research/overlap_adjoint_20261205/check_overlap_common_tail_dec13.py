"""Exact finite tests of the calibrated common disk and crossing bound."""
from fractions import Fraction as F
from itertools import product

count = 0


def check(ok):
    global count
    if not ok:
        raise AssertionError(count)
    count += 1


# Gaussian rationals.
def times(z, w):
    return (z[0]*w[0]-z[1]*w[1], z[0]*w[1]+z[1]*w[0])


def add(z, w, v=1):
    return (z[0]+v*w[0], z[1]+v*w[1])


def norm(z):
    return z[0]**2+z[1]**2


def polynomial(c, s, z):
    h = (F(), F())
    for v in reversed(c):
        h = add(times(h, z), (sum(w*s**i for i, w in enumerate(v)), F()))
    return h


def variations(coefs):
    nz = [x for x in coefs if x]
    return sum(x*y < 0 for x, y in zip(nz, nz[1:]))


def test(r, d, seed):
    # Nonnegative mass coefficients, including sectors with no constant.
    c = [[(1+((seed+13*i+17*j)**3 % 23)) if (i+j) % 2 == 0 else 0
          for i in range(r+1)] for j in range(d+1)]
    c[0][0] = 1
    lam = F(1, 4*r)
    delta = lam/(1-lam)
    a = sum(j*sum(v) for j, v in enumerate(c))
    T = lam/a
    # T is a certified common radius, possibly below the exact minimum.
    check(0 < T < 1 and sum(j*sum(v)*T**j for j, v in enumerate(c)) <= lam*c[0][0])
    for u in (F(1, 9), F(1, 2), F(1)):
        t = T*u
        q = [sum(v[i]*t**j for j, v in enumerate(c)) for i in range(r+1)]
        p = [sum(j*v[i]*t**j for j, v in enumerate(c)) for i in range(r+1)]
        numerator = [F()]*(2*r)
        for i, k in product(range(r+1), repeat=2):
            if i+k:
                numerator[i+k-1] += (i-k)*p[i]*q[k]
        check(numerator[-1] == 0)
        vals = []
        for n in range(33):
            s = F(n, 32)
            H, P = (sum(a*s**i for i, a in enumerate(v)) for v in (q, p))
            m, joint = (sum(i*a*s**i for i, a in enumerate(v)) for v in (q, p))
            H0 = polynomial(c, s, (F(), F()))[0]
            check(H0 <= H <= H0*(1+delta*u))
            check(0 <= P <= H*delta*u)
            check(H*joint-m*P == sum(a*s**(i+1) for i, a in enumerate(numerator)))
            vals.append(P/H)
        area = F()
        levels = sorted(set(vals))
        for left, right in zip(levels, levels[1:]):
            mid = (left+right)/2
            v = [x-mid*y for x, y in zip(p, q)]
            changes = variations([x-mid for x in vals])
            check(changes <= variations(v) <= r)
            area += changes*(right-left)
        check(area == sum(abs(x-y) for x, y in zip(vals, vals[1:])))
        check(area <= r*delta*u)
    for s in (F(), F(1, 7), F(1, 2), F(1)):
        for signs in (1, 2, 3):
            a = [[w*(-1)**((i+signs*j+seed)//2) for i, w in enumerate(v)]
                 for j, v in enumerate(c)]
            zero = (F(), F())
            h, j0 = (polynomial(v, s, zero) for v in (c, a))
            # Taylor recurrence for the normalized reading.
            coeffs = [[sum(w*s**i for i, w in enumerate(row)) for row in v]
                      for v in (c, a)]
            out = []
            for k in range(d+6):
                top = coeffs[1][k] if k <= d else F()
                rem = sum(coeffs[0][l]*out[k-l] for l in range(1, min(k, d)+1))
                out.append((top-rem)/h[0])
                if k:
                    check(T**k*abs(out[k]) <= 2*lam/(1-2*lam))
            for x, y in product(range(-2, 3), repeat=2):
                if x*x+y*y > 4:
                    continue
                z = (T*x/2, T*y/2)
                H, J = (polynomial(v, s, z) for v in (c, a))
                for f, g in ((H, h), (J, j0)):
                    check(norm(add(f, g, -1)) <= delta**2*norm(z)*norm(h)/T**2)
                check(norm(H) >= (1-delta)**2*norm(h))
                check(norm(add(times(J, h), times(j0, H), -1))
                      <= (2*lam/(1-2*lam))**2*norm(z)*norm(H)*norm(h)/T**2)


if __name__ == "__main__":
    for args in product((2, 4, 6), (2, 5), range(3)):
        test(*args)
    print("Overlap common complementary tail:", count, "exact assertions")
