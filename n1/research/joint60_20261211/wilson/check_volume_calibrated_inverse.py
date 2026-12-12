#!/usr/bin/env python3
"""Independent finite exact controls for the Wilson conditional volume inverse.

Human operator: Li Botao. Author: ChatGPT GPT-6 Astra Pro,
independent internal agent /root/acceptance_audit.
No physical Haar integration or formal verification is performed.
"""

from fractions import Fraction as F
from hashlib import sha1, sha256
from math import comb
from pathlib import Path
import json

HERE = Path(__file__).resolve().parent
REPOSITORY = HERE.parents[3]
INPUT_COMMIT = "caf5d4954de9e26069f46a8622224f4e525a65bb"
SOURCES = {
    "n1/research/joint60_20261211/wilson/conditional_terminal_inverse.md": (
        "a144092d0e775d02d3e4663a1fd1b667d13b9374",
        "54d5cf85540df973cfc5cc72ae92e67cc67457dcc4070ef679b6922e488550b2"),
    "n1/research/joint60_20261211/wilson/uniform_even_coupling_remainder.md": (
        "58614ec642ace1f59d6bd6169097aaaec95d3503",
        "73b11ace529f52a2bae749dbb0d8f932d7a9df730a7b276883f83a516ba18fe7"),
    "n1/research/stage40_connected_20261124/extraction/cover_templates_and_bulk_jets.md": (
        "3ff20beb76acd33692f4183f245df5f404adf714",
        "81c4565f2ea9dbc3c71250737c0d224b72f984f2acbfd95be3434da1940e040d"),
    "n1/research/stage40_connected_20261124/extraction/cover_templates_review.md": (
        "ce259e09f1a3f8e1a76bdb8417464c3f223688bd",
        "323b0c956ae22055909119b2db073409e2a74c6492e8310d940f8588069ab9d5"),
    "n1/research/stage40_connected_20261124/extraction/complete_reference_budget.md": (
        "df080d3215284ae1e0144d6dcb069a76c1ad977f",
        "6983b096a9eddd2fa345a4931e0ba2bf1e7ca17d9cc5db01a831fd88c6d9f9d2"),
    "n1/research/stage40_connected_20261124/compact/complete_coarse_analytic_first_step.md": (
        "2a30e6661cc2cf4fd015b340323c1e6dc43bcd1a",
        "2d72ffa5115452185d55bddc58d651ffed883659c31911128124906e9b609a62"),
    "n1/research/stage40_connected_20261124/quartic/finite_collar_gaussian_coefficients.md": (
        "1f0e625693f842cdef3f0a2b27ca57b67e67e798",
        "25ab366193bb2c85245a9d5148848317a30eff34add95af3dcfba84fd08bc44f"),
}


def git_blob(data):
    return sha1(b"blob " + str(len(data)).encode("ascii") + b"\0" + data).hexdigest()


def source_checks():
    result = []
    for path, (expected_git, expected_sha256) in SOURCES.items():
        data = (REPOSITORY / path).read_bytes()
        assert git_blob(data) == expected_git, path
        assert sha256(data).hexdigest() == expected_sha256, path
        result.append({"path": path, "git_blob": expected_git, "sha256": expected_sha256})
    return 2 * len(result), result


def rational_inverse_checks():
    # Both signs of the largest allowed quadratic remainder are retained.
    lower_classical = F(729, 3277)
    assert F(9, 13108) * 324 == lower_classical
    assert F(8) / lower_classical == F(26216, 729)
    assert F(16) / lower_classical == F(52432, 729)
    count = 3
    for exponent in range(1, 25):
        upper_coupling = F(1, 2**exponent)
        error_coefficient = lower_classical / (2 * upper_coupling**4)
        for numerator in range(1, 25):
            coupling = upper_coupling * F(numerator, 25)
            assert -2 * lower_classical / coupling**3 + 2 * error_coefficient * coupling <= -lower_classical / coupling**3
            assert error_coefficient * coupling**2 <= lower_classical / (2 * coupling**2)
            count += 2
            for classical in (lower_classical, F(1)):
                for error_sign in (-1, 1):
                    shifted_response = classical / coupling**2 + error_sign * error_coefficient * coupling**2
                    assert classical / (2 * coupling**2) <= shifted_response <= 3 * classical / (2 * coupling**2)
                    assert lower_classical / (2 * shifted_response) <= coupling**2 <= F(3, 2) / shifted_response
                    assert abs(1 / coupling**2 - shifted_response / classical) <= F(3, 2) * error_coefficient / shifted_response
                    assert abs(coupling**2 - classical / shifted_response) <= F(9, 4) * error_coefficient / shifted_response**3
                    count += 4
    assert count == 10371
    return count


def periodic_walk_checks():
    """Complete signed ring powers versus independently lifted binomial sums.

    These are finite algebra controls, not physical Wilson lattices.
    Each nearest-neighbor step has coefficient one quarter. The temporal
    seam has sign minus, and every winding walk is kept.
    """
    count = 0
    for period in (9, 12, 15, 18):
        signed_counts = [0] * period
        signed_counts[0] = 1
        for length in range(2 * period + 3):
            lifted = 0
            for backward_steps in range(length + 1):
                displacement = length - 2 * backward_steps
                if displacement % period == 0:
                    winding = displacement // period
                    lifted += (-1 if winding % 2 else 1) * comb(length, backward_steps)
            assert signed_counts[0] == lifted
            count += 1
            cover = comb(length, length // 2) if length % 2 == 0 else 0
            if length < period:
                assert signed_counts[0] == cover
                count += 1
            if length == period:
                assert signed_counts[0] - cover == -2
                count += 1
            assert abs(F(signed_counts[0], 4**length)) <= F(1, 2**length)
            count += 1
            following = [0] * period
            for site, value in enumerate(signed_counts):
                for step in (-1, 1):
                    end = site + step
                    sign = -1 if end < 0 or end >= period else 1
                    following[end % period] += sign * value
            signed_counts = following
    return count


def uniform_norm_negative_control():
    # At period 12*index the one-link Taylor coefficient is (-1)^index/2.
    # Its norm is uniformly 1/2, but its second derivative alternates forever.
    count = 0
    for index in range(1, 65):
        coefficient = F((-1)**index, 2)
        following = F((-1)**(index + 1), 2)
        assert abs(coefficient) == F(1, 2)
        assert abs(2 * coefficient - 2 * following) == 2
        assert abs(2 * coefficient - 2 * following) > F(2, 2**(12 * index))
        count += 3
    return count


def main():
    source_count, inputs = source_checks()
    rational_count = rational_inverse_checks()
    walk_count = periodic_walk_checks()
    negative_count = uniform_norm_negative_control()
    proof = HERE / "volume_calibrated_inverse.md"
    proof_data = proof.read_bytes()
    receipt = {
        "input_commit": INPUT_COMMIT,
        "human_operator": "Li Botao",
        "checker_author": "ChatGPT GPT-6 Astra Pro /root/acceptance_audit",
        "review_type": "distinct internal AI arithmetic and scope review",
        "command": "python3 -I -B n1/research/joint60_20261211/wilson/check_volume_calibrated_inverse.py",
        "status": "passed",
        "assertions": {
            "immutable_source_hashes": source_count,
            "rational_inverse_inequalities": rational_count,
            "complete_signed_periodic_walks": walk_count,
            "uniform_norm_only_negative_control": negative_count,
            "total": source_count + rational_count + walk_count + negative_count,
        },
        "sources": inputs,
        "reviewed_proof": {
            "path": str(proof.relative_to(REPOSITORY)),
            "git_blob": git_blob(proof_data),
            "sha256": sha256(proof_data).hexdigest(),
        },
        "checker_sha256": sha256(Path(__file__).read_bytes()).hexdigest(),
        "scope": (
            "Finite exact rational inverse checks, complete signed walk controls, "
            "and seven immutable analytic input files. The walk and alternating "
            "coefficient controls are abstract finite controls, not evaluations "
            "of the physical gauge theory. No physical Haar integration, "
            "continuum construction or formal proof verification is performed. "
            "C16 remains partial and no new score is certified."
        ),
    }
    (HERE / "volume_calibrated_inverse_checks.json").write_text(
        json.dumps(receipt, indent=2, sort_keys=True) + "\n", encoding="utf-8"
    )
    print(json.dumps({"status": receipt["status"], "assertions": receipt["assertions"]}, sort_keys=True))


if __name__ == "__main__":
    main()
