"""Exact noncommuting-word certificate for the side-three refinement.

The proof covers arbitrary periods. This finite check executes every path,
plaquette, seam and link type at coarse periods one, two and three.
"""

from collections import Counter
from itertools import product
import json
from pathlib import Path


def reduce_word(word):
    stack = []
    for label, sign in word:
        if stack and stack[-1] == (label, -sign):
            stack.pop()
        else:
            stack.append((label, sign))
    return tuple(stack)


def inverse_word(word):
    return tuple((label, -sign) for label, sign in reversed(word))


def shift(site, direction, amount, period):
    out = list(site)
    out[direction] = (out[direction] + amount) % period
    return tuple(out)


def edge_word(site, direction, coarse_side):
    if site[direction] % 3 != 2:
        return ()
    cell = tuple((coordinate // 3) % coarse_side for coordinate in site)
    return (((cell, direction), 1),)


def path_to_offset(root, offset, period):
    edges = []
    site = root
    for direction, count in enumerate(offset):
        for _ in range(count):
            edges.append((site, direction))
            site = shift(site, direction, 1, period)
    return edges, site


def word_of_edges(edges, coarse_side):
    return reduce_word(
        letter for site, direction in edges
        for letter in edge_word(site, direction, coarse_side)
    )


def check_period(coarse_side):
    period = 3 * coarse_side
    offsets = tuple(product(range(3), repeat=4))
    cells = tuple(product(range(coarse_side), repeat=4))
    path_count = 0
    seam_path_count = 0
    for cell in cells:
        root = tuple(3 * coordinate for coordinate in cell)
        for direction in range(4):
            next_cell = shift(cell, direction, 1, coarse_side)
            next_root = tuple(3 * coordinate for coordinate in next_cell)
            for offset in offsets:
                first, site = path_to_offset(root, offset, period)
                line = []
                for _ in range(3):
                    line.append((site, direction))
                    site = shift(site, direction, 1, period)
                last, endpoint = path_to_offset(next_root, offset, period)
                assert site == endpoint
                actual = reduce_word(
                    word_of_edges(first, coarse_side)
                    + word_of_edges(line, coarse_side)
                    + inverse_word(word_of_edges(last, coarse_side))
                )
                assert actual == (((cell, direction), 1),)
                path_count += 1
                seam_path_count += cell[direction] == coarse_side - 1

    plaquette_count = 0
    seam_plaquette_count = 0
    multiplicity = Counter()
    for site in product(range(period), repeat=4):
        cell = tuple(coordinate // 3 for coordinate in site)
        offset = tuple(coordinate % 3 for coordinate in site)
        for first in range(4):
            for second in range(first + 1, 4):
                actual = reduce_word(
                    edge_word(site, first, coarse_side)
                    + edge_word(shift(site, first, 1, period), second, coarse_side)
                    + inverse_word(edge_word(shift(site, second, 1, period), first, coarse_side))
                    + inverse_word(edge_word(site, second, coarse_side))
                )
                if offset[first] == 2 and offset[second] == 2:
                    expected = reduce_word((
                        ((cell, first), 1),
                        ((shift(cell, first, 1, coarse_side), second), 1),
                        ((shift(cell, second, 1, coarse_side), first), -1),
                        ((cell, second), -1),
                    ))
                    multiplicity[(cell, first, second)] += 1
                else:
                    expected = ()
                assert actual == expected
                plaquette_count += 1
                seam_plaquette_count += (
                    site[first] == period - 1 or site[second] == period - 1
                )
    assert len(multiplicity) == 6 * coarse_side**4
    assert set(multiplicity.values()) == {9}

    forest = set()
    for offset in offsets:
        if offset == (0, 0, 0, 0):
            continue
        direction = max(i for i, value in enumerate(offset) if value)
        parent = list(offset)
        parent[direction] -= 1
        forest.add((tuple(parent), direction))
    assert len(forest) == 80
    assert all(site[direction] < 2 for site, direction in forest)
    boundary_count = sum(site[direction] == 2 for site in offsets for direction in range(4))
    assert boundary_count == 108
    assert 4 * 81 - len(forest) == 244
    return {
        "coarse_side": coarse_side,
        "fine_side": period,
        "all_offset_paths_checked": path_count,
        "seam_offset_paths_checked": seam_path_count,
        "all_fine_plaquettes_checked": plaquette_count,
        "seam_fine_plaquettes_checked": seam_plaquette_count,
        "copies_of_each_coarse_plaquette": 9,
        "forest_links_per_cell": 80,
        "nonforest_links_per_cell": 244,
        "boundary_links_per_cell": boundary_count,
        "all_noncommuting_word_equalities_passed": True,
    }


def main():
    results = [check_period(coarse_side) for coarse_side in (1, 2, 3)]
    certificate = {
        "method": "exact reduction of noncommuting free-group words",
        "scope": "all side-three offsets, links and plaquettes on three complete periodic lattices",
        "results": results,
    }
    path = Path(__file__).with_name("staircase_reconstruction_certificate.json")
    path.write_text(json.dumps(certificate, indent=2) + "\n")
    print(json.dumps(certificate, indent=2))


if __name__ == "__main__":
    main()
