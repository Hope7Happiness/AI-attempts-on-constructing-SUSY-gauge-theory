"""Exact rough-exterior obstruction for the actual normalized averaged block.

Checks all 81 averaging paths of every coarse edge of a periodic 6^4 fine
lattice, not just the old fixed-thin-edge constraint. Probability estimates
are analytic statements in the accompanying note.
"""

from collections import Counter
from fractions import Fraction
from itertools import product
import json
from pathlib import Path


PERIOD = 6
TARGET = ((1, 1, 1, 1), 0)
NEGATIVE = {
    ((1, 0, 1, 1), 0),
    ((1, 1, 0, 1), 0),
    ((1, 1, 1, 0), 0),
    ((1, 1, 1, 1), 1),
    ((1, 1, 1, 1), 2),
    ((1, 1, 1, 2), 0),
}


def move(point, axis, amount):
    return tuple((value + (amount if j == axis else 0)) % PERIOD
                 for j, value in enumerate(point))


def add(first, second):
    return tuple((a + b) % PERIOD for a, b in zip(first, second))


def main():
    forest = set()
    offsets = tuple(product(range(3), repeat=4))
    for site in offsets:
        if any(site):
            last = max(j for j in range(4) if site[j])
            point = tuple(v - (1 if j == last else 0) for j, v in enumerate(site))
            forest.add((point, last))

    def nonforest(edge):
        point, axis = edge
        return (tuple(v % 3 for v in point), axis) not in forest

    assert nonforest(TARGET)
    assert all(nonforest(edge) for edge in NEGATIVE)
    staples = []
    for mu in range(1, 4):
        for corner in (TARGET[0], move(TARGET[0], mu, -1)):
            face = ((corner, 0), (move(corner, 0, 1), mu),
                    (move(corner, mu, 1), 0), (corner, mu))
            assert face.count(TARGET) == 1
            sign = (-1) ** sum(edge in NEGATIVE for edge in face if edge != TARGET)
            assert sign == -1
            staples.append(sign)

    target_path_occurrences = 0
    affected = Counter()
    mean_scalars_plus = []
    mean_scalars_minus = []
    full_path_count = 0
    for coarse in product(range(2), repeat=4):
        root = tuple(3 * v for v in coarse)
        for mu in range(4):
            numerator_plus = 0
            numerator_minus = 0
            for offset in offsets:
                start = add(root, offset)
                segment = [(move(start, mu, n), mu) for n in range(3)]
                count = segment.count(TARGET)
                assert count <= 1
                sign = (-1) ** sum(edge in NEGATIVE for edge in segment)
                numerator_plus += sign
                numerator_minus += sign * (-1) ** count
                if count:
                    target_path_occurrences += count
                    affected[(coarse, mu)] += count
                full_path_count += 1
            mean_scalars_plus.append(Fraction(numerator_plus, 81))
            mean_scalars_minus.append(Fraction(numerator_minus, 81))

    assert full_path_count == 2**4 * 4 * 81
    assert target_path_occurrences == 3
    assert all(x > 0 for x in mean_scalars_plus + mean_scalars_minus)
    kernel_log_ratio_constant = 2 * 4 * 2 * Fraction(target_path_occurrences, 81)
    assert kernel_log_ratio_constant == Fraction(16, 27)
    numerator_denominator_cost = 2 * kernel_log_ratio_constant
    minimum_energy_difference = 24 - numerator_denominator_cost
    assert minimum_energy_difference == Fraction(616, 27)

    result = {
        "scope": "Exact six staple signs and all actual averaged paths; probability inequality is proved separately",
        "passed": True,
        "fine_periods": [PERIOD] * 4,
        "retained_coarse_links": "all identity",
        "integrated_links_per_coarse_cell": 244,
        "distinguished_link": {"initial_vertex": TARGET[0], "direction": TARGET[1]},
        "negative_exterior_links": [{"initial_vertex": p, "direction": mu}
                                    for p, mu in sorted(NEGATIVE)],
        "conditional_staple_signs": staples,
        "actual_averaging_paths_checked": full_path_count,
        "target_path_occurrences": target_path_occurrences,
        "affected_coarse_edges": [{"initial_vertex": x, "direction": mu,
                                   "target_path_occurrences": n}
                                  for (x, mu), n in sorted(affected.items())],
        "minimum_scalar_path_mean_at_target_plus_identity": str(min(mean_scalars_plus)),
        "minimum_scalar_path_mean_at_target_minus_identity": str(min(mean_scalars_minus)),
        "uniform_kernel_log_ratio_coefficient_over_g_squared": str(kernel_log_ratio_constant),
        "minimum_exponential_good_event_suppression_coefficient": str(minimum_energy_difference),
        "conditional_probability_bound":
            "25920^8 * exp(9) * pi^4/(2*g^3) * exp(-(24*(1+cos(r/2))-32/27)/g^2)",
        "parameter_domain": "0 < r <= pi; 0 < g <= 1; |m| <= 1/2592",
    }
    output = Path(__file__).with_name("averaged_rough_exterior_certificate.json")
    output.write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
