"""Exact Pauli transfer and seam Schur checks in the physical color frames."""

from sympy import I, Matrix, Rational, diag, eye, kronecker_product, simplify, zeros


def main():
    spin_one = Matrix([[0, 1], [1, 0]])
    spin_two = Matrix([[0, -I], [I, 0]])
    spin_three = diag(1, -1)
    identity = eye(2)
    # exp(u) = 2 and exp(v) = 3 give rational hyperbolic functions.
    cosh_u, sinh_u = Rational(5, 4), Rational(3, 4)
    cosh_v, sinh_v = Rational(5, 3), Rational(4, 3)

    def transfer(sign):
        return ((cosh_v * identity + sign * sinh_v * spin_two)
                * (cosh_u * identity + sign * sinh_u * spin_one))

    plus, minus = transfer(1), transfer(-1)
    assert plus.det() == minus.det() == 1
    assert simplify((minus * plus).trace()) == 2 - 4 * (sinh_u * sinh_v)**2 == -2
    even, odd = (plus + minus) / 2, (plus - minus) / 2
    hard = even - identity - odd * (even + identity).inv() * odd
    assert simplify(identity / 2 + hard.inv()) == 37 * I * spin_three / 24

    def boundary(cosine, sine):
        plane = (even + identity).row_join(-I * odd).col_join(
            (I * odd).row_join(even - cosine * identity))
        mixing = zeros(2).col_join(sine * identity)
        return plane.row_join(mixing).col_join(
            (-mixing.T).row_join((1 - cosine) * identity))

    assert boundary(1, 0).nullspace() == [eye(6)[:, 4], eye(6)[:, 5]]
    for slope in (Rational(1, 9), Rational(-1, 4), Rational(2, 3)):
        cosine = (1 - slope**2) / (1 + slope**2)
        sine = 2 * slope / (1 + slope**2)
        matrix = boundary(cosine, sine)
        assert simplify(matrix.det()) == 4 * (1 + cosh_u * cosh_v)**2 * (1 - cosine)**2
        schur = matrix[4:, 4:] - matrix[4:, :4] * matrix[:4, :4].inv() * matrix[:4, 4:]
        expected = (1 - cosine) * identity + sine**2 * (hard + (1 - cosine) * identity).inv()
        assert (schur - expected).applyfunc(simplify) == zeros(2)

    # Lift the fundamental pivot directly by Pauli conjugation.
    pauli = (spin_one, spin_two, spin_three)
    evolution = even.row_join(-I * odd).col_join((I * odd).row_join(even))
    evolution = diag(evolution, identity)
    for first, third in ((0, 0), (2, 1), (0, 3), (-1, 2), (1, 0)):
        squared = first**2 + third**2
        x = Rational(2 * first, 1 + squared)
        z = Rational(2 * third, 1 + squared)
        horizontal = Rational(1 - squared, 1 + squared)
        pivot = x * identity + I * (horizontal * spin_one + z * spin_three)
        rotation = Matrix(3, 3, lambda i, j:
                          (pauli[i] * pivot * pauli[j] * pivot.H).trace() / 2)
        full = evolution + kronecker_product(rotation, identity)
        c = cosh_u * cosh_v
        assert simplify(full.det()) == 16 * ((c + 1) * x**2 + (c - 1) * z**2)**2
        assert full.rank() == (4 if squared == 0 else 6)

    print("Charged trace -2, two Weyl Cartan columns, seam coefficient 37i sigma_3/24, "
          "three displaced Schur checks and five full SU(2) pivot determinants passed.")


if __name__ == "__main__":
    main()
