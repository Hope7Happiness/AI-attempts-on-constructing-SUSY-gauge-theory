"""Exact constants for the complete Ward complement in original current units.

The analytic proof supplies regulator uniformity. This checker certifies its
rational inequalities and, when requested, exact local copies of pinned inputs.
It does not compute an interacting integral, retained sign, or Ward root.
"""

import argparse
from collections import Counter
from fractions import Fraction
import hashlib
import json
from pathlib import Path


def file_identity(path):
    data = path.read_bytes()
    header = b"blob " + str(len(data)).encode("ascii") + b"\0"
    return {
        "git_blob": hashlib.sha1(header + data).hexdigest(),
        "sha256": hashlib.sha256(data).hexdigest(),
        "bytes": len(data),
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input-root", type=Path)
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    counts = Counter()

    def check(group, condition):
        if not condition:
            raise AssertionError(group)
        counts[group] += 1

    # Preserve the sharp N-independent factor from the full two-history bound.
    a = Fraction(1, 2592)
    b = 4 - a
    exponent = 6 * (Fraction(3, 4) / b**2
                    + Fraction(45, 32) / (b**4 * (1 - 3 / b)))
    check("sharp_tail_constant", 0 < exponent < 128)
    rational_factor = (((4 + a)**2 + 4) / b**2)**3
    rational_factor *= (1 - exponent / 128)**(-128)
    rational_factor *= ((1 + a) / (1 - a))**6
    # Raising to the tenth power removes the only square root, 3^(9/2).
    check("sharp_tail_constant",
          rational_factor**10 * 3**45 < Fraction(36**20, 2**16))
    check("sharp_tail_constant", 36**2 < 2**11)
    check("sharp_tail_constant", rational_factor**10 * 3**45 < 2**110)
    check("sharp_tail_constant", (2 * 2304 / a)**2 < 2**48)

    # Original complete Pfaffian upper bound and full-current propagation.
    check("vacuum_and_current_floor", (4 + a)**2 + 4 < 21)
    check("vacuum_and_current_floor", 1 + 6 + Fraction(6**2, 2) > 21)
    check("vacuum_and_current_floor", 7 - a > 1)
    check("vacuum_and_current_floor", Fraction(4, 3 * 4 * 3) == Fraction(1, 9))
    check("vacuum_and_current_floor", 2 * 2**30 == 2**31)
    check("vacuum_and_current_floor", 2048 * 2**32 == 2**43)
    check("vacuum_and_current_floor", 18 + 3 * 3 + 6 == 33)
    check("vacuum_and_current_floor", 2**43 + 2**31 + 33 < 2**44)

    # Retain the unpadded arcs and square the actual c_2 lower bound.
    check("original_normalization_powers",
          (Fraction(1, 3) + Fraction(2, 3), -2 - 2) == (1, -4))
    check("original_normalization_powers", 6 + 2 * 3 == 12)
    check("original_normalization_powers", 2 * 2**44 == 2**45)

    # The derivative bound proves the threshold for every larger real log N.
    check("uniform_logarithmic_threshold", 1 + 4 * 2**52 < 2**55)
    check("uniform_logarithmic_threshold", 2**52 - 56 * 2**45 - 11 > 0)
    check("uniform_logarithmic_threshold",
          1 - Fraction(2**47, 1 + 4 * 2**52) > Fraction(127, 128))
    check("uniform_logarithmic_threshold", 2**48 == 16**12)
    check("uniform_logarithmic_threshold", 36 > 16)
    check("uniform_logarithmic_threshold", 36**4 > 48)

    folder = Path(__file__).resolve().parent
    proof = folder / "wilson_current_relative_tail_20261212.md"
    source_file = folder / "wilson_current_relative_tail_20261212_sources.json"
    source_document = json.loads(source_file.read_text(encoding="utf-8"))
    verified_inputs = []
    if args.input_root is not None:
        for record in source_document["inputs"]:
            actual = file_identity(args.input_root / record["path"])
            check("immutable_input_identity", all(
                actual[key] == record[key] for key in ("git_blob", "sha256", "bytes")))
            verified_inputs.append({"path": record["path"], **actual})

    result = {
        "schema_version": 1,
        "status": "passed",
        "assertions_passed": sum(counts.values()),
        "assertion_groups": dict(sorted(counts.items())),
        "proof": {"path": proof.name, **file_identity(proof)},
        "checker": {"path": Path(__file__).name, **file_identity(Path(__file__))},
        "source_manifest": {"path": source_file.name, **file_identity(source_file)},
        "inputs_verified_locally": args.input_root is not None,
        "verified_inputs": verified_inputs,
        "derived_constants": {
            "current_floor_exponent": 2**44,
            "squared_current_reciprocal_exponent": 2**45,
            "sharp_tail_prefactor_power_of_N": 6,
            "current_relative_prefactor_power_of_N": 12,
            "minimum_log_N": 2**52,
            "threshold_margin_lower_bound": 2**52 - 56 * 2**45 - 11,
            "threshold_derivative_coefficient_lower_bound": {
                "numerator": 127, "denominator": 128},
        },
        "scope": "Exact rational constants and optional input identities; the written proof establishes all-cutoff uniformity and the eventual N^(-N^4/2) current-relative tail.",
        "excluded_claims": [
            "No evaluation of the original interacting Haar/Berezin integral.",
            "No retained numerator sign, nonzero Ward determinant, critical mass, or N-scaled mass residual.",
            "No field or source deletion, no new grade, and no relabeling of open-PR source availability.",
        ],
    }
    output = json.dumps(result, ensure_ascii=False, indent=2) + "\n"
    if args.output is None:
        print(output, end="")
    else:
        args.output.write_text(output, encoding="utf-8")
        print("PASS", result["assertions_passed"], "exact assertions;", args.output.name)


if __name__ == "__main__":
    main()
