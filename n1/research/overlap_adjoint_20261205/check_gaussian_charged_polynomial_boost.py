"""Exact determinant replay for gaussian_charged_polynomial_boost.md."""
import sympy as sp


def pair_inverse(covariance):
    block = sp.Matrix([[1, covariance], [-covariance, 1]])
    return block.inv()


def determinant(matrix):
    return matrix.det(method="domain-ge")


def rows(first, second, reverse=False):
    rotation = sp.eye(4)
    cosine, sine = sp.Rational(3, 5), sp.Rational(4, 5)
    if reverse:
        sine = -sine
    rotation[first, first] = rotation[second, second] = cosine
    rotation[first, second], rotation[second, first] = sine, -sine
    return rotation[:3, :]


def centered(reference, outgoing, physical, plus_root, minus_root):
    local = sp.diag(1, 2, 3, 4, 5, 6, 7, 8)
    perturbation = local.inv() * (outgoing - reference) * local.inv()
    strength_root = sp.diag(*([plus_root] * 3 + [minus_root] * 3))
    left = (perturbation * local).col_join(strength_root * physical)
    right = local.row_join(physical.T * strength_root)
    contact = sp.diag(sp.eye(8), sp.eye(6) - strength_root**2)
    return determinant(contact + left * reference.inv() * right) * determinant(reference)


def direct(outgoing, physical, plus, minus):
    precision = sp.diag(*([plus / (1 - plus)] * 3 + [minus / (1 - minus)] * 3))
    return sp.factor((1 - plus)**3 * (1 - minus)**3
                     * determinant(outgoing + physical.T * precision * physical))


def main():
    soft_hard = sp.Matrix([[11, 1, 0, 0], [0, 2, 0, 0],
                           [0, 0, 3, -1], [0, 0, 0, 4]])
    covariance = sp.zeros(4).row_join(soft_hard).col_join(
        (-soft_hard.T).row_join(sp.zeros(4)))
    reference = (sp.eye(8) + covariance).inv()
    outgoing = sp.diag(0, 0, 1, 1, 1, 1, 1, 1)
    for position, coupling in [(2, 2), (3, 3)]:
        pair = [position, position + 4]
        entries = pair_inverse(coupling)
        for row, fine_row in enumerate(pair):
            for col, fine_col in enumerate(pair):
                outgoing[fine_row, fine_col] = entries[row, col]
    physical = sp.diag(rows(0, 3), rows(2, 3, reverse=True))
    assert physical * physical.T == sp.eye(6)
    plus, minus = sp.symbols("u v")
    polynomial = direct(outgoing, physical, plus, minus)
    coefficients = sp.Poly(polynomial, plus, minus).as_dict()
    assert set(coefficients) == {(2, 0), (3, 1)}
    assert all(value > 0 for value in coefficients.values())
    equal_root = sp.Rational(1, 2)
    boosted_roots = (sp.Integer(8), sp.Rational(1, 32))
    results = []
    for plus_root, minus_root in [(equal_root, equal_root), (1, equal_root), boosted_roots]:
        value = centered(reference, outgoing, physical, plus_root, minus_root)
        assert value == polynomial.subs({plus: plus_root**2, minus: minus_root**2})
        results.append(value)
    assert results[0] == (equal_root**2 / boosted_roots[0]**2)**2 * results[2]
    unobserved_rows = sp.diag(sp.eye(4)[1:, :], rows(2, 3))
    assert centered(reference, outgoing, unobserved_rows, *boosted_roots) == 0
    print(polynomial, results)


if __name__ == "__main__":
    main()
