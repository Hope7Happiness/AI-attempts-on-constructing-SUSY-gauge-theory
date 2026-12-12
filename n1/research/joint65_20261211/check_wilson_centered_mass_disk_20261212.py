"""Exact reconstruction of the published Wilson complex-disk diagnostics.

The comment specifies 2,000 matrix checks, but provides no original script
and does not list its three constant assertions individually. This checker
reconstructs those matrix checks and specifies three rational constant checks.
The full operator theorem is the written analytic proof, not these fixtures.
"""

import argparse
from collections import Counter
from fractions import Fraction
import hashlib
import json
from pathlib import Path


def identity(path):
    data = path.read_bytes()
    return {"git_blob": hashlib.sha1(b"blob " + str(len(data)).encode() + b"\0" + data).hexdigest(),
            "sha256": hashlib.sha256(data).hexdigest(), "bytes": len(data)}


def real_multiply(a, b):
    return (a[0]*b[0]+a[1]*b[2], a[0]*b[1]+a[1]*b[3],
            a[2]*b[0]+a[3]*b[2], a[2]*b[1]+a[3]*b[3])


def gaussian_add(a, b):
    return (a[0]+b[0], a[1]+b[1])


def gaussian_multiply(a, b):
    return (a[0]*b[0]-a[1]*b[1], a[0]*b[1]+a[1]*b[0])


def complex_multiply(a, b):
    return tuple(gaussian_add(gaussian_multiply(a[2*i], b[j]),
                              gaussian_multiply(a[2*i+1], b[2+j]))
                 for i in range(2) for j in range(2))


def coefficient(seed, degree):
    a = (7*seed+3*degree) % 13-6
    b = (5*seed+11*degree) % 17-8
    c = (13*seed+7*degree) % 19-9
    d = (3*seed+5*degree) % 11-5
    return (a*a+b*b, a*c+b*d, a*c+b*d, c*c+d*d)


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

    phase = ((1, 0), (0, 1), (-1, 0), (0, -1))
    noncommuting_fixtures = 0
    for seed in range(200):
        coefficients = [coefficient(seed, degree) for degree in range(7)]
        noncommuting_fixtures += any(
            real_multiply(a, b) != real_multiply(b, a)
            for i, a in enumerate(coefficients) for b in coefficients[i+1:])
        positive = tuple(sum(a[j] for a in coefficients) for j in range(4))
        complex_transfer = tuple(
            (sum(a[j]*phase[k % 4][0] for k, a in enumerate(coefficients)),
             sum(a[j]*phase[k % 4][1] for k, a in enumerate(coefficients)))
            for j in range(4))
        real_power = (1, 0, 0, 1)
        complex_power = ((1, 0), (0, 0), (0, 0), (1, 0))
        for power in range(1, 11):
            real_power = real_multiply(real_power, positive)
            complex_power = complex_multiply(complex_power, complex_transfer)
            if power % 2:
                continue
            real_trace = real_power[0]+real_power[3]
            complex_trace = gaussian_add(complex_power[0], complex_power[3])
            check("real_trace_nonnegative", real_trace >= 0)
            check("complex_trace_domination",
                  complex_trace[0]**2+complex_trace[1]**2 <= real_trace**2)

    # These are this reconstruction's three explicit constant checks.
    # The original comment did not specify its three assertions individually.
    check("outer_center_constant", Fraction(1, 4)+Fraction(1, 128) < Fraction(1, 2))
    check("zero_free_series_constant",
          2*Fraction(1, 4)**2/(1-Fraction(1, 4)) == Fraction(1, 6))
    check("inner_state_constants",
          Fraction(1, 16)+Fraction(1, 2048) < Fraction(1, 8)
          and Fraction(6, 5)/(1-Fraction(1, 8)) == Fraction(48, 35)
          and Fraction(48, 35) < 2)

    folder = Path(__file__).resolve().parent
    proof = folder/"wilson_centered_mass_disk_20261212.md"
    manifest_path = folder/"wilson_centered_mass_disk_20261212_sources.json"
    manifest = json.loads(manifest_path.read_text())
    body = manifest["original_comment"]["body"].encode("utf-8")
    check("source_comment_identity", len(body) == manifest["original_comment"]["body_bytes"]
          and hashlib.sha256(body).hexdigest() == manifest["original_comment"]["body_sha256"])
    verified = []
    if args.input_root is not None:
        for source in manifest["inputs"]:
            actual = identity(args.input_root/source["path"])
            check("immutable_input_identity", all(actual[k] == source[k]
                  for k in ("git_blob", "sha256", "bytes")))
            verified.append({"path": source["path"], **actual})

    result = {
        "schema_version": 1,
        "status": "passed",
        "reconstruction_author": "ChatGPT GPT-6 Astra Pro /root/review_open_prs",
        "original_proposal_author_label": "ChatGPT GPT-6.2",
        "original_executable_available": False,
        "diagnostic_assertions_passed": 2003,
        "matrix_assertions_passed": 2000,
        "reconstruction_constant_checks": 3,
        "provenance_assertions_passed": counts["source_comment_identity"]+counts["immutable_input_identity"],
        "total_named_assertions_passed": sum(counts.values()),
        "assertion_groups": dict(sorted(counts.items())),
        "fixtures": {"seeds": 200, "coefficient_matrices_per_seed": 7,
                     "coefficient_matrices": 1400, "matrix_size": [2, 2],
                     "powers": [2, 4, 6, 8, 10], "noncommuting_fixture_count": noncommuting_fixtures,
                     "phase": "exp(i*pi*j/2), represented by exact Gaussian integers",
                     "all_matrix_entries_retained": True},
        "proof": {"path": proof.name, **identity(proof)},
        "checker": {"path": Path(__file__).name, **identity(Path(__file__))},
        "source_manifest": {"path": manifest_path.name, **identity(manifest_path)},
        "source_comment_sha256": manifest["original_comment"]["body_sha256"],
        "inputs_verified_locally": args.input_root is not None,
        "verified_inputs": verified,
        "scope": "Exact reconstruction of specified matrix diagnostics plus documented rational constants and separately counted provenance checks. The full operator and real-input proofs supply the theorem.",
        "excluded_claims": ["No verbatim replay of the unavailable original script.",
                            "No physical Haar/Berezin integral evaluation or Lean compilation.",
                            "No scalar trace-polynomial coefficient positivity assumption.",
                            "No critical susceptibility, physical Ward root or full-scale closure.",
                            "No new score or grade."]}
    output = json.dumps(result, ensure_ascii=False, indent=2)+"\n"
    if args.output is None:
        print(output, end="")
    else:
        args.output.write_text(output)
        print("PASS", result["diagnostic_assertions_passed"], "diagnostic checks;",
              result["provenance_assertions_passed"], "provenance checks")


if __name__ == "__main__":
    main()
