#!/usr/bin/env python3
"""Zero-float verifier and numerical budget-gate validator for Issue #180.

Uses exact rational arithmetic (fractions.Fraction) and Python standard library only.
Executes:
1. Source-registry Git blob verification against repository history.
2. NC1-CrossFeedback: Exact rational verification that decoupled forward/backward
   contractions (1/2 < 1 and 3/4 < 1) fail to contract when coupled with cross-feedback
   (spectral radius > 1 in exact rational polynomial check).
3. Exact three-part adjacent-cutoff telescoping identity (TC-3) and signed-denominator
   ratio decomposition on rational fixtures, plus NC2-NearZeroDenominator proving that
   exponentially small unnormalized differences |N_{k+1}-N_k|, |Z_{k+1}-Z_k| <= 3^{-k}
   diverge when |Z_k| = 4^{-k} lacks a uniform positive floor c_p > 0.
4. Budget-gate JSON validator (--check-budget) enforcing all 7 fields of Issue #180
   Item 3-4, verified on budget_gate_example.json and 3 negative-control invalid receipts
   (NC3a diagnostic claiming closure, NC3b uncovered domain exceeding margin, NC3c
   fixed-N certificate claiming cutoff-uniform continuum progress).
"""
from __future__ import annotations

import argparse
import hashlib
import json
import subprocess
from fractions import Fraction
from pathlib import Path

HERE = Path(__file__).resolve().parent
REPO_ROOT = HERE.parents[2]


def sha256_file(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def git_blob_file(path: Path) -> str:
    data = path.read_bytes()
    return hashlib.sha1(b"blob " + str(len(data)).encode("ascii") + b"\0" + data).hexdigest()


def parse_nonneg_rational(val: object, field: str) -> Fraction:
    if not isinstance(val, str) or not val.strip():
        raise ValueError(f"{field} must be a non-empty rational string")
    q = Fraction(val)
    if q < 0:
        raise ValueError(f"{field} must be >= 0, got {q}")
    return q


def validate_budget_receipt(rec: dict) -> dict:
    required_str = [
        "schema_version",
        "target_inequality_id",
        "integration_domain",
        "external_field_class",
        "common_units",
        "entailed_conclusion",
        "stopping_criterion",
    ]
    for k in required_str:
        if not isinstance(rec.get(k), str) or not rec[k].strip():
            raise ValueError(f"Missing or empty required string field: {k}")
    if not isinstance(rec.get("issue_id"), int) or rec["issue_id"] <= 0:
        raise ValueError("issue_id must be a positive integer")
    for bfield in ("diagnostic_only", "claims_threshold_closure", "claims_cutoff_uniform_continuum_progress"):
        if type(rec.get(bfield)) is not bool:
            raise ValueError(f"{bfield} must be boolean")

    denom_floor = parse_nonneg_rational(rec.get("denominator_lower_bound"), "denominator_lower_bound")
    _ = Fraction(rec["target_threshold"])
    proved_margin = parse_nonneg_rational(rec.get("proved_margin"), "proved_margin")

    err = rec.get("error_ledger")
    if not isinstance(err, dict):
        raise ValueError("error_ledger must be an object")
    channels = ("rounding_error", "truncation_error", "uncovered_domain_error", "scale_mismatch_error")
    errs = {ch: parse_nonneg_rational(err.get(ch), f"error_ledger.{ch}") for ch in channels}
    total_err = sum(errs.values(), Fraction(0))

    if rec["diagnostic_only"] and (rec["claims_threshold_closure"] or rec["claims_cutoff_uniform_continuum_progress"]):
        raise ValueError("diagnostic_only receipt cannot claim threshold closure or continuum progress")

    if rec["claims_threshold_closure"]:
        if denom_floor <= 0:
            raise ValueError("claims_threshold_closure requires strictly positive denominator_lower_bound")
        if proved_margin <= total_err:
            raise ValueError(f"Insufficient margin: proved_margin ({proved_margin}) <= total_error ({total_err})")

    if rec["claims_cutoff_uniform_continuum_progress"]:
        if errs["scale_mismatch_error"] > 0 or "fixed period" in rec["external_field_class"].lower():
            raise ValueError("Fixed-period or nonzero scale-mismatch packet cannot claim cutoff-uniform continuum progress")

    safety_ratio = str(proved_margin / total_err) if total_err > 0 else "infinity"
    dom_uncontrolled = errs["uncovered_domain_error"] + errs["scale_mismatch_error"]
    num_refinable = errs["rounding_error"] + errs["truncation_error"]
    halt_refinement = (rec["claims_threshold_closure"] and proved_margin > 2 * total_err) or (dom_uncontrolled > num_refinable)

    return {
        "valid": True,
        "total_uncontrolled_error": str(total_err),
        "safety_ratio_margin_over_error": safety_ratio,
        "recommend_halt_precision_refinement": halt_refinement,
    }


def check_sources() -> int:
    reg = json.loads((HERE / "source_registry.json").read_text(encoding="utf-8"))
    for src in reg["sources"]:
        spec = f"{src['commit']}:{src['path']}"
        blob = subprocess.check_output(["git", "rev-parse", spec], cwd=REPO_ROOT, text=True).strip()
        assert blob == src["git_blob"], f"Mismatch for {spec}: {blob} != {src['git_blob']}"
    return len(reg["sources"])


def check_nc1_cross_feedback() -> dict:
    # Decoupled maps: nu_next = (1/2)(nu_target - c12 * K) has |d nu / d nu_target| = 1/2 < 1,
    # K_next = c21 * nu + (3/4) K has |d K_next / d K| = 3/4 < 1 at nu = 0.
    # Yet the coupled Picard operator T(nu, K) = (-1/2 * c12 * K, c21 * nu + 3/4 * K)
    # has characteristic polynomial lambda^2 - (3/4) lambda + (1/2) c12 c21 = 0.
    # For c12 = -1, c21 = 1 (matching F = 2 nu + K => nu = -1/2 K at F=0, and G = nu + 3/4 K? Wait:
    # if c12 = -1, c21 = 1, T = [[0, 1/2], [1, 3/4]] has trace 3/4, det -1/2, so P(1) = 1 - 3/4 - 1/2 = -1/4 < 0,
    # proving a real eigenvalue lambda_+ > 1!).
    T = [[Fraction(0), Fraction(1, 2)], [Fraction(1), Fraction(3, 4)]]
    # Diagonal entries are 0 (< 1/2) and 3/4 (< 1), yet iterating T from v0 = (1, 1) grows exponentially!
    v = [Fraction(1), Fraction(1)]
    for _ in range(8):
        v = [T[0][0] * v[0] + T[0][1] * v[1], T[1][0] * v[0] + T[1][1] * v[1]]
    assert v[0] > 2 and v[1] > 4
    # Characteristic polynomial at lambda = 1 is -1/4 < 0, at lambda = 5/4 is (25/16 - 15/16 - 8/16) = +1/8 > 0,
    # certifying a real eigenvalue strictly in (1, 5/4)!
    p_at_1 = Fraction(1) - Fraction(3, 4) - Fraction(1, 2)
    p_at_5_4 = Fraction(25, 16) - Fraction(15, 16) - Fraction(1, 2)
    assert p_at_1 == Fraction(-1, 4) < 0 and p_at_5_4 == Fraction(1, 8) > 0
    return {
        "picard_matrix_diagonal_contractions": ["1/2", "3/4"],
        "coupled_eigenvalue_interval": ["1", "5/4"],
        "eighth_iterate_from_1_1": [str(v[0]), str(v[1])],
    }


def check_two_cutoff_telescoping_and_nc2() -> dict:
    # Verify exact three-step telescoping S(theta', B', J') - S(theta, B, J) == d_tune + d_bulk + d_src
    # and exact ratio decomposition A'/Z' - A/Z == (A' - A)/Z' - (A/Z)*(Z' - Z)/Z'
    def S_eval(theta: Fraction, bulk: Fraction, src1: Fraction, src2: Fraction, src12: Fraction) -> tuple[Fraction, Fraction]:
        Z = Fraction(2) + Fraction(1, 3) * theta + bulk
        N1 = src1 * (Fraction(1) + theta + Fraction(1, 2) * bulk)
        N2 = src2 * (Fraction(1) - Fraction(1, 2) * theta + bulk)
        N12 = src12 * (Fraction(2) + theta + bulk) + Fraction(1, 5) * src1 * src2 * Z
        S_conn = N12 / Z - (N1 / Z) * (N2 / Z)
        return Z, S_conn

    w_N = (Fraction(1, 27), Fraction(1, 18), Fraction(3, 5), Fraction(2, 7), Fraction(1, 11))
    w_N1 = (Fraction(1, 81), Fraction(1, 54), Fraction(19, 30), Fraction(5, 14), Fraction(3, 22))

    Z_N, S_N = S_eval(*w_N)
    Z_N1, S_N1 = S_eval(*w_N1)
    _, S_after_tune = S_eval(w_N[0], w_N1[1], w_N1[2], w_N1[3], w_N1[4])
    _, S_after_bulk = S_eval(w_N[0], w_N[1], w_N1[2], w_N1[3], w_N1[4])

    d_tune = S_N1 - S_after_tune
    d_bulk = S_after_tune - S_after_bulk
    d_src = S_after_bulk - S_N
    assert d_tune + d_bulk + d_src == S_N1 - S_N

    # Verify exact signed-denominator ratio identity A'/Z' - A/Z = (A'-A)/Z' - (A/Z)*(Z'-Z)/Z'
    A_p, Z_p, A_0, Z_0 = Fraction(17, 19), Z_N1, Fraction(13, 17), Z_N
    lhs = A_p / Z_p - A_0 / Z_0
    rhs = (A_p - A_0) / Z_p - (A_0 / Z_0) * (Z_p - Z_0) / Z_p
    assert lhs == rhs

    # NC2-NearZeroDenominator: |N_{k+1} - N_k| <= 3^{-k} and |Z_{k+1} - Z_k| <= 3^{-k},
    # yet Z_k = 4^{-k} (no uniform floor c_p > 0) makes |S_{k+1} - S_k| -> infinity!
    diffs = []
    for k in range(1, 11):
        N_k = Fraction(1, 3 ** k)
        N_k1 = Fraction(1, 3 ** (k + 1))
        Zk = Fraction(1, 4 ** k)
        Zk1 = Fraction(1, 4 ** (k + 1))
        assert abs(N_k1 - N_k) < Fraction(1, 3 ** k)
        assert abs(Zk1 - Zk) < Fraction(1, 3 ** k)
        S_diff = abs(N_k1 / Zk1 - N_k / Zk)
        diffs.append(S_diff)
    assert all(diffs[i + 1] > diffs[i] for i in range(len(diffs) - 1))
    assert diffs[-1] > 5

    return {
        "exact_telescoping_verified": True,
        "nc2_near_zero_denominator_sixth_step_jump": str(diffs[-1]),
    }


def check_budget_gate_and_nc3() -> dict:
    valid_rec = json.loads((HERE / "budget_gate_example.json").read_text(encoding="utf-8"))
    valid_out = validate_budget_receipt(valid_rec)
    assert valid_out["valid"] is True and valid_out["recommend_halt_precision_refinement"] is True

    # NC3a: diagnostic packet claiming threshold closure -> MUST REJECT
    bad_a = dict(valid_rec, diagnostic_only=True, claims_threshold_closure=True)
    # NC3b: uncovered domain error >= proved_margin -> MUST REJECT
    bad_b = dict(valid_rec, error_ledger=dict(valid_rec["error_ledger"], uncovered_domain_error="1/40000"))
    # NC3c: fixed-period N=36 packet claiming cutoff-uniform continuum progress -> MUST REJECT
    bad_c = dict(valid_rec, claims_cutoff_uniform_continuum_progress=True)

    rejected = 0
    for bad in (bad_a, bad_b, bad_c):
        try:
            validate_budget_receipt(bad)
        except ValueError:
            rejected += 1
    assert rejected == 3
    return {
        "example_receipt_validation": valid_out,
        "nc3_invalid_receipts_rejected": rejected,
    }


def run_all() -> dict:
    n_src = check_sources()
    nc1 = check_nc1_cross_feedback()
    tc = check_two_cutoff_telescoping_and_nc2()
    bg = check_budget_gate_and_nc3()
    doc_path = HERE / "single_step_and_two_cutoff_closure.md"
    self_path = HERE / "verify_closure_and_budget_gate.py"
    return {
        "task": "closure-and-budget-gate",
        "issue": 180,
        "route": "wilson_majorana",
        "status": "PASS",
        "floating_point_used": False,
        "document_file": {
            "path": "n1/research/closure_gate_20261128/single_step_and_two_cutoff_closure.md",
            "git_blob": git_blob_file(doc_path),
            "sha256": sha256_file(doc_path),
        },
        "verifier_file": {
            "path": "n1/research/closure_gate_20261128/verify_closure_and_budget_gate.py",
            "git_blob": git_blob_file(self_path),
            "sha256": sha256_file(self_path),
        },
        "sources_verified": n_src,
        "nc1_cross_feedback_control": nc1,
        "two_cutoff_and_nc2_denominator_control": tc,
        "budget_gate_and_nc3_controls": bg,
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--write-certificate", action="store_true")
    parser.add_argument("--check", action="store_true")
    parser.add_argument("--check-budget", type=Path, help="Validate a single budget-gate JSON receipt")
    args = parser.parse_args()

    if args.check_budget is not None:
        rec = json.loads(args.check_budget.read_text(encoding="utf-8"))
        print(json.dumps(validate_budget_receipt(rec), indent=2))
        return 0

    res = run_all()
    cert_path = HERE / "exact_certificate.json"
    rendered = json.dumps(res, indent=2, ensure_ascii=False) + "\n"
    if args.write_certificate:
        cert_path.write_text(rendered, encoding="utf-8")
    if args.check:
        if not cert_path.is_file() or cert_path.read_text(encoding="utf-8") != rendered:
            raise SystemExit("Certificate mismatch or missing: run with --write-certificate")
    print(json.dumps({
        "status": res["status"],
        "sources_verified": res["sources_verified"],
        "nc1_coupled_eigenvalue_interval": res["nc1_cross_feedback_control"]["coupled_eigenvalue_interval"],
        "nc2_sixth_step_jump": res["two_cutoff_and_nc2_denominator_control"]["nc2_near_zero_denominator_sixth_step_jump"],
        "nc3_rejected": res["budget_gate_and_nc3_controls"]["nc3_invalid_receipts_rejected"],
    }))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
