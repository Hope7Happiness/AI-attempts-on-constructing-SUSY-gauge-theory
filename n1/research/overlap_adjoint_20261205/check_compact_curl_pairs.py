from itertools import combinations, product

import sympy as sp


def step(vertex, direction):
    return tuple(value + (axis == direction) for axis, value in enumerate(vertex))


def main():
    # Four sites in each outer direction and two sites in each inner direction.
    inner_vertices = list(product((1, 2), repeat=4))
    inner_edges = [(vertex, axis) for vertex in inner_vertices
                   for axis in range(4) if vertex[axis] == 1]
    columns = {edge: column for column, edge in enumerate(inner_edges)}
    stencil = []
    inner_faces = []
    for vertex in product(range(4), repeat=4):
        for first, second in combinations(range(4), 2):
            if vertex[first] >= 3 or vertex[second] >= 3:
                continue
            boundary = [(vertex, first), (step(vertex, first), second),
                        (step(vertex, second), first), (vertex, second)]
            row = [0] * len(columns)
            for edge, sign in zip(boundary, (1, 1, -1, -1)):
                if edge in columns:
                    row[columns[edge]] = sign
            if any(row):
                if all(edge in columns for edge in boundary):
                    inner_faces.append(len(stencil))
                stencil.append(row)

    curl = sp.Matrix(stencil)
    gram = curl.T * curl
    assert all(diagonal == 6 for diagonal in gram.diagonal())
    projection = curl * gram.inv() * curl.T
    half = sp.Rational(1, 2)
    assert all(0 <= v <= half for v in projection.diagonal())
    pairs = list(combinations(inner_faces, 2))
    for first, second in pairs:
        diagonal_sum = projection[first, first] + projection[second, second]
        covariance = projection[first, second]
        assert diagonal_sum - 2 * abs(covariance) >= sp.Rational(1, 6)
        assert max(projection[first, first], projection[second, second]) + abs(covariance) <= sp.Rational(11, 12)
    assert 2 * sp.Rational(25, 48) * sp.Rational(11, 12) == sp.Rational(275, 288)
    assert sp.Rational(25, 24) > 1
    print(f"{len(columns)} six-face curls, {len(inner_faces)} inner faces, "
          f"{len(pairs)} exact pair covariance bounds passed")


if __name__ == "__main__":
    main()
