#!/usr/bin/env python3
"""Exact full-field Gaussian-mixture block checks for the Wilson C15 supplier.

Three-site and nine-site calculations are finite charge-compatible algebra
fixtures, not four-dimensional 3^4 cells or physical Haar integrations. Each
retains four spinor coordinates; the separate three-color lift retains every
one of the twelve internal output coordinates and every exterior degree.
"""
from fractions import Fraction as F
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
spec = importlib.util.spec_from_file_location('wilson_mixture_exterior', ENGINE)
E = importlib.util.module_from_spec(spec)
spec.loader.exec_module(E)
CHECKS = []
EPSILON = sp.Matrix([[0, 1], [-1, 0]])
CHARGE = sp.diag(EPSILON, EPSILON)
GAMMA5 = sp.diag(1, 1, -1, -1)
SPIN_B = sp.diag(1, -1)
NONNORMAL = sp.eye(2).row_join(SPIN_B).col_join((-SPIN_B).row_join(2*sp.eye(2)))


def check(value, label):
    if not value:
        raise AssertionError(label)
    CHECKS.append(label)


def as_sympy(value):
    return sp.Rational(value[0].numerator, value[0].denominator)+sp.I*sp.Rational(value[1].numerator, value[1].denominator)


def pfaffian(matrix):
    values = [list(matrix.row(i)) for i in range(matrix.rows)]
    result = sp.Integer(1)
    for k in range(0, matrix.rows, 2):
        pivot = next((j for j in range(k+1, matrix.rows) if values[k][j] != 0), None)
        if pivot is None:
            return sp.Integer(0)
        if pivot != k+1:
            values[k+1], values[pivot] = values[pivot], values[k+1]
            for row in values:
                row[k+1], row[pivot] = row[pivot], row[k+1]
            result = -result
        scale = values[k][k+1]
        result *= scale
        for i in range(k+2, matrix.rows):
            for j in range(i+1, matrix.rows):
                values[i][j] += (values[k+1][i]*values[k][j]-values[k][i]*values[k+1][j])/scale
                values[j][i] = -values[i][j]
    return sp.simplify(result)


def laplacian(sites):
    result = sp.zeros(sites)
    for x in range(sites-1):
        result[x, x] += 1
        result[x+1, x+1] += 1
        result[x, x+1] -= 1
        result[x+1, x] -= 1
    return result


def positive_semidefinite(matrix, label):
    check(matrix == matrix.conjugate().T, label+':Hermitian')
    for size in range(1, matrix.rows+1):
        for chosen in itertools.combinations(range(matrix.rows), size):
            check(sp.simplify(matrix.extract(chosen, chosen).det()) >= 0,
                  label+':principal-minor-'+str(chosen))


def charge(sites):
    return sp.kronecker_product(sp.eye(sites), CHARGE)


def gamma5(sites):
    return sp.kronecker_product(sp.eye(sites), GAMMA5)


def coarse_gaussian(matrix, scalar=1):
    variables = [E.basis(i) for i in range(matrix.rows)]
    return E.scale(E.exp_nilpotent(E.scale(E.bilinear(variables, charge(matrix.rows//4)*matrix, variables), -sp.Rational(1, 2)), matrix.rows), scalar)


def integrate_first(poly, count, reference):
    full = (1 << count)-1
    return E.scale({mask >> count: value for mask, value in poly.items() if mask & full == full}, 1/reference)


def source_transform(density, n, reference):
    result = {}
    for mask in range(1 << n):
        degree = mask.bit_count()
        complement = ((1 << n)-1)^mask
        if complement not in density:
            continue
        sign = (-1)**(degree*(degree-1)//2)*E.sign_product(mask, complement)
        result[mask] = E.mulq(density[complement], E.q(sign/reference))
    return result


def schur_step(operator, mean, contact, label):
    fine, coarse = operator.rows, mean.rows
    cf, cc = charge(fine//4), charge(coarse//4)
    gf, gc = gamma5(fine//4), gamma5(coarse//4)
    check(operator.T*cf == cf*operator, label+':input-full-charge')
    check(operator.conjugate().T == gf*operator*gf, label+':input-full-gamma5')
    lifted = operator+mean.conjugate().T*mean/contact
    check(lifted.det() != 0, label+':lift-invertible-without-input-inverse')
    check(lifted.T*cf == cf*lifted and lifted.conjugate().T == gf*lifted*gf, label+':lifted-full-reality-identities')
    output = sp.eye(coarse)/contact-mean*lifted.inv()*mean.conjugate().T/contact**2
    output = sp.simplify(output)
    check(output.T*cc == cc*output and output.conjugate().T == gc*output*gc, label+':output-full-reality-identities')
    lifted_pfaffian = sp.simplify(pfaffian(cf*lifted)/pfaffian(cf))
    check(lifted_pfaffian > 0, label+':positive-actual-lifted-Pfaffian')
    scalar = sp.simplify(contact**(coarse//2)*lifted_pfaffian)
    check(scalar > 0, label+':positive-entire-retained-scalar')
    solution = lifted.inv()*mean.conjugate().T/contact
    energy = (output+output.conjugate().T)/2-contact*output.conjugate().T*output
    check(sp.simplify(energy-solution.conjugate().T*(operator+operator.conjugate().T)*solution/2) == sp.zeros(coarse),
          label+':complete-Schur-energy-identity')
    if coarse == 4:
        positive_semidefinite(energy, label+':energy-positivity')
        positive_semidefinite(sp.eye(coarse)/contact**2-output.conjugate().T*output, label+':full-operator-norm-bound')
    kernel = operator.nullspace()
    null = sp.Matrix.hstack(*kernel) if kernel else sp.zeros(fine, 0)
    parallel = sp.kronecker_product(sp.ones(fine//4, 1), sp.eye(4))
    check(parallel.row_join(null).rank() == 4, label+':input-kernel-contained-in-full-parallel-spinors')
    image = mean*null
    check(image.rank() == len(kernel), label+':mean-injective-on-full-kernel')
    check(output*image == sp.zeros(coarse, image.cols) and coarse-output.rank() == image.rank(), label+':exact-output-kernel-image')
    coarse_parallel = sp.kronecker_product(sp.ones(coarse//4, 1), sp.eye(4))
    check(coarse_parallel.row_join(image).rank() == 4, label+':next-input-parallel-kernel-containment')
    check(sp.simplify(scalar*pfaffian(cc*output)/pfaffian(cc)-pfaffian(cf*operator)/pfaffian(cf)) == 0,
          label+':original-vacuum-recovered-with-entire-scalar')
    return lifted, output, scalar


def full_exterior_step(operator, mean, contact, output, scalar, label):
    fine, coarse = operator.rows, mean.rows
    total = fine+coarse
    variables = [E.basis(i) for i in range(total)]
    original = E.exp_nilpotent(E.scale(E.bilinear(variables[:fine], charge(fine//4)*operator, variables[:fine]), -sp.Rational(1, 2)), fine)
    transported = E.matrix_apply(mean, variables[:fine])
    differences = [E.add(variables[fine+j], E.scale(transported[j], -1)) for j in range(coarse)]
    kernel = E.scale(E.exp_nilpotent(E.scale(E.bilinear(differences, charge(coarse//4), differences), -1/(2*contact)), total), contact**(coarse//2))
    full_coarse = ((1 << coarse)-1) << fine
    remaining = E.scale({mask & ((1 << fine)-1): value for mask, value in kernel.items()
                         if mask & full_coarse == full_coarse}, 1/pfaffian(charge(coarse//4)))
    check(remaining == E.scalar(1), label+':entire-original-block-kernel-integrates-to-one')
    direct = integrate_first(E.multiply(original, kernel), fine, pfaffian(charge(fine//4)))
    predicted = coarse_gaussian(output, scalar)
    check(direct == predicted, label+':all-unintegrated-output-coefficients-direct-Berezin-integral')
    # Independent complete source reading, with odd marks on the left.
    source = E.add(*(E.multiply(variables[fine+j], transported[j]) for j in range(coarse)))
    original_marked = integrate_first(E.multiply(original, E.exp_nilpotent(source, total)), fine, pfaffian(charge(fine//4)))
    marks = [E.basis(i) for i in range(coarse)]
    noise = E.exp_nilpotent(E.scale(E.bilinear(marks, charge(coarse//4).inv(), marks), -contact/2), coarse)
    original_marked = E.multiply(noise, original_marked)
    resulting_marked = source_transform(direct, coarse, pfaffian(charge(coarse//4)))
    check(original_marked == resulting_marked, label+':every-retained-source-degree-and-negative-noise-sign')
    if operator.det() == 0:
        check(not resulting_marked.get(0) and bool(resulting_marked.get((1 << coarse)-1)),
              label+':zero-vacuum-component-retains-full-saturated-source')
    return direct


def main_fixtures():
    check(NONNORMAL*NONNORMAL.T != NONNORMAL.T*NONNORMAL, 'full-spinor-fixture-is-genuinely-nonnormal')
    check(NONNORMAL.T*CHARGE == CHARGE*NONNORMAL, 'full-spinor-fixture-charge-identity')
    check(NONNORMAL.T == GAMMA5*NONNORMAL*GAMMA5, 'full-spinor-fixture-gamma5-identity')
    positive_semidefinite(laplacian(3), 'complete-three-site-Laplacian')
    positive_semidefinite((NONNORMAL+NONNORMAL.T)/2, 'full-nonnormal-spinor-accretivity')
    mean = sp.kronecker_product(sp.ones(1, 3)/3, sp.eye(4))
    check(3*mean*mean.T == sp.eye(4), 'actual-dilation-times-normalized-full-average')
    inputs = [sp.kronecker_product(laplacian(3), sp.eye(4)), 2*sp.eye(12),
              sp.kronecker_product(laplacian(3), sp.eye(4))+sp.kronecker_product(sp.eye(3), NONNORMAL)]
    fixtures, components = [], []
    for name, operator in zip(['parallel-kernel-singular', 'positive-scalar', 'positive-nonnormal'], inputs):
        lifted, output, scalar = schur_step(operator, mean, sp.Rational(1, 3), name)
        direct = full_exterior_step(operator, mean, sp.Rational(1, 3), output, scalar, name)
        components.append((output, scalar, lifted))
        fixtures.append({'name': name, 'fine_coordinates': 12, 'retained_coordinates': 4,
                         'input_kernel_dimension': 12-operator.rank(),
                         'output_kernel_dimension': 4-output.rank(),
                         'positive_complete_scalar': str(scalar),
                         'retained_density_coefficients': len(direct),
                         'retained_degrees': sorted({mask.bit_count() for mask in direct})})
    check(components[2][0]*components[2][0].T != components[2][0].T*components[2][0],
          'actual-output-component-retains-nonnormality')
    return fixtures, components


def full_color_mixture(components):
    # Each independent color copy is kept, then the same positive component
    # label couples them in the full mixture. No field degree is discarded.
    n = 12
    cc = sp.kronecker_product(CHARGE, sp.eye(3))
    variables = [E.basis(i) for i in range(n)]
    density = {}
    unnormalized_parts = []
    for index, (weight, (output, scalar, lifted_fine)) in enumerate(zip([sp.Rational(1, 2), sp.Rational(1, 3), sp.Rational(1, 6)], components)):
        full_fine_charge = sp.kronecker_product(charge(3), sp.eye(3))
        full_fine_lift = sp.kronecker_product(lifted_fine, sp.eye(3))
        complete_scalar = sp.Rational(1, 3)**6*pfaffian(full_fine_charge*full_fine_lift)/pfaffian(full_fine_charge)
        check(sp.simplify(complete_scalar-scalar**3) == 0, f'full-three-color-c-power-six-and-36-coordinate-Pfaffian-{index}')
        lifted = sp.kronecker_product(output, sp.eye(3))
        component = E.scale(E.exp_nilpotent(E.scale(E.bilinear(variables, cc*lifted, variables), -sp.Rational(1, 2)), n), scalar**3)
        density = E.add(density, E.scale(component, weight))
        unnormalized_parts.append(component)
    body = density[0]
    normalized = E.scale(density, E.invq(body))
    logarithm = E.log_unit(normalized, n)
    check(any(mask.bit_count() == 4 for mask in logarithm), 'genuine-full-color-mixture-has-nonzero-quartic-log')
    check(any(mask.bit_count() >= 6 for mask in logarithm), 'all-higher-mixture-interactions-retained')
    singular_source = source_transform(unnormalized_parts[0], n, pfaffian(cc))
    check(not singular_source.get(0) and bool(singular_source.get((1 << n)-1)),
          'all-twelve-internal-coordinates-in-singular-saturation')
    complete_source = source_transform(density, n, pfaffian(cc))
    without_singular = E.add(density, E.scale(unnormalized_parts[0], -sp.Rational(1, 2)))
    check(complete_source.get((1 << n)-1) != source_transform(without_singular, n, pfaffian(cc)).get((1 << n)-1),
          'removing-zero-vacuum-component-changes-full-physical-source')
    hadamard = sp.Matrix([[1, 1, 1, 1], [1, -1, 1, -1], [1, 1, -1, -1], [1, -1, -1, 1]])/2
    color_direction = sp.Matrix([1, 2, 2])/3
    color_rotation = sp.eye(3)-2*color_direction*color_direction.T
    directions = sp.kronecker_product(hadamard, color_rotation)
    check(directions.T*directions == sp.eye(n), 'full-spin-color-direction-list-unit-Euclidean-norms')
    directional = E.substitute(normalized, E.matrix_apply(directions, variables))
    directional_log = E.log_unit(directional, n)
    for label, polynomial in [('density', directional), ('logarithm', directional_log)]:
        for mask, value in polynomial.items():
            degree = mask.bit_count()
            if not degree:
                continue
            check(degree % 2 == 0, f'{label}:full-parity-{mask}')
            k = degree//2
            bound = sp.factorial2(2*k-1)*3**k if label == 'density' else sp.factorial(2*k)*sp.Rational(3, 2)**k*(2**k-1)/k
            squared = sp.simplify(sp.conjugate(as_sympy(value))*as_sympy(value))
            check(squared <= bound**2, f'{label}:complete-directional-degree-bound-{mask}')
    weight = F(1, 100)
    u = sum(abs(value[0])*weight**mask.bit_count() for mask, value in directional.items() if mask)
    log_norm = sum(abs(value[0])*weight**mask.bit_count() for mask, value in directional_log.items())
    check(all(value[1] == 0 for value in list(directional.values())+list(directional_log.values())),
          'weighted-complete-real-fixture-coefficients')
    S = F(12, 100)
    exponential_majorant = sum((F(3, 2)*S*S)**k/F(int(sp.factorial(k))) for k in range(1, 7))
    check(u <= exponential_majorant < F(1, 2), 'entire-directional-density-radius-majorant')
    check(log_norm <= sum(u**r/F(r) for r in range(1, 7)), 'full-nilpotent-log-radius-majorant')
    return {'fine_internal_coordinates': 36, 'retained_internal_coordinates': 12,
            'colors_retained': 3, 'full_scalar_body': E.describe(body),
            'density_degrees': sorted({mask.bit_count() for mask in normalized}),
            'logarithm_degrees': sorted({mask.bit_count() for mask in logarithm}),
            'density_coefficients': len(normalized), 'logarithm_coefficients': len(logarithm),
            'directional_density_coefficients': len(directional),
            'directional_logarithm_coefficients': len(directional_log)}


def actual_two_step_composition():
    c = sp.Rational(1, 3)
    composite_contact = sp.Rational(4, 9)
    check(composite_contact == c+c/3 == (1-sp.Rational(1, 9))/2, 'actual-composite-b9-contact-four-ninths')
    mean1 = sp.kronecker_product(sp.kronecker_product(sp.eye(3), sp.ones(1, 3)/3), sp.eye(4))
    mean2 = sp.kronecker_product(sp.ones(1, 3)/3, sp.eye(4))
    mean9 = sp.kronecker_product(sp.ones(1, 9)/9, sp.eye(4))
    check(mean2*mean1 == mean9, 'both-original-dilations-and-composite-average')
    records = []
    for name, original in [('nine-site-singular', sp.kronecker_product(laplacian(9), sp.eye(4))),
                           ('nine-site-nonnormal', sp.kronecker_product(sp.eye(9), NONNORMAL))]:
        lifted1, first, scalar1 = schur_step(original, mean1, c, name+':first')
        if name.endswith('singular'):
            site = sp.Matrix(3, 3, lambda i, j: first[4*i, 4*j])
            check(first == sp.kronecker_product(site, sp.eye(4)), name+':full-intermediate-spinor-tensor')
            positive_semidefinite(3*sp.eye(3)-site, name+':intermediate-upper-three')
            positive_semidefinite(site, name+':intermediate-accretivity')
        else:
            spin = first[:4, :4]
            check(first == sp.kronecker_product(sp.eye(3), spin), name+':full-intermediate-three-site-tensor')
            positive_semidefinite(9*sp.eye(4)-spin.T*spin, name+':intermediate-full-nonnormal-norm-three')
        lifted2, second, scalar2 = schur_step(first, mean2, c, name+':second')
        lifted9, direct, scalar9 = schur_step(original, mean9, composite_contact, name+':direct-nine')
        check(second == direct, name+':actual-composite-full-Schur-matrix')
        check(sp.simplify(scalar1*scalar2-scalar9) == 0, name+':both-normalized-Pfaffians-and-entire-scalar')
        check(coarse_gaussian(second, scalar1*scalar2) == coarse_gaussian(direct, scalar9),
              name+':complete-final-density-every-degree')
        check(source_transform(coarse_gaussian(second, scalar1*scalar2), 4, pfaffian(CHARGE))
              == source_transform(coarse_gaussian(direct, scalar9), 4, pfaffian(CHARGE)),
              name+':complete-final-source-every-degree')
        records.append({'name': name, 'fine_middle_final_dimensions': [36, 12, 4],
                        'first_scalar': str(scalar1), 'second_scalar': str(scalar2),
                        'composite_scalar': str(scalar9), 'composite_contact': '4/9'})
    return records


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.parse_args()
    fixtures, components = main_fixtures()
    mixture = full_color_mixture(components)
    composition = actual_two_step_composition()
    print(json.dumps({'arithmetic': 'exact rational complex; complete exterior polynomials',
        'input_engine_git_blob': '394152980e48d91ff013443d881c3150be2de82a',
        'one-color-full-four-spinor-algebra': fixtures,
        'complete-three-color-lift-and-mixture': mixture,
        'two-actual-steps-versus-composite-b9': composition,
        'assertions_passed': len(CHECKS), 'assertion_labels': CHECKS,
        'scope': 'Finite 3-site and9-site charge-compatible algebra, plus all12 internal output coordinates in the three-color lift. No4D Haar simulation, local interaction norm, ordinary massless propagator bound or continuum certificate.'}, indent=2))


if __name__ == '__main__':
    main()
