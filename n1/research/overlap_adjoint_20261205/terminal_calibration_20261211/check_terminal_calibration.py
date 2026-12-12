#!/usr/bin/env python3
"""Exact finite controls for the conditional terminal-coupling inverse.

No gauge integral, infinite-volume limit, or numerical root finding is used.
The analytic derivative supplier is separately pinned in sources.json.
"""

from fractions import Fraction as F
from itertools import product
import hashlib
import json
from pathlib import Path


CHECKS = {}


def check(group, statement):
    if not statement:
        raise AssertionError(group)
    CHECKS[group] = CHECKS.get(group, 0) + 1


def step(site, direction, period, amount=1):
    return tuple((x + amount) % period if j == direction else x
                 for j, x in enumerate(site))


def curl(field, site, mu, nu, period):
    return (field.get((site, mu), F(0))
            + field.get((step(site, mu, period), nu), F(0))
            - field.get((step(site, nu, period), mu), F(0))
            - field.get((site, nu), F(0)))


def affected_plaquettes(field, period):
    candidates = set()
    for site, direction in field:
        for other in range(4):
            if other == direction:
                continue
            mu, nu = sorted((direction, other))
            candidates.add((site, mu, nu))
            candidates.add((step(site, other, period, -1), mu, nu))
    return candidates


def trial_geometry():
    # Period nine is the proof's large-torus domain. The smaller cases
    # check the exact disjointness threshold, rather than infer it.
    for coarse_period in (3, 4, 9):
        fine_period = 3 * coarse_period
        for direction in range(4):
            coarse_field = {((0, 0, 0, 0), direction): F(1)}
            fine_field = {
                (step((0, 0, 0, 0), direction, fine_period, i), direction): F(1, 3)
                for i in range(3)
            }
            for coarse_site in product(range(coarse_period), repeat=4):
                fine_site = tuple(3 * x for x in coarse_site)
                for mu in range(4):
                    hard_product_derivative = sum(
                        (fine_field.get((step(fine_site, mu, fine_period, i), mu), F(0))
                         for i in range(3)), F(0))
                    check('all_hard_products', hard_product_derivative ==
                          coarse_field.get((coarse_site, mu), F(0)))

            fine_faces = affected_plaquettes(fine_field, fine_period)
            nonzero = {face for face in fine_faces
                       if curl(fine_field, *face, fine_period) != 0}
            check('trial_hessian', len(nonzero) == 18)
            check('trial_hessian', all(abs(curl(fine_field, *face, fine_period)) == F(1, 3)
                                      for face in nonzero))
            check('trial_hessian', sum(
                (curl(fine_field, *face, fine_period) ** 2 for face in nonzero), F(0)) == 2)

            coarse_faces = affected_plaquettes(coarse_field, coarse_period)
            check('six_disjoint_surfaces', len(coarse_faces) == 6)
            surfaces = []
            for coarse_site, mu, nu in sorted(coarse_faces):
                fine_site = tuple(3 * x for x in coarse_site)
                surface = {
                    (step(step(fine_site, mu, fine_period, i), nu, fine_period, j), mu, nu)
                    for i in range(3) for j in range(3)
                }
                check('six_disjoint_surfaces', len(surface) == 9)
                for previous in surfaces:
                    check('six_disjoint_surfaces', not (surface & previous))
                surfaces.append(surface)
                fine_curls = [curl(fine_field, *face, fine_period) for face in surface]
                coarse_curl = curl(coarse_field, coarse_site, mu, nu, coarse_period)
                check('linear_boundary_identity', sum(fine_curls, F(0)) == coarse_curl)
                check('linear_boundary_identity', abs(coarse_curl) == 1)
                check('surface_cauchy_schwarz', sum((x*x for x in fine_curls), F(0)) >= F(1, 9))
            check('six_disjoint_surfaces', len(set().union(*surfaces)) == 54)
            check('classical_constants', 6 * F(1, 9) == F(2, 3))
            check('classical_constants', 18 * F(1, 9) == 2)


ONE = (F(1), F(0), F(0), F(0))


def qmul(q, r):
    w, x, y, z = q
    a, b, c, d = r
    return (w*a-x*b-y*c-z*d,
            w*b+x*a+y*d-z*c,
            w*c-x*d+y*a+z*b,
            w*d+x*c-y*b+z*a)


def qinv(q):
    return (q[0], -q[1], -q[2], -q[3])


def qprod(values):
    result = ONE
    for q in values:
        result = qmul(result, q)
    return result


def qunit(axis, tangent):
    q = [(1-tangent*tangent)/(1+tangent*tangent), F(0), F(0), F(0)]
    q[axis] = 2*tangent/(1+tangent*tangent)
    return tuple(q)


def chord_squared(q):
    return 2 * (1-q[0])


def nonabelian_boundaries():
    # The pinned real-jet probe is exp(t T), T=-i sigma_3/2.
    # For E=2(2-Tr exp(t T)), E''(0)=-2 Tr(T^2).
    generator = (F(0), F(0), F(0), F(-1, 2))
    generator_square = qmul(generator, generator)
    check('source_generator_normalization', -4*generator_square[0] == 1)
    fine_generator = tuple(x/3 for x in generator)
    check('source_generator_normalization', -4*qmul(fine_generator, fine_generator)[0] == F(1, 9))
    doubled_generator = tuple(2*x for x in generator)
    check('doubled_generator_negative_control', -4*qmul(doubled_generator, doubled_generator)[0] == 4)
    check('doubled_generator_negative_control', -4*qmul(doubled_generator, doubled_generator)[0] != 1)
    letters = [qunit(1, F(1, 2)), qunit(2, F(1, 3)),
               qunit(3, F(1, 5)), qunit(1, F(-2, 7)),
               qunit(2, F(3, 11)), qunit(3, F(-1, 13))]
    for q in letters:
        check('full_su2_products', sum((x*x for x in q), F(0)) == 1)
        check('full_su2_products', qmul(q, qinv(q)) == ONE)
    check('noncommuting_negative_control', qmul(letters[0], letters[1]) !=
          qmul(letters[1], letters[0]))
    for offset in range(8):
        horizontal = {(i, j): letters[(offset + 2*i + 3*j) % len(letters)]
                      for j in range(4) for i in range(3)}
        vertical = {(i, j): letters[(offset + 3*i + 2*j + 1) % len(letters)]
                    for j in range(3) for i in range(4)}
        frames = {(0, 0): ONE}
        for j in range(3):
            frames[(0, j+1)] = qmul(frames[(0, j)], vertical[(0, j)])
        for j in range(4):
            for i in range(3):
                frames[(i+1, j)] = qmul(frames[(i, j)], horizontal[(i, j)])
        faces = {}
        for j in range(3):
            for i in range(3):
                faces[(i, j)] = qprod([
                    horizontal[(i, j)], vertical[(i+1, j)],
                    qinv(horizontal[(i, j+1)]), qinv(vertical[(i, j)])])
        conjugated = {
            ij: qprod([frames[ij], q, qinv(frames[ij])])
            for ij, q in faces.items()
        }
        boundary = qprod(
            [horizontal[(i, 0)] for i in range(3)]
            + [vertical[(3, j)] for j in range(3)]
            + [qinv(horizontal[(i, 3)]) for i in reversed(range(3))]
            + [qinv(vertical[(0, j)]) for j in reversed(range(3))])
        peeled = qprod([conjugated[(i, j)]
                       for j in range(3) for i in reversed(range(3))])
        check('ordered_nine_face_identity', boundary == peeled)
        for ij, q in faces.items():
            check('full_su2_products', chord_squared(q) == chord_squared(conjugated[ij]))
        check('nonabelian_energy_bound', chord_squared(boundary) <=
              9 * sum((chord_squared(q) for q in faces.values()), F(0)))
    q = qunit(1, F(1, 1000))
    total = 9 * chord_squared(q)
    check('nine_face_constant_negative_control', chord_squared(qprod([q]*9)) > 8*total)
    check('nonabelian_energy_bound', chord_squared(qprod([q]*9)) <= 9*total)


def inverse_bounds():
    # Actual analytic response has this shape. These exact finite
    # polynomial instances check signs, constants and the inverse prices.
    # They do not stand in for the physical response theorem.
    for classical in (F(2, 3), F(3, 4), F(5, 4), F(2)):
        for a in (F(1, 4), F(1, 2), F(1)):
            for rho in (F(1, 2), F(1)):
                for radius in (F(1, 3), F(1)):
                    for g in (F(1, 100), F(1, 20), F(1, 10), F(1, 5)):
                        if g**4 > rho*rho*radius*radius/(6*a):
                            continue
                        for quadratic, quartic in product((F(-1), F(0), F(1)), repeat=2):
                            remainder = a/(rho*rho*radius*radius) * (
                                quadratic*g*g + quartic*g**4/2)
                            derivative = a/(rho*rho*radius*radius) * (
                                2*quadratic*g + 2*quartic*g**3)
                            check('finite_remainder_envelopes', abs(remainder) <=
                                  2*a*g*g/(rho*rho*radius*radius))
                            check('finite_remainder_envelopes', abs(derivative) <=
                                  4*a*g/(rho*rho*radius*radius))
                            value = classical/(g*g) + remainder
                            slope = -2*classical/g**3 + derivative
                            check('finite_monotonicity', slope <= -classical/g**3)
                            check('finite_monotonicity', slope <= -F(2, 3)/g**3)
                            check('finite_inverse_interval', F(1, 3)/value <= g*g <= 3/value)
                            check('finite_inverse_error', abs(1/(g*g)-value/classical) <=
                                  3*a/(rho*rho*radius*radius*value))
                            check('finite_inverse_error', abs(g*g-classical/value) <=
                                  18*a/(rho*rho*radius*radius*value**3))
    # A size bound by itself does not imply monotonicity outside the
    # small-coupling domain. Both signs occur for the exact even quadratic.
    check('window_negative_control', -2*F(2, 3)/F(2)**3+4*F(2) > 0)
    check('window_negative_control', -2*F(2, 3)/F(1, 2)**3+4*F(1, 2) < 0)


def main():
    trial_geometry()
    nonabelian_boundaries()
    inverse_bounds()
    receipt = {
        'scope': 'Exact finite geometric and inverse-inequality controls only; no physical Haar integral or continuum certification.',
        'groups': CHECKS,
        'total_assertions': sum(CHECKS.values()),
        'script_sha256': hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
        'classical_hessian_interval': ['2/3', '2'],
        'second_derivative_extraction_factor': '4/rho^2',
        'remainder_coefficient': '2*a/(rho^2*r_g^2)',
        'inverse_coupling_error_coefficient': '3*a/(rho^2*r_g^2)',
        'bare_coupling_error_coefficient': '18*a/(rho^2*r_g^2)',
    }
    output = Path(__file__).with_name('terminal_calibration_checks.json')
    output.write_text(json.dumps(receipt, indent=2) + '\n')
    print(json.dumps(receipt, indent=2))


if __name__ == '__main__':
    main()
