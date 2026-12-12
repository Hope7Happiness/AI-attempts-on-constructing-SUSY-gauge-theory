#!/usr/bin/env python3
"""Complete exact Wilson clover bracket and physical equation-probe checks.

The nonlinear stencil is built from all six planes, four clover leaves,
four differentiated edges, and both original gluino endpoints. No physical
spin or color coordinate is omitted. Finite checks do not prove the
interacting probability or continuum estimates in the companion note.
"""
import argparse
import hashlib
import importlib.util
import itertools
import json
from pathlib import Path
import sympy as sp

HERE = Path(__file__).resolve().parent
ENGINE = HERE.parent / 'overlap_adjoint_20261205/check_full_source_legendre_axial_dec07.py'
raw = ENGINE.read_bytes()
assert hashlib.sha1(b'blob '+str(len(raw)).encode()+b'\0'+raw).hexdigest() == '394152980e48d91ff013443d881c3150be2de82a'
spec = importlib.util.spec_from_file_location('wilson_mixed_exterior', ENGINE)
E = importlib.util.module_from_spec(spec)
spec.loader.exec_module(E)
CHECKS = []
ORIGIN = (0, 0, 0, 0)
PAULI = [sp.Matrix([[0, 1], [1, 0]]), sp.Matrix([[0, -sp.I], [sp.I, 0]]), sp.diag(1, -1)]
GENERATOR = [-sp.I*p/2 for p in PAULI]
EPSILON, ZERO = sp.Matrix([[0, 1], [-1, 0]]), sp.zeros(2)
CHARGE = ZERO.row_join(EPSILON).col_join(EPSILON.row_join(ZERO))
GAMMA = [sp.diag(1, 1, -1, -1)]
GAMMA += [ZERO.row_join(sp.I*p).col_join((-sp.I*p).row_join(ZERO)) for p in PAULI]
ROTATIONS = [sp.Rational(3, 5)*sp.eye(2)+sp.Rational(4, 5)*sp.I*p for p in PAULI]


def check(value, label):
    if not value:
        raise AssertionError(label)
    CHECKS.append(label)


def move(x, direction):
    mu, sign = abs(direction)-1, (1 if direction > 0 else -1)
    return tuple(x[j]+sign*int(j == mu) for j in range(4))


def adjoint(u):
    return sp.Matrix(3, 3, lambda a, b: sp.simplify(sp.trace(PAULI[a]*u*PAULI[b]*u.inv())/2))


def root_path(x):
    return [j+1 if x[j] == 1 else -j-1 for j in range(4) if x[j]]


def holonomy(links, x, path):
    result = sp.eye(2)
    for direction in path:
        if direction > 0:
            result *= links(x, direction-1)
        else:
            result *= links(move(x, direction), -direction-1).inv()
        x = move(x, direction)
    return sp.simplify(result)


def color_trace(matrix):
    return sp.Matrix(4, 4, lambda a, b: sum(matrix[3*a+c, 3*b+c] for c in range(3)))


def full_bracket(links, label):
    rows = {}
    leaves, edges, endpoints = 0, 0, 0
    coefficient_entry_bound = True
    for rho, sigma in itertools.combinations(range(4), 2):
        r, s = rho+1, sigma+1
        for path in [(r, s, -r, -s), (s, -r, -s, r), (-r, -s, r, s), (-s, r, s, -r)]:
            leaves += 1
            factors, records, x = [], [], ORIGIN
            for direction in path:
                if direction > 0:
                    edge = (x, direction-1)
                    value = links(*edge)
                else:
                    edge = (move(x, direction), -direction-1)
                    value = links(*edge).inv()
                factors.append(value)
                records.append((edge, direction > 0))
                x = move(x, direction)
            check(x == ORIGIN, label+f':entire-clover-leaf-closed-{rho}-{sigma}-{leaves}')
            product = factors[0]*factors[1]*factors[2]*factors[3]
            inverse = product.inv()
            for slot, (edge, positive) in enumerate(records):
                edges += 1
                prefix, suffix = sp.eye(2), sp.eye(2)
                for factor in factors[:slot]:
                    prefix *= factor
                for factor in factors[slot+1:]:
                    suffix *= factor
                color = sp.zeros(3)
                for c in range(3):
                    derivative = GENERATOR[c]*factors[slot] if positive else -factors[slot]*GENERATOR[c]
                    derivative = prefix*derivative*suffix
                    for a in range(3):
                        color[a, c] = sp.simplify(-sp.trace(GENERATOR[a]*(derivative+inverse*derivative*inverse))/4)
                coefficient_entry_bound &= all(sp.simplify(sp.conjugate(z)*z) <= sp.Rational(1, 16) for z in color)
                start, mu = edge
                end = move(start, mu+1)
                spin = -GAMMA[rho]*GAMMA[sigma]*GAMMA[0]*GAMMA[mu]/4
                for target, coefficient in [(start, color), (end, color*adjoint(links(*edge)))]:
                    endpoints += 1
                    rows[target] = rows.get(target, sp.zeros(12)) + sp.kronecker_product(spin, coefficient)
    check((leaves, edges, endpoints) == (24, 96, 192), label+':all-leaves-edges-endpoints-retained')
    check(coefficient_entry_bound, label+':every-full-color-coefficient-entry-bound')
    check(all(sum(abs(x) for x in offset) <= 2 for offset in rows), label+':complete-two-edge-support')
    return {offset: sp.simplify(matrix) for offset, matrix in rows.items()}


def flat_symbol(rows):
    phases = sp.symbols('z0 z1 z2 z3', nonzero=True)
    symbol = sp.zeros(4)
    for offset, matrix in rows.items():
        spin = color_trace(matrix)/3
        check(matrix == sp.kronecker_product(spin, sp.eye(3)), 'flat-full-color-factor:'+str(offset))
        symbol += spin*sp.prod(phases[mu]**offset[mu] for mu in range(4))
    expected = sp.zeros(4)
    for rho in range(4):
        for sigma in range(4):
            if sigma != rho:
                expected -= ((phases[rho]-1/phases[rho])/4
                    *(2+phases[sigma]+1/phases[sigma])/4
                    *GAMMA[rho]*GAMMA[sigma]*GAMMA[0]*GAMMA[sigma])
    for a, b in itertools.product(range(4), repeat=2):
        check(sp.expand(symbol[a, b]-expected[a, b]) == 0, f'full-Wilson-bracket-Laurent-symbol-{a}-{b}')
    for rho in range(4):
        clifford = sum((GAMMA[rho]*GAMMA[sigma]*GAMMA[0]*GAMMA[sigma]
                        for sigma in range(4) if sigma != rho), sp.zeros(4))
        check(clifford == GAMMA[0]*GAMMA[rho]-4*int(rho == 0)*sp.eye(4), f'full-mixed-Clifford-sum-{rho}')
    wilson = 4*sp.eye(4)
    for mu in range(4):
        wilson -= ((sp.eye(4)-GAMMA[mu])*phases[mu]+(sp.eye(4)+GAMMA[mu])/phases[mu])/2
    residual = symbol-(phases[0]-1/phases[0])*sp.eye(4)+GAMMA[0]*wilson/2
    reverse = residual.xreplace({z: 1/z for z in phases})
    odd = sp.simplify((residual-reverse)/2)
    wanted = sp.zeros(4)
    for rho in range(4):
        for sigma in range(4):
            if sigma != rho:
                wanted += ((phases[rho]-1/phases[rho])/4
                    *(2-phases[sigma]-1/phases[sigma])/4
                    *GAMMA[rho]*GAMMA[sigma]*GAMMA[0]*GAMMA[sigma])
    for a, b in itertools.product(range(4), repeat=2):
        check(sp.expand(odd[a, b]-wanted[a, b]) == 0, f'full-flat-odd-residual-{a}-{b}')
    substitution = {phases[0]: sp.sqrt(3)/2+sp.I/2,
                    phases[1]: sp.Rational(1, 2)+sp.I*sp.sqrt(3)/2,
                    phases[2]: 1, phases[3]: 1}
    finite_trace = sp.simplify(18*sp.trace(odd.subs(substitution, simultaneous=True)))
    check(finite_trace == -9*sp.I/2, 'nonzero-full-six-period-thermal-residual')
    return {'full_spin_entries_checked': 32, 'finite_thermal_period': 6,
            'full_spin_color_scaled_residual_trace': str(finite_trace)}


def nonlinear_covariance_and_tree():
    special = {(ORIGIN, 0): ROTATIONS[0], ((0, 1, 0, 0), 2): ROTATIONS[1],
               ((-1, 0, 0, 0), 1): ROTATIONS[2]}
    links = lambda x, mu: special.get((x, mu), sp.eye(2))
    rotations = {ORIGIN: ROTATIONS[1], (1, 0, 0, 0): ROTATIONS[2]}
    gauge = lambda x: rotations.get(x, sp.eye(2))
    transformed = lambda x, mu: sp.simplify(gauge(x)*links(x, mu)*gauge(move(x, mu+1)).inv())
    original = full_bracket(links, 'noncommuting')
    changed = full_bracket(transformed, 'local-gauge-changed')
    root_rotation = sp.kronecker_product(sp.eye(4), adjoint(gauge(ORIGIN)))
    closed_original, closed_changed = {}, {}
    for offset in original:
        expected = root_rotation*original[offset]*sp.kronecker_product(sp.eye(4), adjoint(gauge(offset)).T)
        check(sp.simplify(changed[offset]-expected) == sp.zeros(12), 'complete-nonlinear-gauge-covariance:'+str(offset))
        transport = adjoint(holonomy(links, ORIGIN, root_path(offset)))
        transport_changed = adjoint(holonomy(transformed, ORIGIN, root_path(offset)))
        closed_original[offset] = color_trace(original[offset]*sp.kronecker_product(sp.eye(4), transport.T))
        closed_changed[offset] = color_trace(changed[offset]*sp.kronecker_product(sp.eye(4), transport_changed.T))
        check(sp.simplify(closed_original[offset]-closed_changed[offset]) == sp.zeros(4),
              'complete-returned-nonlinear-row-invariant:'+str(offset))
    max_swaps, checked_edges = 0, 0
    for x in itertools.product((-1, 0, 1), repeat=4):
        for mu in range(4):
            if x[mu] == 1:
                continue
            checked_edges += 1
            target = move(x, mu+1)
            word = root_path(x)+[mu+1]
            position = len(word)-1
            factor, swaps = sp.eye(2), 0
            while position and abs(word[position-1]) > mu+1:
                prefix_word = word[:position-1]
                base = ORIGIN
                for direction in prefix_word:
                    base = move(base, direction)
                prefix = holonomy(links, ORIGIN, prefix_word)
                first, second = word[position-1], word[position]
                plaquette = holonomy(links, base, [first, second, -first, -second])
                factor *= prefix*plaquette*prefix.inv()
                word[position-1], word[position] = word[position], word[position-1]
                position -= 1
                swaps += 1
            if position and word[position-1] == -word[position]:
                word = word[:position-1]+word[position+1:]
            check(word == root_path(target), 'axial-word-telescoping:'+str((x, mu)))
            actual = holonomy(links, ORIGIN, root_path(x))*links(x, mu)*holonomy(links, ORIGIN, root_path(target)).inv()
            check(sp.simplify(actual-factor) == sp.zeros(2), 'nonabelian-three-plaquette-factorization:'+str((x, mu)))
            max_swaps = max(max_swaps, swaps)
    check((checked_edges, max_swaps) == (216, 3), 'entire-local-cube-three-plaquette-budget')
    check(any(matrix != sp.zeros(4) for matrix in closed_original.values()), 'nonlinear-returned-row-not-zero')
    return {'complete_offsets': len(original), 'full_spin_color_row_shape': [12, 12],
            'local_edges_checked': checked_edges, 'max_conjugated_plaquettes_per_edge': max_swaps}


def original_equation_signs():
    n = 8
    j = sp.Matrix([[0, 1], [-1, 0]])
    charge = sp.diag(j, j, j, j)
    swap = sp.zeros(n)
    for i in range(4):
        swap[i, i+4] = swap[i+4, i] = 1
    matrices = [sp.eye(n)+sp.I*swap/2, sp.diag(0, 0, 0, 0, 1, 1, 1, 1)]
    for index, operator in enumerate(matrices):
        full = E.full_source(-charge*operator)
        pair = sp.Matrix(n, n, lambda a, b: -sum(E.derivative(E.derivative(full, int(a)), int(b)).get(0, E.ZERO)[k]
                           *(sp.I if k else 1) for k in range(2)))
        # Ordered physical two-field insertion has the extra minus sign.
        actual = sp.simplify(pair*operator.T*charge)
        body = sum(full.get(0, E.ZERO)[k]*(sp.I if k else 1) for k in range(2))
        check(actual == body*sp.eye(n), f'full-negative-exponent-undivided-equation-contact-{index}')
        if index == 1:
            check(body == 0 and bool(full.get(15)), 'null-Pfaffian-four-source-kept-while-equation-pair-vanishes')


def full_graded_link_bracket():
    # Full two-endpoint Majorana algebra: 4 spin times3 color times2 sites.
    # Temporal vector is a linear combination of complete ghost dyads.
    dyad = GAMMA[0]*CHARGE.inv()/2
    pairs = []
    for a in range(4):
        for b in range(a, 4):
            weight = dyad[a, b]/(2 if a == b else 1)
            if weight:
                pairs.append((sp.eye(4)[:, a], sp.eye(4)[:, b], weight))

    def matrix_add(*matrices):
        return [[E.add(*(matrix[a][b] for matrix in matrices)) for b in range(2)] for a in range(2)]

    def matrix_scale(matrix, value):
        return [[E.scale(matrix[a][b], value) for b in range(2)] for a in range(2)]

    def matrix_multiply(left, right):
        return [[E.add(*(E.multiply(left[a][c], right[c][b]) for c in range(2))) for b in range(2)] for a in range(2)]

    def ordinary(matrix):
        return [[E.scalar(matrix[a, b]) for b in range(2)] for a in range(2)]

    def endpoint(ghost, which, mu):
        answer = [[{}, {}], [{}, {}]]
        spin = CHARGE*GAMMA[mu]*ghost
        for color in range(3):
            polynomial = E.add(*(E.scale(E.basis(12*which+3*a+color), spin[a]) for a in range(4)))
            for a, b in itertools.product(range(2), repeat=2):
                answer[a][b] = E.add(answer[a][b], E.scale(polynomial, GENERATOR[color][a, b]))
        return answer

    def H(which, mu):
        spin = CHARGE*(2*int(mu == 0)*GAMMA[mu]-GAMMA[0])
        answer = [[{}, {}], [{}, {}]]
        for i, j in itertools.product(range(3), repeat=2):
            polynomial = E.add(*(E.scale(E.multiply(E.basis(12*which+3*a+i), E.basis(12*which+3*b+j)), spin[a, b]/4)
                                 for a, b in itertools.product(range(4), repeat=2)))
            commutator = GENERATOR[i]*GENERATOR[j]-GENERATOR[j]*GENERATOR[i]
            for a, b in itertools.product(range(2), repeat=2):
                answer[a][b] = E.add(answer[a][b], E.scale(polynomial, commutator[a, b]))
        return answer

    all_H = []
    for mu in range(4):
        link = ROTATIONS[mu % 3]
        u = ordinary(link)
        quadratic = [[{}, {}], [{}, {}]]
        cross = [[{}, {}], [{}, {}]]
        for xi, zeta, weight in pairs:
            lx, ly = endpoint(xi, 0, mu), endpoint(xi, 1, mu)
            zx, zy = endpoint(zeta, 0, mu), endpoint(zeta, 1, mu)
            qxi = matrix_add(matrix_multiply(lx, u), matrix_multiply(u, ly))
            qzeta = matrix_add(matrix_multiply(zx, u), matrix_multiply(u, zy))
            value = matrix_add(matrix_scale(matrix_multiply(zx, qxi), -1), matrix_multiply(qxi, zy),
                               matrix_scale(matrix_multiply(lx, qzeta), -1), matrix_multiply(qzeta, ly))
            quadratic = matrix_add(quadratic, matrix_scale(value, weight))
            crossed = matrix_add(matrix_scale(matrix_multiply(zx, matrix_multiply(u, ly)), -1),
                                matrix_multiply(matrix_multiply(lx, u), zy),
                                matrix_scale(matrix_multiply(lx, matrix_multiply(u, zy)), -1),
                                matrix_multiply(matrix_multiply(zx, u), ly))
            cross = matrix_add(cross, matrix_scale(crossed, weight))
        hx, hy = H(0, mu), H(1, mu)
        predicted = matrix_add(matrix_scale(matrix_multiply(hx, u), -1), matrix_multiply(u, hy))
        check(quadratic == predicted, f'complete-24-generator-link-two-gluino-bracket-{mu}')
        check(all(not value for row in cross for value in row), f'all-crossed-endpoint-terms-cancel-{mu}')
        all_H.append(hx)
        # Every independent curvature component at both endpoints is tested.
        for which, color, plane in itertools.product(range(2), range(3), itertools.combinations(range(4), 2)):
            rho, sigma = plane
            curvature = GAMMA[rho]*GAMMA[sigma]
            scalar = 0
            for xi, zeta, weight in pairs:
                scalar -= weight*((curvature*xi).T*CHARGE*GAMMA[mu]*zeta
                                  +(curvature*zeta).T*CHARGE*GAMMA[mu]*xi)[0]/2
            actual = scalar*(GENERATOR[color]*link if which == 0 else link*GENERATOR[color])
            coefficient = int(rho == 0 and sigma == mu)-int(sigma == 0 and rho == mu)
            expected = coefficient*(GENERATOR[color]*link if which == 0 else link*GENERATOR[color])
            check(sp.simplify(actual-expected) == sp.zeros(2), f'all-curvature-link-bracket-{mu}-{which}-{color}-{rho}-{sigma}')
    check(all_H[1] == all_H[2] == all_H[3], 'temporal-vector-spatial-H-is-one-site-gauge-tangent')
    check(all_H[0] == matrix_scale(all_H[1], -1), 'temporal-link-two-gluino-residual-retained')
    return {'Majorana_generators': 24, 'link_directions': 4,
            'endpoint_plane_color_curvature_cases': 144,
            'crossed_endpoint_orders': 'all four with their original odd signs'}


def constants():
    beta = sp.symbols('beta', positive=True)
    epsilon = 1/(4*sp.sqrt(beta))
    check(sp.simplify(8*epsilon**3/(3*sp.pi**3)-1/(24*sp.pi**3*beta**sp.Rational(3, 2))) == 0,
          'exact-Haar-small-link-cost')
    check(sp.simplify(6*beta*8*epsilon**2) == 3, 'all-six-plaquette-small-link-action-cost')
    color_error = 3*(sp.Rational(3, 4)*4*3+sp.Rational(3, 4)*2*3*3)
    check(color_error == sp.Rational(135, 2), 'full-color-trace-error-constant')
    check(192*sp.Rational(1, 4)*2*color_error == 6480, 'entire-bracket-roughness-constant')
    check(4-sp.Rational(3, 2)-sp.Rational(5, 2)-1 == -1, 'original-physical-source-powers')
    dyad = GAMMA[0]*CHARGE.inv()/2
    check(dyad.T == dyad, 'temporal-full-spinor-vector-dyad-is-symmetric')
    rebuilt = sp.zeros(4)
    for a in range(4):
        for b in range(a, 4):
            left, right = sp.eye(4)[:, a], sp.eye(4)[:, b]
            weight = dyad[a, b]/(2 if a == b else 1)
            rebuilt += weight*(left*right.T*CHARGE+right*left.T*CHARGE)
    check(rebuilt == GAMMA[0]/2, 'temporal-bracket-uses-entire-polarized-ghost-dyad')


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--audit-only', type=Path, help='Audit six immutable source files in this directory without repeating the finite stencil suite.')
    arguments = parser.parse_args()
    if arguments.audit_only is not None:
        expected = [('current_and_ward.md', '05529a8a27a14f7d99d927dc5f1daac5a51e85f5'),
                    ('wilson_mass_normalization.md', '4ee9b8002ebc3b729d54cf3f2a25879079a0f901'),
                    ('wilson_equation_distributions_dec07.md', '3e30c28545f76b2563ca8681e35fe39fafca7275'),
                    ('mixed_ghost_gluino_equation_momentum.md', '84a95f8129a1c65992843f77a7feef07014648d9'),
                    ('temporal_bracket_chiral_mass_profiles.md', '4b46c97a65c48a73057fabbb276a0561a7f601f8'),
                    ('Lamplight.lean', '0ae62a3467ce55f848a06db09427304a11500ea4')]
        sources = []
        for name, blob in expected:
            source = (arguments.audit_only/name).read_bytes()
            actual = hashlib.sha1(b'blob '+str(len(source)).encode()+b'\0'+source).hexdigest()
            check(actual == blob, 'immutable-source:'+name)
            sources.append({'file': name, 'git_blob': actual, 'bytes': len(source)})
        print(json.dumps({'source_audits': sources, 'assertions_passed': len(CHECKS),
                          'assertion_labels': CHECKS, 'scope': 'Immutable input identity only; finite stencil suite is a separate recorded run.'}, indent=2))
        return
    flat = full_bracket(lambda x, mu: sp.eye(2), 'flat')
    symbol = flat_symbol(flat)
    nonlinear = nonlinear_covariance_and_tree()
    link = full_graded_link_bracket()
    original_equation_signs()
    constants()
    print(json.dumps({'arithmetic': 'exact rational complex and Laurent polynomials',
        'input_engine_git_blob': '394152980e48d91ff013443d881c3150be2de82a',
        'flat_symbol': symbol, 'nonlinear_complete_stencil': nonlinear,
        'full_graded_link_bracket': link,
        'assertions_passed': len(CHECKS), 'assertion_labels': CHECKS,
        'scope': 'Finite full-stencil, source-sign, gauge-covariance and exact nonabelian-word checks only. No physical Haar simulation or continuum proof certificate.'}, indent=2))


if __name__ == '__main__':
    main()
