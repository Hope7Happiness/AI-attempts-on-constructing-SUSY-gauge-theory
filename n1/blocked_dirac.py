"""Exact Schur complement with zero modes, and the polarized on-shell vertex."""

from sympy import I, Matrix, Rational, diag, eye, kronecker_product, sqrt, zeros
from sympy.physics.matrices import msigma


if __name__ == "__main__":
    spatial = tuple(kronecker_product(msigma(2), msigma(j)) for j in (1, 2, 3))
    gamma4 = kronecker_product(msigma(1), eye(2))
    gamma = (*spatial, gamma4)
    chirality = diag(1, 1, -1, -1)
    # Three fine modes and two coarse modes. The average mixes the zero mode
    # with nonzero modes and does not commute with the fine kinetic operator.
    average = kronecker_product(Matrix([[1, 2, 2], [2, 1, -2]]) / 3, eye(4))
    fine = diag(zeros(4), I * gamma[0], 2 * I * gamma4)
    assert fine.H == -fine and average * average.H == eye(8)
    projection = average.H * average
    assert fine * projection != projection * fine
    inverse = (fine + 2 * projection).inv()
    coarse = 2 * eye(8) - 4 * average * inverse * average.H
    gamma5 = diag(chirality, chirality)
    assert coarse.H == gamma5 * coarse * gamma5
    assert coarse * gamma5 + gamma5 * coarse == coarse * gamma5 * coarse
    zero_modes = Matrix.hstack(*fine.nullspace())
    blocked = average * zero_modes
    assert blocked.rank() == 8 - coarse.rank() == 4
    assert coarse * blocked == zeros(8, 4)
    assert 2 * inverse * average.H * blocked == zero_modes

    # Differentiate both the continuum kinetic operator and the average.
    # On null external legs only the variation of the kinetic operator survives.
    delta_fine = kronecker_product(diag(1, 2, 3), gamma4)
    delta_average = kronecker_product(Matrix([[1, -2, 3], [4, -1, 2]]), eye(4))
    delta_l = delta_fine + 2 * (delta_average.H * average + average.H * delta_average)
    delta_coarse = -4 * (
        delta_average * inverse * average.H + average * inverse * delta_average.H
        - average * inverse * delta_l * inverse * average.H
    )
    right_lift = 2 * inverse * average.H
    left_lift = 2 * average * inverse
    assert fine * right_lift == average.H * coarse
    assert eye(8) - average * right_lift == coarse / 2
    stationary_derivative = (
        left_lift * delta_fine * right_lift
        - left_lift * delta_average.H * coarse - coarse * delta_average * right_lift
    )
    assert (delta_coarse - stationary_derivative).applyfunc(lambda value: value.expand()) == zeros(8)
    assert blocked.H * delta_coarse * blocked == zero_modes.H * delta_fine * zero_modes
    assert blocked.H * delta_coarse * blocked != zeros(4)

    # Rational sufficient inequalities used in the infinite-dimensional proof.
    assert sqrt(Rational(6, 100)) + Rational(3, 200) < Rational(3, 10)
    assert 5 / (3 * sqrt(8)) + Rational(1, 12) < Rational(9, 10)
    assert Rational(1, 64) + Rational(2, 31) < Rational(1, 8)
    print("Exact blocked kinetic matrix: four zero modes, inverse lift, chiral identity and polarized derivative passed.")

    # Noncollinear continuum null momenta. The reconstructed gauge vertex and
    # link variation cancel before this contraction, with one common denominator.
    r, s = Matrix([1, I, 0, 0]), Matrix([0, 0, 1, I])
    spinors = [eye(4)[:, j] for j in range(4)]
    for p, spinor in zip((r, s, -r - s), spinors):
        assert p.dot(p) == 0
        assert sum((g * x for g, x in zip(gamma, p)), zeros(4)) * spinor == zeros(4, 1)
    charge = gamma[1] * gamma4
    numerators = []
    for left, right, varied in ((0, 1, 2), (1, 2, 0), (2, 0, 1)):
        numerators.append(sum(
            (spinors[left].T * charge * g * spinors[right])[0]
            * (spinors[varied].T * charge * g * spinors[3])[0] for g in gamma
        ))
    assert numerators == [0, -2, 2]
    print(f"Noncollinear on-shell three-gluino numerators = {numerators}; total = {sum(numerators)}")
