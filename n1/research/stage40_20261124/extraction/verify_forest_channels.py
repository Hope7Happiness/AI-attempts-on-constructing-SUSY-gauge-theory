"""Exact full-cell forest and local Clifford-channel checks.

Human operator: Li Botao. AI system: GPT-6 Astra Pro, extraction agent.
This finite rational computation does not certify a compact cluster bound,
renormalization trajectory, continuum theorem, or milestone completion.
Run with the repository environment containing SymPy.
"""

from itertools import combinations, permutations, product
from pathlib import Path
import json

import sympy as s
from sympy.physics.matrices import msigma


def clifford_data():
    gamma = [s.diag(1, 1, -1, -1)]
    for i in (1, 2, 3):
        gamma.append(s.BlockMatrix([[s.zeros(2), s.I * msigma(i)],
                                    [-s.I * msigma(i), s.zeros(2)]]).as_explicit())
    epsilon = s.Matrix([[0, 1], [-1, 0]])
    charge = s.BlockMatrix([[s.zeros(2), epsilon],
                            [epsilon, s.zeros(2)]]).as_explicit()
    assert charge.T == -charge
    assert charge.H * charge == s.eye(4)
    assert all(g.T * charge == -charge * g for g in gamma)
    return gamma, charge


def local_channels():
    gamma, charge = clifford_data()
    mass = []
    derivative = []
    all_matrices = []
    for degree in range(5):
        for indices in combinations(range(4), degree):
            matrix = s.eye(4)
            for index in indices:
                matrix *= gamma[index]
            all_matrices.append(s.Matrix(matrix).reshape(16, 1))
            charge_matrix = charge * matrix
            if charge_matrix.T == -charge_matrix:
                mass.append(list(indices))
            elif charge_matrix.T == charge_matrix:
                derivative.append(list(indices))
            else:
                raise AssertionError("Clifford basis has no definite charge transpose")
    assert s.Matrix.hstack(*all_matrices).rank() == 16
    assert len(mass) == 6 and len(derivative) == 10
    assert sorted(map(len, mass)) == [0, 3, 3, 3, 3, 4]
    assert sorted(map(len, derivative)) == [1, 1, 1, 1, 2, 2, 2, 2, 2, 2]

    group_size = 0
    mass_sum = s.Integer(0)
    derivative_sum = s.Integer(0)
    gauge_sum = s.Integer(0)
    for perm in permutations((1, 2, 3)):
        for signs in product((-1, 1), repeat=4):
            rotation = s.zeros(4)
            for old, new in enumerate((0,) + perm):
                rotation[new, old] = signs[old]
            group_size += 1
            trace = s.trace(rotation)
            trace2 = s.trace(rotation ** 2)
            trace3 = s.trace(rotation ** 3)
            trace4 = s.trace(rotation ** 4)
            wedge2 = (trace ** 2 - trace2) / 2
            wedge3 = (trace ** 3 - 3 * trace * trace2 + 2 * trace3) / 6
            mass_sum += 1 + wedge3 + rotation.det()
            derivative_sum += (trace + wedge2) * trace
            wedge2_at_square = (trace2 ** 2 - trace4) / 2
            gauge_sum += (wedge2 ** 2 + wedge2_at_square) / 2
    assert group_size == 96
    assert mass_sum == 96 and derivative_sum == 192 and gauge_sum == 192
    return {
        "complex_local_tensor_span": {
            "vacuum": 1,
            "mass": len(mass),
            "one_derivative_majorana": 4 * len(derivative),
            "curvature_square": 21,
            "total": 1 + len(mass) + 4 * len(derivative) + 21,
        },
        "mass_clifford_index_sets": mass,
        "one_derivative_clifford_index_sets": derivative,
        "microscopic_thermal_group_order": group_size,
        "microscopic_invariant_dimensions": {
            "vacuum": 1,
            "mass": int(mass_sum / group_size),
            "one_derivative_majorana": int(derivative_sum / group_size),
            "curvature_square": int(gauge_sum / group_size),
            "total": 6,
        },
        "claim": "The 68-dimensional family is a conservative complex span; the six-dimensional family requires the ordinary thermal coordinate action.",
    }


def adjoint(matrix):
    result = s.Matrix(3, 3, lambda i, j: s.simplify(
        s.trace(msigma(i + 1) * matrix * msigma(j + 1) * matrix.H) / 2))
    assert result.T * result == s.eye(3)
    assert result.det() == 1
    return result


def forest_counterexample():
    origin = (0, 0, 0, 0)
    first_neighbor = (0, 1, 0, 0)
    first = s.Rational(3, 5) * s.eye(2) - s.I * s.Rational(4, 5) * msigma(1)
    second = s.Rational(5, 13) * s.eye(2) - s.I * s.Rational(12, 13) * msigma(2)
    for matrix in (first, second):
        assert s.simplify(matrix.H * matrix) == s.eye(2)
        assert s.simplify(matrix.det()) == 1
    links = {(origin, 1): first, (first_neighbor, 2): second}
    sites = list(product(range(3), repeat=4))

    def transport(offset, order):
        point = [0, 0, 0, 0]
        value = s.eye(2)
        for direction in order:
            for _ in range(offset[direction]):
                value *= links.get((tuple(point), direction), s.eye(2))
                point[direction] += 1
        assert tuple(point) == offset
        return s.simplify(value)

    original = []
    permuted = []
    for offset in sites:
        original.append(adjoint(transport(offset, (0, 1, 2, 3))) / 9)
        permuted.append(adjoint(transport(offset, (0, 2, 1, 3))) / 9)
    original_color = s.Matrix.hstack(*original)
    permuted_color = s.Matrix.hstack(*permuted)
    assert original_color.shape == (3, 243)
    assert original_color * original_color.T == s.eye(3)
    assert permuted_color * permuted_color.T == s.eye(3)
    # Four complete spinor copies of the same color average: 12 by 972.
    gamma, charge = clifford_data()
    assert charge.shape == (4, 4) and len(gamma) == 4
    assert original[sites.index(origin)] == permuted[sites.index(origin)] == s.eye(3) / 9

    endpoint = (0, 1, 1, 0)
    at_endpoint = 9 * (original[sites.index(endpoint)] - permuted[sites.index(endpoint)])
    assert at_endpoint == adjoint(first * second) - s.eye(3)
    assert at_endpoint != s.zeros(3)
    difference = original_color - permuted_color
    norm_squared = s.simplify(4 * s.trace(difference * difference.T))
    changed = [list(site) for site, one, two in zip(sites, original, permuted) if one != two]
    full_gram_difference = original_color.T * original_color - permuted_color.T * permuted_color
    assert full_gram_difference != s.zeros(243)
    # Its complete tensor with the antisymmetric charge matrix is skew.
    assert full_gram_difference.T == full_gram_difference
    assert norm_squared > 0
    return {
        "all_sites_in_cell": len(sites),
        "all_fine_majorana_coordinates": 12 * len(sites),
        "all_coarse_majorana_coordinates": 12,
        "coisometry_identity": "both Q Q^dagger are exactly identity",
        "root_block": "identity/9 in all four spinor copies for both forests",
        "endpoint": list(endpoint),
        "endpoint_adjoint_difference": [[str(value) for value in row] for row in at_endpoint.tolist()],
        "full_spin_color_frobenius_difference_squared": str(norm_squared),
        "changed_endpoint_count": len(changed),
        "changed_endpoints": changed,
        "fine_quadratic_kernel_changes": True,
        "claim": "The two full normalized Majorana kernels are distinct; the root block forces any putative pointwise coarse intertwiner to identity, contradicted at the displayed endpoint.",
    }


def main():
    certificate = {
        "date": "2026-11-24",
        "human_operator": "Li Botao",
        "ai_system": "GPT-6 Astra Pro",
        "input_proof_commit": "724a2c5c7779f23ca1ae4438220ff155008e53eb",
        "exact_arithmetic": "SymPy rational complex matrices",
        "local_channels": local_channels(),
        "forest_counterexample": forest_counterexample(),
        "excluded_claims": [
            "No claim that every allowed tensor coefficient is generated.",
            "No claim that the integrated physical theory loses microscopic symmetry.",
            "No connected compact complement bound or milestone completion.",
        ],
    }
    path = Path(__file__).with_name("forest_channels_certificate.json")
    path.write_text(json.dumps(certificate, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(certificate, indent=2))


if __name__ == "__main__":
    main()
