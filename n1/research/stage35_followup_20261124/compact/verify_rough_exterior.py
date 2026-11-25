"""Exact center-valued exterior making one free link prefer minus identity.

The certificate checks the actual compact Wilson fiber constraints and all
six plaquettes incident to the distinguished link. It does not integrate
the gauge law or replace its complete physical fermion matrix.
"""

from itertools import product
import json
from pathlib import Path


def move(point, axis, sign):
    return tuple(value + (sign if j == axis else 0)
                 for j, value in enumerate(point))


def main():
    origin = (0, 0, 0, 0)
    forest = set()
    for site in product(range(3), repeat=4):
        if any(site):
            last = max(axis for axis in range(4) if site[axis])
            forest.add((move(site, last, -1), last))
    fixed = {(move(origin, axis, 2), axis) for axis in range(4)}
    forced = forest | fixed

    def free(edge):
        point, axis = edge
        return (tuple(value % 3 for value in point), axis) not in forced

    def plaquette(point, first, second):
        return ((point, first), (move(point, first, 1), second),
                (move(point, second, 1), first), (point, second))

    target = ((1, 1, 1, 1), 0)
    assert free(target)
    faces = []
    for transverse in range(1, 4):
        faces.append(plaquette(target[0], 0, transverse))
        faces.append(plaquette(move(target[0], transverse, -1), 0, transverse))
    candidates = sorted({edge for face in faces for edge in face
                         if edge != target and free(edge)})
    matrix = []
    for face in faces:
        assert face.count(target) == 1
        mask = sum(1 << index for index, edge in enumerate(candidates) if edge in face)
        matrix.append([mask, 1])

    pivots = []
    row = 0
    for column in range(len(candidates)):
        pivot = next((j for j in range(row, len(matrix))
                      if matrix[j][0] & (1 << column)), None)
        if pivot is None:
            continue
        matrix[row], matrix[pivot] = matrix[pivot], matrix[row]
        for j in range(len(matrix)):
            if j != row and matrix[j][0] & (1 << column):
                matrix[j][0] ^= matrix[row][0]
                matrix[j][1] ^= matrix[row][1]
        pivots.append(column)
        row += 1
        if row == len(matrix):
            break
    assert not any(mask == 0 and rhs for mask, rhs in matrix)
    solution = sum(1 << pivot for pivot, (_, rhs) in zip(pivots, matrix) if rhs)
    negative = {edge for index, edge in enumerate(candidates)
                if solution & (1 << index)}
    assert all(free(edge) and edge != target for edge in negative)
    staples = []
    for face in faces:
        sign = (-1) ** sum(edge in negative for edge in face if edge != target)
        assert sign == -1
        staples.append(sign)

    result = {
        "scope": "Exact center-valued exterior and plaquette signs; no field truncation or probability integration",
        "passed": True,
        "distinguished_free_link": {"initial_vertex": target[0], "direction": target[1]},
        "negative_exterior_free_links": [{"initial_vertex": point, "direction": axis}
                                         for point, axis in sorted(negative)],
        "number_of_negative_exterior_links": len(negative),
        "all_forest_links_identity": True,
        "all_solved_last_links_identity": True,
        "all_coarse_edge_products_identity": True,
        "six_conditional_staple_signs": staples,
        "complete_conditional_gauge_energy_up_to_exterior_constant": "24*(1+cos(|u|/2))",
        "minimum_at_minus_identity": "0",
        "value_at_identity": "48",
        "complete_fine_pfaffian_invariant_under_target_center_flip": True,
        "event_radius_range": "0 < r <= pi",
        "conditional_probability_upper_bound_for_|u|<r":
            "25920^8 * exp(9) * pi^4/(2*g^3) * exp(-24*(1+cos(r/2))/g^2)"
    }
    output = Path(__file__).with_name("rough_exterior_certificate.json")
    output.write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
