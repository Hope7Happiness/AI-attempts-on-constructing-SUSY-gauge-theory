#!/usr/bin/env python3
"""Exact finite replay for the direct logarithmic comparison.

The written proof establishes the analytic uniform estimates. This program
checks the declared finite algebra, scalar-density examples, thermal grid
counting, saturation cases, factorial factors, and immutable input bytes.
All comparisons below use integers or fractions, including enclosing
intervals for logarithms. No floating-point observation is called exact.
"""

import argparse
from bisect import bisect_right
from fractions import Fraction
from hashlib import sha1, sha256
from itertools import product
import json
from math import factorial, isqrt, prod
from pathlib import Path


COUNTS = {}


def check(condition, group):
    if not condition:
        raise AssertionError(group)
    COUNTS[group] = COUNTS.get(group, 0) + 1


def square_root(value):
    value = Fraction(value)
    numerator = isqrt(value.numerator)
    denominator = isqrt(value.denominator)
    if numerator * numerator != value.numerator:
        raise AssertionError("Non-rational square root in exact fixture")
    if denominator * denominator != value.denominator:
        raise AssertionError("Non-rational square root in exact fixture")
    return Fraction(numerator, denominator)


def logarithm(value, terms=96):
    """Rational enclosure from the convergent atanh series, with tail."""
    value = Fraction(value)
    if value <= 0:
        raise ValueError("The logarithm requires positive input")
    if value == 1:
        return Fraction(0), Fraction(0)
    coefficient = (value - 1) / (value + 1)
    partial = 2 * sum(
        (coefficient ** (2 * j + 1) / (2 * j + 1) for j in range(terms)),
        Fraction(0),
    )
    remainder = (
        2 * abs(coefficient) ** (2 * terms + 1)
        / ((2 * terms + 1) * (1 - coefficient * coefficient))
    )
    if coefficient > 0:
        return partial, partial + remainder
    return partial - remainder, partial


def add(left, right):
    return left[0] + right[0], left[1] + right[1]


def scale(value, interval):
    value = Fraction(value)
    if value >= 0:
        return value * interval[0], value * interval[1]
    return value * interval[1], value * interval[0]


def absolute_logarithmic_ratio(left, right):
    ratio = Fraction(left, right)
    return logarithm(ratio if ratio >= 1 else 1 / ratio)


def free_symbol_bounds():
    grid = [Fraction(-1), Fraction(-1, 2), Fraction(0), Fraction(1, 2), Fraction(1)]
    for cosine in product(grid, repeat=4):
        sum_chord = sum(1 - item for item in cosine)
        norm_squared = (sum_chord - 1) ** 2 + sum(1 - item * item for item in cosine)
        expanded = 1 + 2 * sum(
            (1 - cosine[i]) * (1 - cosine[j])
            for i in range(4) for j in range(i + 1, 4)
        )
        check(norm_squared == expanded, "free_kernel_identity")
        check(1 <= norm_squared <= 49, "free_kernel_range")
        if sum_chord < 1:
            lower = sum_chord / 2
        else:
            lower = (6 + sum_chord) / 14
        check(lower >= sum_chord / 8, "free_symbol_lower_bound")
    check(12 + 6144 * Fraction(1, 32) + 24 * Fraction(15, 2) == 384,
          "inverse_square_layer_integral")
    check(Fraction(1, 6) - Fraction(2, 15) == Fraction(1, 30), "rate_arithmetic")
    check(Fraction(7, 6) - Fraction(17, 15) == Fraction(1, 30), "rate_arithmetic")
    check(4 * Fraction(7, 24) == Fraction(7, 6), "rate_arithmetic")
    check(4 * 96 == 384, "factorial_exponent_arithmetic")


def thermal_grid_counts():
    for period in [2, 4, 6, 8, 10]:
        spatial = range(-period // 2, period // 2)
        twice_radii_squared = sorted(
            (2 * x) ** 2 + (2 * y) ** 2 + (2 * z) ** 2 + (2 * t + 1) ** 2
            for x, y, z, t in product(spatial, repeat=4)
        )
        check(len(twice_radii_squared) == period ** 4, "complete_thermal_momentum_grid")
        check(twice_radii_squared[0] == 1, "exact_thermal_gap_in_index_units")
        for numerator in range(1, 4 * period + 1):
            # Threshold t = numerator / (4N). The grid ball radius is Nt.
            count = bisect_right(twice_radii_squared, Fraction(numerator ** 2, 4))
            check(count <= min(period ** 4, numerator ** 4), "thermal_ball_count")
        check(12 * len(twice_radii_squared) == 12 * period ** 4,
              "all_spin_color_multiplicities")


def elementary_logarithms():
    values = [Fraction(1, 4), Fraction(9, 16), Fraction(16, 25), Fraction(1)]
    for left, right in product(values, repeat=2):
        upper = max(Fraction(0), left - right) / right
        if left > right:
            enclosure = logarithm(left / right)
            check(enclosure[1] <= upper, "logarithm_one_sided_transport")
        else:
            check(upper == 0, "logarithm_one_sided_transport")
    # Exact comparison of the two decay functions needs only their exponents.
    # The new probability exponent is smaller for beta > 1, hence its
    # exponential upper bound is larger, despite a smaller count threshold.
    check(Fraction(1, 6) > Fraction(2, 15), "probability_rate_direction")


def entropy_and_transport_fixtures():
    """Full 192-slot scalar spectra; not asserted to be physical gauge fields."""
    volume = 16
    dimension = 12 * volume
    free = [Fraction(16, 25)] * 8 + [Fraction(1)] * (dimension - 8)
    free_pfaffian = prod(square_root(value) for value in free)
    spectra = [
        [Fraction(9, 16)] * 4 + [Fraction(1)] * (dimension - 4),
        [Fraction(16, 25)] * 8 + [Fraction(1)] * (dimension - 8),
        [Fraction(0)] * 4 + [Fraction(1)] * (dimension - 4),
        [Fraction(0)] * 8 + [Fraction(1)] * (dimension - 8),
        [Fraction(1)] * dimension,
    ]
    gauge_weights = list(map(Fraction, [2, 3, 5, 7, 11]))
    pure_gauge = sum(gauge_weights)
    free_inverse_square = sum(1 / value ** 2 for value in free)
    check(free_inverse_square <= 384 * volume, "free_inverse_square_fixture")
    for rank in [0, 4, 8, 12]:
        densities = [prod(square_root(value) for value in spectrum[rank:])
                     for spectrum in spectra]
        normalizer = sum(weight * density for weight, density in zip(gauge_weights, densities))
        check(normalizer > 0, "positive_original_density_normalizer")
        actual_log_distance = (Fraction(0), Fraction(0))
        expected_displacement = Fraction(0)
        entropy = (Fraction(0), Fraction(0))
        saturated_weight = Fraction(0)
        for weight, density, spectrum in zip(gauge_weights, densities, spectra):
            check(len(spectrum) == dimension, "complete_scalar_spectrum_fixture")
            if not density:
                check(any(value == 0 for value in spectrum[rank:]), "vanishing_density_support")
                continue
            probability = weight * density / normalizer
            if any(value == 0 for value in spectrum):
                saturated_weight += probability
            entropy = add(entropy, scale(probability, logarithm(1 / density)))
            distance = (Fraction(0), Fraction(0))
            for left, right in zip(spectrum[rank:], free[rank:]):
                check(left > 0, "retained_logarithm_positive_support")
                distance = add(distance, absolute_logarithmic_ratio(left, right))
            actual_log_distance = add(actual_log_distance, scale(probability, distance))
            expected_displacement += probability * sum(
                (left - right) ** 2 for left, right in zip(spectrum, free)
            )
            one_sided_linear = sum(max(Fraction(0), left - right) / right
                                   for left, right in zip(spectrum, free))
            check(one_sided_linear ** 2 <= free_inverse_square * sum(
                (left - right) ** 2 for left, right in zip(spectrum, free)),
                "complete_cauchy_schwarz_transport")
        check(entropy[1] <= logarithm(pure_gauge / normalizer)[0], "density_entropy_inequality")
        base = scale(2, logarithm(free_pfaffian * pure_gauge / normalizer))
        for value in free[:rank]:
            base = add(base, logarithm(1 / value))
        needed = max(Fraction(0), (actual_log_distance[1] - base[0]) / 2)
        check(needed ** 2 <= 384 * volume * expected_displacement,
              "uncapped_absolute_log_transport")
        if rank == 0:
            check(saturated_weight == 0, "vacuum_zero_strata_accounting")
        elif rank >= 4:
            check(saturated_weight > 0, "terminal_saturated_strata_retained")


def factorial_source_fixtures():
    dimension = 192
    volume = 16
    period = 2
    free = [Fraction(16, 25)] * 16 + [Fraction(1)] * (dimension - 16)
    for index, value in enumerate(free, 1):
        check(value ** 4 >= Fraction(index, 3072 * volume), "ordered_free_factorial_bound")
    free_pfaffian = prod(square_root(value) for value in free)
    for zero_count in [0, 4, 8]:
        spectrum = ([Fraction(0)] * zero_count + [Fraction(1, 16)] * 8
                    + [Fraction(1, 4)] * 8 + [Fraction(1)] * (dimension - zero_count - 16))
        for rank in [0, 4, 8, 12]:
            density = prod(square_root(value) for value in spectrum[rank:])
            for threshold in [Fraction(1, 16), Fraction(1, 4)]:
                low_count = sum(value <= threshold for value in spectrum)
                for count in range(1, max(1, low_count - rank + 1)):
                    if low_count < rank + count:
                        continue
                    prefix = prod(1 / square_root(value) for value in free[:rank])
                    forced = square_root(threshold) ** count * prod(
                        1 / square_root(value) for value in free[rank:rank + count]
                    )
                    remaining = prod(
                        square_root(max(Fraction(1), left / right))
                        for left, right in zip(spectrum[rank + count:], free[rank + count:])
                    )
                    check(density <= free_pfaffian * prefix * forced * remaining,
                          "complete_undivided_factorial_product")
                    check(prefix ** 2 <= (2 * period) ** rank, "thermal_prefix_factor")
                    upper_eighth_power = ((3072 * volume * threshold ** 4) ** count
                                          * Fraction(factorial(rank), factorial(rank + count)))
                    check(forced ** 8 <= upper_eighth_power, "exact_factorial_ratio")
                    check(Fraction(factorial(rank + count), factorial(rank)) >= factorial(count),
                          "factorial_lower_bound")
                    if zero_count > rank:
                        check(density == 0, "unsaturated_zero_density")
                    elif zero_count:
                        check(density > 0, "saturated_source_survives")


def audit_sources(source_root, external_root):
    manifest_path = Path(__file__).with_name("uncapped_logarithmic_transport_sources.json")
    manifest = json.loads(manifest_path.read_text())
    records = []
    for entry in manifest["sources"]:
        base = external_root if entry.get("external") else source_root
        if base is None:
            records.append({"path": entry["path"], "status": "external_source_not_supplied"})
            continue
        path = base / entry["path"]
        data = path.read_bytes()
        git_blob = sha1(b"blob " + str(len(data)).encode() + b"\0" + data).hexdigest()
        check(git_blob == entry["git_blob"], "immutable_source_blob")
        check(sha256(data).hexdigest() == entry["sha256"], "immutable_source_sha256")
        records.append({"path": entry["path"], "status": "verified", "git_blob": git_blob})
    return records


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--source-root", type=Path, default=Path(__file__).resolve().parents[4])
    parser.add_argument("--external-source-root", type=Path)
    arguments = parser.parse_args()
    free_symbol_bounds()
    thermal_grid_counts()
    elementary_logarithms()
    entropy_and_transport_fixtures()
    factorial_source_fixtures()
    sources = audit_sources(arguments.source_root, arguments.external_source_root)
    result = {
        "status": "passed",
        "arithmetic": "integer and rational; rigorous rational logarithm intervals",
        "assertions": sum(COUNTS.values()),
        "groups": COUNTS,
        "sources": sources,
        "all_sources_verified": all(entry["status"] == "verified" for entry in sources),
        "scope": "Finite algebra and scalar-source inequalities only; analytic uniformity is in the proof and separate review.",
        "new_grade_requested": False,
    }
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
