"""Exact quartet and calibrated terminal mass checks."""
from fractions import Fraction as F
from itertools import combinations, product


count = 0


def check(test):
    global count
    if not test:
        raise AssertionError(count)
    count += 1


def squared(z):
    return z[0]**2+z[1]**2


def times(z, w):
    a, b = z
    x, y = w
    return a*x-b*y, a*y+b*x


def plus(z, w):
    return z[0]+w[0], z[1]+w[1]


def shifted(v, im, z):
    return plus((v, im), times(z, (1-v, -im)))


def circle():
    # The real and imaginary parts of the two eigenvalues of the circle.
    vals = [(F(0), F(0)), (F(1), F(0))]
    vals += [(F(a*a, a*a+b*b), F(a*b, a*a+b*b))
             for a in range(1, 6) for b in range(1, 5)]
    for m in map(F, [1, F(1, 2), F(1, 8192), F(1, 97)]):
        for k, j in product(range(-5, 6), repeat=2):
            if k*k+j*j > 25:
                continue
            z = (m*k/5, m*j/5)
            base = []
            for v, im in vals:
                check(v*v+im*im == v)
                d = v+m*m*(1-v)
                l, r = shifted(v, im, z), shifted(v, -im, z)
                check(times(l, r) == plus((v, 0), times(times(z, z), (1-v, 0))))
                check(squared(l)*squared(r) <= d*d)
                check(max(squared(l), squared(r)) <= 2*d)
                check(m*m/d == m*m+(1-m*m)*m*m*(1-v)/d)
                base.append((v, d, squared(l), squared(r)))
            # Exact saturated coefficients, also at zero z, using three
            # four-spin blocks and a projection onto two of the blocks.
            group = base[0], base[5], base[-1]
            for slots in combinations(range(3), 2):
                q2 = max(m*m/group[i][1] for i in slots)
                for omit in product(range(4), repeat=2):
                    full = F(1)
                    for i, (_, d, a, b) in enumerate(group):
                        key = omit[slots.index(i)] if i in slots else 0
                        full *= (a if not key & 1 else 1)*(b if not key & 2 else 1)/(d*d)
                    h = sum(mask.bit_count() for mask in omit)
                    check(full <= (2*q2/(m*m))**h)


def contacts():
    for b in (3, 9, 27, 81):
        c, x, s = F(b-1, 2*b), F(2, b+1), F(b+1, 2*b)
        pin = 1/(b*c)
        check(c*(1+pin) == s and x == pin/(1+pin))
        for v, w in product((F(0), F(3, 4), F(1, 5), F(1)), (F(0), F(1, 32), F(1))):
            m = x*w
            terminal = x*(1+(1-x)*w)
            check(terminal == (m+pin)/(1+pin))
            # One detected quartet with eigenvalue real part squared modulus v.
            check(c*c*((1+pin)**2*v+(m+pin)**2*(1-v))
                  == s*s*(v+terminal**2*(1-v)))
            if m:
                p = v+m*m*(1-v)
                check(c*c*(1+2*pin*(v+m*(1-v))/p+pin**2/p)
                      == s*s*(v+terminal**2*(1-v))/p)


def exponents():
    for r, u, rho in product((4, 6, 8, 10), (F(1, 2), F(1, 10), F(1, 8192)),
                             (F(1), F(3, 5), F(1, 1000))):
        w = rho*u**r
        v = 1+F(5, 6)*w
        for a, b in product(range(r+1), range(r+5)):
            if (a+b) % 2:
                continue
            if b:
                check((r-1)*b-a >= 0)
                check(v**a*w**b/u**(a+b) <= 2**r*rho)
                if not a:
                    check(w**b/u**b <= rho*u**(2*r-2))
            elif a:
                check((v**a-1)/u**a <= r*2**r*rho)
            if a+b:
                check((a+b)*u**(a+b) <= 2*u*u)
                check((w/u)**(a+b) <= rho**2*u**(2*r-2))
        check((w/u)/(1-w/u) <= 2*rho*u**(r-1))
        for h in range(r-1):
            check(u**(-h)*(w/u) <= rho*u)
        check((w/u)**2*u**(-r) <= rho*u**(r-2))


def calibration():
    # Construct a positive count law with mean exactly one at u.
    for u, r, k in product((F(1, 32), F(1, 51)), (4, 6, 10), (1, 4, 8)):
        l = F(1, 5*k*r)
        prob = {(r, 0): l, (0, 2*k): (1-r*l)/(2*k)}
        prob[0, 0] = 1-sum(prob.values())
        check(sum(p*(a+b) for (a, b), p in prob.items()) == 1)
        check(prob[0, 0] >= F(1, 2))
        for w in (u**r, u**r/3):
            z = sum(p*(w/u)**(a+b) for (a, b), p in prob.items())
            check(0 <= z/prob[0, 0]-1 <= 2*(w/u)**2)
            top = sum(p*(1+w)**a*w**b/u**(a+b)
                      for (a, b), p in prob.items())
            check(top >= prob[0, 0]+l/u**r)


if __name__ == "__main__":
    circle()
    contacts()
    exponents()
    calibration()
    print("Overlap calibrated sea:", count, "exact assertions")
