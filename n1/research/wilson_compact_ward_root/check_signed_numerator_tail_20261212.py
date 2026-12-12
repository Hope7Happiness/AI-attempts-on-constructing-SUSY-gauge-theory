"""Exact constants for the existing PR298 full signed Ward tail theorem.

Original proof/arithmetic: Li Botao and OpenAI Codex, PR298 at
5b280a7522d09b9f39f7d65ea749d594f52a1c53. Focused replay and additional
determinant identities: GPT-6 Astra Pro /root/wilson_mass_response.
No interacting Haar integral or physical numerator sign is evaluated.
"""

import argparse
from collections import Counter
from fractions import Fraction
import hashlib
from itertools import product
import json
from math import comb
from pathlib import Path


def identities():
    counts = Counter()

    def check(condition, group):
        if not condition:
            raise AssertionError(group)
        counts[group] += 1

    a = Fraction(1, 2592)
    b = 4 - a
    exponent = 6 * (3 / (4 * b**2) + 45 / (32 * b**4 * (1 - 3 / b)))
    check(0 < exponent < 128, "rational_tail_margin")
    exponential_upper = (1 - exponent / 128) ** (-128)
    # The irrational 3^(9/2) is eliminated by the tenth power.
    factor = (((4 + a)**2 + 4) / b**2)**3 * exponential_upper
    factor *= ((1 + a) / (1 - a))**6 / 36**2
    check(factor**10 * 3**45 < Fraction(1, 2**16), "rational_tail_margin")

    check((2 * 2304 / a)**2 < 2**48, "all_cutoff_prefactor")
    # Coefficients of N^4-60N-480 in powers of N-36. Positivity proves
    # this polynomial is positive for every real N>=36, not only fixtures.
    coefficients = [comb(4, k) * 36**(4-k) for k in range(5)]
    coefficients[0] -= 60 * 36 + 480
    coefficients[1] -= 60
    check(coefficients == [1676976, 186564, 7776, 144, 1], "all_cutoff_prefactor")
    check(all(value > 0 for value in coefficients), "all_cutoff_prefactor")
    check(Fraction(1, 10) - Fraction(8, 5) == -Fraction(3, 2), "all_cutoff_prefactor")
    check(Fraction(3, 2) * 36**4 == 2519424, "first_required_cutoff")
    check(16 * 12**2 == 2304, "complete_row_constant")

    # Exact closed spatial walks for the full flat symbol, lengths <=4.
    # At N>=36 these cannot wind. No physical field integration is replaced.
    steps = [(1, 0, 0), (-1, 0, 0), (0, 1, 0),
             (0, -1, 0), (0, 0, 1), (0, 0, -1)]
    expected = [Fraction(1), Fraction(0), Fraction(3, 2),
                Fraction(0), Fraction(45, 8)]
    walks = []
    for length in range(5):
        closed = sum(all(sum(step[axis] for step in walk) == 0
                         for axis in range(3))
                     for walk in product(steps, repeat=length))
        walks.append(closed)
        check(Fraction(closed, 2**length) == expected[length], "flat_spatial_moments")
    check(3 * Fraction(3, 8) + 18 * Fraction(1, 2)**2 == Fraction(45, 8),
          "flat_spatial_moments")

    # Algebra of two independently integrated columns; these arbitrary
    # scalars are not claimed as sampled physical Ward rows.
    for s1, s2, t1, t2 in product(range(-3, 4), repeat=4):
        S1, S2, T1, T2 = 2*s1 + 1, 3*s2 - 1, 5*t1 + 2, 7*t2 - 2
        full = s2*t1 - s1*t2
        retained = S2*T1 - S1*T2
        difference = ((s2-S2)*t1 + S2*(t1-T1)
                      - (s1-S1)*t2 - S1*(t2-T2))
        check(full-retained == difference, "complete_determinant_telescoping")

    return dict(sorted(counts.items())), walks, coefficients


def file_hashes(path):
    data = path.read_bytes()
    git_blob = hashlib.sha1(b"blob " + str(len(data)).encode() + b"\0" + data).hexdigest()
    return {"name": path.name, "bytes": len(data), "git_blob": git_blob,
            "sha256": hashlib.sha256(data).hexdigest()}


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    counts, walks, coefficients = identities()
    this = Path(__file__).resolve()
    receipt = {
        "schema_version": 1,
        "result": "PASS",
        "kind": "finite_exact_arithmetic",
        "scientific_input": "19e99ef91ceb4c2da27f43aa6b0e724a0cf89a09",
        "original_proof_commit": "5b280a7522d09b9f39f7d65ea749d594f52a1c53",
        "original_proof_blob": "27e3cebade3350c1ed2adcc3332fa256d20f313c",
        "original_checker_blob": "beac55ab1edfcb8fa7a19c8fb43ac682c427a3cf",
        "original_author": "OpenAI Codex; precise model version unrecorded",
        "operator": "Li Botao",
        "focused_replay_author": "GPT-6 Astra Pro /root/wilson_mass_response",
        "groups": counts,
        "assertions": sum(counts.values()),
        "closed_walk_counts_lengths_zero_through_four": walks,
        "all_cutoff_prefactor_polynomial_coefficients": coefficients,
        "proof": file_hashes(this.with_name("signed_numerator_tail_20261212.md")),
        "checker": file_hashes(this),
        "scope": "Constants and finite identities only; no interacting integral, numerator sign, mass root or physical residual limit."
    }
    output = json.dumps(receipt, ensure_ascii=False, indent=2) + "\n"
    if args.output:
        args.output.write_text(output, encoding="utf-8")
    print(output, end="")


if __name__ == "__main__":
    main()
