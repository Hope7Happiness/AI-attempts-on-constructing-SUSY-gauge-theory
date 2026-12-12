"""Exact finite checks for the source-derived Ward endpoint certificate.

Python standard library only. These are rational spectral/Gram fixtures,
not a Wilson--Majorana Haar integral, Lean proof, or physical root search.
See november_physical_input_audit.md for hypotheses, derivation and pins.
"""

from fractions import Fraction as F
import json
import sys


def dot(x, y):
    return sum((a * b for a, b in zip(x, y)), F(0))


def add(x, y):
    return tuple(a + b for a, b in zip(x, y))


def scale(a, x):
    return tuple(a * b for b in x)


def gamma(x):
    return (x[0], x[1], -x[2], -x[3])


def thermal(n):
    assert n >= 36 and n % 3 == 0
    t = n // 3
    r, s = F(2), F(1)
    z = r**n + s**n
    # Positive folded derivative and ordinary weights; both arcs retained.
    q = (r*s)**(t-3) * (r*r-s*s) * (r**t-s**t) / (2*n**3*z)
    h = (r**(2*t-2)*s**(t-2) + s**(2*t-2)*r**(t-2)) / (n**3*z)
    ell = (r**(2*t-2)*s**(t-2) - s**(2*t-2)*r**(t-2)) / (n**3*z)
    k = (r**t+s**t)/(r**t-s**t)
    assert q/h == F(3, 4)/k
    assert ell == q/F(3, 4)
    assert q*k*k < q + 2*h/t
    return t, z, q, h, ell, k


def readouts(n, u, e, zero_gap=F(0)):
    t, z, q, h, ell, k = thermal(n)
    b = add(u, scale(-1, e))
    g = q*dot(u, u)
    j = q*dot(u, gamma(u))
    d = k*j
    c = h*dot(u, u)+zero_gap
    c1 = -ell*dot(u, gamma(u))
    hh = k*g
    qq = k*k*g
    a, magnetic, cross = q*dot(e, e), q*dot(b, b), q*dot(e, b)
    tau1, tau2 = -q*dot(u, e), q*k*dot(u, gamma(e))
    p = g*tau2+d*tau1          # P / Z^2
    delta = c1*tau2-c*tau1     # delta_hat / Z^2
    wronskian = c1*d+c*g
    w = add(scale(g*k, gamma(u)), scale(-d, u))
    positive = g*hh-d*j
    lower = g*g-d*j+g*abs(d-j)
    upper = g*(g*g+2*c*g/t-d*d)
    wnorm = q*dot(w, w)
    assert g == a+2*cross+magnetic
    assert q*dot(w, u) == 0
    assert p == q*dot(w, e)
    assert positive == q*dot(w, gamma(u))
    assert wnorm == g*(g*qq-d*d)
    assert abs(d-j) <= hh-g
    assert positive >= lower >= g*g-j*j >= 0
    assert lower >= g*g-d*d
    assert upper >= wnorm >= 0
    assert g*delta-c1*p == wronskian*(-tau1)
    return locals()


def endpoint_check(n, a, orientation, epsilon, zero_gap=F(0)):
    u = (F(1), F(1), a, a)
    e = scale(F(1, 2), add(scale(1+epsilon, u), scale(orientation, gamma(u))))
    v = readouts(n, u, e, zero_gap)
    q, g, j, d = (v[x] for x in ('q', 'g', 'j', 'd'))
    residual = add(add(scale(2, e), scale(-1, u)), scale(-orientation, gamma(u)))
    residual_norm = q*dot(residual, residual)
    projection = q*dot(u, residual)
    perpendicular_norm = residual_norm-projection*projection/g
    signed_error = q*dot(v['w'], residual)
    assert 2*v['p'] == orientation*v['positive']+signed_error
    assert residual == scale(epsilon, u)
    assert perpendicular_norm == signed_error == 0
    assert v['a']*v['magnetic']-v['cross']**2 > 0
    assert abs(j) < g and v['upper'] > 0
    assert orientation*v['p'] > 0
    assert v['lower']**2 > v['upper']*perpendicular_norm
    if abs(epsilon) <= F(1, 2**20):
        assert v['lower']**2 > v['upper']*residual_norm
    if abs(epsilon) >= 10:
        assert v['lower']**2 < v['upper']*residual_norm
    return {
        'N': n,
        'a': str(a),
        'orientation': orientation,
        'epsilon': str(epsilon),
        'd_over_G': str(d/g),
        'old_slope_hypothesis': abs(d) < g,
        'Lstar_over_G_squared': str(v['lower']/g**2),
        'P_over_Z_squared_G_squared': str(v['p']/g**2),
        'projected_residual_squared': str(perpendicular_norm),
    }


def nonimplication_checks():
    u = (F(1),)*4
    records = []
    for orientation in (-1, 1):
        for eps in (F(1, 100), F(1, 10**6)):
            b = scale(orientation*eps, gamma(u))
            e = add(u, scale(-1, b))
            v = readouts(36, u, e)
            g, k = v['g'], v['k']
            assert v['j'] == v['d'] == v['c1'] == 0
            assert v['magnetic']/g == eps**2
            assert v['a']*v['magnetic']-v['cross']**2 == eps**2*g*g
            assert v['p'] == -orientation*eps*k*g*g
            assert v['delta'] == v['wronskian'] > 0
            # log(36)<4 makes this rational number smaller than the #270 cap.
            assert v['magnetic'] < F(4097952, 64775*36*4)
            records.append({'epsilon': str(eps), 'magnetic_over_G': str(eps**2),
                            'P_sign': -orientation, 'delta_equals_W': True})
    e = (F(1), F(-1), F(1), F(-1))
    v = readouts(36, u, e)
    assert v['p'] == v['delta'] == 0
    assert v['wronskian'] > 0 and v['g'] > abs(v['d'])
    assert v['a']*v['magnetic']-v['cross']**2 == v['g']**2 > 0
    assert v['magnetic'] < F(4097952, 64775*36*4)
    return {'arbitrarily_small_relative_magnetic_family': records,
            'common_zero_with_strict_gram_and_absolute_cap': True}


def sharp_lower_check():
    # General K>=I commuting with Gamma: exact attainable lower for first moments.
    cases = 0
    for u in ((F(1),F(2),F(3),F(4)), (F(1),F(1),F(1,128),F(1,128))):
        for kp, km in ((F(1),F(1)), (F(3),F(1)), (F(1),F(4)), (F(2),F(3))):
            ku = (kp*u[0],kp*u[1],km*u[2],km*u[3])
            g, j = dot(u,u), dot(u,gamma(u))
            h, d = dot(u,ku), dot(u,gamma(ku))
            exact, lower = g*h-d*j, g*g-d*j+g*abs(d-j)
            assert exact >= lower >= g*g-j*j
            assert lower >= g*g-d*d
            if kp == 1 or km == 1:
                assert exact == lower
            cases += 1
    return cases


def nonparallel_residual_check():
    u = (F(1),)*4
    for eta in (F(1,10), F(-1), F(-2)):
        e = scale(F(1,2), add(u, scale(1+eta, gamma(u))))
        v = readouts(36,u,e)
        residual = scale(eta,gamma(u))
        rperp = v['q']*dot(residual,residual)
        error = v['q']*dot(v['w'],residual)
        assert v['q']*dot(u,residual) == 0
        assert 2*v['p'] == v['positive']+error
        assert error*error == v['wnorm']*rperp
        if eta == F(1,10):
            assert v['upper']*rperp < v['lower']**2
            assert v['p'] > 0
        elif eta == -1:
            assert v['p'] == 0
            assert v['wnorm']*rperp == v['positive']**2
        else:
            assert v['p'] < 0
            assert v['upper']*rperp > v['lower']**2
    return 3


def main():
    t, z, q, h, ell, k = thermal(36)
    assert q == F(1820, 1855425871899)
    assert k == F(4097, 4095)
    fixtures = []
    for n in (36, 39, 72):
        for a in (F(1), F(1,128)):
            for orientation in (-1, 1):
                fixtures.append(endpoint_check(n,a,orientation,F(1,2**20)))
    assert any(not f['old_slope_hypothesis'] for f in fixtures)
    # A large parallel residual fails a full-norm test but has no numerator error.
    fixtures.append(endpoint_check(36,F(1),-1,F(10)))
    # Extra equal-eigenvalue current weight stays in c2 and the thermal budget.
    fixtures.append(endpoint_check(36,F(1),1,F(1,2**20),F(1,100)))
    result = {
        'status': 'PASS',
        'python': sys.version.split()[0],
        'arithmetic': 'fractions.Fraction; no floating-point assertions',
        'thermal_N36': {'Z': str(z), 'derivative_weight': str(q), 'coth': str(k)},
        'endpoint_fixtures': fixtures,
        'sharp_first_moment_lower_fixtures': sharp_lower_check(),
        'nonparallel_residual_and_sharp_boundary_fixtures': nonparallel_residual_check(),
        'nonimplication': nonimplication_checks(),
        'scope': 'Exact finite spectral algebra only; physical source supplier remains open.'
    }
    print(json.dumps(result,indent=2))


if __name__ == '__main__':
    main()
