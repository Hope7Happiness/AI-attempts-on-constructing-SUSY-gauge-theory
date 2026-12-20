"""Certify both flat moments and finite conditional transfer identities.

Rational enclosures adapted from #668 check_overlap_cyclic_toron_haar_dec20.py.
There is no unrestricted interacting quadrature in this checker.
"""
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


def tail(r):
    return 11 * 6561 / (4096 * PI_LO**5) * ((1+r)**(-5) + (1-r)**(-5))


def improved_tail(r):
    # Poisson bound for the actual side modes, not just their means.
    t = 2 * PI_LO * (1-r)
    z = 1 / sum(t**j / factorial(j) for j in range(31))
    assert 0 < z < 1
    p = 1 + 2*(z/(1-z) + t*z/(1-z)**2 + t*t*z*(1+z)/(3*(1-z)**3))
    return up(tail(r) * p / 2)


def moments(lo, hi, cosines):
    left = constants(lo)
    right = constants(hi) if hi is not None else None
    rest = improved_tail(lo if hi is None else hi)
    base = Q(591509, 3*10**6)
    denominator = first = second = 0
    for (_, c_hi), (c_lo, _) in zip(cosines, cosines[1:]):
        response = base + 2*(upper_response(c_lo, c_hi, left) + rest)
        a, b = weight(c_lo, c_hi, right)
        assert response > 0 and b >= a > 0
        denominator += (1+c_lo)*a
        first += (1+c_hi)*response*b
        second += (1+c_hi)*response**2*b
    assert denominator > 0
    return first / denominator, second / denominator


def transfer():
    # Two spatial fibers, reflection-paired temporal samples, actual density f.
    mean_bound = Q(186, 100)
    second_bound = Q(459, 100)
    assert (1+Q(1, 64))*mean_bound**2 < second_bound
    assert second_bound-mean_bound**2 < Q(133, 125)**2
    assert mean_bound + Q(133, 125)/8 + Q(7, 1000) == 2
    assert mean_bound + Q(133, 125)/10 + Q(336, 10000) == 2
    p = [Q(i, 6) for i in (1, 2, 2, 1)]
    k = [Q(i, 10) for i in (8, 11, 11, 8)]
    odd = (1, 1, -1, -1)
    even = (2, -1, -1, 2)
    total = flat = square = variance = error = excess = 0
    full = inner = middle = outer = 0
    for j, spatial in enumerate((Q(1, 3), Q(2, 3))):
        y = [Q(i, 10) + j*Q(1, 10) for i in (20, 10, 10, 20)]
        f = [k[i] + even[i]*Q(j+1, 25) + odd[i]*Q(1, 5) for i in range(4)]
        folded = [(f[i]+f[3-i])/2 for i in range(4)]
        assert all(x > 0 for x in f)
        assert all(sum(a*b for a, b in zip(p, z)) == 1 for z in (k, f, folded))
        m = sum(a*b for a, b in zip(p, y))
        assert sum(a*b*(c-1) for a, b, c in zip(p, y, k)) < 0
        assert sum(p[i]*(f[i]-folded[i])*y[i] for i in range(4)) == 0
        for i in range(4):
            w = spatial*p[i]
            total += w*f[i]*y[i]
            flat += w*y[i]
            square += w*y[i]**2
            variance += w*(y[i]-m)**2
            error += w*(folded[i]-k[i])**2
            excess += w*(folded[i]-k[i])*(y[i]-m)
            # G0 sees both angles. G1 sees the first independent sign as well.
            m0 = y[i] + Q(j+1, 1000)
            x_average = 0
            for a in (-1, 1):
                m1 = m0 + Q(a, 500)
                x_average_1 = 0
                for b in (-1, 1):
                    x = m1 + Q(b, 250)
                    x_average_1 += x/2
                    x_average += x/4
                    full += w*f[i]*(x-y[i])**2/4
                    inner += w*f[i]*(x-m1)**2/4
                    middle += w*f[i]*(m1-m0)**2/4
                    outer += w*f[i]*(m0-y[i])**2/4
                assert x_average_1 == m1
            assert x_average == m0
    assert 0 < error <= Q(1, 64)
    assert total < flat + excess
    assert excess**2 <= error*variance
    assert 0 < variance < square-flat**2
    assert min(inner, middle, outer) > 0
    assert full == inner+middle+outer < Q(7, 1000)**2


def gaussian():
    # Exact test of the commuting quadratic identity on a periodic 2^4 lattice.
    def difference(values, axis):
        return [values[i ^ (1 << axis)] - values[i] for i in range(16)]

    fields = [[(3*i*i + 5*a*i + 7*a) % 17 for i in range(16)] for a in range(4)]
    d = [[difference(field, a) for field in fields] for a in range(4)]
    curl = sum((d[a][b][i]-d[b][a][i])**2 for a in range(4)
               for b in range(a) for i in range(16))
    # On this lattice the backward differences equal the forward ones.
    divergence = sum(sum(d[a][a][i] for a in range(4))**2 for i in range(16))
    kinetic = sum(x*x for gradients in d for gradient in gradients for x in gradient)
    assert min(curl, divergence) > 0 and curl + divergence == kinetic
    # N=2 charged temporal product, x = 1+2s+epsilon/2, c = -cos(2 alpha).
    x = Q(7, 5)
    products = []
    for cosine in (Q(0), Q(1, 2), Q(3, 4), Q(1)):
        c = 1-2*cosine**2
        value = 4*(x-cosine)*(x+cosine)
        assert value == 2*(2*x*x-1+c)
        products.append(1/value)
    assert all(a < b for a, b in zip(products, products[1:]))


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
    radii = [Q(i, 1000) for i in (0, 20, 40, 60, 80, 100, 120, 150, 180, 220, 260, 300)]
    assert 3*Q(17, 100)**2 < radii[-1]**2
    cases = list(zip(radii, radii[1:])) + [(Q(17, 100), None)]
    expected = ((1853222, 4576401), (1859319, 4587181), (1851282, 4503157),
                (1828688, 4328922), (1791816, 4077266), (1741862, 3767845),
                (1707629, 3521109), (1602749, 2985316), (1521252, 2582503),
                (1398298, 2090789), (1332258, 1837964), (1760079, 3386960))
    assert len(cases) == len(expected)
    for (lower, upper), bounds in zip(cases, expected):
        a, b = moments(lower, upper, cosines)
        result = ((a*10**6).__ceil__(), (b*10**6).__ceil__())
        print(lower, upper, "upper bounds in millionths", result)
        assert result == bounds
        assert a < Q(186, 100) and b < Q(459, 100)
    transfer()
    gaussian()
    print("PASS flat moments, transfer, discarded conditional means, Gaussian identities.")


if __name__ == "__main__":
    check()
