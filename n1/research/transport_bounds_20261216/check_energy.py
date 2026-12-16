"""Independent radial and thermal Fourier checks for the skew-screened energy."""

import cmath
from fractions import Fraction as Q
from itertools import product
from math import sin, cos, sqrt, exp, log, log1p, fsum, pi


def rational_checks():
    angular = primitives = residuals = 0
    for m in [Q(1, 16), Q(1, 7), Q(1, 3)]:
        a = 4*m*m
        # x=r^2, s=x+a. Differentiate the primitive and restore 2 dx.
        for i in range(201):
            x = Q(i, 200)
            s = x+a
            assert x*(1/s**2 - x/s**3 + x**2/s**4) == (1/s - 2*a/s**2
                                                       + 2*a*a/s**3 - a**3/s**4)
            primitives += 1
        # Orbit under all coordinate signs and cyclic permutations.
        for p in [(Q(1, 2), 0, 0, 0), (Q(1, 4), Q(2, 5), Q(1, 2), Q(-1, 11))]:
            r2 = sum(t*t for t in p)
            s = r2+a
            for direction in [(1, 0, 0, 0), (1, 2, -2, 3), (0, -1, 2, 1)]:
                result = Q(0)
                for shift in range(4):
                    for signs in product((-1, 1), repeat=4):
                        q = [p[(j+shift) % 4] * signs[j] for j in range(4)]
                        dot = sum(x*y for x, y in zip(direction, q))
                        deriv = [2*(u/s - 2*x*dot/s**2) for u, x in zip(direction, q)]
                        result += 12*sum(t*t for t in deriv)
                expected = 48*(1/s**2 - r2/s**3 + r2**2/s**4)*sum(t*t for t in direction)
                assert result/64 == expected
                angular += 1
        # Divided-difference residual in the eigenbasis of -i K.
        for x, y in product((Q(k, 7) for k in range(-48, 49)), repeat=2):
            fx = x/(1+m*m*x*x)
            fy = y/(1+m*m*y*y)
            lhs = (x-y)**2-(fx-fy)**2
            denom = (1+m*m*x*x)*(1+m*m*y*y)
            rhs = (x-y)**2*(denom**2-(1-m*m*x*y)**2)/denom**2
            assert lhs == rhs >= 0
            residuals += 1
    return angular, primitives, residuals


def radial_checks():
    # Work directly in log r. Factor 6/pi^2 is stripped.
    errors = []
    for m in (0.25, 0.0625, 1e-3, 1e-8):
        a = 4*m*m
        def density(t):
            r2 = exp(2*t)
            q = r2/(r2+a)
            return q*q*(1-q+q*q)
        n = 20000
        lower = log(m)-18
        h = -lower/n
        integral = h/3 * fsum(density(lower+j*h)*(1 if j in (0, n)
                               else 4 if j % 2 else 2) for j in range(n+1))
        c = a/(1+a)
        radial = log(1/m) - log(2) - 2/3
        remainder = (log1p(a)+2*c-c*c+c**3/3)/2
        errors.append(abs(integral-radial-remainder))
        assert 0 < remainder <= 6*m*m
    assert max(errors) < 1e-11
    return len(errors), max(errors)


def dot(x, y):
    return sum(a*b for a, b in zip(x, y))


def coeff(p, mass):
    a = 3 - sum(cos(t) for t in p)
    q = [sin(t) for t in p]
    omega = sqrt(a*a+dot(q, q))
    v = (1+a/omega)/2
    return [s/(2*omega*(v+mass*mass*(1-v))) for s in q]


def thermal_checks():
    errors = []
    modes = 0
    for N in (2, 4):
        grid = list(product(range(N), repeat=4))
        V = N**4
        momenta = [[(n+(j == 3)/2)*2*pi/N for j, n in enumerate(a)] for a in grid]
        # Each Fourier mode occurs once. Use a nonsymmetric complex profile.
        amplitudes = {a: complex((j % 5)-2, (3*j % 7)-3)/V for j, a in enumerate(grid)}
        phases = [cmath.exp(2j*pi*t/N) for t in range(N)]
        f = {x: sum(c*phases[dot(x, a) % N] for a, c in amplitudes.items()) for x in grid}
        def plus(x, y):
            return tuple((u+v) % N for u, v in zip(x, y))
        gradient = {z: fsum(abs(f[plus(x,z)]-f[x])**2 for x in grid)/V for z in grid}
        for mass in (0., 0.125, 0.375):
            symbol = {n: coeff(p, mass) for n, p in zip(grid, momenta)}
            # Position calculation by inverse Fourier transform with thermal seam.
            # The antiperiodic sign of a wrapped separation drops out after squaring.
            direct = 0.
            for z in grid:
                amps = [0j]*4
                for p, v in zip(momenta, symbol.values()):
                    phase = cmath.exp(1j*dot(z, p))/V
                    for j in range(4):
                        amps[j] += phase*v[j]
                direct += 12*sum(abs(a)**2 for a in amps)*gradient[z]
            # Independently sum the squared shifts on the thermal momentum grid.
            shifts = {a: (12/V)*fsum(sum((u-v)**2 for u, v in zip(
                      symbol[plus(n,a)], symbol[n])) for n in grid) for a in grid}
            fourier = fsum(abs(amplitudes[a])**2*x for a, x in shifts.items())
            errors.append(abs(fourier-direct)/(1+direct))
            if mass == 0:
                zero = shifts
            else:
                for a in grid:
                    assert 0 <= shifts[a] <= zero[a]+1e-12
                    modes += 1
    assert max(errors) < 1e-11
    return modes, len(errors), max(errors)


if __name__ == "__main__":
    print("Exact angular averages, primitive derivatives and residuals:", rational_checks())
    print("Radial integrals and maximum error:", radial_checks())
    print("Screened modes, Fourier comparisons and maximum scaled error:", thermal_checks())
