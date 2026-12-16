"""Finite exact diagnostics for overlap_separation_filter_dec16.md."""

from fractions import Fraction as Q
from itertools import product
from math import comb, factorial, isqrt


checked = 0


def check(claim):
    global checked
    if not claim:
        raise AssertionError(f"check {checked + 1}")
    checked += 1


def filters(z, degree):
    p = z**2 / (1 + z**2)
    q = 1 - p
    r = z * q
    n = 2 * degree - 1
    terms = [comb(n, j) * p ** (j - 1) * q ** (n - j)
             for j in range(degree, n + 1)]
    return p * sum(terms), r * sum(terms)


def rational_checks():
    check(16**2 * 2 * Q(1, 64)**2 < Q(1, 4))
    check(2 * Q(25 - 16, 25 + 16) > Q(2, 5))
    check(sum(Q(3, 2)**k / factorial(k) for k in range(4)) > 4)
    check(1 * Q(1, 64) - Q(3, 256) >= Q(1, 640))
    check(Q(2, 5) / 256 == Q(1, 640))
    check(2 * 3**2 * 64 * 20 == 23040)
    for degree in range(1, 18):
        for i in range(-80, 81):
            z = Q(i, 16)
            f, g = filters(z, degree)
            check(0 <= f <= 1 and z * g == f)
            check(filters(-z, degree) == (f, -g))
            if z:
                check(f + filters(1/z, degree)[0] == 1)
            else:
                check(g == 0)
            if abs(z) <= Q(1, 2):
                check(abs(g) <= 2 * Q(16, 25)**degree)
            if abs(z) >= 2:
                check(1 - f <= Q(16, 25)**degree)


def multiply(a, b):
    return tuple(tuple(sum(s * t for s, t in zip(row, col))
                       for col in zip(*b)) for row in a)


def matrix_checks():
    # Real half-overlap normal forms, repeated for Kramers multiplicity.
    for m, n in product(range(8), range(1, 7)):
        v, u = Q(m*m, m*m+n*n), Q(m*n, m*m+n*n)
        a = ((v, u), (u, -v))
        d = ((v, u), (-u, v))
        check(multiply(a, a) == ((v, 0), (0, v)))
        k = ((0, -Q(n, m)), (Q(n, m), 0)) if m else ((0, 0), (0, 0))
        check(multiply(d, k) == (((1-v, -u), (u, 1-v)) if m else k))
        for scale in (Q(1, 2), Q(1, 8), Q(1, 16)):
            for degree in range(1, 8):
                p = v / (scale**2 + v)
                q = 1 - p
                w = sum(comb(2*degree-1, j)*p**(j-1)*q**(2*degree-1-j)
                        for j in range(degree, 2*degree))
                f = p * w
                # G(A/d) Gamma / d, computed without spectral square roots.
                g = multiply(a, ((1, 0), (0, -1)))
                for i, j in product(range(2), repeat=2):
                    check(f*k[i][j] == g[i][j] * w/(scale**2+v) - (i == j)*f)


def qproduct(x, y):
    a, b, c, d = x
    e, f, g, h = y
    return (a*e-b*f-c*g-d*h, a*f+b*e+c*h-d*g,
            a*g-b*h+c*e+d*f, a*h+b*g-c*f+d*e)


def qnorm2(x):
    return sum(s*s for s in x)


def minor2(a, b, c, d):
    # Squared quaternionic determinant from the Gram identity.
    s = qproduct((a[0], -a[1], -a[2], -a[3]), b)
    t = qproduct((c[0], -c[1], -c[2], -c[3]), d)
    return ((qnorm2(a) + qnorm2(c)) * (qnorm2(b) + qnorm2(d))
            - qnorm2(tuple(x+y for x, y in zip(s, t))))


def minor_checks():
    zero = (0, 0, 0, 0)
    basis = [tuple(int(i == j) for i in range(4)) for j in range(4)]
    tests = [zero, *basis]
    for a, b, c in product(tests, repeat=3):
        check(minor2(a, b, c, zero) == qnorm2(b)*qnorm2(c))
    for x in product(tests, repeat=4):
        y = tuple(tuple(i + j for i, j in zip(t, u))
                  for t, u in zip(x, basis))
        s, t = minor2(*x), minor2(*y)
        check(s >= 0 and t >= 0)
        # Compare |sqrt(s)-sqrt(t)| with each matching bound.
        for base in (x, y):
            # Lower bound each nonnegative norm by its integer floor.
            h = sum(isqrt(qnorm2(z)) for z in base) + 2
            check(s+t <= h*h or (s+t-h*h)**2 <= 4*s*t)


def factorial_checks():
    for a, c in product(range(19), repeat=2):
        for p in range(min(a, c)+1):
            matches = comb(a, p)*comb(c, p)*factorial(p)
            cost = matches**2 * Q(factorial(a-p)*factorial(c-p),
                                  factorial(a)*factorial(c))
            check(cost == comb(a, p)*comb(c, p))
            check(cost <= Q(max(a, c)**(2*p), factorial(p)**2))
    for u in (Q(0), Q(1), Q(3, 2), Q(-4, 7)):
        for v in (Q(0), Q(1), Q(1, 2), Q(1, 9)):
            # A quartet of the centered physical mass polynomial.
            check((1-u)**2*v + 2*(1-u)*u*v + u**2 == v + u**2*(1-v))


if __name__ == "__main__":
    rational_checks()
    matrix_checks()
    minor_checks()
    factorial_checks()
    print(f"{checked} exact checks passed")
