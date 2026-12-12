#!/usr/bin/env python3
"""Exact scalar and provenance checks for the full complex-link tube.
The analytic continuation and operator estimates are proved in the note.
No sampled field, floating-point calculation, or source truncation is used.
"""

from fractions import Fraction
from hashlib import sha1, sha256
from pathlib import Path
import argparse
import json

HERE = Path(__file__).resolve().parent
CHECKS = []
parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument(
    "--donor-source-dir", type=Path,
    help="Pinned donor checkout root, or directory containing Lens.lean and Tag.lean",
)
args = parser.parse_args()

def power(exponent):
    return Fraction(2**max(exponent, 0), 2**max(-exponent, 0))

def check(name, statement):
    if not statement:
        raise AssertionError(name)
    CHECKS.append(name)

def git_blob(data):
    return sha1(b"blob " + str(len(data)).encode() + b"\0" + data).hexdigest()

eta = power(-210)
rho = power(-8500)
e = power(-7000)

check("strip_input", eta == Fraction(1, 2**210))
check("coth_small_argument", 1/(1-(eta/4)**2) < 2)
check("zeroth_scalar_exponential_sum", 8/eta == power(213))
check("first_scalar_exponential_sum", 8/eta**2 == power(423))
check("full_exponential_first_moment",
      power(204)*4*power(423)*power(213)**3 == power(1268) < power(1280))
check("full_tube_inside_halfstrip", rho < eta/2)
check("coarse_tube_inside_halfstrip", 8*rho < eta/2)
check("path_coarse_amplification",
      (1+rho)**3-1 == 3*rho+3*rho*rho+rho**3 <= 7*rho < 8*rho)
check("initial_full_hop_variation", 8*rho <= power(1280)*rho)
check("coarse_sign_input_exponent", 1280+3 == 1283)

check("initial_real_admissibility", power(-7001) < Fraction(1, 120))
check("initial_real_gap", 1-30*e >= Fraction(1, 2))
check("coarse_real_sign_safety", power(2567)*e < Fraction(1, 2))
check("fine_sign_input_small", power(1280)*rho < power(-10))
check("coarse_sign_input_small", power(1283)*rho < power(-10))
check("slack_perturbation_factor", (32+power(-10))/256 < 1)
check("slack_common_margin", 1-power(-9)+power(-10) == 1-power(-10))
check("polarity_geometric_sum", 1/(1-(1-power(-10))) == power(10))
check("polarity_geometric_derivative_sum",
      1/(1-(1-power(-10)))**2 == power(20))
check("full_polarity_difference", power(10)/16+power(20) < power(21))
check("fine_polarity_exponent", 1280+21 == 1301)
check("coarse_polarity_exponent", 1283+21 == 1304)
check("fine_complex_involution_norm", 1+power(1301)*rho <= 2)
check("coarse_complex_involution_norm", 1+power(1304)*rho <= 2)

check("full_center_path_variation", (1+rho)**4-1 <= 15*rho)
check("complete_cell_Cauchy_factor", Fraction(81, 9**2) == 1)
check("unnormalized_Q_norm", 1+15*rho <= 2)
check("Gram_variation", 30*rho+225*rho*rho <= 45*rho)
check("Gram_branch_domain", 3*e+45*rho < Fraction(1, 2))
check("Gram_inversehalf_geometric_norm", 1/(1-Fraction(1, 2)) == 2)
check("Gram_inversehalf_Lipschitz", 1/(1-Fraction(1, 2))**2 == 4)
check("Gram_inversehalf_variation", 4*45 == 180)
check("normalized_Q_variation", 2*15+180 == 210 < 2**8)
check("both_complex_Q_factor", (1+power(8)*rho)**2 <= 2)
check("full_W_difference", 2*power(1304)+6*power(8) <= power(1306))
check("full_X_difference", power(1306)+power(1301)/2 <= power(1307))
check("evaluated_X_difference", power(1307)*rho == power(-7193))

gap_square = power(-7170)
check("real_gap_square_range", 0 < gap_square < 1)
check("real_defect_margin", (1-gap_square/2)**2 >= 1-gap_square)
check("real_defect_exponent", gap_square/2 == power(-7171))
check("complete_tube_defect_margin",
      1-power(-7171)+power(-7193) <= 1-power(-7172) < 1)
check("full_complex_inverse_Neumann_factor",
      power(3585)*power(-7193) == power(-3608) < Fraction(1, 2))
check("full_complex_inverse_norm",
      power(3585)/(1-power(-3608)) <= power(3586))
check("full_original_source_factors", 3+3586 == 3589)
check("full_original_source_norm_domain",
      power(3589)*power(-3590) == Fraction(1, 2))

source_pins = {
    "shop_inputs.md": "702c4a357e063353c57ee7f4bc1b8eb57e514b17",
    "centre_anchored_block.md": "598dca75ef51013c556072d94912ce19cb919814",
    "blocked_art_centre_block.md": "a3712087c7557a6b353ded95e2d135195222bd24",
    "adjoint_gap_slack_locality.md": "e6c844c9636ae12d749a2652b044ad3333c57c9b",
    "blocked_art_safe_certified.md": "2426c84c885fe623500586c09fffe455febb58cd",
    "fine_coarse_overlap.md": "1b539a40a85d8d5bb454d374f0840f19e37bf96d",
    "all_level_evaluated_constants_exact.md": "816210cdf16e5e9bb1e5354a81910ccc835db410",
    "Lens.lean": "69083f010e29ce3e954bf3bd0a579d8a6cfeaf8a",
    "Tag.lean": "c26046e436af8f19f1133603ec655b2ceb478573",
}
source_receipt = {}
for filename, expected in source_pins.items():
    if filename in {"Lens.lean", "Tag.lean"}:
        candidates = []
        if args.donor_source_dir is not None:
            candidates.extend((
                args.donor_source_dir / "YM" / "CF" / "Tulip" / filename,
                args.donor_source_dir / filename,
            ))
        candidates.append(HERE / "complex_link_tube_inputs" / filename)
    else:
        candidates = (
            HERE / filename,
            HERE / "source_exact" / filename,
            HERE / "complex_link_tube_inputs" / filename,
        )
    data = next(
        (p.read_bytes() for p in candidates
         if p.exists() and git_blob(p.read_bytes()) == expected),
        None,
    )
    check("immutable_source_"+filename, data is not None)
    source_receipt[filename] = {
        "git_blob": git_blob(data),
        "sha256": sha256(data).hexdigest(),
        "bytes": len(data),
    }

proof = HERE / "all_level_complex_link_tube_exact.md"
data = proof.read_bytes()
report = {
    "status": "passed",
    "exact_assertions": len(CHECKS),
    "checks": CHECKS,
    "route_source_commit": "0ae32e7b874cee486488de96dfae989af05de275",
    "donor_source_commit": "986dd35e0c0c930b90b0cd5886fb066ff7126be0",
    "source_files": source_receipt,
    "proof": {
        "filename": proof.name,
        "git_blob": git_blob(data),
        "sha256": sha256(data).hexdigest(),
    },
    "evaluated_constants": {
        "actual_real_guard": "max_P||1-V_P||<=2^-7001",
        "full_independent_matrix_tube_radius": "2^-8500",
        "exponential_first_E_moment_upper": "2^1280",
        "full_interface_defect_upper": "1-2^-7172",
        "complex_inverse_upper": "2^3586",
        "sufficient_complete_source_norm": "sup||A||<=2^-3590",
        "resulting_sourced_operator_norm_upper": "1/2",
    },
    "scope": (
        "Exact rational inequalities and immutable source pins. The analytic "
        "operator theorem is on the full independent-matrix tube about the "
        "evaluated guard, not the larger older real base. No H1 polymer norm "
        "or source-integrated induction is certified by these finite checks."
    ),
}
destination = HERE / "all_level_complex_link_tube_exact_checks.json"
destination.write_text(json.dumps(report, indent=2)+"\n")
print(json.dumps({
    "status": report["status"],
    "exact_assertions": report["exact_assertions"],
    "proof_git_blob": report["proof"]["git_blob"],
    "proof_sha256": report["proof"]["sha256"],
    "receipt": str(destination),
}, indent=2))
