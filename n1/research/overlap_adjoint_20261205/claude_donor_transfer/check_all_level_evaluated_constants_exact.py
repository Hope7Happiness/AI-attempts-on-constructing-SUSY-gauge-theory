#!/usr/bin/env python3
"""Exact rational/algebraic receipt for the evaluated overlap constants.

No sampled momentum, binary floating-point trigonometric function, or
old numerical certificate is used.  The companion proof establishes
the analytic inequalities to which these exact budgets are applied.
"""

from fractions import Fraction
from hashlib import sha1, sha256
from itertools import product
from math import factorial
from pathlib import Path
import json

import sympy as sp


HERE = Path(__file__).resolve().parent
CHECKS = []


def power(exponent):
    return Fraction(2 ** max(exponent, 0), 2 ** max(-exponent, 0))


def check(name, proposition):
    if not proposition:
        raise AssertionError(name)
    CHECKS.append(name)


def git_blob(data):
    return sha1(b"blob " + str(len(data)).encode() + b"\0" + data).hexdigest()


# Elementary inputs to W31's exact extended-domain Lemma G.
x = sp.symbols("x", real=True)
check(
    "pi_upper_integral_identity",
    sp.simplify(
        sp.integrate(x**4 * (1 - x)**4 / (1 + x*x), (x, 0, 1))
        - (sp.Rational(22, 7) - sp.pi)
    ) == 0,
)
check(
    "pi_lower_geometric_remainder",
    sp.expand(
        (1 + x*x) * sum((-1)**j * x**(2*j) for j in range(8))
        - (1 - x**16)
    ) == 0,
)
check(
    "pi_lower_integral_budget",
    4 * sum(Fraction((-1)**j, 2*j + 1) for j in range(8)) > 3,
)
check("sqrt3_lower_bound", Fraction(5, 3)**2 <= 3)
check(
    "u_star_rational_lower",
    (36 + 18*Fraction(5, 3)) / (49 * Fraction(22, 7)**2)
    == Fraction(33, 242),
)
check("u_star_one_eighth", Fraction(33, 242) > Fraction(1, 8))
check("cosh_1_30_below_two", 1 / (1 - Fraction(1, 30)**2) < 2)
check("cosh_1_30_minus_one", Fraction(1, 899) < Fraction(1, 800))
check("sinh_1_30_budget", Fraction(1, 30) * 2 == Fraction(1, 15))
check(
    "extended_h_error",
    Fraction(12, 800) + Fraction(6, 225) == Fraction(1, 24),
)
check("gamma_lower", 1 - Fraction(1, 24) - Fraction(32, 225) > Fraction(1, 2))
check("h_real_part_lower", 1 - Fraction(8, 24) == Fraction(2, 3))
check("kappa_upper", 2 + Fraction(128, 225) < 4)
check(
    "C_g_squared_upper",
    Fraction(4 * 4, 1) / (3**2 * Fraction(1, 2)**2 * Fraction(1, 8)) < 8**2,
)
check("C_beta_upper", Fraction(4 * 2, 1) / (3 * Fraction(1, 2)) < 8)
check("one_coordinate_alias_majorant", 4 + Fraction(64 * 16, 3) < power(9))
check("full_alias_remainder", 8 * (4 + Fraction(64 * 16, 3))**4 < power(39))

# Full regular numerator and denominator, with no alias omission.
check("primitive_complex_h_bound", 1 + 12*9 < power(8))
check("primitive_a_bound", power(8) * (power(4) + power(4)) == power(13))
check("regular_sigma_bound", power(5)**2 == power(10))
check(
    "regular_tilde_N_bound",
    power(26) + power(58) + power(88) < power(90),
)
check("regular_f_bound", power(10) + power(92) < power(93))
check("near_pole_sinc_lower", 1 - Fraction(1, 96) >= Fraction(1, 2))
check("near_pole_remainder", power(-50) * power(39) == power(-11))
check("near_pole_reverse_triangle", power(-8) - power(-11) >= power(-9))
check("near_pole_denominator", (power(-8) - power(-11))**2 >= power(-18))
check("away_pole_denominator", power(-50)**2 / 4 == power(-102))
check("real_cauchy_margin", Fraction(1, 40) < Fraction(3, 4))
check("imaginary_cauchy_margin", Fraction(2, 40) < Fraction(1, 10))
check("f_derivative_bound", 40 * power(93) < power(99))
check("f_complex_displacement", 4 * power(-210) * power(99) == power(-109))
check("f_complex_lower", power(-102) - power(-109) > power(-103))
check("regular_N_bound", power(18) + power(49) < power(50))
check("regular_vector_numerator", 4 * power(50) == power(52))
check(
    "full_spin_color_symbol_bound",
    4 * (power(93) + 2 * power(52)) * power(103) < power(204),
)
check("initial_cosh_budget", 1 / (1 - Fraction(1, 10)**2) == Fraction(100, 99))
initial_h_lower = 1 - 8 * (
    6 * Fraction(1, 99) * Fraction(100, 99) + 6 * Fraction(10, 99)**2
)
check("initial_h_exact_lower", initial_h_lower == Fraction(201, 9801))
check("initial_h_one_sixtyfourth", initial_h_lower > Fraction(1, 64))
check("initial_full_symbol_bound", 4 * (16 + 2 * 4) * 8 < power(12))

derivative_indices = [a for a in product(range(6), repeat=4) if sum(a) <= 5]
check("derivative_indices_count", len(derivative_indices) == 126)
check(
    "derivative_factorial_bound",
    max(
        factorial(a[0])*factorial(a[1])*factorial(a[2])*factorial(a[3])
        for a in derivative_indices
    ) == factorial(5) < power(7),
)
parseval_coefficient_sum = sum(
    factorial(5) // (
        factorial(5 - sum(a))
        * factorial(a[0])*factorial(a[1])*factorial(a[2])*factorial(a[3])
    )
    for a in derivative_indices
)
check("parseval_coefficient_sum", parseval_coefficient_sum == 3125 < power(12))
check("original_symbol_derivative_exponent", 204 + 5*211 + 7 == 1266)
check(
    "original_E_moment_squared",
    55**2 * 3125 * power(2*1266) < power(2*1280),
)

# Entire cell symbol and inverse strip.
check("free_inverse_upper", Fraction(702027, 256) < power(12))
check("complete_alias_Q_bound", 9 * power(5) < power(9))
check("whole_W_symbol", power(18)*power(204) + 1 + power(18) < power(223))
check("whole_X_symbol", (1 + power(223)*power(204))/2 < power(428))
check("X_derivative_exponent", 428 + 211 == 639)
check("X_complex_displacement", 4 * power(-700) * power(639) == power(-59))
check("X_neumann_factor", power(12) * power(-59) < Fraction(1, 2))
check("X_complex_inverse", power(12)/(1 - power(-47)) < power(13))
check(
    "analytic_cell_transform",
    1 / (1 - Fraction(8, 3) * power(-210)) < 2,
)
check("full_cell_dimension", 81 * 4 * 3 == 972 < power(10))
check("xws_cell_HS_exponent", 428 + 2 + 5 == 435)
check("inverse_cell_HS_exponent", 13 + 2 + 5 == 20)
check("xws_derivative_exponent", 435 + 5*211 + 7 == 1497)
check("inverse_derivative_exponent", 20 + 5*701 + 7 == 3532)
check("exact_offset_factor", 81**2 == 6561 < power(13))
check("xws_original_moment_exponent", 1497 + 12 + 13 == 1522 < 1536)
check("inverse_original_moment_exponent", 3532 + 12 + 13 == 3557 < 3584)
check(
    "xws_original_moment_squared",
    55**2 * 3125 * 6561**2 * power(2*1497) < power(2*1536),
)
check(
    "inverse_original_moment_squared",
    55**2 * 3125 * 6561**2 * power(2*3532) < power(2*3584),
)

# Original initial-level sign constant.
check("initial_kernel_complex_change", 8 * (Fraction(64, 63) - 1) == Fraction(8, 63))
check("initial_resolvent_neumann", 1 / (1 - Fraction(8, 63)) < 2)
check(
    "initial_coth_budget",
    (1 / (1 - Fraction(1, 128)**2)) * 128 < power(8),
)
check("initial_first_scalar_sum", 1 / (2 * Fraction(1, 128)**2) == power(13))
check("initial_first_kernel_moment", 8 * power(13) * power(8)**3 == power(40))
check("initial_sigma_y", 3 * power(40) < power(42))
check("initial_compact_integral", Fraction(44, 3) * power(42) < power(46))
check("initial_tail_integral", Fraction(24, 121*3) < 1)
check("initial_Sigma_s", power(46) + 1 < power(47))

# Original W30 curved-domain hypotheses and every retained error term.
check(
    "S1_full_factor_four",
    sp.expand((1 + x)**2 - 4*x - (x - 1)**2) == 0,
)
check("Pi_x_inverse_budget", 1536 + 3584 == 5120)
check("Pi_w_s_budget", 1536 + 1536 == 3072)
curvature = power(-7000)
plaquette = power(-7001)
check("original_field_to_commutator", 2 * plaquette == curvature)
check("original_initial_admissibility", plaquette < Fraction(1, 120))
check("initial_resolvent_gap", 1 - 30 * curvature >= Fraction(1, 2))
check("coarse_curvature_below_one", 9 * curvature <= 1)
check("input_rho_coefficient", 6 + Fraction(1, 4) < power(3))
check("coarse_rho_coefficient", 54 + Fraction(81, 4) < power(7))
check(
    "input_rho_at_endpoint",
    (6 * curvature + curvature**2 / 4) * power(2560)
    <= power(2563) * curvature < Fraction(1, 2),
)
check(
    "coarse_rho_at_endpoint",
    (54 * curvature + 81 * curvature**2 / 4) * power(2560)
    <= power(2567) * curvature < Fraction(1, 2),
)
gamma = 1 - Fraction(8, 3) * curvature + Fraction(222, 81) * curvature**2
check("original_gamma_domain", Fraction(1, 2) <= gamma <= 1)
check("original_gamma_error", 1 - gamma <= 3 * curvature)
check("initial_sign_error", 47 + 1 == 48 < 2563)
check("R1_budget", (3 + Fraction(9, 2))/9 <= 1)
check("C1_budget", 12 + 27 <= 64)
check("R2_budget", Fraction(16, 3) + 3 <= 16)
check("C2_budget", 7 + Fraction(9, 2) <= 16)
check("two_block_defects", 8 + 16 == 24 < power(5))
check(
    "whole_W_error_coefficient",
    15 + power(2567) + power(1285) <= power(2568),
)
check("whole_W_error_below_one", power(2568)*curvature < 1)
check(
    "whole_X_error_coefficient",
    (power(2568) + power(2564) + power(3072))/2 <= power(3072),
)
check(
    "whole_inverse_error_coefficient",
    power(5120) + power(3072 + 3584) <= power(6657),
)
check("whole_inverse_error_endpoint", power(6657)*curvature == power(-343))
check("whole_inverse_error_below_half", power(-343) < Fraction(1, 2))
check("whole_inverse_norm_exponent", 3584 + 1 == 3585)
check("whole_gap_exponent", 2 + 2*3584 == 7170)
check("full_spin_color_overlap_exponent", 3585 * 6 == 21510)
check("full_spin_color_determinant_exponent", 12 * 3585 == 2 * 21510)
check("full_gap_determinant_exponent", 7170 * 3 == 21510)
check("original_Hops_endpoint", power(3585) * power(-3585) == 1)

source_pins = {
    "along_levels_uniform.md": "3d893c5f06cc0274f81a954093c9cb7c2a6fd40c",
    "blocked_art_uniform_safe.md": "f674458857ff5be0d20a7c76f625d06a6b1251f0",
    "along_all_levels.md": "286938a502708f993d20dc648602611a379edec5",
    "blocked_involution_vs_art.md": "001cd742782f0429eda6f318cafb94013f284053",
    "fine_coarse_overlap.md": "1b539a40a85d8d5bb454d374f0840f19e37bf96d",
    "all_level_free_gap_exact.md": "ba69fc3013547a1284543a8664214bbc0e13a2f6",
    "all_level_free_second_moments_exact.md": "8a68fa94734bbe1a5acb31527b472bba634982c0",
}
source_receipt = {}
for filename, expected in source_pins.items():
    candidates = (HERE / "source_exact" / filename, HERE / filename)
    data = next(
        (
            candidate.read_bytes() for candidate in candidates
            if candidate.exists() and git_blob(candidate.read_bytes()) == expected
        ),
        None,
    )
    check("immutable_source_" + filename, data is not None)
    source_receipt[filename] = {
        "git_blob": git_blob(data),
        "sha256": sha256(data).hexdigest(),
        "bytes": len(data),
    }

proof = HERE / "all_level_evaluated_constants_exact.md"
proof_data = proof.read_bytes()
report = {
    "status": "passed",
    "exact_assertions": len(CHECKS),
    "checks": CHECKS,
    "source_commit": "0ae32e7b874cee486488de96dfae989af05de275",
    "source_files": source_receipt,
    "proof": {
        "filename": proof.name,
        "git_blob": git_blob(proof_data),
        "sha256": sha256(proof_data).hexdigest(),
    },
    "evaluated_constants": {
        "free_symbol_strip_width": "2^-210",
        "free_symbol_HS_upper": "2^204",
        "full_E_weighted_second_moment_upper": "2^1280",
        "free_inverse_strip_width": "2^-700",
        "free_inverse_strip_operator_norm_upper": "2^13",
        "x_w_s_weighted_row_and_column_upper": "2^1536",
        "inverse_weighted_row_and_column_upper": "2^3584",
        "initial_sign_Sigma_upper": "2^47",
        "original_coarse_plaquette_upper": "2^-7001",
        "original_inverse_norm_upper": "2^3585",
        "original_gap_upper": "sqrt(1-2^-7170)",
        "finite_volume_full_anchored_overlap_lower": "2^(-21510*|Lambda|)",
        "finite_volume_local_log_density_lower": "-21510*log(2)",
        "original_Hops_strict_operator_norm_domain": "||A||<2^-3585",
    },
    "scope": (
        "Exact rational inequalities, exponent accounting, elementary integral "
        "identities, and immutable source provenance. Analytic continuation, "
        "the full alias sums, and original operator comparisons are proved in "
        "the companion document; no sampled or floating-point input is used."
    ),
}
destination = HERE / "all_level_evaluated_constants_exact_checks.json"
destination.write_text(json.dumps(report, indent=2) + "\n")
print(json.dumps({
    "status": report["status"],
    "exact_assertions": report["exact_assertions"],
    "proof_git_blob": report["proof"]["git_blob"],
    "proof_sha256": report["proof"]["sha256"],
    "receipt": str(destination),
}, indent=2))
