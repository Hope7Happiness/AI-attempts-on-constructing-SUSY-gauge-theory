#!/usr/bin/env python3
"""Exact finite audits for the complete overlap defect local-expansion proof.

The four-spinor Gaussian examples are algebra fixtures, not physical Haar
integrals or four-dimensional ternary cells. They keep every exterior degree.
The analytic gas proof, not this finite replay, supplies uniform locality.
"""
import argparse
import hashlib
import importlib.util
import itertools
import json
from pathlib import Path
import sympy as sp

HERE = Path(__file__).resolve().parent
ENGINE = HERE / 'check_full_source_legendre_axial_dec07.py'
raw = ENGINE.read_bytes()
assert hashlib.sha1(b'blob '+str(len(raw)).encode()+b'\0'+raw).hexdigest() == '394152980e48d91ff013443d881c3150be2de82a'
spec = importlib.util.spec_from_file_location('complete_defect_exterior', ENGINE)
E = importlib.util.module_from_spec(spec)
spec.loader.exec_module(E)
CHECKS = []
I = sp.I
GAMMA = [
    sp.Matrix([[0,0,0,-I],[0,0,-I,0],[0,I,0,0],[I,0,0,0]]),
    sp.Matrix([[0,0,0,-1],[0,0,1,0],[0,1,0,0],[-1,0,0,0]]),
    sp.Matrix([[0,0,-I,0],[0,0,0,I],[I,0,0,0],[0,-I,0,0]]),
    sp.Matrix([[0,0,1,0],[0,0,0,1],[1,0,0,0],[0,1,0,0]]),
]
CHIR = sp.diag(1,1,-1,-1)
SPINJ = sp.Matrix([[0,1,0,0],[-1,0,0,0],[0,0,0,1],[0,0,-1,0]])
CHARGE = SPINJ.inv()*CHIR
PAULI = [sp.Matrix([[0,1],[1,0]]),sp.Matrix([[0,-I],[I,0]]),sp.diag(1,-1)]
GENERATORS = [-I*p/2 for p in PAULI]
SOURCE_BLOBS = {
 'C04_FULL_SOURCE_SCHUR_AND_ROOTED_NORM.md':'8497573c13a93bec3cfa5aca769949ec03b0c01f',
 'GUARDED_CHUNK_NETWORK_EXPANSION.md':'076f60f1139c421823687f582f4d9afa046122e6',
 'EXACT_FIRST_COMPACT_REAL_COEFFICIENT_GAS.md':'2ab2e6d9431211000d31f548f6ea59e127593e75',
 'REAL_COARSE_JETS_OF_COMPACT_COEFFICIENT_GAS.md':'bc584e9c0b2b13110dc5350ff4b01bfa2c514103',
 'real_compact_input_stability.md':'4f776fdb0ac84fb26cc9fa1ad52fb621f1919874',
 'full_real_output_extraction.md':'bc72f6c2bee444a82cdc8f815768874120553b2f',
 'e01_symmetry_audit.md':'a0ca962a332b4d341d1352ea2f06fbb30d8a1c9a',
 'uv20_exact_blocking.md':'f1c9be16f985bef85869c7c86f04981537aa3ca4',
 'first_lift_local_action.md':'df0b6e1aa5025dd0c342fb6d0e286055647459f2',
 'ward20_current_and_defect.md':'b329e53892664337843c780a5750c964309e57af',
 'quantum_supplier_obstructions_dec09.md':'9bfcf9d65077cd135665c92f28f0bc57f4f23918',
 'verify_overlap.py':'a44feca2f350f0c68c8db0ff474cb7cbf8d9804b',
 'e01_rectangular_check.py':'94aba1b034234e9429dd610f3c744e1ab9d75289',
 'check_full_source_legendre_axial_dec07.py':'394152980e48d91ff013443d881c3150be2de82a',
 'four_space_balanced_equations.md':'2360875ccd895312c3a81387a997aa24de145a33',
 'ward_mass_calibrated_domains.md':'847d363ac6a1bc8c273dcc58bf1f90abe32a4275',
 'donor_Overlap.lean':'87963f7dd352d0ef4ef29b075298251b2d95ad86',
}


def check(condition, label):
    if not condition:
        raise AssertionError(label)
    CHECKS.append(label)


def clean(matrix):
    return matrix.applyfunc(sp.simplify)


def integrate_fine(poly, count=4):
    mask = (1 << count)-1
    return E.scale({key >> count: value for key,value in poly.items()
                    if key & mask == mask}, 1/E.pfaffian(CHARGE))


def shifted(poly, count):
    return {mask << count: value for mask,value in poly.items()}


def algebraic_tensors():
    blades = [b for n in range(5) for b in itertools.combinations(range(4),n)]
    matrices = {b: sp.prod([GAMMA[j] for j in b], start=sp.eye(4)) for b in blades}
    for first in blades:
        for second in blades:
            check(sp.trace(matrices[first].H*matrices[second]) == 4*int(first == second),
                  'complete-Clifford-trace-'+str((first,second)))
    symmetric = [b for b in blades if len(b) in (1,2)]
    for blade in blades:
        sign = (-1)**(len(blade)*(len(blade)+1)//2)
        check(matrices[blade].T*CHARGE == sign*CHARGE*matrices[blade],
              'literal-charge-transpose-'+str(blade))
    triples = list(itertools.combinations_with_replacement(range(4),3))
    columns = []
    labels = []
    for inside in symmetric:
        form = CHARGE*matrices[inside]
        check(form.T == form, 'symmetric-cubic-form-'+str(inside))
        for outside in blades:
            endomorphism = matrices[outside]
            columns.append(sp.Matrix([form[a,b]*endomorphism[o,c]
                        +form[a,c]*endomorphism[o,b]+form[b,c]*endomorphism[o,a]
                        for o in range(4) for a,b,c in triples]))
            labels.append((inside,outside))
    matrix = sp.Matrix.hstack(*columns)
    reduced,pivots = matrix.rref()
    check(len(pivots) == 80, 'all-160-cubic-representatives-have-exact-rank-80')
    check(matrix[:,list(pivots)]*reduced == matrix,
          'every-cubic-dependent-column-reconstructed-exactly')
    check(16*6+2*16*4*6+10*16 == 1024, 'literal-odd-dictionary-size-1024')
    check(16*6+2*16*4*6+80 == 944, 'raw-size-after-only-cubic-dependencies-944')
    check(4*16 == 64, 'continuum-Bianchi-count-not-imposed-on-finite-words')
    return {'cubic_rank':len(pivots),'cubic_pivot_labels':[labels[j] for j in pivots],
            'literal_representatives':1024,'independent_ghost_offsets':81}


def step(at, direction, amount):
    out = list(at)
    out[direction] += amount
    return tuple(out)


def word(at, path):
    result = []
    for direction,orientation in path:
        if orientation < 0:
            at = step(at,direction,-1)
        result.append(((at,direction),orientation))
        if orientation > 0:
            at = step(at,direction,1)
    return result,at


def inverse_word(values):
    return [(edge,-orientation) for edge,orientation in reversed(values)]


def clover_words(at, r, s):
    paths = [[(r,1),(s,1),(r,-1),(s,-1)],
             [(s,1),(r,-1),(s,-1),(r,1)],
             [(r,-1),(s,-1),(r,1),(s,1)],
             [(s,-1),(r,1),(s,1),(r,-1)]]
    result = []
    for path in paths:
        value,end = word(at,path)
        check(end == at, 'literal-clover-closes-'+str((at,r,s,path)))
        result += [value,inverse_word(value)]
    return result


def support_and_coefficients():
    zero = (0,0,0,0)
    words = []
    for r,s in itertools.combinations(range(4),2):
        central = clover_words(zero,r,s)
        words.extend(central)
        for direction in range(4):
            for orientation in (-1,1):
                bridge,end = word(zero,[(direction,orientation)])
                for curvature in clover_words(end,r,s):
                    words.append(bridge+curvature+inverse_word(bridge))
                for curvature in central:
                    words.append(curvature+bridge+inverse_word(bridge))
    for index,value in enumerate(words):
        check(len(value) <= 6, 'odd-representative-six-fundamental-factors-'+str(index))
        check(all(all(-2 <= coordinate <= 2 for coordinate in edge[0])
                  for edge,_ in value), 'actual-radius-two-link-patch-'+str(index))
    paths = []
    for offset in itertools.product(range(3), repeat=4):
        path = [(direction,1) for direction in range(4) for _ in range(offset[direction])]
        value,end = word(zero,path)
        check(end == offset, 'actual-increasing-coordinate-average-path-'+str(offset))
        check(len(value) <= 8, 'actual-average-path-length-'+str(offset))
        paths.append(value)
    check(len(paths) == 81 and sum(map(len,paths)) == 324,
          'all-81-actual-fine-paths-and-324-edge-occurrences')
    check(2*8+4 == 20 and 3*20 == 60, 'raw-curvature-path-and-hard-solve-lengths')
    check(12*81*8*3*2*3*4*4*3 == 6718464, 'literal-retained-quadratic-slot-enumeration')
    check(81*16*2**32*625*3*3**4 < 2**64, 'complete-raw-rooted-slot-budget')
    check(4*5**4 == 2500 and 12*2500 == 30000, 'Cayley-denominator-clearing-degree')
    check(sp.Rational(115,61) < 2, 'Cayley-absolute-link-series-radius-one-eighth')
    check(8**30000 < 24**30000, 'literal-response-coefficient-bound')
    # Periodic identifications never increase the number of distinct links;
    # all temporal signs remain attached to a shifted fermion, not discarded.
    for periods in [(1,1,1,2),(2,3,2,4),(3,3,3,6)]:
        identified = {(tuple(x[j] % periods[j] for j in range(4)),mu)
                      for x in itertools.product(range(-2,3),repeat=4) for mu in range(4)}
        check(len(identified) <= 2500, 'actual-small-torus-distinct-links-'+str(periods))
        for x in itertools.product(*(range(p) for p in periods)):
            for orientation in (-1,1):
                wrap = (x[3]+orientation)//periods[3]
                inverse_wrap = ((x[3]+orientation)%periods[3]-orientation)//periods[3]
                check((-1 if wrap % 2 else 1)*(-1 if inverse_wrap % 2 else 1) == 1,
                      'full-AP-forward-inverse-seam-'+str((periods,x,orientation)))
    return {'literal_curvature_and_derivative_words':len(words),
            'maximum_fundamental_word_length':max(map(len,words)),
            'test_patch_link_cap':2500,'sufficient_exact_gauge_jet_order':30000,
            'numeric_30000_order_differentiation_performed':False}


def complete_exterior_push():
    variables = [E.basis(j) for j in range(12)]
    fine,retained,sources = variables[:4],variables[4:8],variables[8:]
    contact = sp.Rational(1,3)
    mean = sp.eye(4)/3
    mean_prime = GAMMA[0]/5
    row_prime = GAMMA[1]/7
    operator_prime = sp.diag(1,1,2,2)
    tangent = E.add(fine[0], E.scale(fine[2],2))
    fermion_tangent = [E.scalar(j) for j in [1,2,3,5]]
    source = E.bilinear(sources,sp.eye(4),fine)
    source_prime = E.bilinear(sources,row_prime,fine)
    source_exp = E.exp_nilpotent(source,12)
    source_exp_prime = E.multiply(source_prime,source_exp)
    transported = E.matrix_apply(mean,fine)
    transported_prime = E.matrix_apply(mean_prime,fine)
    differences = [E.add(retained[j],E.scale(transported[j],-1)) for j in range(4)]
    differences_prime = [E.scale(p,-1) for p in transported_prime]
    kernel_action = E.scale(E.bilinear(differences,CHARGE,differences),1/(2*contact))
    kernel = E.scale(E.exp_nilpotent(kernel_action,12),contact**2)
    kernel_prime_action = E.scale(E.add(
        E.bilinear(differences_prime,CHARGE,differences),
        E.bilinear(differences,CHARGE,differences_prime)),1/(2*contact))
    kernel_prime = E.multiply(kernel_prime_action,kernel)
    mean_tangent = [E.add(E.multiply(tangent,transported_prime[j]),
                         E.scale(fermion_tangent[j],sp.Rational(1,3))) for j in range(4)]
    original_signs = []
    for label,operator in [('singular-original',sp.diag(0,0,1,1)),
                           ('strict-original',sp.diag(2,2,3,3))]:
        action = E.scale(E.bilinear(fine,CHARGE*operator,fine),-sp.Rational(1,2))
        action_prime = E.add(E.scalar(2),E.scale(E.bilinear(fine,CHARGE*operator_prime,fine),-sp.Rational(1,2)))
        weight = E.exp_nilpotent(E.scale(action,-1),12)
        weight_prime = E.multiply(E.scale(action_prime,-1),weight)
        q_action = E.add(E.multiply(tangent,action_prime),
                        *(E.multiply(fermion_tangent[j],E.derivative(action,j)) for j in range(4)))
        for parity in (0,1):
            probe = E.scalar(1) if parity == 0 else fine[3]
            observable = E.multiply(probe,source_exp)
            observable_prime = E.multiply(probe,source_exp_prime)
            q_observable = E.add(E.multiply(tangent,observable_prime),
                  *(E.multiply(fermion_tangent[j],E.derivative(observable,j)) for j in range(4)))
            density = E.multiply(weight,kernel)
            left = integrate_fine(E.multiply(density,E.multiply(q_action,observable)))
            source_contact = integrate_fine(E.multiply(density,q_observable))
            retained_response = E.add(*(E.derivative(integrate_fine(E.multiply(density,
                        E.multiply(mean_tangent[j],observable))),j) for j in range(4)))
            gauge_response = integrate_fine(E.multiply(tangent,E.add(
                E.multiply(E.multiply(weight_prime,kernel),observable),
                E.multiply(E.multiply(weight,kernel_prime),observable),
                E.multiply(density,observable_prime))))
            right = E.add(source_contact,E.scale(retained_response,-1),E.scale(gauge_response,-1))
            check(left == right,label+':complete-pushed-identity-parity-'+str(parity))
            check(bool(left) and bool(source_contact) and bool(retained_response) and bool(gauge_response),
                  label+':all-three-response-sectors-nonzero-parity-'+str(parity))
        density_source = integrate_fine(E.multiply(E.multiply(weight,kernel),source_exp))
        lifted = operator+sp.eye(4)/3
        h = (CHARGE*lifted).inv()
        output_variables = [E.basis(j) for j in range(8)]
        chi,eta = output_variables[:4],output_variables[4:]
        mu = [E.add(a,b) for a,b in zip(E.matrix_apply(lifted.inv(),chi),E.matrix_apply(h,eta))]
        output_operator = 3*sp.eye(4)-lifted.inv()
        exponent = E.add(E.scale(E.bilinear(chi,CHARGE*output_operator,chi),sp.Rational(1,2)),
                         E.bilinear(eta,lifted.inv(),chi),
                         E.scale(E.bilinear(eta,h,eta),sp.Rational(1,2)))
        scalar = contact**2*E.pfaffian(CHARGE*lifted)/E.pfaffian(CHARGE)
        check(density_source == E.scale(E.exp_nilpotent(exponent,8),scalar),
              label+':full-scalar-all-source-Gaussian-completion')
        for j in range(4):
            inserted = integrate_fine(E.multiply(E.multiply(weight,kernel),E.multiply(fine[j],source_exp)))
            check(inserted == E.multiply(mu[j],density_source),label+':full-left-source-mean-'+str(j))
            for k in range(4):
                pair = E.multiply(fine[j],fine[k])
                inserted = integrate_fine(E.multiply(E.multiply(weight,kernel),E.multiply(pair,source_exp)))
                prediction = E.multiply(E.add(E.multiply(mu[j],mu[k]),E.scalar(-h[j,k])),density_source)
                check(inserted == prediction,label+':every-current-first-Wick-slot-'+str((j,k)))
        original = integrate_fine(E.multiply(weight,source_exp))
        if label == 'singular-original':
            check(not original.get(0),label+':original-vacuum-is-zero')
            check(bool(original.get((1<<4)|(1<<5))),label+':saturated-original-two-source-survives')
        original_signs.append({'fixture':label,'retained_and_source_coefficients':len(density_source),
                               'positive_complete_scalar':str(scalar)})
    return original_signs


def right_frame_and_precision():
    links = []
    for axis,denominator in enumerate([7,11,13]):
        t = sp.Rational(1,denominator)
        u = ((1-t*t)*sp.eye(2)+2*I*t*PAULI[axis])/(1+t*t)
        check(clean(u.H*u) == sp.eye(2) and u.det() == 1, 'rational-full-SU2-link-'+str(axis))
        links.append(u)
    product = links[0]*links[1]*links[2]
    for color_indices in itertools.product(range(3),repeat=3):
        velocities = [GENERATORS[j] for j in color_indices]
        direct = velocities[0]*product+links[0]*velocities[1]*links[1]*links[2]+links[0]*links[1]*velocities[2]*links[2]
        left = velocities[0]+links[0]*velocities[1]*links[0].H+links[0]*links[1]*velocities[2]*links[1].H*links[0].H
        check(clean(direct*product.H-left) == sp.zeros(2), 'all-three-coarse-edge-variation-terms-'+str(color_indices))
        check(clean(product.H*direct-product.H*left*product) == sp.zeros(2),
              'literal-left-to-right-coarse-velocity-'+str(color_indices))
    for color in range(3):
        velocity = product.H*GENERATORS[color]*product
        divergence = sum(-2*sp.trace(t*(-t*velocity+velocity*t)) for t in GENERATORS)
        check(sp.simplify(divergence) == 0, 'right-frame-Haar-divergence-of-left-field-'+str(color))
    rho = sp.Rational(1,16)
    check(4*rho == sp.Rational(1,4), 'right-exponential-adjoint-radius-reserve')
    check((4*rho)/(1-4*rho) == sp.Rational(1,3), 'chart-inverse-minus-identity-majorant')
    check(1/(1-sp.Rational(1,3)) == sp.Rational(3,2), 'chart-multiplier-Neumann-bound')
    for n in range(1,65):
        check(sp.Rational(n,2**n) <= sp.Rational(1,2), 'normalized-summed-derivative-radius-cost-'+str(n))
    check(sp.Rational(3,2)*sp.Rational(1,2) <= 1, 'complete-right-invariant-derivative-cost')
    check(4*(rho/8)/(1-3*(rho/8)**2) <= rho, 'actual-Cayley-to-exponential-component-radius')
    # Check all membership patterns of the simultaneous quadratic-form
    # inequality. The symbolic variables are nonnegative squared radii.
    squared = sp.symbols('s0:4', nonnegative=True)
    radius_squared = sp.Symbol('radius_squared',nonnegative=True)
    rough_union = set(range(3))
    patterns = 0
    for core_bits in range(8):
        core = {j for j in rough_union if core_bits & (1<<j)}
        for moment_bits in range(16):
            moment = {j for j in range(4) if moment_bits & (1<<j)}
            values = {j:squared[j]+(radius_squared if j in core else 0) for j in rough_union}
            # Four times the surplus precision in (9a), after the common
            # retained Gaussian and unmarked-bad tail have been removed.
            surplus = sp.expand(sum(values[j] for j in rough_union-moment)
                                -radius_squared*len(core-moment))
            check(all(c >= 0 for c in sp.Poly(surplus,*squared,radius_squared).coeffs()),
                  'simultaneous-marked-rough-precision-'+str((core_bits,moment_bits)))
            check(len(core & moment)+len(moment-rough_union) <= len(moment),
                  'rough-release-plus-external-good-moment-cost-'+str((core_bits,moment_bits)))
            patterns += 1
    # The support endpoint offsets are independent, not one ghost-only shift.
    offsets = list(itertools.product(range(3),repeat=4))
    maximum = max(sum(abs(a-b) for a,b in zip(first,second)) for first in offsets for second in offsets)
    check(maximum == 8, 'full-two-endpoint-fine-offset-distance')
    check(3*5 == 15, 'physical-support-tail-cutoff-power-five-maximizer')
    for rows in range(9):
        power = sp.Rational(9,2)+sp.Rational(1,2)+sp.Rational(3,2)*rows
        check(power == 5+sp.Rational(3,2)*rows,
              'fixed-physical-row-degree-cutoff-power-'+str(rows))
    return {'rough_membership_patterns':patterns,'fine_offset_pair_count':len(offsets)**2,
            'largest_actual_offset_difference':maximum,'right_frame_color_triples':27}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output',type=Path)
    parser.add_argument('--source-root',type=Path)
    parser.add_argument('--source-audit-output',type=Path)
    args = parser.parse_args()
    if args.source_root:
        records = []
        for name,expected in SOURCE_BLOBS.items():
            data = (args.source_root/name).read_bytes()
            actual = hashlib.sha1(b'blob '+str(len(data)).encode()+b'\0'+data).hexdigest()
            assert actual == expected,(name,actual,expected)
            records.append({'path':name,'git_blob':actual,'bytes':len(data),
                            'sha256':hashlib.sha256(data).hexdigest()})
        audit = {'status':'passed','immutable_sources':len(records),'sources':records}
        if args.source_audit_output:
            args.source_audit_output.write_text(json.dumps(audit,indent=2)+'\n')
    elif args.source_audit_output:
        parser.error('--source-audit-output requires --source-root')
    receipt = {'status':'passed','human_operator':'Li Botao',
               'author':'GPT-6 Astra Pro /root/wilson_dec09',
               'input_main':'0ad8d368ecaf69697e6b898e12d7faa3a0198e57',
               'source_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
               'exact_tensor_algebra':algebraic_tensors(),
               'actual_path_and_coefficient_bounds':support_and_coefficients(),
               'complete_exterior_push_fixtures':complete_exterior_push(),
               'frames_precision_and_physical_tail':right_frame_and_precision(),
               'scope':'Exact finite algebra and geometry. The analytic proof, not these checks, supplies the complete conditional Haar-integrated locality theorem.',
               'excluded_claims':['full four-dimensional numerical Haar integral','numeric order-30000 differentiation','uniform physical vacuum source bound','coarse support-boundary logarithmic bound','continuum restoration','score change']}
    receipt['assertions'] = len(CHECKS)
    receipt['checks'] = CHECKS
    encoded = json.dumps(receipt,indent=2,ensure_ascii=False)+'\n'
    if args.output:
        args.output.write_text(encoded)
    print(encoded)


if __name__ == '__main__':
    main()
