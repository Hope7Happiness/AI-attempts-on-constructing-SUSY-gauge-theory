#!/usr/bin/env python3
"""Exact finite controls for the dated PR #273 scope correction.

This is not a proof of physical-history admission or of an infinite-volume
theorem.  It checks the explicit obstructions and repaired finite budgets.
Every spin-color fiber below has all 12 inherited coordinates.
"""

from fractions import Fraction
from itertools import product
import json


checks = 0


def check(condition):
    global checks
    checks += 1
    if not condition:
        raise AssertionError("exact control failed at check " + str(checks))


def sparse_transpose(matrix):
    return {(j, i): value for (i, j), value in matrix.items() if value}


def sparse_scale(factor, matrix):
    return {key: factor * value for key, value in matrix.items()
            if factor * value}


def sparse_add(left, right):
    result = dict(left)
    for key, value in right.items():
        result[key] = result.get(key, Fraction(0)) + value
        if not result[key]:
            del result[key]
    return result


def sparse_multiply(left, right):
    by_row = {}
    for (j, k), value in right.items():
        by_row.setdefault(j, []).append((k, value))
    result = {}
    for (i, j), value in left.items():
        for k, other in by_row.get(j, []):
            key = (i, k)
            result[key] = result.get(key, Fraction(0)) + value * other
    return {key: value for key, value in result.items() if value}


def full_charge(site_count):
    # Literal C = sigma_1 tensor (i sigma_2), on every one of three colors.
    # The coordinate order is site, spin, color; this is only a basis order.
    matrix = {}
    for site in range(site_count):
        for first, second, sign in [(0, 3, 1), (1, 2, -1)]:
            for color in range(3):
                i = 12 * site + 3 * first + color
                j = 12 * site + 3 * second + color
                matrix[i, j] = Fraction(sign)
                matrix[j, i] = Fraction(-sign)
    return matrix


def nonorthogonal_tube_control():
    # Full 3^4 torus, 12 coordinates per site.  Only one allowed atom pair
    # is nonzero, but all other site fibers retain their mass term.
    sites = 3 ** 4
    dimension = 12 * sites
    charge = full_charge(sites)
    identity = {(i, i): Fraction(1) for i in range(dimension)}
    check(len(charge) == dimension)
    check(sparse_transpose(charge) == sparse_scale(-1, charge))
    check(sparse_multiply(charge, charge) == sparse_scale(-1, identity))

    link = Fraction(4097, 4096)
    inverse_link = 1 / link
    check(link * inverse_link == 1)
    check(link != inverse_link)
    # alpha=1, M_D=1, gamma=3/4, L=3.  Since 2<e<3, (18) allows
    # epsilon >= 3/2336; both link orientations fit this smaller tube.
    check(link - 1 <= Fraction(3, 2336))
    check(1 - inverse_link <= Fraction(3, 2336))
    check(Fraction(3, 2336) <= Fraction(1, 48))
    check(Fraction(3, 2336) <= Fraction(1, 4))

    effective = dict(identity)
    for spin_color in range(12):
        effective[spin_color, 12 + spin_color] = link / 4
        effective[12 + spin_color, spin_color] = inverse_link / 4
    majorana = sparse_multiply(charge, effective)
    defect = sparse_add(sparse_transpose(majorana), majorana)
    expected = (link - inverse_link) / 4
    check(expected == Fraction(8193, 67125248))
    check(len(defect) == 24)
    check(all(abs(value) == expected for value in defect.values()))
    check(all(effective[i, i] == 1 for i in range(dimension)))
    # A symmetric spin-scalar contact has C P skew and cannot cancel this
    # defect.  This checks the assertion on a full-fiber example; the
    # proof in the correction note covers the actual composed contact.
    contact = sparse_scale(Fraction(1, 3), identity)
    contact_majorana = sparse_multiply(charge, contact)
    check(sparse_transpose(contact_majorana)
          == sparse_scale(-1, contact_majorana))
    total = sparse_add(majorana, contact_majorana)
    check(sparse_add(sparse_transpose(total), total) == defect)
    return {
        "full_torus_sites": sites,
        "full_spin_color_dimension": dimension,
        "forward_link_scalar": str(link),
        "reverse_link_scalar": str(inverse_link),
        "nonzero_skew_defect_magnitude": str(expected),
        "nonzero_skew_defect_entries": len(defect),
    }


def circle_distance(first, second, period):
    distance = abs(first - second)
    return min(distance, period - distance)


def partition_axis(period, width):
    if period <= 2 * width:
        return [tuple(range(period))]
    count = (period + 2 * width - 1) // (2 * width)
    small, extra = divmod(period, count)
    lengths = [small + (1 if index < extra else 0)
               for index in range(count)]
    start = 0
    intervals = []
    for length in lengths:
        intervals.append(tuple(range(start, start + length)))
        start += length
    check(start == period)
    check(all(width <= length <= 2 * width for length in lengths))
    return intervals


def anisotropic_control():
    block_ratio = 3
    cutoff = 12
    cover_radius = 48
    grouping = cover_radius // (4 * cutoff)
    width = grouping * cutoff
    periods = (3, 195, 195, 195)
    old_rank = 12
    for period in periods:
        old_rank *= period
    rank_budget = 12 * (2 * width) ** 4
    check(min(periods) <= 4 * cover_radius)
    check(old_rank == 266935500)
    check(rank_budget == 3981312)
    check(old_rank > rank_budget)
    check(max(period // 2 for period in periods) == 97)
    check(97 > cover_radius)

    axis_summaries = {}
    for period in (3, 21, 24, 27, 48, 51, 195):
        intervals = partition_axis(period, width)
        check(sorted(point for interval in intervals for point in interval)
              == list(range(period)))
        check(all(len(interval) <= 2 * width for interval in intervals))
        max_neighbors = 0
        for interval in intervals:
            center = interval[(len(interval) - 1) // 2]
            check(max(circle_distance(point, center, period)
                      for point in interval) <= width)
            neighbors = [other for other in intervals
                         if min(circle_distance(first, second, period)
                                for first in interval for second in other)
                         <= width]
            check(len(neighbors) <= 3)
            max_neighbors = max(max_neighbors, len(neighbors))
            # Complete the width collar by literal centered L=3 cells.
            completed = set()
            for coarse in range(period // block_ratio):
                cell = {(block_ratio * coarse + offset) % period
                        for offset in (-1, 0, 1)}
                if min(circle_distance(point, hit, period)
                       for point in cell for hit in interval) <= width:
                    completed.update(cell)
            for point in completed:
                check(circle_distance(point, center, period) <= cover_radius)
        axis_summaries[str(period)] = {
            "intervals": len(intervals),
            "max_length": max(map(len, intervals)),
            "max_reachable_intervals": max_neighbors,
        }

    axis_partitions = [partition_axis(period, width) for period in periods]
    maximal_rank = 0
    for intervals in product(*axis_partitions):
        rank = 12
        for interval in intervals:
            rank *= len(interval)
        check(rank <= rank_budget)
        maximal_rank = max(maximal_rank, rank)
    check(maximal_rank == 383328)
    return {
        "periods": periods,
        "old_one_box_rank": old_rank,
        "declared_rank_budget": rank_budget,
        "old_one_box_radius": 97,
        "declared_cover_radius": cover_radius,
        "corrected_max_box_rank": maximal_rank,
        "axis_checks": axis_summaries,
    }


def cauchy_control():
    tube_radius = Fraction(1, 48)
    cumulative_radius = tube_radius / 2
    # A single read link and both its endpoints have support diameter 1.
    local_direction_bound = (1 + 1) ** 2
    variable_radius = cumulative_radius / (2 * local_direction_bound)
    remote_direction = (1 + 100) ** 2
    remote_increment = variable_radius * 2 * remote_direction
    # At an imaginary Lie parameter the link norm change is exp(x)-1,
    # which is at least x.  Thus this rational lower bound alone refutes
    # global-tube membership of the unmodified polynomial direction.
    check(remote_increment == Fraction(10201, 384))
    check(remote_increment > tube_radius)
    local_increment = variable_radius * 2 * local_direction_bound
    check(local_increment == cumulative_radius)
    # exp(x)-1 <= x/(1-x) for 0<=x<1; the restricted field is admitted.
    repaired_upper_bound = local_increment / (1 - local_increment)
    check(repaired_upper_bound == Fraction(1, 95))
    check(repaired_upper_bound <= tube_radius)
    return {
        "global_remote_increment_lower_bound": str(remote_increment),
        "tube_radius": str(tube_radius),
        "restricted_link_change_upper_bound": str(repaired_upper_bound),
    }


def norm_contract_control():
    charge = full_charge(1)
    identity = {(i, i): Fraction(1) for i in range(12)}
    source_transport = sparse_scale(12, identity)
    covariance = sparse_scale(-1, charge)
    coarse = sparse_multiply(sparse_transpose(source_transport),
                             sparse_multiply(covariance, source_transport))
    check(coarse == sparse_scale(144, covariance))
    check(sparse_multiply(sparse_transpose(covariance), covariance)
          == identity)
    check(144 > 36)
    # This is a sharp norm-contract example for ||R||<=12, not a claim
    # that the actual composed Q,c attain ||R||=12.
    rank_budget = 12 * 24 ** 4
    check(8 <= rank_budget)
    check((2 * rank_budget) ** 3 <= rank_budget ** 4)
    check(Fraction(144, 2) == 72)
    return {"coarse_operator_factor": 144,
            "coarse_quadratic_source_factor": 72,
            "complete_fiber_dimension": 12}


def grouped_convergence_control():
    # A symmetric positive three-site matrix, tensored with I_12, gives
    # a full-fiber Majorana example of norm convergence without absolute
    # convergence after inserting every singleton between every power.
    # This tests the distinction, not the geometric box admission (51).
    step = Fraction(1, 96)
    diagonal = 1 - step
    off_diagonal = -Fraction(3, 4) * step
    eigenvalues = (diagonal + 2 * off_diagonal,
                   diagonal - off_diagonal)
    absolute_word_growth = diagonal + 2 * abs(off_diagonal)
    check(eigenvalues == (Fraction(187, 192), Fraction(383, 384)))
    check(all(0 < value < 1 for value in eigenvalues))
    check(absolute_word_growth == Fraction(193, 192))
    check(absolute_word_growth > 1)
    for order in (1, 2, 3, 10):
        check(max(eigenvalues) ** order < 1)
        check(absolute_word_growth ** order > 1)
    return {"operator_eigenvalues": [str(value) for value in eigenvalues],
            "absolute_word_growth": str(absolute_word_growth),
            "full_spin_color_dimension": 36}


def main():
    report = {
        "nonorthogonal_tube": nonorthogonal_tube_control(),
        "anisotropic_partition": anisotropic_control(),
        "supported_cauchy_tube": cauchy_control(),
        "source_norm_contract": norm_contract_control(),
        "grouped_vs_absolute_convergence": grouped_convergence_control(),
    }
    report["exact_checks"] = checks
    report["status"] = "PASS"
    report["physical_history_admitted"] = False
    report["score_change_requested"] = False
    print(json.dumps(report, indent=2, sort_keys=True))


if __name__ == '__main__':
    main()
