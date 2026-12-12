#!/usr/bin/env python3
"""Check the actual stress-bracket charge identity on the full 192-coordinate
thermal 2^4 fixture from the pinned original stress source. No field is removed."""
from pathlib import Path
import argparse
import hashlib
import importlib.util
import json

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]
SOURCE = ROOT / "n1/research/overlap_adjoint_20261205/check_covariant_translation_stress_dec09.py"
raw = SOURCE.read_bytes()
assert hashlib.sha1(b"blob " + str(len(raw)).encode() + b"\0" + raw).hexdigest() == "a1b0e0151513295ff27c69eb4472275a5906d2a1"
spec = importlib.util.spec_from_file_location("original_stress_source_dec09", SOURCE)
original = importlib.util.module_from_spec(spec)
spec.loader.exec_module(original)
s = original.s
checks = []


def check(value, label):
    if not value:
        raise AssertionError(label)
    checks.append(label)


def equal(a, b):
    difference = s.SparseMatrix(a - b).applyfunc(s.expand)
    return difference == s.SparseMatrix(difference.rows, difference.cols, {})


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    h, hops, differences = original.build_physical_matrices()
    charge = s.SparseMatrix(s.kronecker_product(s.eye(16), original.charge, s.eye(3)))
    chir = s.SparseMatrix(s.kronecker_product(s.eye(16), original.chir, s.eye(3)))
    charge_chir = charge * chir
    check(h.rows == 192 and len(original.bonds) == 64,
          "all_original_coordinates_and_links")
    check(equal(charge_chir.T, -charge_chir), "charge_chir_is_skew")
    check(equal(h.T * charge_chir, charge_chir * h),
          "complete_kernel_charge_transpose")
    for e in original.bonds:
        check(equal(hops[e].T * charge_chir, -charge_chir * hops[e]),
              "each_original_hop_difference_transpose:" + repr(e))
    for nu in range(4):
        check(equal(differences[nu].T * charge_chir,
                    -charge_chir * differences[nu]),
              "full_covariant_difference_transpose:" + str(nu))
        for e in original.bonds:
            x, mu = e
            y = original.move(x, mu)
            transported = original.clean(original.links[e] *
                              original.field[y, nu, mu] * original.links[e].H)
            tangent = original.field[x, nu, mu] - transported
            derivative = original.link_mark(e, tangent)
            check(equal(derivative.T * charge_chir, charge_chir * derivative),
                  "actual_curvature_link_mark_transpose:" + repr((nu, e)))
            bracket = (hops[e] * differences[nu] +
                       differences[nu] * hops[e]) / 2 - derivative / 4
            check(equal(bracket.T * charge_chir, charge_chir * bracket),
                  "complete_actual_stress_bracket_transpose:" + repr((nu, e)))
    result = {
        "status": "passed",
        "assertions": len(checks),
        "physical_fixture": "All 192 original spin/color/site coordinates and all "
                            "64 links on the original thermal 2^4 lattice; all four "
                            "directions; three noncommuting rational SU(2) link values.",
        "source_git_blob": "a1b0e0151513295ff27c69eb4472275a5906d2a1",
        "checks": checks,
        "scope": "Exact matrix transpose audit only. No physical continuum or "
                 "analytic norm conclusion is inferred from the finite fixture."
    }
    if args.output:
        args.output.write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps({k: v for k, v in result.items() if k != "checks"}, indent=2))


if __name__ == "__main__":
    main()

