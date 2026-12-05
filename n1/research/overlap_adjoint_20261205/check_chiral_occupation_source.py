"""Exact quaternionic Wilson-occupation and exterior-conditioning identities."""

from itertools import combinations
from math import prod

from sympy import I, Matrix, Rational, diag, eye, simplify, sqrt, zeros


def coordinates(lines):
    return [index for line in lines for index in (2 * line, 2 * line + 1)]


def rotate(first, second, unit):
    result = eye(8)
    left = slice(2 * first, 2 * first + 2)
    right = slice(2 * second, 2 * second + 2)
    result[left, left] = result[right, right] = Rational(3, 5) * eye(2)
    result[left, right] = Rational(4, 5) * unit
    result[right, left] = -Rational(4, 5) * unit.H
    return result


def subset_law(frame, occupied):
    basis = frame[:, coordinates(occupied)]
    rank = len(occupied)
    law = {}
    for selected in combinations(range(4), rank):
        minor = basis[coordinates(selected), :]
        determinant = simplify(minor.det(method="domain-ge"))
        assert determinant.is_nonnegative
        law[frozenset(selected)] = determinant
    assert sum(law.values()) == 1
    return (basis * basis.H).applyfunc(simplify), law


def mass_reading(projector, strengths):
    plus = diag(1, 1, 1, 1, 0, 0, 0, 0)
    half_overlap = plus * projector + (eye(8) - plus) * (eye(8) - projector)
    source = diag(*(value for value in strengths for _ in range(2)))
    return sqrt(simplify((half_overlap + source * (eye(8) - half_overlap)).det(method="domain-ge")))


def main():
    quaternioni = diag(I, -I)
    quaternionj = Matrix([[0, 1], [-1, 0]])
    quaternionk = quaternioni * quaternionj
    frame = (rotate(0, 2, quaternioni) * rotate(0, 3, quaternionj)
             * rotate(1, 2, quaternionk) * rotate(1, 3, quaternioni)
             * rotate(2, 3, quaternionj))
    frame = frame.applyfunc(simplify)
    assert (frame.H * frame).applyfunc(simplify) == eye(8)
    reference = frozenset((0, 1))
    terminal = frozenset((1, 2))
    weights = [Rational(i, 7) for i in range(1, 5)]
    averaged_projector = zeros(8)
    averaged_coefficient = 0
    for rank in range(5):
        for occupied in combinations(range(4), rank):
            projector, law = subset_law(frame, occupied)
            probability = prod(weight if i in occupied else 1 - weight
                               for i, weight in enumerate(weights))
            averaged_projector += probability * projector
            for strength in (0, Rational(2, 5), 1):
                value = sum(weight * strength**len(selected ^ reference)
                            for selected, weight in law.items()
                            if (selected ^ reference) <= terminal)
                assert mass_reading(projector, [0, strength, strength, 0]) == value
                if strength == Rational(2, 5):
                    averaged_coefficient += probability * value
            # Exterior forces line 0 occupied and line 3 empty.
            if rank == 0:
                continue
            basis = frame[:, coordinates(occupied)]
            forced = basis[coordinates([0]), :]
            kernel = forced.nullspace()
            if forced.rank() < 2:
                assert not any(weight for rows, weight in law.items() if 0 in rows and 3 not in rows)
                continue
            kernel_basis = Matrix.hstack(*kernel) if kernel else zeros(2 * rank, 0)
            remaining = (basis * kernel_basis)[coordinates([1, 2]), :]
            exterior = sum(weight for rows, weight in law.items() if 0 in rows and 3 not in rows)
            # A nonorthonormal null frame requires division by its Gram determinant.
            exterior_formula = (sqrt((forced * forced.H).det()) *
                                sqrt(simplify((remaining.H * remaining).det()
                                              / (kernel_basis.H * kernel_basis).det())))
            assert simplify(exterior_formula - exterior) == 0
            if exterior and kernel:
                strength = Rational(2, 5)
                gram = remaining.H * remaining
                positive = remaining[:2, :]
                counting = sqrt(simplify((gram + (strength**-2 - 1) *
                                          positive.H * positive).det() / gram.det()))
                expected = sum(weight * strength**len(rows ^ reference) for rows, weight in law.items()
                               if 0 in rows and 3 not in rows)
                assert simplify(exterior * strength**rank * counting - expected) == 0
    assert (averaged_projector - frame * diag(*(p for p in weights for _ in range(2))) * frame.H).applyfunc(simplify) == zeros(8)
    assert mass_reading(averaged_projector, [0, Rational(2, 5), Rational(2, 5), 0]) == averaged_coefficient
    print("PASS: 16 Wilson occupations, 48 centered coefficients, exterior Gram factors and finite-sign mixture")


if __name__ == "__main__":
    main()
