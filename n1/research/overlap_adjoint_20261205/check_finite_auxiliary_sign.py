"""Replay the finite-layer boundary determinant and oriented source identities exactly."""

from sympy import Matrix, Rational, diag, eye, kronecker_product, zeros


def pfaffian4(matrix):
    return (matrix[0, 1] * matrix[2, 3] - matrix[0, 2] * matrix[1, 3]
            + matrix[0, 3] * matrix[1, 2])


def boundary_determinant(first, last, forward, backward, layers):
    dimension = forward.rows
    matrix = zeros(layers * dimension)
    matrix[:dimension, :dimension] = first
    matrix[:dimension, -dimension:] = last
    for layer in range(1, layers):
        rows = slice(layer * dimension, (layer + 1) * dimension)
        previous = slice((layer - 1) * dimension, layer * dimension)
        matrix[rows, rows] = forward
        matrix[rows, previous] = -backward
    return matrix.det(method="domain-ge")


def main():
    chir = diag(1, 1, -1, -1)
    plus = (eye(4) + chir) / 2
    minus = eye(4) - plus
    symplectic = Matrix([[0, 1], [-1, 0]])
    charge = diag(-symplectic, symplectic)
    row_pairs = [(Matrix([1, 2, 0, 1]), Matrix([-1, 0, 1, 2])),
                 (Matrix([0, 1, 2, -1]), Matrix([2, 0, 1, 1]))]
    skew_sources = [a * b.T - b * a.T for a, b in row_pairs]
    for kernel in (Matrix([[0, 3], [3, 0]]), diag(-3, 3), diag(3, 3)):
        hermitian = kronecker_product(kernel, eye(2))
        assert hermitian**2 == 9 * eye(4)
        if kernel[0, 0] == 0:
            assert chir * hermitian != hermitian * chir
        exact = (eye(4) + chir * hermitian / 3) / 2
        if kernel == diag(-3, 3):
            assert exact == zeros(4)
        forward = eye(4) + hermitian / 8
        backward = eye(4) - hermitian / 8
        for layers in (2, 3):
            total = forward**layers + backward**layers
            finite = (plus * forward**layers + minus * backward**layers) * total.inv()
            assert finite.T * charge == charge * finite
            assert pfaffian4(charge * finite) / pfaffian4(charge) > 0
            denominator = boundary_determinant(forward, backward, forward, backward, layers)
            assert denominator == total.det()
            assert denominator == (Rational(11, 8)**layers + Rational(5, 8)**layers)**4
            coefficients = []
            for left, right in ((0, 0), (1, 0), (0, 1), (1, 1)):
                perturbation = charge.inv() * (left * skew_sources[0] + right * skew_sources[1])
                value = pfaffian4(charge * (finite + perturbation))
                coefficients.append(value)
                determinant = boundary_determinant(
                    (plus + perturbation) * forward, (minus + perturbation) * backward,
                    forward, backward, layers)
                assert determinant == denominator * value**2
            ordered_rows = Matrix.vstack(*(row.T for pair in row_pairs for row in pair))
            assert coefficients[3] - coefficients[2] - coefficients[1] + coefficients[0] == ordered_rows.det()
            difference = finite - exact
            assert difference.T * difference == eye(4) * (5**layers / (Rational(11)**layers + 5**layers))**2
    print("PASS: 6 layer determinants, 24 boundary source determinants, 6 ordered four-row insertions")


if __name__ == "__main__":
    main()
