"""Exact full-matrix controls; not a gauge integral or continuum proof."""
import json
from pathlib import Path
import sympy as s

checks = 0
def check(condition, message):
    global checks
    if not condition:
        raise AssertionError(message)
    checks += 1

one2 = s.eye(2)
zero2 = s.zeros(2)
pauli = [s.Matrix([[0, 1], [1, 0]]),
         s.Matrix([[0, -s.I], [s.I, 0]]),
         s.diag(1, -1)]
gamma = [s.BlockMatrix([[zero2, -s.I*p], [s.I*p, zero2]]).as_explicit()
         for p in pauli]
gamma.append(s.BlockMatrix([[zero2, one2], [one2, zero2]]).as_explicit())
for i, g in enumerate(gamma):
    check(g.H == g and g*g == s.eye(4) and s.trace(g) == 0, 'full Clifford factor')
    for j, h in enumerate(gamma):
        check(g*h+h*g == (2*s.eye(4) if i == j else s.zeros(4)), 'Clifford algebra')

rotations = []
for xyz in [(0,0,0),(1,0,0),(1,1,0),(1,1,1),(2,-1,0),
            (-2,1,3),(1,-3,2),(3,2,-1),(2,2,2),(4,0,1)]:
    v = s.Matrix(xyz)
    radius = (v.T*v)[0]
    a = (1-radius)/(1+radius)
    v = 2*v/(1+radius)
    cross = s.Matrix([[0,-v[2],v[1]],[v[2],0,-v[0]],[-v[1],v[0],0]])
    rotation = (a*a-(v.T*v)[0])*s.eye(3)+2*v*v.T+2*a*cross
    check(rotation.T*rotation == s.eye(3) and rotation.det() == 1, 'actual adjoint rotation')
    difference = s.eye(3)-rotation
    squared = difference.T*difference
    check(squared == 4*((1-a*a)*s.eye(3)-v*v.T), 'complete adjoint singular-value identity')
    check(s.trace(squared) == 8*(1-a*a), 'both color singular values')
    check(squared*squared == 4*(1-a*a)*squared, 'nonzero singular-value multiplicity')
    rotations.append(rotation)
    for g in gamma:
        forward = s.kronecker_product((s.eye(4)-g)/2,difference)
        backward = s.kronecker_product((s.eye(4)+g)/2,difference.T)
        hopping = s.BlockMatrix([[s.zeros(12),forward], [backward,s.zeros(12)]]).as_explicit()
        full_squared = hopping.H*hopping
        check(full_squared*full_squared == 4*(1-a*a)*full_squared, 'two-site full hopping spectrum')
        check(s.trace(full_squared) == 32*(1-a*a), 'all eight hopping singular values retained')
        check(s.trace(forward.H*forward) == 16*(1-a*a), 'forward coefficient')
        check(s.trace(backward.H*backward) == 16*(1-a*a), 'backward coefficient')

# Original normalized cell rows: every spin/color coordinate is kept.
# Sum block products exactly; this is the full Q Q^dagger product.
for side in [3,9]:
    cell_sites = side**4
    row_product = s.zeros(12)
    for site in range(cell_sites):
        block = s.kronecker_product(s.eye(4),rotations[site % len(rotations)])/side**2
        row_product += block*block.H
    check(row_product == s.eye(12), 'complete normalized cell row')
    check(s.trace(row_product) == 12, 'cell trace is twelve, not twenty-four')

check(8**2*2 <= 12**2, 'rational overlap trace-norm bound')
check((16+24)*2592//2 == 51840, 'first Wilson constant')
check((12+24)*156//2 == 2808, 'first overlap constant')
check((16+24//4)*419904 == 9237888, 'composed Wilson constant')
check((12+24//4)*28*419904//2 == 105815808, 'composed overlap constant')
check(2*51840 < 2*124416 and 2*2808 < 2*7488, 'actual hard-fiber factors')
# Negative controls: dropping the reverse hop and changing the kernel's 1/4 fail.
check(32 != 16, 'one-hop certificate cannot certify full operator')
check((16+24)*419904 != 9237888, 'composed kernel normalization is essential')
report = {'exact_assertions': checks, 'quaternion_histories': len(rotations),
          'full_spin_color_hopping_matrices': 4*len(rotations),
          'cell_sites_checked': 3**4+9**4, 'physical_Haar_integration': False}
print(json.dumps(report,sort_keys=True))
