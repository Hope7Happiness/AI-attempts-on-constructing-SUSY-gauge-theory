"""Exact finite-support audit for the normalized compact surgery estimate.

This verifies the actual filling supports and conditional-energy incidence
constants.  It does not verify a contour expansion or a mixing theorem.
"""

from collections import Counter, defaultdict
from fractions import Fraction
from importlib.util import module_from_spec, spec_from_file_location
from itertools import product
import json
from pathlib import Path


HERE = Path(__file__).resolve().parent
PREVIOUS = HERE.parents[1] / "stage35_20261124" / "quartic" / "verify_nonabelian_fillings.py"
SPEC = spec_from_file_location("nonabelian_fillings", PREVIOUS)
FILLING = module_from_spec(SPEC)
SPEC.loader.exec_module(FILLING)


def translate_edge(edge, shift):
    point, axis = edge
    return tuple(point[j] + shift[j] for j in range(4)), axis


def translate_plaquette(plaquette, shift):
    point, first, second = plaquette
    return tuple(point[j] + shift[j] for j in range(4)), first, second


def main():
    forest = set()
    for site in FILLING.CELL:
        if any(site):
            last = max(axis for axis in FILLING.AXES if site[axis])
            forest.add((FILLING.move(site, last, -1), last))
    fixed = {(FILLING.move(FILLING.ORIGIN, axis, 2), axis)
             for axis in FILLING.AXES}
    forced = forest | fixed

    def free(edge):
        return (FILLING.reduce_cell(edge[0]), edge[1]) not in forced

    rows = []
    weighted_columns = Counter()
    targets = set()
    for site in FILLING.CELL:
        for direction in FILLING.AXES:
            anchor = site, direction
            if not free(anchor):
                continue
            targets.add(anchor)
            target = FILLING.move(site, direction, 1)
            word = (FILLING.tree_path(site) + [direction + 1]
                    + [-step for step in reversed(FILLING.tree_path(
                        FILLING.reduce_cell(target)))])
            if target[direction] == 3:
                word += [-(direction + 1)] * 3
            original, endpoint = FILLING.path_edges(word)
            assert endpoint == FILLING.ORIGIN
            columns = Counter()
            factors = []
            while word:
                cancellation = next((j for j in range(len(word) - 1)
                                     if word[j] == -word[j + 1]), None)
                if cancellation is not None:
                    before, _ = FILLING.path_edges(word)
                    del word[cancellation:cancellation + 2]
                    after, _ = FILLING.path_edges(word)
                    assert FILLING.freely_reduce(before) == FILLING.freely_reduce(after)
                    continue
                inversion = next(j for j in range(len(word) - 1)
                                 if abs(word[j]) > abs(word[j + 1]))
                first, second = word[inversion:inversion + 2]
                prefix, base = FILLING.path_edges(word[:inversion])
                old_segment, _ = FILLING.path_edges([first, second], base)
                new_segment, _ = FILLING.path_edges([second, first], base)
                loop = old_segment + FILLING.inverse(new_segment)
                corner = base
                for step in (first, second):
                    if step < 0:
                        corner = FILLING.move(corner, -step - 1, -1)
                first_axis, second_axis = sorted((abs(first) - 1, abs(second) - 1))
                assert FILLING.is_cyclic_plaquette(
                    loop, FILLING.canonical_plaquette(corner, first_axis, second_axis))
                before, _ = FILLING.path_edges(word)
                word[inversion], word[inversion + 1] = second, first
                after, _ = FILLING.path_edges(word)
                factor = prefix + loop + FILLING.inverse(prefix)
                assert FILLING.freely_reduce(before + FILLING.inverse(after)) == FILLING.freely_reduce(factor)
                factors.extend(factor)
                columns[corner, first_axis, second_axis] += 1
            assert FILLING.freely_reduce(factors) == FILLING.freely_reduce(original)
            length = sum(columns.values())
            support = {anchor}
            for (corner, first_axis, second_axis), count in columns.items():
                weighted_columns[FILLING.reduce_cell(corner), first_axis, second_axis] += length * count
                support.update(edge for edge, _ in FILLING.canonical_plaquette(
                    corner, first_axis, second_axis) if free(edge))
            rows.append({"support": support, "plaquettes": {
                plaquette: Fraction(length * count, 96)
                for plaquette, count in columns.items()}})

    assert len(targets) == len(rows) == 240
    assert max(weighted_columns.values()) == 192
    terms = list(rows)
    for site in FILLING.CELL:
        for first in FILLING.AXES:
            for second in range(first + 1, 4):
                coefficient = Fraction(2) - Fraction(weighted_columns[site, first, second], 96)
                assert coefficient >= 0
                if not coefficient:
                    continue
                support = {edge for edge, _ in FILLING.canonical_plaquette(site, first, second)
                           if free(edge)}
                if support:
                    terms.append({"support": support,
                                  "plaquettes": {(site, first, second): coefficient}})

    # Every support is contained in the coordinate cube [0,3]^4. Therefore
    # shifts by -3,0,3 are the complete list that can meet a target in [0,2]^4.
    assert all(0 <= coordinate <= 3 for term in terms
               for edge in term["support"] for coordinate in edge[0])
    incident = defaultdict(list)
    for cells in product(range(-1, 2), repeat=4):
        shift = tuple(3 * value for value in cells)
        for term in terms:
            support = {translate_edge(edge, shift) for edge in term["support"]}
            overlap = support & targets
            if not overlap:
                continue
            translated = {"support": support,
                          "plaquettes": {translate_plaquette(p, shift): coefficient
                                         for p, coefficient in term["plaquettes"].items()}}
            for target in overlap:
                incident[target].append(translated)

    collar_counts = Counter()
    plaquette_counts = Counter()
    largest_conditional_coefficient = Fraction(0)
    largest_incident_terms = 0
    largest_anchor_distance = 0
    for target in targets:
        support = {target}
        coefficients = Counter()
        for term in incident[target]:
            support.update(term["support"])
            coefficients.update(term["plaquettes"])
        assert all(coefficient <= 2 for coefficient in coefficients.values())
        largest_conditional_coefficient = max(largest_conditional_coefficient,
                                              max(coefficients.values(), default=Fraction(0)))
        collar_counts[len(support) - 1] += 1
        plaquette_counts[len(coefficients)] += 1
        largest_incident_terms = max(largest_incident_terms, len(incident[target]))
        largest_anchor_distance = max(largest_anchor_distance,
            max(sum(abs(a - b) for a, b in zip(edge[0], target[0])) for edge in support))

    result = {
        "scope": "Exact conditional-interaction supports and incidence only; no mixing or contour theorem",
        "passed": True,
        "free_link_types_checked": len(targets),
        "exact_group_word_fillings_checked": len(rows),
        "maximum_row_length_weighted_column_sum": max(weighted_columns.values()),
        "maximum_positive_plaquette_coefficient_in_any_single_link_conditional_energy": str(largest_conditional_coefficient),
        "maximum_other_free_links_in_conditional_collar": max(collar_counts),
        "maximum_plaquettes_in_single_link_conditional_energy": max(plaquette_counts),
        "maximum_nonnegative_interaction_terms_incident_to_one_link": largest_incident_terms,
        "maximum_collar_anchor_distance_in_fine_edges": largest_anchor_distance,
        "collar_size_histogram": dict(sorted(collar_counts.items())),
        "plaquette_count_histogram": dict(sorted(plaquette_counts.items())),
        "mass_interval": "|m| <= 1/2592",
        "conditional_energy_lower_coefficient_for_squared_logarithms": "1/(96*pi^2)",
        "conditional_energy_upper_interior_coefficient": "4609/384",
        "conditional_energy_upper_collar_coefficient": "12",
        "denominator_cube_cost_per_link": "4609/128",
        "all_retained_relative_Grassmann_norm_cost_per_changed_link": "192"
    }
    output = HERE / "relative_collar_certificate.json"
    output.write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
