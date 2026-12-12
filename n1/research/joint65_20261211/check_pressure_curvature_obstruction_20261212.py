#!/usr/bin/env python3
"""Separate exact checks of the full three-state pressure obstruction.

Original construction: ChatGPT GPT-6.2, Issue #270 comment 7653402322.
Maintained checker: ChatGPT GPT-6 Astra Pro; human operator Li Botao.
This does not replay the original author's reported 3,945 JS assertions.
All arithmetic used for mathematical checks is integer or Fraction arithmetic.
No numerical check proves the analytic interval bound or a physical theorem.
"""

from collections import Counter
from fractions import Fraction
from hashlib import sha1, sha256
import json
from math import comb
from pathlib import Path


def run_mathematical_checks():
    counts = Counter()

    def check(condition, group):
        if not condition:
            raise AssertionError(group)
        counts[group] += 1

    spatial_extents = (2, 3, 4, 8)
    thermal_extents = (2, 4, 6)
    exponential_values = (Fraction(1, 2), Fraction(1), Fraction(2))
    state_cases = 0
    moment_cases = 0
    trace_ratio_cases = 0

    for V_s in spatial_extents:
        d = 6 * V_s
        # Every transfer-coefficient matrix is diagonal and nonnegative.
        # The binomial entry is strictly positive at each allowed degree.
        transfer_coefficients = [comb(d, degree) for degree in range(d + 1)]
        check(all(value > 0 for value in transfer_coefficients),
              "transfer_binomial_coefficients")
        for N_t in thermal_extents:
            M = d * N_t
            V = V_s * N_t
            moment_cases += 1
            coefficients = [comb(M, degree) for degree in range(M + 1)]
            moments = tuple(
                sum(degree ** order * coefficient
                    for degree, coefficient in enumerate(coefficients))
                for order in range(3)
            )
            # Direct binomial sums, independently of the derivative formula.
            check(moments[0] == 2 ** M, "binomial_moments")
            check(moments[1] == M * 2 ** (M - 1), "binomial_moments")
            check(moments[2] == M * (M + 1) * 2 ** (M - 2),
                  "binomial_moments")

            for l in range(1, d // 2 + 1):
                state_cases += 1
                K = l * N_t
                check(0 <= d // 2 - l <= d
                      and 0 <= d // 2 + l <= d,
                      "transfer_degree_range")
                check(M == 6 * V and K % N_t == 0 and N_t % 2 == 0,
                      "volume_and_thermal_degree")
                # Preserve three thermal weights and their two derivatives.
                weights = (moments[0], 2 ** M, 2 ** M)
                first = (moments[1],
                         (M // 2 + K) * weights[1],
                         (M // 2 - K) * weights[2])
                second = (moments[2],
                          (M // 2 + K) ** 2 * weights[1],
                          (M // 2 - K) ** 2 * weights[2])
                Z = sum(weights)
                Z_first = sum(first)
                Z_second = sum(second)
                check(len(weights) == 3 and len(first) == 3
                      and len(second) == 3 and all(value > 0 for value in weights),
                      "complete_positive_state")
                check(Z == 3 * 2 ** M, "full_trace_at_center")
                check(2 * Z_first == M * Z, "first_trace_derivative")
                check(12 * (Z_second * Z - Z_first ** 2)
                      == (M + 8 * K ** 2) * Z ** 2,
                      "second_trace_derivative")
                rho_first = tuple(
                    Fraction(derivative * Z - weight * Z_first, Z ** 2)
                    for weight, derivative in zip(weights, first)
                )
                check(rho_first == (Fraction(0), Fraction(K, 3), Fraction(-K, 3)),
                      "complete_state_derivative")
                check(sum(rho_first) == 0, "state_trace_derivative")
                check(sum(abs(value) for value in rho_first) ** 2
                      == Fraction(4 * K ** 2, 9),
                      "squared_trace_norm")

                # e^tau is rational here. These are exact polynomial
                # evaluations, not floating-point evaluations of hyperbolics.
                for exponential in exponential_values:
                    trace_ratio_cases += 1
                    Z_ref = sum(coefficient * exponential ** degree
                                for degree, coefficient in enumerate(coefficients))
                    Z = (Z_ref
                         + 2 ** M * exponential ** (M // 2 + K)
                         + 2 ** M * exponential ** (M // 2 - K))
                    cosh_half_to_M = Fraction(
                        (1 + exponential) ** M,
                        2 ** M * exponential ** (M // 2),
                    )
                    twice_cosh_K = exponential ** K + exponential ** (-K)
                    check(Z / Z_ref == 1 + twice_cosh_K / cosh_half_to_M,
                          "full_trace_ratio")

    # Exact rational constants used in the analytic proof.
    check(Fraction(64, 49) < 2, "analytic_rational_constants")
    check(1 + Fraction(5, 3) + Fraction(5, 3) ** 2 / 2
          == Fraction(73, 18) > 3, "analytic_rational_constants")

    epsilon_spatial_extents = (2, 3, 4, 8, 16, 32)
    epsilon_thermal_extents = (2, 4, 10)
    square_roots = (Fraction(1), Fraction(1, 2), Fraction(1, 3),
                    Fraction(2, 3), Fraction(3, 4), Fraction(1, 4))
    epsilon_cases = 0
    excluded_epsilon_cases = 0
    for V_s in epsilon_spatial_extents:
        d = 6 * V_s
        for N_t in epsilon_thermal_extents:
            M = d * N_t
            V = V_s * N_t
            for sqrt_epsilon in square_roots:
                epsilon = sqrt_epsilon ** 2
                if not (0 < epsilon <= 1 and d * sqrt_epsilon >= 8
                        and M * epsilon >= 4):
                    excluded_epsilon_cases += 1
                    continue
                epsilon_cases += 1
                l = (d * sqrt_epsilon / 4).__floor__()
                K = l * N_t
                check(4 * l <= d * sqrt_epsilon < 4 * (l + 1),
                      "floor_choice")
                check(1 <= l <= d // 2, "epsilon_degree_range")
                check(d * sqrt_epsilon / 8 <= l, "floor_lower_bound")
                check(l <= d * sqrt_epsilon / 4, "floor_upper_bound")
                check(M * sqrt_epsilon / 8 <= K, "thermal_lower_bound")
                check(K <= M * sqrt_epsilon / 4, "thermal_upper_bound")
                check(K % N_t == 0, "epsilon_thermal_multiple")
                check(6 * (Fraction(5, 3 * M) + epsilon / 4)
                      <= 4 * epsilon, "pressure_rational_majorant")
                curvature = Fraction(M, 12) + Fraction(2 * K ** 2, 3)
                squared_norm = Fraction(4 * K ** 2, 9)
                check(curvature >= M ** 2 * epsilon / 96,
                      "curvature_lower_bound")
                check(squared_norm >= M ** 2 * epsilon / 144,
                      "state_lower_bound")
                check(curvature / V >= M * epsilon / 16,
                      "curvature_per_volume")
                check(squared_norm / V >= M * epsilon / 24,
                      "state_per_volume")

    return {
        "result": "PASS",
        "arithmetic": "integer and exact rational",
        "assertions": sum(counts.values()),
        "assertions_by_group": dict(sorted(counts.items())),
        "fixtures": {
            "trace": {
                "V_s": list(spatial_extents),
                "N_t": list(thermal_extents),
                "l": "every integer from 1 through 3 V_s",
                "exp_tau": [str(value) for value in exponential_values],
                "binomial_moment_cases": moment_cases,
                "complete_state_cases": state_cases,
                "rational_trace_ratio_cases": trace_ratio_cases,
            },
            "epsilon": {
                "V_s": list(epsilon_spatial_extents),
                "N_t": list(epsilon_thermal_extents),
                "sqrt_epsilon": [str(value) for value in square_roots],
                "filter": "0 < epsilon <= 1; d sqrt(epsilon) >= 8; M epsilon >= 4",
                "admitted_cases": epsilon_cases,
                "excluded_cases": excluded_epsilon_cases,
            },
        },
    }


def git_blob(data):
    return sha1(b"blob " + str(len(data)).encode("ascii") + b"\0" + data).hexdigest()


def verify_provenance(result):
    directory = Path(__file__).resolve().parent
    provenance = json.loads(
        (directory / "pressure_curvature_obstruction_20261212_provenance.json")
        .read_text(encoding="utf-8")
    )
    body = provenance["original_comment"]["body_utf8"].encode("utf-8")
    source = provenance["original_comment"]
    if (len(body) != source["utf8_bytes"]
            or sha256(body).hexdigest() != source["sha256"]
            or git_blob(body) != source["git_blob"]):
        raise AssertionError("original comment byte integrity")
    if (source["id"] != 7653402322
            or source["author_model"] != "ChatGPT GPT-6.2"
            or source["author_reported_checks"]["assertions"] != 3945
            or source["author_reported_checks"]["replayed"] is not False):
        raise AssertionError("original author and non-replay attribution")
    for record in provenance["maintained_files"]:
        data = (directory / record["name"]).read_bytes()
        if (len(data) != record["utf8_bytes"]
                or sha256(data).hexdigest() != record["sha256"]
                or git_blob(data) != record["git_blob"]):
            raise AssertionError("maintained file byte integrity: " + record["name"])
    if provenance["independent_checks"]["mathematical_result"] != result:
        raise AssertionError("independent mathematical receipt")
    return {
        "result": "PASS",
        "exact_original_comment_utf8_bytes": len(body),
        "maintained_files_verified": len(provenance["maintained_files"]),
        "original_3945_JS_assertions": "author-reported; not replayed",
        "independent_mathematical_receipt": "exact match",
    }


def main():
    result = run_mathematical_checks()
    print(json.dumps({
        "mathematical_checks": result,
        "provenance_checks": verify_provenance(result),
        "scope": (
            "Finite exact identities for the complete auxiliary three-state model. "
            "The analytic interval inequality is proved in the note. "
            "No original Wilson-law counterexample, physical source-map theorem, "
            "continuum estimate, or scientific score is asserted."
        ),
    }, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
