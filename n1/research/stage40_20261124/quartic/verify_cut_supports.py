"""Independent finite support audit of the positive compact cut decomposition.

Reviewer: GPT-6 Astra Pro, quartic agent. Human operator: Li Botao.
The imported path primitives fix the repository's original forest convention.
This program tracks all vertices, including the conjugating paths, before any
periodic identification. It certifies geometry, not the analytic cut theorem.
"""

from collections import Counter
import importlib.util
import json
from pathlib import Path


HERE = Path(__file__).resolve().parent
PATH_SOURCE = HERE.parents[1] / "stage35_20261124/quartic/verify_nonabelian_fillings.py"
SPEC = importlib.util.spec_from_file_location("original_forest_words", PATH_SOURCE)
WORDS = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(WORDS)


def vertex_cells(edges):
    result = set()
    for (site, direction), _ in edges:
        for vertex in (site, WORDS.move(site, direction, 1)):
            result.add(tuple(coordinate // 3 for coordinate in vertex))
    return result


def complete_filling_support(path):
    path = list(path)
    original, endpoint = WORDS.path_edges(path)
    assert endpoint == WORDS.ORIGIN
    cells = vertex_cells(original)
    while path:
        cancellation = next((index for index in range(len(path) - 1)
                             if path[index] == -path[index + 1]), None)
        if cancellation is not None:
            del path[cancellation:cancellation + 2]
            continue
        index = next(index for index in range(len(path) - 1)
                     if abs(path[index]) > abs(path[index + 1]))
        prefix, base = WORDS.path_edges(path[:index])
        first, second = path[index:index + 2]
        before, _ = WORDS.path_edges([first, second], base)
        after, _ = WORDS.path_edges([second, first], base)
        cells.update(vertex_cells(prefix + before + WORDS.inverse(after)
                                  + WORDS.inverse(prefix)))
        path[index], path[index + 1] = second, first
    spans = tuple(max(cell[axis] for cell in cells)
                  - min(cell[axis] for cell in cells) for axis in WORDS.AXES)
    assert max(spans) <= 1
    return cells


def main():
    forest = set()
    for site in WORDS.CELL:
        if any(site):
            direction = max(axis for axis in WORDS.AXES if site[axis])
            forest.add((WORDS.move(site, direction, -1), direction))
    assert len(forest) == 80
    residual_histogram = Counter()
    averaged_histogram = Counter()
    averaged_unions = [set() for _ in WORDS.AXES]
    for site in WORDS.CELL:
        for direction in WORDS.AXES:
            if (site, direction) not in forest:
                target = WORDS.move(site, direction, 1)
                path = (WORDS.tree_path(site) + [direction + 1]
                        + [-step for step in reversed(
                            WORDS.tree_path(WORDS.reduce_cell(target)))])
                if target[direction] == 3:
                    path += [-(direction + 1)] * 3
                residual_histogram[len(complete_filling_support(path))] += 1
            path = (WORDS.tree_path(site) + [direction + 1] * 3
                    + [-step for step in reversed(WORDS.tree_path(site))]
                    + [-(direction + 1)] * 3)
            cells = complete_filling_support(path)
            averaged_histogram[len(cells)] += 1
            averaged_unions[direction].update(cells)
    assert residual_histogram == {1: 136, 2: 108}
    assert averaged_histogram == {2: 324}
    for direction, cells in enumerate(averaged_unions):
        assert cells == {WORDS.ORIGIN, WORDS.move(WORDS.ORIGIN, direction, 1)}
    # Ordinary plaquettes can cross two cell faces; their complete vertex
    # support still has coordinate diameter at most one in every direction.
    plaquettes = 0
    for site in WORDS.CELL:
        for first in WORDS.AXES:
            for second in range(first + 1, 4):
                cells = vertex_cells(WORDS.canonical_plaquette(site, first, second))
                assert len(cells) <= 4
                assert all(max(cell[axis] for cell in cells)
                           - min(cell[axis] for cell in cells) <= 1
                           for axis in WORDS.AXES)
                plaquettes += 1
    assert plaquettes == 486
    result = {
        "scope": "Finite support geometry only; no analytic determinant or connected-integration certification",
        "reviewer": "GPT-6 Astra Pro, quartic agent",
        "passed": True,
        "residual_rows": 244,
        "residual_support_cell_histogram": dict(sorted(residual_histogram.items())),
        "averaged_rows": 324,
        "averaged_support_cell_histogram": dict(sorted(averaged_histogram.items())),
        "full_averaged_kernel_support_cells": 2,
        "ordinary_plaquette_types_checked": plaquettes,
        "all_supports_maximum_coordinate_diameter": 1,
        "maximum_collar_cells_per_bad_cell": 81,
        "gauge_coordinates_per_cell": 732,
        "fine_spinor_color_entries_per_cell": 972,
    }
    output = HERE / "cut_support_certificate.json"
    output.write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
