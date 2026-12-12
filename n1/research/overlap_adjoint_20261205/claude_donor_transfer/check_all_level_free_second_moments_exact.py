#!/usr/bin/env python3
"""Exact algebraic checks accompanying the analytic uniform-moment proof.

These checks do not sample momenta and do not certify trigonometric
floating-point error bounds.  The analytic derivative majorants and
uniform convergence are proved in the companion Markdown document.
"""

from fractions import Fraction
from hashlib import sha1, sha256
from itertools import product
from math import comb, factorial
from pathlib import Path
import json

import sympy as sp


HERE = Path(__file__).resolve().parent
CHECKS = []


def check(name, proposition):
    if not proposition:
        raise AssertionError(name)
    CHECKS.append(name)


def git_blob(data):
    return sha1(b"blob " + str(len(data)).encode() + b"\0" + data).hexdigest()


for derivative in range(6):
    check(
        f"reciprocal_induction_order_{derivative}",
        sum(
            Fraction(1, 2**r * factorial(r))
            for r in range(1, derivative + 1)
        ) <= 1,
    )
    check(
        f"nonzero_weight_product_order_{derivative}",
        sum(
            comb(derivative, r) * factorial(r + 1) * 2**r
            for r in range(derivative + 1)
        ) <= 2**(derivative + 1) * factorial(derivative + 1),
    )
    check(
        f"zero_weight_reciprocal_order_{derivative}",
        2 * sum(
            Fraction(1, 4**r * factorial(r))
            for r in range(1, derivative + 1)
        ) <= 1,
    )
    check(
        f"zero_weight_product_order_{derivative}",
        2 * sum(
            Fraction(1, 4**r * factorial(r))
            for r in range(derivative + 1)
        ) <= 3,
    )
    check(
        f"common_weight_constant_order_{derivative}",
        2**(derivative + 3) <= 9 * 4**derivative,
    )

alias, radius = sp.symbols("alias radius", real=True)
check(
    "nonzero_alias_decay_factor",
    sp.expand(
        4 * (2 * alias - 1)**2 - (alias + 1)**2
        - 3 * (5 * alias - 1) * (alias - 1)
    ) == 0,
)
check(
    "summable_alias_majorant_telescopes",
    sp.factor(
        1 / (alias * (alias + 1)) - (1 / alias - 1 / (alias + 1))
    ) == 0,
)
check("four_coordinate_majorant", (1 + 2)**4 == 81)

# Preserve the complete dot products rather than expanding spinor matrices.
a, sigma, p_dot_rho, rho_squared, blocking = sp.symbols(
    "a sigma p_dot_rho rho_squared blocking"
)
numerator_squared = a*a*sigma + 2*a*sigma*p_dot_rho + sigma*sigma*rho_squared
regular_squared = a*a + 2*a*p_dot_rho + sigma*rho_squared
check(
    "full_remainder_regularization",
    sp.expand(numerator_squared - sigma * regular_squared) == 0,
)
denominator = sigma + blocking**2 * regular_squared
check(
    "full_overlap_scalar_identity",
    sp.expand(
        (sigma - blocking**2 * regular_squared)**2
        + 4 * blocking**2 * numerator_squared
        - denominator**2
    ) == 0,
)
check(
    "origin_denominator",
    denominator.subs({sigma: 0, a: 2, p_dot_rho: 0}) == 4 * blocking**2,
)

fourier = sp.symbols("fourier_1:5")
derivative_polynomial = 0
derivative_terms = 0
for alpha in product(range(6), repeat=4):
    degree = sum(alpha)
    if degree > 5:
        continue
    coefficient = factorial(5) // (
        factorial(5 - degree)
        * factorial(alpha[0]) * factorial(alpha[1])
        * factorial(alpha[2]) * factorial(alpha[3])
    )
    derivative_polynomial += coefficient * sp.prod(
        fourier[coordinate]**(2 * alpha[coordinate])
        for coordinate in range(4)
    )
    derivative_terms += 1
check("parseval_derivative_count", derivative_terms == 126)
check(
    "parseval_polynomial_identity",
    sp.expand(
        derivative_polynomial - (1 + sum(x*x for x in fourier))**5
    ) == 0,
)
check(
    "four_dimensional_lattice_shell",
    sp.expand(
        (2 * alias + 1)**4 - (2 * alias - 1)**4
        - (64 * alias**3 + 16 * alias)
    ) == 0,
)
check(
    "shell_upper_bound_positive_polynomial",
    sp.expand(
        80 * (1 + alias**2)**3 - alias**3 * (64 * alias**3 + 16 * alias)
    ) == 80 + 240 * alias**2 + 224 * alias**4 + 16 * alias**6,
)
check("lattice_sum_upper_bound", 1 + 80 * (1 + Fraction(1, 2)) == 121)
check(
    "weight_comparison_square",
    sp.expand(5 * (1 + radius**2) - (1 + 2 * radius)**2 - (radius - 2)**2)
    == 0,
)
check("fourier_constant", 55**2 == 25 * 121)

source_pins = {
    "blocked_art_safe.md": "f32c6afd4918e3c49d92a965203223659535f0d1",
    "blocked_art_uniform_safe.md": "f674458857ff5be0d20a7c76f625d06a6b1251f0",
    "along_levels_uniform.md": "3d893c5f06cc0274f81a954093c9cb7c2a6fd40c",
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
    observed = git_blob(data)
    source_receipt[filename] = {
        "git_blob": observed,
        "sha256": sha256(data).hexdigest(),
        "bytes": len(data),
    }

proof = HERE / "all_level_free_second_moments_exact.md"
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
    "scope": (
        "Exact finite algebraic identities and rational inequalities only. "
        "The accompanying analytic proof supplies uniform derivative bounds, "
        "the untruncated alias limit, and the Fourier moment theorem."
    ),
}
destination = HERE / "all_level_free_second_moments_exact_checks.json"
destination.write_text(json.dumps(report, indent=2) + "\n")
print(json.dumps({
    "status": report["status"],
    "exact_assertions": report["exact_assertions"],
    "proof_git_blob": report["proof"]["git_blob"],
    "receipt": str(destination),
}, indent=2))
