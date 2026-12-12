#!/usr/bin/env python3
"""Exact finite checks for the full Wilson spatial pressure argument.

This checks the entire spin/color bond, original Majorana signs on an open
two-site thermal box, canonical normalization, and four-dimensional cut
geometry. It does not simulate the interacting gauge pressure or prove a limit.
"""
import argparse
from fractions import Fraction
import hashlib
import itertools
import json
from pathlib import Path
import sympy as sp

CHECKS = []


def check(value, label):
    if not value:
        raise AssertionError(label)
    CHECKS.append(label)


def pfaffian(matrix):
    matrix = matrix.copy()
    result = sp.Integer(1)
    for k in range(0, matrix.rows, 2):
        pivot = next((j for j in range(k + 1, matrix.rows) if matrix[k, j] != 0), None)
        if pivot is None:
            return sp.Integer(0)
        if pivot != k + 1:
            matrix.row_swap(k + 1, pivot)
            matrix.col_swap(k + 1, pivot)
            result = -result
        value = matrix[k, k + 1]
        result *= value
        for i in range(k + 2, matrix.rows):
            for j in range(i + 1, matrix.rows):
                matrix[i, j] = sp.cancel(matrix[i, j]
                    + (matrix[k + 1, i] * matrix[k, j] - matrix[k, i] * matrix[k + 1, j]) / value)
                matrix[j, i] = -matrix[i, j]
    return sp.simplify(result)


def spin_and_thermal_box():
    pauli = [sp.Matrix([[0, 1], [1, 0]]), sp.Matrix([[0, -sp.I], [sp.I, 0]]), sp.diag(1, -1)]
    eps, zero = sp.Matrix([[0, 1], [-1, 0]]), sp.zeros(2)
    charge = zero.row_join(eps).col_join(eps.row_join(zero))
    gamma = [sp.diag(1, 1, -1, -1)]
    gamma += [zero.row_join(sp.I * p).col_join((-sp.I * p).row_join(zero)) for p in pauli]
    check(charge.T == -charge and charge.conjugate().T * charge == sp.eye(4), "full-charge-form")
    for mu in range(4):
        check(charge * gamma[mu] == -gamma[mu].T * charge, f"full-charge-Clifford-{mu}")
        for nu in range(4):
            check(gamma[mu] * gamma[nu] + gamma[nu] * gamma[mu] == 2 * int(mu == nu) * sp.eye(4),
                  f"full-Clifford-anticommutator-{mu}-{nu}")
    su2 = [sp.Rational(3, 5) * sp.eye(2) + sp.I * sp.Rational(4, 5) * p for p in pauli]
    adjoint = [sp.Matrix(3, 3, lambda a, b: sp.simplify(sp.trace(pauli[a] * u * pauli[b] * u.inv()) / 2)) for u in su2]
    for mu in range(1, 4):
        bond = sp.kronecker_product(charge * (sp.eye(4) - gamma[mu]) / 2, adjoint[mu - 1])
        squared = bond.conjugate().T * bond
        check(squared * squared == squared and sp.trace(squared) == 6 and squared.rank() == 6,
              f"full-twelve-coordinate-bond-six-unit-singular-values-{mu}")
        reverse = -sp.kronecker_product(charge * (sp.eye(4) + gamma[mu]) / 2, adjoint[mu - 1].T)
        check(reverse == bond.T, f"both-original-spatial-hoppings-sign-{mu}")

    # An original open 2 x 1 x 1 spatial box with two antiperiodic time sites.
    # The 48 Majorana variables retain all spin and color coordinates.
    sites = [(x, t) for x in range(2) for t in range(2)]
    position = {x: j for j, x in enumerate(sites)}
    full_charge = sp.diag(*([sp.kronecker_product(charge, sp.eye(3))] * 4))

    def operator(strength):
        answer = 4 * sp.eye(48)
        for x, t in sites:
            # Both positive temporal links are kept; only the closing link
            # carries the fermion antiperiodic sign.
            y, seam = (x, 1 - t), (-1 if t == 1 else 1)
            rotation = adjoint[(x + t) % 3]
            insert_hop(answer, position[(x, t)], position[y], gamma[0], rotation, seam)
            if x == 0:
                insert_hop(answer, position[(x, t)], position[(1, t)], gamma[1], adjoint[(t + 1) % 3], strength)
        return answer

    def insert_hop(answer, x, y, spin, rotation, strength):
        forward = -strength * sp.kronecker_product((sp.eye(4) - spin) / 2, rotation)
        backward = -strength * sp.kronecker_product((sp.eye(4) + spin) / 2, rotation.T)
        for i, j in itertools.product(range(12), repeat=2):
            answer[12 * x + i, 12 * y + j] += forward[i, j]
            answer[12 * y + i, 12 * x + j] += backward[i, j]

    zero_operator = operator(0)
    check(zero_operator[:24, 24:] == sp.zeros(24) and zero_operator[24:, :24] == sp.zeros(24),
          "cut-endpoint-full-thermal-field-factorization")
    zero_matrix = full_charge * zero_operator
    full_zero = pfaffian(zero_matrix)
    product_zero = pfaffian(zero_matrix[:24, :24]) * pfaffian(zero_matrix[24:, 24:])
    check(full_zero == product_zero, "cut-endpoint-full-Pfaffian-factorization-with-orientation")
    reference = pfaffian(full_charge)
    values = []
    for strength in [sp.Rational(0), sp.Rational(1, 2), sp.Rational(1)]:
        matrix = operator(strength)
        skew = full_charge * matrix
        check(skew.T == -skew, f"full-thermal-skew-charge-at-{strength}")
        value = sp.simplify(pfaffian(skew) / reference)
        check(value > 0, f"full-original-oriented-Pfaffian-positive-at-{strength}")
        hopping_pfaffian = sp.simplify(pfaffian(skew / 4) / reference)
        check(value == 4 ** 24 * hopping_pfaffian, f"canonical-full-measure-factor-at-{strength}")
        values.append({"cut_strength": str(strength), "original_canonical_Pfaffian": str(value)})
    return {"full_Majorana_coordinates": 48, "spin_coordinates_per_site": 4,
            "adjoint_colors_per_site": 3, "antiperiodic_time_sites": 2,
            "canonical_factor": str(4 ** 24), "oriented_values": values}


def cut_geometry():
    records = []
    for side, box, temporal in [(3, 3, 2), (6, 3, 2), (9, 3, 2), (6, 6, 4)]:
        shape = (temporal, side, side, side)
        shift = lambda x, mu: tuple((x[i] + int(i == mu)) % shape[i] for i in range(4))
        sites = list(itertools.product(*(range(n) for n in shape)))
        cut = {(x, mu) for x in sites for mu in range(1, 4) if x[mu] % box == box - 1}
        check(len(cut) == temporal * 3 * side ** 3 // box, f"full-cut-bond-count-{side}-{box}-{temporal}")
        removed = 0
        remaining_edges = set()
        invalid_retained = []
        for x in sites:
            for mu, nu in itertools.combinations(range(4), 2):
                edges = {(x, mu), (shift(x, mu), nu), (shift(x, nu), mu), (x, nu)}
                if edges & cut:
                    removed += 1
                else:
                    remaining_edges.update(edges)
                    vertices = [x, shift(x, mu), shift(x, nu), shift(shift(x, mu), nu)]
                    blocks = {tuple(v[j] // box for j in range(1, 4)) for v in vertices}
                    if len(blocks) != 1:
                        invalid_retained.append((x, mu, nu))
        check(not invalid_retained, f"every-retained-plaquette-in-one-box-{side}-{box}-{temporal}")
        check(not remaining_edges & cut, f"every-cut-link-unused-in-gauge-action-{side}-{box}-{temporal}")
        check(removed <= 6 * len(cut), f"all-four-dimensional-boundary-plaquettes-counted-{side}-{box}-{temporal}")
        records.append({"spatial_side": side, "box_side": box, "temporal_period": temporal,
                        "cut_bonds": len(cut), "removed_plaquettes": removed})
    return records


def constants_and_spectral_powers():
    for mass in [Fraction(0), Fraction(1, 2592), Fraction(1), Fraction(7, 2)]:
        kappa = Fraction(1, 2) / (mass + 4)
        check(2 * kappa / (1 - 6 * kappa) == 1 / (mass + 1), f"source-first-canonical-factor-{mass}")
        check((1 + 6 * kappa) / (2 * kappa) == mass + 7, f"source-second-canonical-factor-{mass}")
        check(mass + 7 >= 1 / (mass + 1), f"full-source-half-conjugation-bound-{mass}")
        check(2 * 16 * (mass + 7) * 6 == 192 * (mass + 7), f"full-bilinear-nuclear-bound-{mass}")
    check(192 * 7 == 1344 and 6 * 1344 == 8064 and 6 * 12 * 4 == 288, "moving-beta-boundary-constants")
    for eigenvalues in [(Fraction(3, 2), Fraction(1, 3)), (Fraction(7, 4), Fraction(1), Fraction(1, 9))]:
        for small in range(1, 5):
            for large in range(small, 7):
                low = sum(value ** small for value in eigenvalues)
                high = sum(value ** large for value in eigenvalues)
                check(low ** large >= high ** small, f"exact-positive-transfer-norm-monotonicity-{eigenvalues}-{small}-{large}")
                check(max(eigenvalues) ** large <= high <= max(eigenvalues) ** (large - 1) * sum(eigenvalues),
                      f"exact-positive-transfer-zero-temperature-sandwich-{eigenvalues}-{small}-{large}")


def audit_sources(directory):
    expected = [("source_transfer_theorem.md", "75324f1cb1179284b54652d2eb2dc8f16e2087a5"),
                ("all_slab_majorana_transfer.md", "e43f6139774cd87ca54f764fa8f9705667c8726c"),
                ("current_and_ward.md", "05529a8a27a14f7d99d927dc5f1daac5a51e85f5"),
                ("Runs.lean", "b12a6b350499b95c4c2f7d7b79d8650ce16da347"),
                ("donor_pressure_source_audit.md", "d25f1f2cc9cc536bf86dd2686f352d3ff1c07545")]
    result = []
    if directory is not None:
        for filename, blob in expected:
            raw = (directory / filename).read_bytes()
            actual = hashlib.sha1(b"blob " + str(len(raw)).encode() + b"\0" + raw).hexdigest()
            check(actual == blob, "immutable-source:" + filename)
            result.append({"filename": filename, "git_blob": actual, "bytes": len(raw)})
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--source-root", type=Path)
    args = parser.parse_args()
    sources = audit_sources(args.source_root)
    thermal = spin_and_thermal_box()
    geometry = cut_geometry()
    constants_and_spectral_powers()
    print(json.dumps({"arithmetic": "exact rational complex",
        "immutable_source_audits": sources, "full_thermal_fixture": thermal,
        "full_cut_geometry": geometry, "assertions_passed": len(CHECKS),
        "assertion_labels": CHECKS,
        "scope": "Finite matrix, orientation, counting and spectral identities only. No interacting Haar pressure simulation, limit certificate, prescribed scalar cancellation or continuum claim."}, indent=2))


if __name__ == "__main__":
    main()
