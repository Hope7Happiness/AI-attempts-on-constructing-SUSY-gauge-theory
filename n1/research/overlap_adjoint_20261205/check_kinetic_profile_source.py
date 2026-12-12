"""Exact finite checks of the Wilson rank comparison and Majorana source factors."""
from itertools import combinations, product
from pathlib import Path
from runpy import run_path

import numpy as np
from sympy import Matrix, Rational, diag, eye, simplify, sqrt, symbols, zeros


def terminal_minor():
    # A null direction, a nonzero skew pole and noncommuting kinetic weights.
    rows = Matrix([[1, 1, 0, 0], [0, 0, 1, 1], [1, -1, 0, 0]]) / sqrt(2)
    kernel = eye(4)[:, :1]
    pole = Matrix([[0, 0, 0, 0], [0, 0, 3, 1], [0, -3, 0, 2], [0, -1, -2, 0]])
    frame = rows * kernel
    null_gram = frame.T * frame
    complement = eye(3) - frame * null_gram.inv() * frame.T
    x, inverse_mass = symbols('x inverse_mass')
    update = eye(3) + x * rows * pole * rows.T + x * (inverse_mass - 1) * frame * frame.T
    assert rows * rows.T == eye(3) and pole * kernel == zeros(4, 1)
    highest = update.det().expand().coeff(inverse_mass, 1)
    hard = complement * rows * pole * rows.T * complement
    assert simplify(highest - x * null_gram.det() * (eye(3) + x * hard).det()) == 0

    # The fine projection must remove the weighted null range.
    root_weight = Matrix([[2, 1, 0, 0], [1, 2, 0, 0], [0, 0, 2, 1], [0, 0, 1, 3]])
    weighted_kernel = root_weight * kernel
    fine_complement = eye(4) - weighted_kernel * (weighted_kernel.T * weighted_kernel).inv() * weighted_kernel.T
    transfer = complement * rows * root_weight.inv()
    weighted_pole = fine_complement * root_weight * pole * root_weight * fine_complement
    assert transfer * fine_complement == transfer
    assert transfer * weighted_pole * transfer.T == hard


def chiral_marked_volume():
    # Tensor each real coordinate with its charge partner: on a two-line
    # kernel the complex Gram square root equals this ordinary 2x2 determinant.
    kernel = Matrix([[1, 1], [1, -1], [1, 1], [1, -1]]) / 2
    probabilities = [Rational(1, 6), Rational(1, 3), Rational(2, 5), Rational(1, 2)]
    mean = 0
    for keep in product((0, 1), repeat=4):
        probability = 1
        for selected, p in zip(keep, probabilities):
            probability *= p if selected else 1 - p
        mean += probability * (kernel.T * diag(*keep) * kernel).det()
    assert kernel.T * kernel == eye(2)
    assert mean == (kernel.T * diag(*probabilities) * kernel).det()
    return mean


def thermal_wilson_counts():
    fixture = run_path(str(Path(__file__).with_name('verify_overlap.py')))
    actual = fixture['matrices'](fixture['links']('curved_rational'))
    free = fixture['matrices'](fixture['links']('free'))
    original = actual['grading'] @ actual['H']
    reference = free['grading'] @ free['H']
    # Separate rows on one temporal slice as a rank perturbation and estimate
    # the remaining part by its Hilbert-Schmidt cost. Use the actual stencil.
    temporal_rows = []
    for index, site in enumerate(fixture['SITES']):
        if site[-1] == 0:
            temporal_rows.extend(range(12 * index, 12 * (index + 1)))
    difference = original - reference
    boundary = np.zeros_like(difference)
    boundary[temporal_rows, :] = difference[temporal_rows, :]
    interior = difference - boundary
    original_values = np.linalg.svd(original, compute_uv=False)
    reference_values = np.linalg.svd(reference, compute_uv=False)
    boundary_rank = np.linalg.matrix_rank(boundary)
    for h in (0.02, 0.1, 0.25):
        count = np.count_nonzero(original_values < 1 - 1e-10)
        upper = (np.count_nonzero(reference_values <= 1 + h) + boundary_rank
                 + np.linalg.norm(interior, 'fro')**2 / h**2)
        assert count <= upper
    free_expected = []
    for momentum in product(range(2), repeat=4):
        angles = np.pi * np.array(momentum, dtype=float)
        angles[-1] += np.pi / 2
        deficits = 1 - np.cos(angles)
        square = 1 + 2 * sum(deficits[i] * deficits[j] for i, j in combinations(range(4), 2))
        free_expected.extend([square] * 12)
    assert np.allclose(np.sort(reference_values**2), np.sort(free_expected), rtol=0, atol=1e-12)
    return len(original_values), boundary_rank, count


if __name__ == '__main__':
    terminal_minor()
    print('Exact leading terminal minor and weighted fine complement passed.')
    print('Exact Bernoulli four-mode residue =', chiral_marked_volume())
    print('Thermal Wilson coordinates, row-perturbation rank and strict subunit modes =', thermal_wilson_counts())
