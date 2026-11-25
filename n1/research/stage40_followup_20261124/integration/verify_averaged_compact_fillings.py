"""Exact compact path identities for the actual 81-path averaged block.

All equalities are identities of noncommuting covering-lattice link words.
No numerical gauge sampling, tangent-space replacement, or analytic tail
theorem is certified by this finite program.
"""

from collections import Counter
from fractions import Fraction
import importlib.util
import json
from pathlib import Path


HERE = Path(__file__).resolve().parent
SOURCE = HERE.parents[1] / "stage35_20261124/quartic/verify_nonabelian_fillings.py"
SPEC = importlib.util.spec_from_file_location("verified_word_operations", SOURCE)
WORDS = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(WORDS)


def exact_filling(word):
    """Return every actual plaquette factor, checking its free-group identity."""
    word = list(word)
    original, endpoint = WORDS.path_edges(word)
    assert endpoint == WORDS.ORIGIN
    factors = []
    columns = Counter()
    while word:
        cancellation = next((j for j in range(len(word) - 1)
                             if word[j] == -word[j + 1]), None)
        if cancellation is not None:
            before, _ = WORDS.path_edges(word)
            del word[cancellation:cancellation + 2]
            after, _ = WORDS.path_edges(word)
            assert WORDS.freely_reduce(before) == WORDS.freely_reduce(after)
            continue
        j = next(j for j in range(len(word) - 1)
                 if abs(word[j]) > abs(word[j + 1]))
        first, second = word[j:j + 2]
        prefix, base = WORDS.path_edges(word[:j])
        old, _ = WORDS.path_edges([first, second], base)
        new, _ = WORDS.path_edges([second, first], base)
        loop = old + WORDS.inverse(new)
        corner = base
        for step in (first, second):
            if step < 0:
                corner = WORDS.move(corner, -step - 1, -1)
        mu, nu = sorted((abs(first) - 1, abs(second) - 1))
        assert WORDS.is_cyclic_plaquette(
            loop, WORDS.canonical_plaquette(corner, mu, nu))
        before, _ = WORDS.path_edges(word)
        word[j], word[j + 1] = second, first
        after, _ = WORDS.path_edges(word)
        factor = prefix + loop + WORDS.inverse(prefix)
        assert WORDS.freely_reduce(before + WORDS.inverse(after)) == WORDS.freely_reduce(factor)
        factors.extend(factor)
        key = WORDS.reduce_cell(corner), mu, nu
        # Staircase-reference plaquettes used here are exactly identity,
        # even when the coarse background has nonzero curvature.
        assert not (key[0][mu] == 2 and key[0][nu] == 2)
        columns[key] += 1
    assert WORDS.freely_reduce(factors) == WORDS.freely_reduce(original)
    return columns


def main():
    forest = set()
    for site in WORDS.CELL:
        if any(site):
            last = max(axis for axis in WORDS.AXES if site[axis])
            forest.add((WORDS.move(site, last, -1), last))
    thin = {(WORDS.move(WORDS.ORIGIN, axis, 2), axis) for axis in WORDS.AXES}
    assert len(forest) == 80 and len(thin) == 4 and not forest & thin

    fine_weighted = Counter()
    boundary_counts = Counter()
    nonforest_rows = 0
    old_filling_rows = 0
    for site in WORDS.CELL:
        for mu in WORDS.AXES:
            if (site, mu) in forest:
                continue
            nonforest_rows += 1
            target = WORDS.move(site, mu, 1)
            word = (WORDS.tree_path(site) + [mu + 1]
                    + [-step for step in reversed(WORDS.tree_path(WORDS.reduce_cell(target)))])
            boundary = target[mu] == 3
            if boundary:
                word += [-(mu + 1)] * 3
                boundary_counts[mu] += 1
            original, endpoint = WORDS.path_edges(word)
            assert endpoint == WORDS.ORIGIN
            reduced = [(edge, sign) for edge, sign in original
                       if (WORDS.reduce_cell(edge[0]), edge[1]) not in forest]
            expected = [((site, mu), 1)]
            if boundary:
                expected += [((WORDS.move(WORDS.ORIGIN, mu, 2), mu), -1)]
            assert WORDS.freely_reduce(reduced) == WORDS.freely_reduce(expected)
            columns = exact_filling(word)
            n = sum(columns.values())
            if (site, mu) in thin:
                assert n == 0
            else:
                old_filling_rows += 1
            for key, count in columns.items():
                fine_weighted[key] += n * count

    averaged_weighted = Counter()
    averaged_columns = Counter()
    histogram = Counter()
    straight_incidence = Counter()
    full_path_maximum = 0
    for site in WORDS.CELL:
        for mu in WORDS.AXES:
            path = (WORDS.tree_path(site) + [mu + 1] * 3
                    + [-step for step in reversed(WORDS.tree_path(site))])
            full_path_maximum = max(full_path_maximum, len(path))
            path_edges, endpoint = WORDS.path_edges(path)
            assert endpoint == WORDS.move(WORDS.ORIGIN, mu, 3)
            reduced = [(edge, sign) for edge, sign in path_edges
                       if (WORDS.reduce_cell(edge[0]), edge[1]) not in forest]
            straight, _ = WORDS.path_edges([mu + 1] * 3, site)
            straight_reduced = [(edge, sign) for edge, sign in straight
                                if (WORDS.reduce_cell(edge[0]), edge[1]) not in forest]
            assert WORDS.freely_reduce(reduced) == WORDS.freely_reduce(straight_reduced)
            for edge, _ in straight:
                straight_incidence[WORDS.reduce_cell(edge[0]), edge[1]] += 1
            columns = exact_filling(path + [-(mu + 1)] * 3)
            n = sum(columns.values())
            histogram[n] += 1
            for key, count in columns.items():
                averaged_weighted[key] += n * count
                averaged_columns[key] += count

    assert nonforest_rows == 244
    assert old_filling_rows == 240
    assert set(boundary_counts.values()) == {27}
    assert max(fine_weighted.values()) == 192
    assert sum(histogram.values()) == 324
    assert max(histogram) == 18
    assert max(averaged_weighted.values()) == 1134
    assert max(averaged_columns.values()) == 108
    assert set(straight_incidence.values()) == {3}
    assert Fraction(1134, 81) == 14
    plaquette_cost = 2 * 192 + 2 * 27 * 4 * Fraction(1134, 81)
    kernel_cost = 2 * 27
    coercivity_denominator = max(plaquette_cost / 2, kernel_cost)
    assert plaquette_cost == 3408 and kernel_cost == 54
    assert coercivity_denominator == 1704
    result = {
        "scope": "Exact noncommuting path identities and incidence counts; no analytic concentration or connected-correlation certification",
        "passed": True,
        "forest_links_per_cell": 80,
        "integrated_nonforest_links_per_cell": nonforest_rows,
        "old_residual_link_filling_rows": old_filling_rows,
        "residual_filling_weighted_column_maximum": max(fine_weighted.values()),
        "boundary_links_per_coarse_edge": 27,
        "averaged_paths_per_coarse_edge": 81,
        "averaged_path_filling_rows": sum(histogram.values()),
        "averaged_path_swap_histogram": dict(sorted(histogram.items())),
        "averaged_path_maximum_factor_count": max(histogram),
        "averaged_path_weighted_column_maximum": max(averaged_weighted.values()),
        "averaged_path_unweighted_column_maximum": max(averaged_columns.values()),
        "averaged_path_weighted_column_after_division_by_81": 14,
        "total_actual_path_plaquette_factors": sum(averaged_columns.values()),
        "full_path_maximum_length": full_path_maximum,
        "straight_path_incidence_per_fine_link": 3,
        "all_filling_plaquettes_have_identity_staircase_reference": True,
        "global_distance_bound_plaquette_coefficient": int(plaquette_cost),
        "global_distance_bound_kernel_coefficient": kernel_cost,
        "global_action_coercivity_denominator": int(coercivity_denominator),
    }
    output = HERE / "averaged_compact_fillings_certificate.json"
    output.write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
