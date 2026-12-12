"""Exact scope controls; no physical Wilson gauge-law assertion.

The gauge fixture uses actual SU(2) links on a periodic six-site-per-axis
lattice. The scalar full-rank Majorana operator is a logical test of the
stated hypotheses, not a replacement for the physical Wilson operator.
All twelve spin-color coordinates are retained. No floating arithmetic.
"""
from fractions import Fraction
from itertools import product, combinations
from functools import lru_cache
from math import comb
import hashlib
import json
from pathlib import Path

counts = {}

def require(condition, category):
    if not condition:
        raise AssertionError(category)
    counts[category] = counts.get(category, 0) + 1

def mul(left, right):
    return (left[0]*right[0]-left[1]*right[1],
            left[0]*right[1]+left[1]*right[0])

def conj(value):
    return (value[0], -value[1])

identity = (Fraction(1), Fraction(0))
side = 6
volume = side**4
sites = tuple(product(range(side), repeat=4))
remote = (3, 3, 3, 3)
root = (0, 0, 0, 0)

def shift(site, direction):
    result = list(site)
    result[direction] = (result[direction]+1) % side
    return tuple(result)

def link(site, direction, parameter):
    if site == remote and direction == 0:
        return ((1-parameter**2)/(1+parameter**2),
                2*parameter/(1+parameter**2))
    return identity

def plaquette(site, first, second, parameter):
    result = mul(link(site, first, parameter),
                 link(shift(site, first), second, parameter))
    result = mul(result, conj(link(shift(site, second), first, parameter)))
    return mul(result, conj(link(site, second, parameter)))

def scalar(parameter):
    prices = []
    for site in sites:
        for first, second in combinations(range(4), 2):
            value = plaquette(site, first, second, parameter)
            require(value[0]**2+value[1]**2 == 1, 'full_SU2_plaquettes')
            prices.append(1-value[0])
    require(len(prices) == 6*volume, 'complete_gauge_roster')
    require(sum(bool(price) for price in prices) == (0 if parameter == 0 else 6),
            'changed_plaquette_count')
    require(sum(prices) == 12*parameter**2/(1+parameter**2),
            'exact_gauge_price_sum')
    return 1 + Fraction(1, 16)*(sum(prices)/(6*volume))**2

# Literal inherited C_4 = sigma_1 tensor (i sigma_2), tensored with I_3.
# Its spin pairs are (0, 3) with sign +1 and (1, 2) with sign -1.
charge = [[Fraction(0) for _ in range(12)] for _ in range(12)]
for first_spin, second_spin, sign in [(0, 3, 1), (1, 2, -1)]:
    for color in range(3):
        charge[3*first_spin+color][3*second_spin+color] = sign
        charge[3*second_spin+color][3*first_spin+color] = -sign
for i in range(12):
    for j in range(12):
        require(charge[i][j] == -charge[j][i], 'full_skew_matrix')
        require(sum(charge[i][k]*charge[k][j] for k in range(12))
                == (-1 if i == j else 0), 'full_charge_square')

def pfaffian(matrix):
    @lru_cache(None)
    def value(indices):
        if not indices:
            return Fraction(1)
        first = indices[0]
        return sum(((-1)**(j+1))*matrix[first][indices[j]]
                   *value(indices[1:j]+indices[j+1:])
                   for j in range(1, len(indices)))
    return value(tuple(range(len(matrix))))

flat = scalar(Fraction(0))
actual = scalar(Fraction(1, 4))
require(flat == 1, 'flat_value')
require(actual-1 == Fraction(1, 1156*volume**2), 'remote_scalar_change')
require(Fraction(1, 2) < actual < 2, 'real_gap_and_norm')
# If each complex link multiplier has norm at most exp(1/128), then
# each plaquette norm is at most exp(1/32) <= 32/31. The averaged
# analytically continued price is at most 63/31, independently of volume.
require(Fraction(63, 31)**2/Fraction(16) < Fraction(1, 2),
        'uniform_complex_tube_margin')

for i in range(12):
    for j in range(12):
        require(sum(actual*charge[i][k]*(-charge[k][j]/actual)
                    for k in range(12)) == (1 if i == j else 0),
                'full_covariance_inverse')

pf_flat = pfaffian(charge)
pf_actual = pfaffian([[actual*entry for entry in row] for row in charge])
require(pf_flat != 0 and pf_actual/pf_flat == actual**6,
        'full_majorana_pfaffian_scaling')

# The scalar multiplier does not add matrix entries at remote endpoints,
# yet every root reads the remote link. The chosen full twelve-coordinate
# root trace is the m=1 term of the original note, with c=16.
root_trace_change = Fraction(12, 2*16)*(actual-flat)
require(root_trace_change == Fraction(3, 9248*volume**2),
        'exact_remote_root_trace')
require(root_trace_change != 0, 'endpoint_locality_implication_rejected')
for direction in range(4):
    require(link(root, direction, Fraction(1, 4)) == identity,
            'unchanged_root_links')
require(all(min(x, side-x) > 1 for x in remote), 'remote_outside_root_collar')

# The multiplier is 1+t^4/[4 V^2 (1+t^2)^2]. Hence its link derivatives
# of orders one and two at the flat field vanish exactly; multiplying an
# admitted operator by it leaves the flat curvature Hessian unchanged.
denominator = [4*volume**2, 0, 8*volume**2, 0, 4*volume**2]
series = []
for degree in range(9):
    numerator = Fraction(1 if degree == 4 else 0)
    numerator -= sum(denominator[j]*series[degree-j]
                     for j in range(1, min(degree, 4)+1))
    series.append(numerator/denominator[0])
for degree in range(4):
    require(series[degree] == 0, 'flat_jets_below_four')
require(series[4] == Fraction(1, 4*volume**2), 'nonzero_fourth_flat_jet_coefficient')
require(series[6] == -Fraction(1, 2*volume**2)
        and series[8] == Fraction(3, 4*volume**2), 'exact_scalar_series_recurrence')

# The gauge-invariant local quartic (psi^T C psi/2)^2 retains all twelve
# coordinates. From the full local Pfaffian alpha^6 its expectation is
# 6*5/alpha^2, so even a one-vertex residual contraction reads the remote link.
local_pairs = [(i, j) for i in range(12) for j in range(i+1, 12) if charge[i][j]]
require(len(local_pairs) == 6, 'all_spin_color_pairs_retained')
quartic_value = Fraction(0)
for first_pair, second_pair in combinations(local_pairs, 2):
    ordered = first_pair+second_pair
    inversions = sum(ordered[i] > ordered[j] for i in range(4) for j in range(i+1, 4))
    sorted_indices = sorted(ordered)
    coefficient = 2*charge[first_pair[0]][first_pair[1]]*charge[second_pair[0]][second_pair[1]]*(-1)**inversions
    covariance_minor = [[-charge[i][j]/actual for j in sorted_indices] for i in sorted_indices]
    quartic_value += coefficient*pfaffian(covariance_minor)
require(quartic_value == Fraction(30, 1)/actual**2, 'complete_quartic_contractions')
require(quartic_value != 30, 'residual_quartic_read_detected')
require(comb(6, 2)*2 == 30, 'complete_quartic_multiplicity')

# Splitting a complete invariant source quadratic into duplicate labels
# leaves each label's bound unchanged while multiplying its complete norm.
coupling = Fraction(1, 4)
radius = Fraction(1, 4)
require(radius**2 <= coupling/2, 'coupled_source_radius')
single_norm = 6*coupling**2*radius**2
for copies in [2, 17, 257]:
    require(copies*single_norm > single_norm, 'per_vertex_sum_implication_rejected')
    require(copies*single_norm == 6*(copies*coupling**2)*radius**2,
            'full_source_coefficient_sum')

# Triangle-bound control: each of two orientations is flat subtracted.
rank, order, ratio = 12, 3, Fraction(1, 2)
trace_at_u = rank*ratio**order
trace_at_flat = -trace_at_u
paired = -(2*(trace_at_u-trace_at_flat))/(4*order)
require(abs(paired) == rank*ratio**order/order, 'flat_subtraction_factor_two')
require(abs(paired) > rank*ratio**order/(2*order), 'old_far_constant_rejected')

print(json.dumps({'status': 'PASS', 'scope': 'Finite logical controls only; no score',
                  'counts': counts, 'total_checks': sum(counts.values()),
                  'volume': volume, 'full_spin_color_dimension': 12,
                  'root_trace_change': str(root_trace_change),
                  'program_sha256': hashlib.sha256(Path(__file__).read_bytes()).hexdigest()},
                 sort_keys=True, indent=2))
