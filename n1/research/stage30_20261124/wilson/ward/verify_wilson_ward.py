"""Exact finite checks for the Wilson thermal channel and Ward packet.

This checks finite Clifford, group, source, and Grassmann identities.
It does not certify a continuum limit or an analytic uniform estimate.
"""

from itertools import combinations, combinations_with_replacement, permutations, product
from math import factorial
from pathlib import Path
import json

import sympy as s
from sympy.physics.matrices import msigma


def clifford_data():
    # The exact basis of the pinned one-Majorana transfer construction.
    gamma = [s.diag(1, 1, -1, -1)]
    for i in (1, 2, 3):
        gamma.append(s.BlockMatrix([[s.zeros(2), s.I*msigma(i)],
                                    [-s.I*msigma(i), s.zeros(2)]]).as_explicit())
    epsilon = s.Matrix([[0, 1], [-1, 0]])
    charge = s.BlockMatrix([[s.zeros(2), epsilon],
                            [epsilon, s.zeros(2)]]).as_explicit()
    assert charge.T == -charge
    assert all(g.T * charge == -charge * g for g in gamma)
    volume = gamma[0] * gamma[1] * gamma[2] * gamma[3]
    for mu in range(4):
        lift = s.I * volume * gamma[mu]
        assert lift.T * charge * lift == charge
        assert lift.det() == 1
        for nu in range(4):
            assert lift * gamma[nu] * lift.inv() == (-1 if nu == mu else 1) * gamma[nu]
    return gamma, charge


def check_channels(gamma, charge):
    group_size = 0
    two_form_sum = 0
    derivative_sum = 0
    for perm in permutations((1, 2, 3)):
        for signs in product((-1, 1), repeat=4):
            rotation = s.zeros(4)
            for old, new in enumerate((0,) + perm):
                rotation[new, old] = signs[old]
            group_size += 1
            two_form = (s.trace(rotation)**2 - s.trace(rotation**2)) / 2
            endomorphism = (s.eye(4) + rotation).det()
            two_form_sum += endomorphism * two_form
            derivative_sum += endomorphism * two_form * s.trace(rotation)
    assert group_size == 96
    assert two_form_sum == 192
    assert derivative_sum == 576

    plane = {(mu, nu): gamma[mu] * gamma[nu] for mu, nu in combinations(range(4), 2)}
    cubic_contractions = [
        [gamma[0]],
        gamma[1:],
        [plane[0, i] for i in (1, 2, 3)],
        [plane[i, j] for i, j in combinations((1, 2, 3), 2)],
    ]
    cubic_columns = []
    for matrices in cubic_contractions:
        entries = []
        for out in range(4):
            for a, b, c in combinations_with_replacement(range(4), 3):
                entries.append(s.simplify(sum(
                    (charge * matrix)[a, b] * matrix[out, c]
                    + (charge * matrix)[a, c] * matrix[out, b]
                    + (charge * matrix)[b, c] * matrix[out, a]
                    for matrix in matrices)))
        cubic_columns.append(s.Matrix(entries))
    tensor = s.Matrix.hstack(*cubic_columns)
    assert tensor.shape == (80, 4)
    assert tensor.rank() == 1
    assert cubic_columns[1] == -cubic_columns[0]
    assert cubic_columns[2] == cubic_columns[0]
    assert cubic_columns[3] == -cubic_columns[0]
    assert cubic_columns[0] != s.zeros(80, 1)

    # Independent field jets check both gluino-equation contractions.
    momenta = s.symbols('p0:4')
    fields = dict(zip(combinations(range(4), 2), s.symbols('f01 f02 f03 f12 f13 f23')))

    def curvature(mu, nu):
        if mu == nu:
            return s.Integer(0)
        return fields[mu, nu] if mu < nu else -fields[nu, mu]

    slash = sum((momenta[mu] * gamma[mu] for mu in range(4)), s.zeros(4))
    electric = sum((plane[0, i] * curvature(0, i) for i in (1, 2, 3)), s.zeros(4))
    magnetic = sum((plane[i, j] * curvature(i, j)
                    for i, j in combinations((1, 2, 3), 2)), s.zeros(4))
    b1 = sum((gamma[i] * curvature(0, i) * momenta[0] for i in (1, 2, 3)), s.zeros(4))
    b2 = gamma[0] * sum(curvature(i, 0) * momenta[i] for i in (1, 2, 3))
    b3 = sum((gamma[j] * curvature(i, j) * momenta[i]
              for i, j in product((1, 2, 3), repeat=2)), s.zeros(4))
    b4 = sum((gamma[0] * gamma[i] * gamma[j] * curvature(i, j) * momenta[0]
              for i, j in combinations((1, 2, 3), 2)), s.zeros(4))
    b5 = sum((gamma[0] * gamma[i] * gamma[j]
              * (curvature(0, j) * momenta[i] - curvature(0, i) * momenta[j])
              for i, j in combinations((1, 2, 3), 2)), s.zeros(4))
    b6 = gamma[1] * gamma[2] * gamma[3] * (curvature(2, 3) * momenta[1]
             + curvature(3, 1) * momenta[2] + curvature(1, 2) * momenta[3])
    assert (electric * slash + b1 + b2 + b5).applyfunc(s.expand) == s.zeros(4)
    assert (magnetic * slash - b4 + b3 - b6).applyfunc(s.expand) == s.zeros(4)

    # Formal local quotient: A1..A6, B1..B6, O_T, with g^2=4.
    relations = []
    for i in range(6):
        row = [0] * 13
        row[i] = row[i + 6] = 1
        relations.append(row)
    for coefficients in ({3: 1, 4: -1}, {5: 1},
                         {6: -1, 7: -1, 10: -1},
                         {9: 1, 8: -1, 11: 1},
                         {1: 1, 12: -1}, {0: 1, 2: 1, 12: 1}):
        row = [0] * 13
        for index, value in coefficients.items():
            row[index] = value
        relations.append(row)
    rank = s.Matrix(relations).rank()
    assert rank == 11
    return {"thermal_group_order": group_size, "F_lambda_multiplicity": 2,
            "derivative_contractions_per_position": 6, "cubic_tensor_shape": [80, 4],
            "cubic_tensor_rank": 1, "massless_local_quotient_dimension": 13-rank}


def check_current_and_heat(gamma, charge):
    count = 0
    for rho, sigma in combinations(range(4), 2):
        for mu in range(4):
            exterior = gamma[rho] * gamma[sigma] * gamma[mu] if mu not in (rho, sigma) else s.zeros(4)
            right = exterior + int(sigma == mu)*gamma[rho] - int(rho == mu)*gamma[sigma]
            assert gamma[rho]*gamma[sigma]*gamma[mu] == right
            count += 1
    for (mu, nu), (rho, sigma) in product(combinations(range(4), 2), repeat=2):
        trace = s.trace(gamma[mu]*gamma[nu]*gamma[rho]*gamma[sigma])
        expected = 4*(int(mu == sigma and nu == rho)-int(mu == rho and nu == sigma))
        assert trace == expected
    pauli_generators = [-s.I*msigma(i)/2 for i in (1, 2, 3)]
    adjoint_generators = []
    for first in pauli_generators:
        adjoint_generators.append(s.Matrix(3, 3, lambda i, j:
            -2*s.trace(pauli_generators[i]*(first*pauli_generators[j]-pauli_generators[j]*first))))
    for i, j in product(range(3), repeat=2):
        assert s.trace(adjoint_generators[i]*adjoint_generators[j]) == -2*int(i == j)
    assert all(sum(adjoint_generators[a][a, b] for a in range(3)) == 0 for b in range(3))
    # Actual Wilson link entry for the positive-mass zero-source example.
    assert adjoint_generators[2][0, 1] == -1
    hopping_pairing = charge*(s.eye(4)-gamma[1])/2
    assert hopping_pairing[0, 0] == s.I/2
    wilson_source_derivative = -hopping_pairing[0, 0]*adjoint_generators[2][0, 1]
    assert wilson_source_derivative == s.I/2
    gauge = -s.Rational(5, 3)/2 - s.Rational(1, 12)
    fermion = -s.Rational(2, 3)*(-s.Rational(1, 4))
    assert gauge == -s.Rational(11, 12)
    assert 8*gauge == -s.Rational(22, 3)
    assert 8*fermion == s.Rational(4, 3)
    assert 8*(gauge+fermion) == -6
    corners = sorted(2*sum(corner) for corner in product((0, 1), repeat=4))
    assert corners.count(0) == 1
    for period in (3, 6, 9):
        shift = s.zeros(period)
        for x in range(period):
            shift[x, (x+1) % period] = -1 if x == period-1 else 1
        derivative = (shift - shift.T)/2
        assert derivative.T == -derivative
        assert shift**period == -s.eye(period)
    return {"current_Clifford_products": count, "spin_trace_pairs": 36,
            "color_trace_pairs": 9, "gauge_log_coefficient": str(8*gauge),
            "Majorana_log_coefficient": str(8*fermion), "total_log_coefficient": -6,
            "Wilson_corner_masses": corners, "AP_periods_checked": [3, 6, 9],
            "actual_Wilson_zero_source_derivative_over_Pfaffian": str(wilson_source_derivative),
            "constrained_gauge_bound": 180**2 * 16 * 324}


def clean(poly):
    return {mask: s.expand(value) for mask, value in poly.items() if s.expand(value) != 0}


def add(*polys):
    out = {}
    for poly in polys:
        for mask, value in poly.items():
            out[mask] = out.get(mask, 0) + value
    return clean(out)


def scale(poly, scalar):
    return clean({mask: value*scalar for mask, value in poly.items()})


def multiply(first, second):
    out = {}
    for mask_a, value_a in first.items():
        for mask_b, value_b in second.items():
            if mask_a & mask_b:
                continue
            sign = (-1)**sum((mask_b & ((1 << i)-1)).bit_count()
                            for i in range(mask_a.bit_length()) if mask_a & (1 << i))
            mask = mask_a | mask_b
            out[mask] = out.get(mask, 0) + sign*value_a*value_b
    return clean(out)


def left_derivative(poly, index):
    return clean({mask ^ (1 << index): value*(-1)**((mask & ((1 << index)-1)).bit_count())
                  for mask, value in poly.items() if mask & (1 << index)})


def row_poly(row):
    return clean({1 << i: value for i, value in enumerate(row)})


def quadratic(matrix):
    return clean({(1 << i) | (1 << j): matrix[i, j]
                  for i, j in combinations(range(matrix.rows), 2)})


def grass_exp(poly, dimension):
    result, power = {0: s.Integer(1)}, {0: s.Integer(1)}
    for order in range(1, dimension+1):
        power = multiply(power, poly)
        if not power:
            break
        result = add(result, scale(power, s.Rational(1, factorial(order))))
    return result


def moment(matrix, rows):
    dimension = matrix.rows
    poly = grass_exp(scale(quadratic(matrix), -1), dimension)
    for row in rows:
        poly = multiply(poly, row_poly(row))
    return s.factor((-1)**(dimension//2)*poly.get((1 << dimension)-1, 0))


def check_pfaffian_derivative():
    t = s.symbols('t')
    matrix = s.zeros(4)
    for number, (i, j) in enumerate(combinations(range(4), 2), 1):
        matrix[i, j] = number + (-1)**number * t + number*t*t
        matrix[j, i] = -matrix[i, j]
    rows = [s.Matrix([[1+t, 2, t*t, -1]]), s.Matrix([[3, -t, 1, 2-t]])]
    basic_rows = [s.eye(4)[i, :] for i in range(4)]
    direct = s.diff(moment(matrix, rows), t)
    differentiated = moment(matrix, [rows[0].diff(t), rows[1]]) + moment(matrix, [rows[0], rows[1].diff(t)])
    differentiated -= sum(s.diff(matrix[i, j], t)*moment(matrix, [basic_rows[i], basic_rows[j]]+rows)/2
                          for i, j in product(range(4), repeat=2))
    assert s.expand(direct-differentiated) == 0
    zero_example = s.zeros(4)
    zero_example[0, 1] = t
    zero_example[1, 0] = -t
    assert moment(zero_example, []) == 0
    assert moment(zero_example, basic_rows[2:]) == -t
    assert moment(s.zeros(4), basic_rows) == 1

    # Nontrivial exact 3C block with all four fine coordinates integrated.
    plane = s.Matrix([[0, 1], [-1, 0]])
    fine_charge = s.diag(plane, plane)
    physical = s.diag(2+t, 2+t, 3-t, 3-t)
    average = (s.Rational(3, 5)*s.eye(2)).row_join(s.Rational(4, 5)*s.eye(2))
    assert average*average.T == s.eye(2)
    lifted = physical+average.T*average
    inverse = lifted.inv()
    coarse = 3*s.eye(2)-3*average*inverse*average.T
    weight = moment(fine_charge*lifted, [])/3
    contraction = (rows[0]*inverse*fine_charge.inv()*rows[1].T)[0]
    means = [s.sqrt(3)*row*inverse*average.T for row in rows]
    reconstructed = weight*(contraction*moment(plane*coarse, [])+moment(plane*coarse, means))
    original = moment(fine_charge*physical, rows)
    assert s.factor(reconstructed-original) == 0
    assert s.factor(s.diff(reconstructed,t)-s.diff(original,t)) == 0
    assert s.factor(moment(fine_charge*physical, []) - weight*moment(plane*coarse, [])) == 0
    return {"generic_two_source_derivative": "exact", "corank_four_derivative": -1,
            "normalized_3C_block_all_sources": "exact", "normalized_3C_block_derivative": "exact"}


def check_full_graded_identity():
    x = s.symbols('x')
    matrix = s.zeros(4)
    for number, (i, j) in enumerate(combinations(range(4), 2), 1):
        matrix[i, j] = number+x*(-1)**number
        matrix[j, i] = -matrix[i, j]
    fermion_action = quadratic(matrix)
    gauge_action = {0: x*x/2}
    action = add(gauge_action, fermion_action)
    velocity = row_poly([1, -2, 3, 1])
    shifts = [1+x, 2-x, 3+x*x, 4]

    def variation(poly):
        result = multiply(velocity, {mask: s.diff(value,x) for mask,value in poly.items()})
        for i, shift in enumerate(shifts):
            result = add(result, scale(left_derivative(poly,i),shift))
        return result

    expected_fermion = row_poly((s.Matrix([shifts])*matrix).tolist()[0])
    expected_fermion = add(expected_fermion, multiply(velocity, quadratic(matrix.diff(x))))
    assert clean(variation(fermion_action)) == clean(expected_fermion)
    gaussian = grass_exp(scale(fermion_action,-1),4)
    varied_action = variation(action)

    def gaussian_integral(poly):
        # Full Grassmann integral, then normalized real Gaussian in x.
        coefficient = s.Poly(s.expand(poly.get(15,0)),x)
        result = 0
        for (power,), value in coefficient.terms():
            if power % 2 == 0:
                result += value*(1 if power == 0 else s.factorial2(power-1))
        return s.simplify(result)

    for mask in range(16):
        insertion = {mask:s.Integer(1)}
        lhs = gaussian_integral(multiply(gaussian,variation(insertion)))
        rhs = gaussian_integral(multiply(gaussian,multiply(varied_action,insertion)))
        assert lhs == rhs, (mask,lhs,rhs)

    # An external odd source is to the left of the physical field.
    eta_then_field = multiply({1 << 4:s.Integer(1)},{1:s.Integer(1)})
    source_variation = left_derivative(eta_then_field,0)
    assert source_variation == {1 << 4:-1}
    return {"ordered_insertions_checked": 16, "odd_action_gauge_term_sign": "+",
            "source_left_placement_sign": "-", "integrated_full_odd_Ward_identity": "exact"}


def main():
    gamma, charge = clifford_data()
    report = {
        "scope": "Exact finite identities only; analytic theorem scope remains in the proof notes.",
        "channels": check_channels(gamma, charge),
        "current_and_one_loop": check_current_and_heat(gamma, charge),
        "source_minors": check_pfaffian_derivative(),
        "graded_Ward": check_full_graded_identity(),
    }
    path = Path(__file__).with_name('wilson_ward_certificate.json')
    path.write_text(json.dumps(report,indent=2)+'\n')
    print(json.dumps(report,indent=2))


if __name__ == '__main__':
    main()
