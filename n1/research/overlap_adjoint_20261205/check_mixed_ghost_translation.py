"""Exact mixed-ghost link signs, four-leaf curl symbol, and Wilson trace tests."""

from functools import cache
from itertools import combinations, product
from pathlib import Path
from runpy import run_path

import sympy as sp


def walk(path, origin, period=None):
    site = list(origin)
    for axis in path:
        direction = abs(axis) - 1
        shift = 1 if axis > 0 else -1
        if shift < 0:
            site[direction] -= 1
        base = tuple(i % period for i in site) if period else tuple(site)
        yield base, direction, shift
        if shift > 0:
            site[direction] += 1


def leaves(p, q):
    p, q = p + 1, q + 1
    return [(p, q, -p, -q), (q, -p, -q, p), (-p, -q, p, q), (-q, p, q, -p)]


def check_symbol():
    z = sp.symbols("z1:5", nonzero=True)
    d = [u - 1 for u in z]
    centered = [(u - 1/u)/2 for u in z]
    backward_average = [(1 + 1/u)/2 for u in z]
    filter_ = [(2 + u + 1/u)/4 for u in z]
    origin = (0, 0, 0, 0)

    def path_symbol(path, polarization):
        return sum(s * sp.prod(u**n for u, n in zip(z, site))
                   for site, direction, s in walk(path, origin) if direction == polarization)

    actual = {}
    for rho, mu, pol in product(range(4), repeat=3):
        symbol = (sum(path_symbol(path, pol) for path in leaves(rho, mu))/4
                  if rho != mu else 0)
        link = -2*(1 + z[mu])*symbol
        velocity = centered[rho] if pol == mu else 0
        gradient = d[mu] * backward_average[rho] if pol == rho else 0
        assert sp.expand(link + 4*filter_[mu]*(velocity - gradient)) == 0
        actual[rho, mu, pol] = link

    for p, q in combinations(range(4), 2):
        loop = leaves(p, q)[0]
        weights = [path_symbol(loop, mu) for mu in range(4)]
        for rho, pol in product(range(4), repeat=2):
            direct = sum(w * actual[rho, mu, pol] for mu, w in enumerate(weights))
            pure_translation = -4*centered[rho]*weights[pol]
            residue = 0
            for mu, w in enumerate(weights):
                v = centered[rho] if pol == mu else 0
                gauge = d[mu]*backward_average[rho] if pol == rho else 0
                residue -= 4*w*(filter_[mu]-1)*(v-gauge)
            assert sp.expand(direct - pure_translation - residue) == 0
        for rho in range(4):
            assert sp.expand(sum(w * sum(actual[rho, mu, pol]*d[pol] for pol in range(4))
                                 for mu, w in enumerate(weights))) == 0


def check_nonlinear(gamma, charge, generators):
    # Two unequal, noncommuting link directions, with arbitrarily small rational amplitudes available.
    origin = (0, 0, 0, 0)
    end = (0, 0, 0, 1)
    period = 4

    @cache
    def field(site, mu):
        axis = (sum(site) + mu) % 3
        t = sp.Rational(1 + (site[mu] + 2*mu) % 3, 10000)
        return ((1 - t**2)*sp.eye(2) + 4*t*generators[axis])/(1 + t**2)

    def clover(site, p, q):
        matrix = sp.zeros(2)
        for path in leaves(p, q):
            transport = sp.eye(2)
            for base, mu, sign in walk(path, site, period):
                link = field(base, mu)
                transport = transport * (link if sign == 1 else link.H)
            matrix += transport - transport.H
        return matrix.applyfunc(sp.expand) / 8

    gauge = field(origin, 3)
    assert field(origin, 0)*field(origin, 1) != field(origin, 1)*field(origin, 0)
    xi, zeta = sp.eye(4)[:, 0], sp.eye(4)[:, 2]
    vector = [(xi.T*charge*g*zeta)[0] for g in gamma]
    assert vector == [sp.I, -1, 0, 0]
    boson = []
    for site in (origin, end):
        direct, expected = sp.zeros(2), sp.zeros(2)
        for p, q in combinations(range(4), 2):
            curvature = clover(site, p, q)
            for generator in generators:
                component = -2*sp.trace(generator*curvature)
                blade = component * gamma[p]*gamma[q]
                direct += (((blade*xi).T*charge*gamma[3]*zeta)[0]
                           + ((blade*zeta).T*charge*gamma[3]*xi)[0]) * generator
            if q == 3:
                expected -= 2*vector[p]*curvature
        assert (direct - expected).applyfunc(sp.expand) == sp.zeros(2)
        boson.append(expected)
    assert (boson[0]*gauge + gauge*boson[1]).applyfunc(sp.expand) != sp.zeros(2)

    # Represent odd matrices by the coefficients of theta1 and theta2.
    zero = sp.zeros(2)
    def forms(ghost):
        return [[(sp.eye(4)[:, row].T*charge*gamma[3]*ghost)[0] * generators[(col+site) % 3]
                 for col, row in enumerate((3, 1))] for site in range(2)]

    def wedge(left, right):
        return left[0]*right[1] - left[1]*right[0]

    left, right = forms(xi)
    other_left, other_right = forms(zeta)
    assert left[0] != zero and other_left[1] != zero
    for link, lx, ly, mx, my, orientation in [
            (gauge, left, right, other_left, other_right, 1),
            (gauge.H, right, left, other_right, other_left, -1)]:
        def variation(a, b):
            return [orientation*(a[j]*link + link*b[j]) for j in range(2)]
        x, y = variation(lx, ly), variation(mx, my)
        direct = orientation*(-wedge(mx, x) + wedge(x, my) - wedge(lx, y) + wedge(y, ly))
        expected = -(wedge(lx, mx) + wedge(mx, lx))*link + link*(wedge(ly, my) + wedge(my, ly))
        assert (direct - expected).applyfunc(sp.expand) == zero
        assert direct.applyfunc(sp.expand) != zero

    basis = sp.eye(4)
    for s, t in product((0, 1), (2, 3)):
        u, w = basis[:, s], basis[:, t]
        v = [(u.T*charge*g*w)[0] for g in gamma]
        slash = sum((v[j]*gamma[j] for j in range(4)), sp.zeros(4))
        for mu, g in enumerate(gamma):
            l, r = charge*g*u, charge*g*w
            assert (l*r.T + r*l.T)/2 == charge*(2*v[mu]*g - slash)/4

    @cache
    def temporal_velocity_square(site, mu):
        # Combine (e2,e3) and (e1,e4) to select v=e4. Evaluate both odd
        # endpoint matrices before taking their ordered Grassmann products.
        total = sp.zeros(2)
        for sign, a, b in ((1, 1, 2), (-1, 0, 3)):
            def endpoint(ghost):
                return [(basis[:, row].T*charge*gamma[mu]*basis[:, ghost])[0]
                        * generators[(i + site[0] + 2*site[1]) % 3]
                        for i, row in enumerate((0, 3))]
            l, r = endpoint(a), endpoint(b)
            total += sign*(wedge(l, r) + wedge(r, l))/2
        return total

    assert temporal_velocity_square(origin, 0) != zero
    for path in ((1, 2, -1, -2), (-2, 3, 2, -3), (1, 2, 3, -1, -2, -3)):
        transport, varied = sp.eye(2), sp.zeros(2)
        for site, mu, sign in walk(path, origin, period):
            tip = tuple((n + int(i == mu)) % period for i, n in enumerate(site))
            link = field(site, mu)
            left, right = temporal_velocity_square(site, mu), temporal_velocity_square(tip, mu)
            if sign < 0:
                left, right, link = right, left, link.H
            varied = varied*link + transport*(-left*link + link*right)
            transport = transport*link
        first = temporal_velocity_square(origin, 0)
        assert (varied + first*transport - transport*first).applyfunc(sp.expand) == zero
        assert sp.expand(sp.trace(varied)) == 0


def check_wilson_trace():
    # Real Cartan wave on 4^4, in a (1,j) plaquette. The parameter multiplying
    # the link angle is t. The normalized trace is cos(t*flux/2).
    origin = (0, 0, 0, 0)
    for pol, expected in ((2, sp.I/2), (3, sp.I)):
        def flux(path, base):
            return sum(sign * (1, 0, -1, 0)[(x[0] + x[2]) % 4]
                       for x, mu, sign in walk(path, base, 4) if mu == pol)
        def delta(base, mu):
            end = tuple((n + int(i == mu)) % 4 for i, n in enumerate(base))
            return -sp.Rational(1, 2) * sum(
                v * sum(flux(loop, base) + flux(loop, end) for loop in leaves(rho, mu))
                for rho, v in enumerate((sp.I, -1, 0, 0)) if rho != mu)
        path = leaves(0, pol)[0]
        angular_change = sum(sign*delta(base, mu) for base, mu, sign in walk(path, origin, 4))
        assert flux(path, origin) == -1
        assert -flux(path, origin)*angular_change/4 == expected


if __name__ == "__main__":
    gamma, _, charge = run_path(str(Path(__file__).with_name("check_ward_mass_response.py")))["donor_spin"]()
    generators = [-sp.I/2 * x for x in (sp.Matrix([[0, 1], [1, 0]]),
                  sp.Matrix([[0, -sp.I], [sp.I, 0]]), sp.diag(1, -1))]
    check_symbol()
    check_nonlinear(gamma, charge, generators)
    check_wilson_trace()
    print("Passed 64 link and 96 plaquette Laurent identities, pure gradients, and the nonlinear endpoint signs.")
    print("Passed 16 mixed-Weyl Fierz identities and the temporal-velocity fermion cancellation on three spatial loops.")
    print("Two normalized Wilson trace polarizations at the same momentum give t^2 coefficients i/2 and i.")
