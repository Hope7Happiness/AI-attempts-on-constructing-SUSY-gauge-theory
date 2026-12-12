#!/usr/bin/env python3
"""Exact full-spinor algebra for magnetic_spatial_energy_form.md.

The two-site matrices are complete finite algebra fixtures, not gauge-law
samples. The interacting, dimension-independent theorem is the written proof.
"""

from fractions import Fraction
from hashlib import sha1, sha256
from itertools import combinations, product
import json
from pathlib import Path

import sympy as sp


HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]
CHECKS = 0


def check(condition, description):
    global CHECKS
    if not condition:
        raise AssertionError(description)
    CHECKS += 1


def matrix_equal(left, right, description):
    check(sp.simplify(left - right) == sp.zeros(left.rows, left.cols), description)


def positive_semidefinite(matrix, description):
    matrix_equal(matrix, matrix.adjoint(), description + ": Hermiticity")
    for size in range(1, matrix.rows + 1):
        for positions in combinations(range(matrix.rows), size):
            minor = sp.factor(matrix.extract(positions, positions).det())
            check(minor.is_nonnegative is True,
                  description + ": principal minor " + str(positions))


def rotation(quaternion):
    scalar, x, y, z = quaternion
    vector = sp.Matrix([x, y, z])
    cross = sp.Matrix([[0, -z, y], [z, 0, -x], [-y, x, 0]])
    return ((scalar**2 - (vector.T * vector)[0]) * sp.eye(3)
            + 2 * vector * vector.T + 2 * scalar * cross)


def source_hashes():
    manifest = json.loads((HERE / "magnetic_spatial_energy_sources.json").read_text())
    seen = []
    for item in manifest["input_main_sources"]:
        data = (ROOT / item["path"]).read_bytes()
        blob = sha1(b"blob " + str(len(data)).encode() + b"\0" + data).hexdigest()
        check(blob == item["git_blob"], item["path"] + ": Git blob")
        check(sha256(data).hexdigest() == item["sha256"], item["path"] + ": SHA-256")
        check(len(data) == item["bytes"], item["path"] + ": byte count")
        seen.append(item["path"])
    return seen


def clifford_data():
    identity = sp.eye(2)
    zero = sp.zeros(2)
    pauli = [sp.Matrix([[0, 1], [1, 0]]),
             sp.Matrix([[0, -sp.I], [sp.I, 0]]),
             sp.diag(1, -1)]
    epsilon = sp.Matrix([[0, 1], [-1, 0]])
    charge = zero.row_join(epsilon).col_join(epsilon.row_join(zero))
    gamma = [sp.diag(1, 1, -1, -1)]
    for matrix in pauli:
        gamma.append(zero.row_join(sp.I * matrix).col_join(
            (-sp.I * matrix).row_join(zero)))
    for first, second in product(range(4), repeat=2):
        matrix_equal(gamma[first] * gamma[second] + gamma[second] * gamma[first],
                     (2 if first == second else 0) * sp.eye(4),
                     "complete Clifford anticommutator")
    for matrix in gamma:
        matrix_equal(matrix, matrix.adjoint(), "Hermitian original gamma")
        matrix_equal(matrix.T * charge, -charge * matrix, "original charge convention")
    bivectors = [gamma[first] * gamma[second]
                 for first, second in ((1, 2), (1, 3), (2, 3))]
    for first, second in product(range(3), repeat=2):
        matrix_equal(bivectors[first] * bivectors[second]
                     + bivectors[second] * bivectors[first],
                     (-2 if first == second else 0) * sp.eye(4),
                     "all spatial bivector pairs")
    for matrix in bivectors:
        matrix_equal(matrix, -matrix.adjoint(), "anti-Hermitian spatial bivector")
        matrix_equal(matrix * gamma[0], gamma[0] * matrix,
                     "time-current magnetic unitary conversion")
    return gamma, bivectors


def full_matrix_checks(bivectors):
    rational = sp.Rational
    rotations = [rotation((rational(3, 5), rational(4, 5), 0, 0)),
                 rotation((rational(5, 13), 0, rational(12, 13), 0)),
                 rotation((rational(8, 17), 0, 0, rational(15, 17)))]
    for matrix in rotations:
        matrix_equal(matrix.T * matrix, sp.eye(3), "complete rational adjoint rotation")
        check(matrix.det() == 1, "adjoint determinant one")
    zero = sp.zeros(3)
    shifts = [zero.row_join(rotations[0]).col_join(rotations[0].row_join(zero)),
              sp.diag(rotations[1], rotations[2]),
              sp.diag(rotations[2], rotations[1])]
    for matrix in shifts:
        matrix_equal(matrix.T * matrix, sp.eye(6), "full six-color-position shift")

    fields = [sp.Matrix([[rational(1, 2), rational(2, 3), rational(-1, 3)],
                         [rational(1, 5), rational(-1, 2), rational(3, 7)],
                         [rational(2, 7), rational(1, 3), rational(4, 5)]]),
              sp.Matrix([[rational(-2, 3), rational(1, 4), rational(3, 5)],
                         [rational(3, 8), rational(1, 2), rational(-1, 7)],
                         [rational(2, 9), rational(-3, 4), rational(1, 2)]])]
    blocks = []
    magnetic = []
    for field in fields:
        color_blocks = [sum((field[plane, color] * bivectors[plane]
                             for plane in range(3)), sp.zeros(4))
                        for color in range(3)]
        magnetic.append(sum(entry**2 for entry in field))
        matrix_equal(sum((block * block.adjoint() for block in color_blocks), sp.zeros(4)),
                     magnetic[-1] * sp.eye(4), "full spinor-color magnetic identity")
        blocks.append(color_blocks)

    nonscalar = False
    cases = 0
    for mass in (rational(-1, 2592), rational(0), rational(1, 2592)):
        spatial = ((mass + 4) * sp.eye(6)
                   - sum((matrix + matrix.T for matrix in shifts), sp.zeros(6)) / 2)
        lower_squares = sum(((matrix - sp.eye(6)).T * (matrix - sp.eye(6))
                             for matrix in shifts), sp.zeros(6)) / 2
        upper_squares = sum(((matrix + sp.eye(6)).T * (matrix + sp.eye(6))
                             for matrix in shifts), sp.zeros(6)) / 2
        matrix_equal(spatial - (mass + 1) * sp.eye(6), lower_squares,
                     "exact lower spatial metric as sum of squares")
        matrix_equal((mass + 7) * sp.eye(6) - spatial, upper_squares,
                     "exact upper spatial metric as sum of squares")
        inverse = spatial.inv()
        full_metric = sp.kronecker_product(inverse, sp.eye(4))
        for profile in ((1, 1), (1, sp.I), (rational(2, 3), rational(3, 5) + sp.I / 7)):
            full_rows = sp.Matrix.hstack(*[
                profile[site] * blocks[site][color]
                for site in range(2) for color in range(3)])
            check(full_rows.shape == (4, 24), "all four spinors and all colors on both sites")
            size = sum(sp.expand_complex(value * sp.conjugate(value)) * magnetic[site]
                       for site, value in enumerate(profile))
            matrix_equal(full_rows * full_rows.adjoint(), size * sp.eye(4),
                         "complete spatial magnetic row Gram")
            gram = sp.simplify(full_rows * full_metric * full_rows.adjoint())
            positive_semidefinite(gram - size / (mass + 7) * sp.eye(4),
                                  "complete lower inverse-metric sandwich")
            positive_semidefinite(size / (mass + 1) * sp.eye(4) - gram,
                                  "complete upper inverse-metric sandwich")
            diagonal_only = sp.zeros(4)
            for site in range(2):
                row = sp.Matrix.hstack(*[profile[site] * block for block in blocks[site]])
                metric = sp.kronecker_product(inverse[3*site:3*site+3, 3*site:3*site+3], sp.eye(4))
                diagonal_only += row * metric * row.adjoint()
            check(sp.simplify(gram - diagonal_only) != sp.zeros(4),
                  "spatial cross terms retained and nonzero")
            if gram != gram[0, 0] * sp.eye(4):
                nonscalar = True
            cases += 1
    check(nonscalar, "a complex physical profile has nonscalar full-spinor Gram")
    return cases


def clover_checks():
    rational = sp.Rational
    quaternions = [(1, 0, 0, 0),
                   (rational(3, 5), rational(4, 5), 0, 0),
                   (rational(5, 13), 0, rational(12, 13), 0),
                   (rational(8, 17), 0, 0, rational(15, 17)),
                   (rational(-3, 5), 0, rational(4, 5), 0)]
    for quaternion in quaternions:
        check(sum(entry**2 for entry in quaternion) == 1, "complete unit quaternion")
    for leaves in product(quaternions, repeat=4):
        curvature = sum((sp.Matrix(leaf[1:]) for leaf in leaves), sp.zeros(3, 1)) / 2
        norm = (curvature.T * curvature)[0]
        imaginary = sum(sum(entry**2 for entry in leaf[1:]) for leaf in leaves)
        energy = 2 * sum(1 - leaf[0] for leaf in leaves)
        check(norm <= imaginary, "complete four-leaf clover sum")
        check(imaginary <= energy, "original quaternion to Wilson energy bound")
    for period in (3, 4, 5):
        incidences = {}
        for center in product(range(period), repeat=3):
            for first, second in combinations(range(3), 2):
                for first_shift, second_shift in product((0, -1), repeat=2):
                    base = list(center)
                    base[first] = (base[first] + first_shift) % period
                    base[second] = (base[second] + second_shift) % period
                    key = (tuple(base), first, second)
                    incidences[key] = incidences.get(key, 0) + 1
        check(len(incidences) == 3 * period**3, "all spatial plaquettes on periodic torus")
        check(set(incidences.values()) == {4}, "exact four clover incidences per plaquette")
    return len(quaternions)**4


def scalar_checks():
    check(Fraction(1, 2) / Fraction(4, 3) == Fraction(3, 8), "Bessel ratio lower constant")
    check(Fraction(4, 3) * 6 == 8, "tilted disk density coefficient")
    check(8 * 2**2 == 32, "small-clover disk constant")
    check(Fraction(32, 128) == Fraction(1, 4), "exact exponential tilt normalization")
    check(Fraction(1, 128) / 2 / 4 == Fraction(1, 1024), "magnetic lower coefficient")
    check(16 / Fraction(4) == 4, "old pressure upper coefficient in g normalization")
    check(Fraction(3 * 2592, 2048 * 18145) == Fraction(243, 1161280),
          "complete mass-window physical lower coefficient")
    check(Fraction(24 * 2592, 2591) == Fraction(62208, 2591),
          "complete mass-window physical upper coefficient")
    check(2 * 4 / 4 == 2, "spatial Wilson energy coefficient")
    check(Fraction(3) - Fraction(7, 2) == Fraction(-1, 2),
          "physical current spatial-smear power")
    check(-1 - 3 == -4, "physical magnetic anticommutator power")
    variable = sp.Symbol("r", real=True)
    check(sp.cancel((1 - variable**2) / (1 - variable)) == 1 + variable,
          "local sharp clover ratio")


def main():
    sources = source_hashes()
    _, bivectors = clifford_data()
    matrix_cases = full_matrix_checks(bivectors)
    clover_cases = clover_checks()
    scalar_checks()
    receipt = {
        "status": "passed",
        "exact_assertions": CHECKS,
        "full_spinor_metric_cases": matrix_cases,
        "quaternion_clover_cases": clover_cases,
        "source_files_verified": sources,
        "input_main": "caf5d4954de9e26069f46a8622224f4e525a65bb",
        "author": "ChatGPT GPT-6 Astra Pro /root/majorana",
        "human_operator": "Li Botao",
        "scope": "Exact finite algebra, source hashes and scalar constants only; no gauge integral or continuum construction.",
    }
    (HERE / "magnetic_spatial_energy_checks.json").write_text(json.dumps(receipt, indent=2) + "\n")
    print(json.dumps(receipt, indent=2))


if __name__ == "__main__":
    main()
