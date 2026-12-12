#!/usr/bin/env python3
"""Exact integer-exponent and provenance checks for the polymer supplier.

The analytic support and operator arguments are in the accompanying proof.
This script never constructs an integer of the form 2**(2**7200).
"""
from fractions import Fraction
from hashlib import sha1, sha256
from pathlib import Path
import json

HERE = Path(__file__).resolve().parent
CHECKS = []

def power(exponent):
    return Fraction(2**max(exponent, 0), 2**max(-exponent, 0))

def check(name, statement):
    if not statement:
        raise AssertionError(name)
    CHECKS.append(name)

def git_blob(data):
    return sha1(b"blob " + str(len(data)).encode() + b"\0" + data).hexdigest()

rho, a_art, eta = power(-8500), power(-212), power(-210)
check("whole_coarse_radius_fits_art_weight", a_art+8*rho <= eta/2)
check("initial_exponential_majorant", 2*a_art <= Fraction(1,2) and 8*rho <= 1)
check("initial_complete_on_site_and_eight_hops", 6*2+48*2*2 == 204 < 2**1100)
check("four_dimensional_full_alias_weight", 204+4*213 == 1056)
check("full_spin_color_R1_factor", 6*2*power(1056) < power(1060) <= power(1100))
check("full_slack_polymer_budget", 2+power(2*1100-8) <= power(2200))

# First application of original Lemma B: compare logarithmic exponents.
first = dict(a=-212, kappa=2200, r_gap=-10, w=25, L=252, d=-1120)
check("first_radius_exponent", 25+252 == 277)
check("first_ball_budget", 4*(277+2) == 1116)
check("first_smaller_rate", -1120 <= -212-1)
check("first_weighted_ball_budget", -1120+1116 == -4)
check("first_ball_exponential_upper", 1/(1-power(-4)) < 2)
check("first_tail_exponent", -212+252 == 40 and 2200-2**40 <= -12)
check("first_truncated_operator_gap", 1-power(-10)+power(-12) <= 1-power(-11))
check("first_near_prefactor", 12*2*power(1116) <= power(1121))
check("first_power_gap_product", 25-11 == 14)
check("first_near_term", 1121-2**14 <= -3)
check("first_far_decay_exponent", -212-1+252 == 39)
check("first_far_term", 25+2200*2**25-2**39 <= -3)
check("first_complete_q", Fraction(1,8)+Fraction(1,8) == Fraction(1,4))
check("first_complete_Q", power(1121)+Fraction(1,8) <= power(1122))
check("first_residue_sum_exponent", 25+1122 == 1147)
check("first_complete_series", 2+Fraction(4,3)*(Fraction(1,4)+power(1147)) <= power(1151))
check("full_sign_polymer_exponent", 1100+1151-4 == 2247)
check("full_sign_rounding", power(2247) < power(2300))
check("both_original_P_bounds", (2+power(2247))/2 <= power(2247))

a_f=power(-1127)
check("all_cell_sites", 3**4 == 81)
check("all_cell_spin_color_columns", 81*4*3 == 972)
check("all_coarse_spin_color_rows", 4*3 == 12)
check("coarse_support_weight_conversion", 81*a_f <= power(-1120))
check("cell_weight_exponential_upper", 1/(1-81*a_f) <= 2)
check("complete_Q_row_majorant", 2*972 == 1944)
check("complete_Q_column_majorant", 2*12 == 24)
check("both_full_Q_polymer_norms", max(1944,24)*2 == 3888 < 2**12)
check("whole_coarse_lifted_involution_exponent", 12+2300+12 == 2324)
check("full_chirality_and_complement_cost", power(2324)+2*2+2*power(24) <= power(2325))
check("fine_rate_is_smaller", -1127 <= -1120)
check("full_interface_polymer_product_exponent", 2325+2300 == 4625)
check("full_interface_H1_budget", (2+power(4625))/2 <= power(4625) <= power(4700))

# Second application: do not form kappa**w, only its integer exponent.
second = dict(a=-1127, kappa=4700, r_gap=-7172, w=7200, L=8400, d=-62416)
check("second_radius_exponent", 7200+8400 == 15600)
check("second_ball_budget", 4*(15600+2) == 62408)
check("second_smaller_rate", -62416 <= -1127-1)
check("second_weighted_ball_budget", -62416+62408 == -8)
check("second_ball_exponential_upper", 1/(1-power(-8)) < 2)
check("second_tail_decay_exponent", -1127+8400 == 7273)
check("second_tail_smallness", 4700-2**7273 <= -7173)
check("second_truncated_operator_gap", 1-power(-7172)+power(-7173) == 1-power(-7173))
check("second_near_prefactor", 12*2*power(62408) <= power(62413))
check("second_power_gap_product", 7200-7173 == 27)
check("second_near_term", 62413-2**27 <= -3)
check("second_far_decay_exponent", -1127-1+8400 == 7272)
check("second_far_term", 7200+4700*2**7200-2**7272 <= -3)
check("second_complete_q", Fraction(1,8)+Fraction(1,8) == Fraction(1,4))
check("second_complete_Q", power(62413)+Fraction(1,8) <= power(62414))
check("second_residue_sum_exponent", 7200+62414 == 69614)
check("second_complete_series", 2+Fraction(4,3)*(Fraction(1,4)+power(69614)) <= power(70000))
check("complete_half_logarithm_budget", power(70000)/2 == power(69999))

check("local_potential_rate", -62416-1 == -62417)
check("shell_polynomial_coefficient_sum", 1+76+230+76+1 == 384)
check("shell_denominator_margin", 0 < power(-62417) <= 1)
check("shell_majorant_integer_factor", 384*2**4 == 6144 < 2**13)
check("shell_majorant_exponent", 13+4*62417 == 249681)
check("full_trace_factor", Fraction(4*3,2) == 6)
check("local_potential_complete_bound", 6*power(249681)*power(70000) <= power(319684))
check("full_derivative_radius_factor", -(-8500) == 8500)

source_pins={
 "shop_inputs.md":"702c4a357e063353c57ee7f4bc1b8eb57e514b17",
 "fine_coarse_overlap.md":"1b539a40a85d8d5bb454d374f0840f19e37bf96d",
 "centre_anchored_block.md":"598dca75ef51013c556072d94912ce19cb919814",
 "blocked_art_centre_block.md":"a3712087c7557a6b353ded95e2d135195222bd24",
 "all_level_evaluated_constants_exact.md":"816210cdf16e5e9bb1e5354a81910ccc835db410",
 "all_level_complex_link_tube_exact.md":"39b8b77a3fb4b2320bfddb5720c1f2ca22af16e1",
}
sources={}
for filename,expected in source_pins.items():
 candidates=(HERE/filename,HERE/"source_exact"/filename,HERE/"complex_link_tube_inputs"/filename)
 data=next((p.read_bytes() for p in candidates
            if p.exists() and git_blob(p.read_bytes())==expected),None)
 check("immutable_source_"+filename,data is not None)
 sources[filename]=dict(git_blob=git_blob(data),sha256=sha256(data).hexdigest(),bytes=len(data))

proof=HERE/"all_level_restricted_polymer_exact.md"
data=proof.read_bytes()
report={
 "status":"passed","exact_assertions":len(CHECKS),"checks":CHECKS,
 "source_files":sources,
 "proof":dict(filename=proof.name,git_blob=git_blob(data),sha256=sha256(data).hexdigest()),
 "first_regrouping_exponents":first,"second_regrouping_exponents":second,
 "evaluated_constants":{
  "restricted_real_guard":"max_P||1-V_P||<=2^-7001",
  "full_independent_matrix_tube_radius":"2^-8500",
  "H1_polymer_rate":"2^-1127","H1_polymer_norm_upper":"2^4700",
  "inverse_polymer_rate":"2^-62416","inverse_polymer_norm_upper":"2^70000",
  "half_logarithm_polymer_norm_upper":"2^69999",
  "local_potential_rate":"2^-62417","local_potential_norm_upper":"2^319684",
 },
 "scope":(
  "Exact scalar exponent arithmetic and immutable input provenance. "
  "The analytical support, covariance, holomorphy, and full-series claims "
  "require the accompanying proof and independent review. "
  "No H3 physical-source norm or integrated C15 propagation is inferred."
 ),
}
out=HERE/"all_level_restricted_polymer_exact_checks.json"
out.write_text(json.dumps(report,indent=2)+"\n")
print(json.dumps(dict(status=report["status"],exact_assertions=len(CHECKS),
 proof_git_blob=report["proof"]["git_blob"],proof_sha256=report["proof"]["sha256"],
 receipt=str(out)),indent=2))
