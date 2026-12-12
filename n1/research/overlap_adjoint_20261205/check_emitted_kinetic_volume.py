"""Exact measurements of emitted planes with neutral, charged and singular fixtures."""

from itertools import combinations
from pathlib import Path
from runpy import run_path

from sympy import I, Matrix, Rational, diag, eye, simplify, sqrt, zeros

occupation = run_path(str(Path(__file__).with_name("check_chiral_occupation_source.py")))
coordinates = occupation["coordinates"]
rotate = occupation["rotate"]


def moore(matrix):
    return sqrt(simplify(matrix.det(method="domain-ge")))


def main():
    quaternionj = Matrix([[0, 1], [-1, 0]])
    rotated = (rotate(0, 2, diag(I, -I)) * rotate(0, 3, quaternionj)
               * rotate(1, 2, diag(I, -I) * quaternionj) * rotate(1, 3, eye(2)))
    plus = diag(1, 1, 1, 1, 0, 0, 0, 0)
    minus = eye(8) - plus
    checks = 0
    labeled = 0
    for frame in (eye(8), rotated):
        for rank in range(5):
            for occupied in combinations(range(4), rank):
                basis = frame[:, coordinates(occupied)]
                projector = (basis * basis.H).applyfunc(simplify)
                kinetic = minus * (eye(8) - projector) * minus
                for selected in ([0], [0, 1]):
                    selected_rows = coordinates(selected)
                    source = diag(*(int(i in selected_rows) for i in range(8)))
                    forced = plus - source
                    forced_rows = [i for i in range(4) if i not in selected_rows]
                    # Empty negative rows have weight one; occupied ones use the kinetic form.
                    measured = moore((forced + kinetic) * projector
                                     + (minus + source) * (eye(8) - projector))
                    protected = moore(plus * projector + (minus + source) * (eye(8) - projector))
                    gram = projector.extract(selected_rows, selected_rows)
                    forced_basis = basis[forced_rows, :]
                    if forced_basis.rank() < len(forced_rows):
                        assert measured == protected == 0
                    else:
                        vectors = forced_basis.nullspace()
                        null = Matrix.hstack(*vectors) if vectors else zeros(2 * rank, 0)
                        positive = (basis * null)[selected_rows, :]
                        factor = moore(forced_basis * forced_basis.H) / moore(null.H * null)
                        assert simplify(measured - factor *
                                        moore(positive.H * (eye(gram.rows) - gram) * positive)) == 0
                        assert simplify(protected - factor * moore(positive.H * positive)) == 0
                    if rank == 2:
                        assert simplify(measured - protected * moore(eye(gram.rows) - gram)) == 0
                    assert 0 <= measured <= protected
                    # At a fixed nonzero physical strength, recover each labeled
                    # coefficient by subtracting the values of its proper subsets.
                    strength = Rational(2, 5)
                    free_rank = rank - len(forced_rows) // 2
                    original_terms = {}
                    kinetic_terms = {}
                    negative_lines = list(range(2, 2 + len(selected)))
                    for size in range(len(negative_lines) + 1):
                        for subset in combinations(negative_lines, size):
                            label = frozenset(subset)
                            selected_negative = diag(*(int(i in coordinates(subset)) for i in range(8)))
                            original_value = moore((plus + strength * selected_negative) * projector
                                                  + (strength * source + minus) * (eye(8) - projector))
                            kinetic_value = strength**(len(selected) - free_rank) * moore(
                                (forced + kinetic + strength**2 * selected_negative) * projector
                                + (source + minus) * (eye(8) - projector))
                            original_terms[label] = original_value - sum(
                                v for t, v in original_terms.items() if t < label)
                            kinetic_terms[label] = kinetic_value - sum(
                                v for t, v in kinetic_terms.items() if t < label)
                            assert 0 <= kinetic_terms[label] <= original_terms[label]
                            if size <= free_rank:
                                floor = max(0, 1 - gram.trace() / 2)
                                assert floor**(free_rank-size) * original_terms[label] <= kinetic_terms[label]
                            if original_terms[label]:
                                assert max(0, free_rank-len(selected)) <= size <= free_rank
                            labeled += 1
                    checks += 1
    print(f"PASS: {checks} kinetic and anomalous weights, {labeled} labeled comparisons with both index signs")


if __name__ == "__main__":
    main()
