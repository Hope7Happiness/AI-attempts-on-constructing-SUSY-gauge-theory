"""Certify the temporal Haar eigenangle bounds on the flat cyclic family."""
from fractions import Fraction as Q
from itertools import product
from math import factorial, isqrt


P = 10**12
PI_LO, PI_HI = Q(3141592653589, P), Q(3141592653590, P)


def down(x):
    return Q((P * x).__floor__(), P)


def up(x):
    return Q((P * x).__ceil__(), P)


def arctan_sum(x, n):
    return sum((-1)**j * x**(2*j+1) / (2*j+1) for j in range(n))


def cosine_grid(k):
    # Degree 27 Maclaurin polynomial and Lipschitz error for the pi enclosure.
    for i in range(k+1):
        x = PI_LO * i / k
        y = sum((-1)**j * x**(2*j) / factorial(2*j) for j in range(14))
        error = PI_HI**28 / factorial(28) + PI_HI - PI_LO
        yield max(-1, down(y - error)), min(1, up(y + error))


def hyperbolic(r, mass_squared):
    """Enclose cosh(M) and sinh(M)/(2M) via positive series in M squared."""
    x = 4 * PI_LO**2 * r**2 + mass_squared
    y = 4 * PI_HI**2 * r**2 + mass_squared
    assert 0 < x <= y < 13

    def pair(d):
        def term(z, j):
            return z**j / factorial(2*j+d) / 2**d

        a = sum(term(x, j) for j in range(15))
        b = sum(term(y, j) for j in range(15)) + 2 * term(y, 15)
        return down(a), up(b)

    return pair(0), pair(1)


def constants(r):
    return [hyperbolic(r, m2) for m2 in (Q(9, 4), Q(9), Q(27, 4))]


def upper_response(c_lo, c_hi, data):
    h_lo, h_hi = zip(*[(b_lo / (a_hi-c_lo), b_hi / (a_lo-c_hi))
                       for ((a_lo, a_hi), (b_lo, b_hi)) in data])
    return up(9*h_hi[0] + 18*h_hi[1] - 27*h_lo[2])


def weight(c_lo, c_hi, data):
    if data is None:
        return 1, 1
    small, large = zip(*[(a_lo-c_hi, a_hi-c_lo)
                         for ((a_lo, a_hi), _) in data])
    assert min(small) > 0
    return (down(small[0]**4 * small[1]**2 / large[2]**4),
            up(large[0]**4 * large[1]**2 / small[2]**4))


def nearest_mean(lower, upper, cosines):
    left = constants(lower)
    right = constants(upper) if upper is not None else None
    numerator = denominator = 0
    for (_, c_hi), (c_lo, _) in zip(cosines, cosines[1:]):
        response = upper_response(c_lo, c_hi, left)
        a, b = weight(c_lo, c_hi, right)
        assert response > 0
        numerator += (1+c_hi) * response * b
        denominator += (1+c_lo) * a
    assert denominator > 0
    return numerator / denominator


def tail(r):
    return 11 * 6561 / (4096 * PI_LO**5) * ((1+r)**(-5) + (1-r)**(-5))


def check():
    # Rigorous Machin bounds and inverse-fifth-power sum on Z^3 without 0.
    assert PI_LO < 16*arctan_sum(Q(1, 5), 12) - 4*arctan_sum(Q(1, 239), 13)
    assert PI_HI > 16*arctan_sum(Q(1, 5), 13) - 4*arctan_sum(Q(1, 239), 12)
    zeta = Q(12, 16) + Q(1, 512)
    for k in product(range(-4, 5), repeat=3):
        m = sum(x*x for x in k)
        if m:
            zeta += Q(P, m**2 * isqrt(P*P*m))
    assert zeta < 11

    cosines = list(cosine_grid(2048))
    radii = [Q(i, 1000) for i in (0, 45, 75, 100, 150, 220, 300)]
    assert 3*Q(17, 100)**2 < radii[-1]**2
    cases = list(zip(radii, radii[1:])) + [(Q(17, 100), None)]
    expected = (1984381, 1976462, 1929586, 1956818, 1890992, 1791599, 1902994)
    assert len(cases) == len(expected)
    for (lower, upper), bound in zip(cases, expected):
        near = nearest_mean(lower, upper, cosines)
        rest = tail(lower if upper is None else upper)
        total = Q(591509, 3*10**6) + 2 * (near + rest)
        print(lower, upper, "upper bound in millionths", bound)
        assert (total * 10**6).__ceil__() == bound < 1985000
    print("PASS temporal Haar eigenangle, flat cyclic weight, all spatial angles.")


if __name__ == "__main__":
    check()
