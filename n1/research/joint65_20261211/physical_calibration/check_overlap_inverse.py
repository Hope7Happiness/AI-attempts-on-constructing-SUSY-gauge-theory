#!/usr/bin/env python3
"""Exact finite arithmetic and immutable-source checks, not analytic proof."""
from __future__ import annotations

import argparse
from fractions import Fraction
import hashlib
import json
from pathlib import Path


def git_blob(data: bytes) -> str:
    return hashlib.sha1(b"blob " + str(len(data)).encode() + b"\0" + data).hexdigest()


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--source-root", type=Path, required=True,
                        help="Directory containing COMMIT/REPOSITORY_PATH source bytes")
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    here = Path(__file__).resolve().parent
    checks = []

    def require(label: str, condition: bool) -> None:
        if not condition:
            raise AssertionError(label)
        checks.append(label)

    source_manifest = json.loads((here / "source_manifest.json").read_text())
    for source in source_manifest["sources"]:
        source_bytes = (args.source_root / source["commit"] / source["path"]).read_bytes()
        require("source bytes: " + source["path"], len(source_bytes) == source["bytes"])
        require("source Git blob: " + source["path"], git_blob(source_bytes) == source["git_blob"])
        require("source SHA256: " + source["path"],
                hashlib.sha256(source_bytes).hexdigest() == source["sha256"])

    # The proof supplies the elementary analytic inequality e < 3.
    # These checks verify all subsequent integer/rational reductions.
    require("Haar denominator", 192 < 2**8)
    require("collar factor 24", 24 < 2**5)
    require("collar factor 960", 960 < 2**10)
    require("exponential collar comparison", 3**3 < 2**5)
    require("collar exponent", 5 + 5 + 3*10 == 40)
    require("Wilson exponential loss", Fraction(48, 2**44) < 1)
    require("radial and Haar exponent", 3*22 + 8 == 74)
    require("per-site pressure exponent", 180 + 3*74 + 6*40 + 2 == 644)
    require("minimum volume absorbs constant", 74 <= 4**4)
    require("extra log term", Fraction(3, 2)*4 <= 4**4)
    require("upper envelope rounding", 12 + Fraction(9, 2) <= 17)
    require("total secant envelope loss", 646 + 17 == 663)
    require("forward secant gain", Fraction(9, 2)*150 - 663 == 12)
    require("backward secant coefficient", 2*(Fraction(9, 2) + 663) == 1335)
    require("mean lower coefficient", Fraction(12, 6) == 2)
    require("mean upper coefficient", Fraction(1335, 6) == Fraction(445, 2))
    require("nonempty coupling window at minimum even period", 2**(152-150)-1 >= 1)
    require("running-window base", 1 + 2*160 < 2**(160-150))

    # This polynomial identity establishes induction for every N >= 160;
    # the finite checks below also include the nearby excluded periods.
    for n in [152, 154, 156, 158, 160, 162, 166, 180, 310, 312, 1000]:
        require(f"window monotonic step N={n}", 1 + 2*(n+1) <= 2*(1 + 2*n))
        require(f"pressure constant absorption N={n}", 74 <= n**4)
        require(f"pressure extra-log absorption N={n}", Fraction(3, 2)*n <= n**4)
        if n >= 160:
            require(f"running-window sufficient condition N={n}", 1 + 2*n <= 2**(n-150))

    # Exact target is log(2)/2^151, so its common positive log factor
    # cancels in every interval comparison below.
    require("target below uniform endpoint", Fraction(1, 2**151) < Fraction(1, 2**150-1))
    require("target period 308 fails the selected strict upper bound", not (445 < 2**8))
    require("target period 310 passes the selected strict upper bound", 445 < 2**10)
    require("target period 312 meets 3-divisibility", 312 % 6 == 0)
    lower = Fraction(2**152, 2**150-1) - 1
    upper = 445 * 2**150 - 1
    require("positive lower inverse", lower > 1)
    require("nonempty inverse interval", lower < upper)
    require("inverse upper endpoint inside period-310 window", upper < 2**160-1)
    require("lower endpoint exact simplification",
            lower == 3 + Fraction(4, 2**150-1))

    proof = here / "overlap_original_vacuum_inverse.md"
    proof_bytes = proof.read_bytes()
    report = {
        "passed": True,
        "exact_checks": len(checks),
        "source_files": len(source_manifest["sources"]),
        "checks": checks,
        "proof": {"path": proof.name, "bytes": len(proof_bytes),
                  "git_blob": git_blob(proof_bytes),
                  "sha256": hashlib.sha256(proof_bytes).hexdigest()},
        "limitations": [
            "No numerical gauge or Grassmann integration was run.",
            "No finite computation establishes pressure, strict monotonicity, compactness, or the volume-limit theorem.",
            "Those statements are proved analytically in the reviewed note.",
            "No all-depth, full-source, continuum, or score closure follows from this receipt."
        ],
    }
    rendered = json.dumps(report, indent=2) + "\n"
    if args.output:
        args.output.write_text(rendered)
    print(json.dumps({key: report[key] for key in ["passed", "exact_checks", "source_files", "proof"]}))


if __name__ == "__main__":
    main()
