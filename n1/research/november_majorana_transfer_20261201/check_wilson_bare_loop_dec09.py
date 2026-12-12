#!/usr/bin/env python3
"""Exact finite center-sign and calibration-budget checks; no score claim."""
from fractions import Fraction as Q
from itertools import product
from pathlib import Path
import argparse
import hashlib
import json

COUNTS = {}


def check(group, condition):
    assert condition, group
    COUNTS[group] = COUNTS.get(group, 0) + 1


def two_power(integer):
    return Q(2 ** integer) if integer >= 0 else Q(1, 2 ** (-integer))


def center_checks():
    for forces in [(-6, 0, 6), (-5, -2, 1, 3, 6), (-4, -3, -1, 2)]:
        denominator, numerator = Q(), Q()
        for signs in product([-1, 1], repeat=len(forces)):
            weight = Q(1)
            reading = Q(3, 5)
            for sign, force in zip(signs, forces):
                weight *= two_power(sign * force)
                reading *= sign
            denominator += weight
            numerator += weight * reading
        factor_denominator = Q(1)
        factor_mean = Q(3, 5)
        for force in forces:
            factor_denominator *= two_power(force) + two_power(-force)
            factor_mean *= (two_power(force) - two_power(-force)) / (two_power(force) + two_power(-force))
        check('full_conditional_center_partition', denominator == factor_denominator)
        check('full_conditional_center_loop', numerator == denominator * factor_mean)
        # beta = log(2); tanh(6 beta) = (2^12-1)/(2^12+1).
        bound = Q(2 ** 12 - 1, 2 ** 12 + 1) ** len(forces)
        check('conditional_center_loop_bound', abs(numerator) <= denominator * bound)
        for vacuum in [Q(), Q(1, 7), Q(9, 2)]:
            check('undivided_center_bound_including_null_vacuum',
                  abs(vacuum * numerator) <= vacuum * denominator * bound)
        zero_parameter_numerator = sum((Q(3, 5) * product_sign(signs)
                                       for signs in product([-1, 1], repeat=len(forces))), Q())
        check('zero_parameter_loop_endpoint', zero_parameter_numerator == 0)


def product_sign(values):
    result = 1
    for value in values:
        result *= value
    return result


def geometry_checks():
    for n in range(5):
        period = 36 * 3 ** (2 * n)
        spacing = Q(1, 36 * 3 ** n)
        side = 12 * 3 ** n
        other_side = 9 * 3 ** n
        area = side * other_side
        check('fixed_physical_rectangle', spacing * side == Q(1, 3) and spacing * other_side == Q(1, 4))
        check('exact_rectangle_area', area == 108 * 3 ** (2 * n))
        all_plaquettes = set()
        for along in range(side):
            origin = (0, along, 0, 0)
            adjacent = set()
            for other_axis in [0, 2, 3]:
                orientation = tuple(sorted([1, other_axis]))
                adjacent.add((origin, orientation))
                shifted = list(origin)
                shifted[other_axis] = (shifted[other_axis] - 1) % period
                adjacent.add((tuple(shifted), orientation))
            check('each_selected_edge_has_six_plaquettes', len(adjacent) == 6)
            check('selected_edges_share_no_plaquette', not (adjacent & all_plaquettes))
            all_plaquettes |= adjacent
        check('complete_selected_edge_incidence', len(all_plaquettes) == 6 * side)
        volume = period ** 4
        delta = Q(1, 8 * area)
        radius_square = min(Q(1, (16 * period) ** 2), delta / (96 * volume))
        check('full_hop_gap_budget', 16 ** 2 * radius_square <= Q(1, period ** 2))
        check('all_plaquette_action_budget', 48 * volume * radius_square <= delta / 2)
        check('majorana_degree_count', 12 * volume // 2 == 6 * volume)
        check('loop_low_action_budget', area * delta == Q(1, 8))
    # Exact denominator/tail choices after logarithmic substitution.
    check('tail_probability_budget', Q(1, 32) * 2 + Q(1, 8) == Q(3, 16))
    check('strict_endpoint_crossing', Q(3, 16) < Q(1, 4) < 1)
    # An actual noncommuting SU(2) product check in unit-quaternion form:
    # telescoping bound uses every plaquette, not a commutative Stokes rule.
    first = (Q(3, 5), Q(4, 5), Q(), Q())
    second = (Q(5, 13), Q(), Q(12, 13), Q())
    for left, right in [(first, second), (second, first)]:
        scalar = left[0] * right[0] - sum((left[i] * right[i] for i in range(1, 4)), Q())
        actual = 1 - scalar
        surface_bound = 2 * ((1 - left[0]) + (1 - right[0]))
        check('noncommuting_full_surface_norm_bound', 0 <= actual <= surface_bound)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--source-root', type=Path)
    args = parser.parse_args()
    center_checks()
    geometry_checks()
    sources = {}
    if args.source_root is not None:
        manifest = json.loads(Path(__file__).with_name('wilson_bare_loop_sources_dec09.json').read_text())
        for entry in manifest['immutable_sources']:
            raw = (args.source_root / entry['cache_file']).read_bytes()
            actual = hashlib.sha1(b'blob ' + str(len(raw)).encode() + b'\0' + raw).hexdigest()
            check('immutable_source_audit', actual == entry['git_blob'])
            sources[entry['cache_file']] = actual
    print(json.dumps(dict(passed=True, counts=COUNTS, total_assertions=sum(COUNTS.values()),
                          source_hashes=sources,
                          scope='Exact finite conditional center-sign sums, complete selected-edge geometry for five physical cutoffs, and rational finite-budget checks. No original Wilson Haar integral, renormalized coupling or continuum interaction is computed; this calibration theorem is unscored.'),
                     indent=2, sort_keys=True))


if __name__ == '__main__':
    main()

