"""Replay the on-site Weyl trace and homogeneous source derivative exactly."""
from functools import cache
from itertools import combinations, product
from math import comb
from pathlib import Path
from runpy import run_path

import sympy as sp


def check_clover():
    directory = Path(__file__).parent
    gamma, chir, charge = run_path(str(directory / "check_ward_mass_response.py"))["donor_spin"]()
    paths = run_path(str(directory / "check_mixed_ghost_translation.py"))
    generators = [-sp.I * a / 2 for a in (
        sp.Matrix([[0, 1], [1, 0]]), sp.Matrix([[0, -sp.I], [sp.I, 0]]), sp.diag(1, -1))]
    period = 5
    root = (1, 3, 2, 0)

    def shifted(site, mu, amount):
        return tuple((x + (amount if n == mu else 0)) % period for n, x in enumerate(site))

    @cache
    def link(site, mu):
        direction = (sum(site) + 2*mu) % 3
        strength = sp.Rational(1 + (site[mu] + 2*mu) % 4, 8192)
        return ((1-strength**2)*sp.eye(2) + 4*strength*generators[direction]) / (1+strength**2)

    def loop(site, path, mu_test=None, generator=None):
        # Vary all positive links in the ambient graph with one gluino at root.
        # Normalized transports implement both signs on a lifted thermal pair.
        rotation, tangent = sp.eye(2), sp.zeros(2)
        for base, mu, sign in paths["walk"](path, site, period):
            edge = link(base, mu)
            change = sp.zeros(2)
            if mu == mu_test:
                if base == root:
                    change += generator * edge
                if shifted(base, mu, 1) == root:
                    change += edge * generator
            if sign < 0:
                edge = edge.H
                change = -edge * change * edge
            tangent = tangent * edge + rotation * change
            rotation = rotation * edge
        return rotation, tangent

    count = 0
    nonzero = set()
    for rho, sigma in combinations(range(4), 2):
        leaves = paths["leaves"](rho, sigma)
        color_response = {}
        for mu in (rho, sigma):
            total = 0
            for generator, leaf in product(generators, leaves):
                matrix, change = loop(root, leaf, mu, generator)
                total -= 2*sp.trace(generator*(change + matrix.H*change*matrix.H))
            color_response[mu] = sp.expand(total)/8
        def wilson(site):
            return sp.trace(loop(site, leaves[0])[0])/2

        minus_r = shifted(root, rho, -1)
        minus_s = shifted(root, sigma, -1)
        corners = [wilson(site) for site in (root, minus_r, shifted(minus_r, sigma, -1), minus_s)]
        for i, j, t in product(range(2), range(2, 4), (-1, 1)):
            xi, eta = sp.eye(4)[:, i], sp.eye(4)[:, j]
            v = [(xi.T * charge * g * eta)[0] for g in gamma]
            projector = (sp.eye(4) + t*chir)/2
            dyad = eta*xi.T + xi*eta.T
            direct = sum(color_response[mu]*sp.trace(
                projector*gamma[rho]*gamma[sigma]*dyad*charge*gamma[mu]) for mu in (rho, sigma))
            w0, wr, wrs, ws = corners
            expected = 3*(v[rho]*(w0-wr-wrs+ws) + v[sigma]*(w0+wr-wrs-ws))/4
            assert sp.expand(direct - expected) == 0
            if expected != 0:
                nonzero.add(t)
            count += 1
    assert nonzero == {-1, 1}
    return count


def check_mass():
    pf = run_path(str(Path(__file__).with_name("check_local_mass_full_output.py")))["pfaffian"]
    pair = sp.Matrix([[0, 1], [-1, 0]])
    charge = sp.diag(*([pair]*3 + [-pair]*3))
    eye = sp.eye(12)
    plus = sp.diag(*([1]*6 + [0]*6))
    skew = sp.zeros(6).row_join(sp.eye(6)).col_join((-sp.eye(6)).row_join(sp.zeros(6)))
    frame = eye[:4, :]
    for i in (2, 3):
        frame[i, :] = (3*eye[i, :] + 4*eye[i+2, :])/5
    four = frame.T*frame
    both = sp.diag(1, 1, 0, 0, 0, 0, 1, 1, 0, 0, 0, 0)
    linear = sp.diag(1, 2, 3, -1, -2, -3, 2, 1, 3, -2, -1, -3)
    linear[4, 2], linear[3, 5], linear[10, 8] = 4, -1, 3
    count = 0
    nonzero = set()
    for kernel in (sp.zeros(12), four, skew*four*skew.T, both):
        other = eye-kernel
        operator = (eye + other*skew*other/2).inv()*other
        action = charge*operator
        reduced = pf(charge*(operator+kernel))
        for selected in (plus, eye-plus):
            for u in map(sp.Integer, (-2, -1, 0, 2, 3)):
                # Positive-exponent raw mass perturbation with fixed contact.
                # Replacing both rows makes the Pfaffian degree at most six
                # in the variation parameter (rank of the selected rows).
                values = []
                for h in range(7):
                    rows = eye+h*linear
                    mass = rows.T*charge*selected*rows
                    values.append((1-u)**3 * pf(action + u*mass/(1-u)))
                derivative = sum(sp.Rational((-1)**(h-1)*comb(6, h), h)*(values[h]-values[0])
                                 for h in range(1, 7))
                expected = 0
                if selected*kernel == kernel:
                    expected = reduced*u**(int(kernel.trace())//2)*(1-u)*sp.trace(kernel*linear)
                assert derivative == expected
                if derivative:
                    nonzero.add(selected == plus)
                count += 1
    assert nonzero == {True, False}
    return count


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run with assertions enabled.")
    print(f"{check_clover()} rational clover Weyl traces passed.")
    print(f"{check_mass()} raw mass Pfaffian derivative comparisons passed.")
