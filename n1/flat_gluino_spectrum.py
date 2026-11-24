"""Exact Fourier Schur derivatives and quaternionic singular-value powers."""

from itertools import combinations_with_replacement
from pathlib import Path
from runpy import run_path

from sympy import I, Matrix, Rational, diag, eye, factor, im, kronecker_product
from sympy import re, symbols, zeros


def fourier_coefficients(cosine, sine, inverse_plus, inverse_minus):
    """Return the pure cosine, mixed, and pure sine Schur coefficients."""
    columns = ((cosine / 2, sine / (2 * I)), (cosine / 2, -sine / (2 * I)))
    pure_cosine = zeros(cosine.cols)
    mixed = zeros(cosine.cols)
    pure_sine = zeros(cosine.cols)
    for (left, right), inverse in zip(columns, (inverse_plus, inverse_minus)):
        pure_cosine += left.H * inverse * left
        mixed += left.H * inverse * right + right.H * inverse * left
        pure_sine += right.H * inverse * right
    return pure_cosine, mixed, pure_sine


def check_vacuum(gamma, color):
    chirality = kronecker_product(gamma[0] * gamma[1] * gamma[2] * gamma[3], eye(3))
    positive = [i for i in range(12) if chirality[i, i] == 1]
    negative = [i for i in range(12) if chirality[i, i] == -1]
    assert len(positive) == len(negative) == 6
    first = [kronecker_product(vector, generator) for vector in gamma for generator in color]
    mixed = []
    frequency = 0
    for mu, rho, nu in ((0, 1, 3), (1, 2, 3), (2, 0, 3), (0, 1, 2)):
        for i, j in combinations_with_replacement(range(3), 2):
            frequency += 1
            inverse = kronecker_product(-I * gamma[rho] / frequency, eye(3))
            cosine = kronecker_product(gamma[mu], color[i])
            sine = kronecker_product(gamma[nu], color[j])
            left, entry, right = fourier_coefficients(cosine, sine, inverse, -inverse)
            assert left == right == zeros(12)
            expected = kronecker_product(gamma[mu] * gamma[rho] * gamma[nu],
                                         color[i] * color[j] + color[j] * color[i])
            assert 2 * frequency * entry == expected
            mixed.append(entry)

    def real_column(operator):
        assert operator.H == -operator and chirality * operator == -operator * chirality
        block = operator.extract(negative, positive)
        return Matrix([re(x) for x in block] + [im(x) for x in block])

    first_columns = Matrix.hstack(*(real_column(x) for x in first))
    mixed_columns = Matrix.hstack(*(real_column(x) for x in mixed))
    assert (first_columns.rank(), mixed_columns.rank()) == (12, 24)
    assert first_columns.row_join(mixed_columns).rank() == 36


def check_shifted_frequency(gamma, color):
    # Flat Cartan temporal coefficient 1/2 at physical period 2 pi.
    neutral = eye(3)[:, 2]
    charged_column = color[0] * neutral
    cosine = kronecker_product(gamma[0], charged_column)
    sine = kronecker_product(gamma[1], charged_column)
    triple = gamma[0] * gamma[3] * gamma[1]
    scalar_blocks = []
    for frequency in range(3, 9):
        inverses = [kronecker_product(gamma[3],
                                     (sign * I * frequency * eye(3) + color[2] / 2).inv())
                    for sign in (1, -1)]
        left, mixed, right = fourier_coefficients(cosine, sine, *inverses)
        coefficient = -frequency / (frequency**2 - Rational(1, 4))
        assert left == right == zeros(4) and mixed == coefficient * triple
        scalar_blocks.append(Matrix([[0, coefficient], [coefficient, 0]]))
    assert diag(*scalar_blocks).rank() == 12


def check_singular_coordinates():
    lower, upper = symbols("s1 s2", positive=True)
    # Left and right anti-Hermitian quaternionic generators, one off-diagonal pair.
    tangent = Matrix([[upper, -lower], [lower, -upper]])
    assert factor(kronecker_product(tangent, eye(4)).det()) == (lower - upper)**4 * (lower + upper)**4
    assert diag(1, lower, lower, lower).det() == lower**3

    energies = (Rational(1, 3), Rational(2, 5), Rational(3, 7))
    quaternionic_triple = diag(*(s * eye(2) for s in energies))
    schur = zeros(6).row_join(-quaternionic_triple.H).col_join(
        quaternionic_triple.row_join(zeros(6)))
    ratio_squared = schur.det() / (eye(12) + schur).det()
    product = 1
    for s in energies:
        product *= s**2 / (1 + s**2)
    assert ratio_squared == product**2
    powers = tuple(1 + 3 + 2 + 8 * i for i in range(3))
    assert powers == (6, 14, 22)
    assert tuple(sum(powers[:j]) for j in (1, 2, 3)) == (6, 20, 42)


def check_filtered_physical_rows():
    # Three quaternionic color lines at each of two final vertices.
    fine_period, block_size = 27, 9
    cells_per_axis = fine_period // block_size
    flat_row = Rational(block_size**4, block_size**2 * fine_period**2)
    assert flat_row == Rational(1, cells_per_axis**2)
    first_unit = diag(I, -I)
    second_unit = Matrix([[0, 1], [-1, 0]])

    def mix(unit):
        return (3 * eye(2)).row_join(4 * unit).col_join(
            (-4 * unit.H).row_join(3 * eye(2))) / 5

    left = diag(mix(first_unit), eye(2))
    right = diag(eye(2), mix(second_unit))
    assert left.H * left == right.H * right == eye(6) and left * right != right * left
    energies = (Rational(1, 9), Rational(2, 7), Rational(3, 5))
    chiral = left * diag(*(r * eye(2) for r in energies)) * right.H
    squared = chiral * chiral.H
    above_window = eye(6)
    for low in energies[:2]:
        above_window = above_window * (squared - low**2 * eye(6)) / (energies[2]**2 - low**2)
    projector = eye(6) - above_window
    assert projector**2 == projector and projector.rank() == 4
    row_x, row_y = flat_row * left, flat_row * right
    filtered = cells_per_axis * row_x * chiral.inv() * projector * row_y.H
    assert filtered.rank() == 4
    assert (filtered.H * filtered).trace() == Rational(373, 1458)


if __name__ == "__main__":
    library = run_path(str(Path(__file__).with_name("joint_bv.py")))
    gamma, _, color, _ = library["current_matrices"]()
    check_vacuum(gamma, color)
    check_shifted_frequency(gamma, color)
    check_singular_coordinates()
    check_filtered_physical_rows()
    print("Chiral Schur ranks in real coordinates: constant 12, mixed 24, joint 36.")
    print("All 24 two-frequency-sign Hessians have factor +1/(2L); both pure terms vanish.")
    print("At Cartan coefficient 1/2 the mixed coefficient is -L/(L^2-1/4); six pairs have rank 12.")
    print("Ordered threshold powers 6, 14, 22; equal-threshold powers 6, 20, 42.")
    print("Distinct quaternionic frames: physical filtered complex rank 4, squared trace 373/1458.")
