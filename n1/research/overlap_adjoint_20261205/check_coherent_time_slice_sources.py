"""Exact tests of centered one- and two-time-slice source coefficients."""

from itertools import combinations, product

from sympy import Matrix, Rational, diag, eye, zeros


def row_projector(weights):
    column = Matrix(weights)
    return column * column.T / column.dot(column)


def coupled_overlap(resonant):
    # Each real coordinate carries two identical spin-partner coordinates.
    # In these real blocks the normalized Pfaffian is the scalar determinant.
    matrix = zeros(6)
    for layer, slope in enumerate([1, 2, 3]):
        block = Matrix([[1, -slope], [slope, 1]]) / (1 + slope**2)
        if resonant and layer == 0:
            block = zeros(2)
        for i, j in product(range(2), repeat=2):
            matrix[layer + 3*i, layer + 3*j] = block[i, j]
    rotation = eye(3) - 2*row_projector([1, -1, 2])
    frame = diag(rotation, eye(3))
    return frame * matrix * frame.T


def raw_pair_coefficient(matrix, left, right):
    # Evaluate the unregularized determinant at the four strengths 0 and 1.
    first = diag(left, zeros(3))
    second = diag(zeros(3), right)
    def reading(mass):
        return (matrix + (eye(6) - matrix)*mass).det(method="domain-ge")
    return reading(first + second) - reading(first) - reading(second) + reading(zeros(6))


def check(name, matrix, chirality, expected_kernel):
    assert matrix.T == chirality * matrix * chirality
    assert matrix.T + matrix == 2 * matrix.T * matrix
    assert 2*(6 - matrix.rank()) == expected_kernel
    layers = [eye(3).col(j) for j in range(3)]
    singles = [row_projector(u) for u in layers]
    differences = [row_projector(u-v) for u, v in combinations(layers, 2)]
    parent = row_projector([1, 1, 1])
    actual = raw_pair_coefficient(matrix, parent, parent)
    values = [[raw_pair_coefficient(matrix, left, right)
               for right in singles + differences] for left in singles + differences]
    assert all(value >= 0 for row in values for value in row)
    single_mean = sum(values[i][j] for i, j in product(range(3), repeat=2)) / 9
    weights = [1]*3 + [Rational(-2, 3)]*3
    signed = sum(weights[i]*weights[j]*values[i][j]
                 for i, j in product(range(6), repeat=2))
    assert actual == signed
    assert actual <= 9 * single_mean
    print(f"{name}: kernel={expected_kernel}, parent={actual}, "
          f"one-slice upper={9*single_mean}, signed={signed}")
    return actual


def main():
    mixed = diag(eye(3), -eye(3))
    # For the two charged fixtures the other chirality is an identity spectator.
    # It has unit determinant at every strength; only the displayed rows vary.
    assert check("invertible", coupled_overlap(False), mixed, 0) > 0
    assert check("paired zero", coupled_overlap(True), mixed, 4) > 0
    for name, shape in [("charged detected", [1, 2, 1]),
                        ("charged undetected", [1, -1, 0])]:
        matrix = eye(6) - diag(row_projector(shape), row_projector([1, 0, 0]))
        value = check(name, matrix, eye(6), 4)
        assert (value == 0) == (name == "charged undetected")
    print("Checked 144 nonnegative two-pair minors in four full source fixtures.")


if __name__ == "__main__":
    main()
