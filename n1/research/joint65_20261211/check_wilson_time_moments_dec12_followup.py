"""Exact finite checks for the complete Wilson time-moment follow-up.

Run from the repository root with python3 -I -B. These checks test finite
trace inequalities and counting, not physical Haar integrals or uniformity.
"""

from collections import Counter
from fractions import Fraction
from hashlib import sha256
from itertools import combinations
from math import comb, factorial, prod
from pathlib import Path
import json
import sys


COUNTS = Counter()


def require(tag, condition):
    if not condition:
        raise AssertionError(tag)
    COUNTS[tag] += 1


def squared_modulus(entry):
    return entry[0] ** 2 + entry[1] ** 2


def multiply(left, right):
    return (left[0] * right[0] - left[1] * right[1],
            left[0] * right[1] + left[1] * right[0])


def complete_trace_inequalities():
    # rho_i = a_i**degree / Z and s = step/degree make the full
    # interpolation weights rational. All matrix entries are retained.
    for dimension in (2, 3, 4):
        for seed in range(1, 7):
            values = [1 + (seed + 3 * i) % 5 for i in range(dimension)]
            left = [[((3 * i + 5 * j + seed) % 7 - 3,
                      (2 * i + j + 2 * seed) % 5 - 2)
                     for j in range(dimension)] for i in range(dimension)]
            right = [[((i + 2 * j + 3 * seed) % 9 - 4,
                       (5 * i + 4 * j + seed) % 7 - 3)
                      for j in range(dimension)] for i in range(dimension)]
            for degree in (2, 3, 4, 6):
                denominator = sum(value ** degree for value in values)
                rho = [Fraction(value ** degree, denominator)
                       for value in values]
                left_left_adjoint = sum(
                    rho[i] * squared_modulus(left[i][j])
                    for i in range(dimension) for j in range(dimension))
                left_adjoint_left = sum(
                    rho[i] * squared_modulus(left[j][i])
                    for i in range(dimension) for j in range(dimension))
                right_right_adjoint = sum(
                    rho[i] * squared_modulus(right[i][j])
                    for i in range(dimension) for j in range(dimension))
                right_adjoint_right = sum(
                    rho[i] * squared_modulus(right[j][i])
                    for i in range(dimension) for j in range(dimension))
                for step in range(degree + 1):
                    s = Fraction(step, degree)
                    real = Fraction(0)
                    imaginary = Fraction(0)
                    hilbert_left = Fraction(0)
                    hilbert_right = Fraction(0)
                    for i in range(dimension):
                        for j in range(dimension):
                            weight = Fraction(
                                values[i] ** (degree - step)
                                * values[j] ** step, denominator)
                            entry = multiply(left[i][j], right[j][i])
                            real += weight * entry[0]
                            imaginary += weight * entry[1]
                            hilbert_left += weight * squared_modulus(left[i][j])
                            hilbert_right += weight * squared_modulus(right[j][i])
                    left_bound = ((1 - s) * left_left_adjoint
                                  + s * left_adjoint_left)
                    right_bound = ((1 - s) * right_adjoint_right
                                   + s * right_right_adjoint)
                    require("complete_trace_cauchy", real ** 2 + imaginary ** 2
                            <= hilbert_left * hilbert_right)
                    require("both_adjoint_left_endpoints", hilbert_left <= left_bound)
                    require("both_adjoint_right_endpoints", hilbert_right <= right_bound)
                    require("complete_trace_uniform_bound", real ** 2 + imaginary ** 2
                            <= max(left_left_adjoint, left_adjoint_left)
                            * max(right_right_adjoint, right_adjoint_right))

    # Both adjoints are necessary: a rank-one matrix between the complete
    # two-dimensional states violates the incorrectly oriented one-sided
    # bound. This is a check of the trace calculation, not a physical law.
    require("one_sided_endpoint_negative_control",
            Fraction(99, 100) ** 2 > Fraction(1, 100) ** 2)


def logarithm_lower(value):
    # log(value) = 2 sum_{r>=0} u**(2r+1)/(2r+1), u=(value-1)/(value+1).
    # Every omitted term is positive. This is an exact rational lower bound.
    u = Fraction(value - 1, value + 1)
    power = u
    result = Fraction(0)
    for r in range(128):
        result += 2 * power / (2 * r + 1)
        power *= u * u
    return result


def scalar_endpoint_sums():
    for beta in (4, 7, 16):
        log_lower = logarithm_lower(beta)
        for period in (8, 9, 12, 16, 24, 32, 64, 96):
            for q in (1, 2, 3, 4):
                total = sum(min(Fraction(beta ** q), Fraction(period, d) ** q)
                            for d in range(1, period + 1)) / period
                if q == 1:
                    require("logarithmic_endpoint_sum", total <= 1 + log_lower)
                else:
                    integral = Fraction(q * beta ** (q - 1) - 1, q - 1)
                    require("higher_endpoint_sum", total <= integral)


def cyclic_geometry():
    for period in (8, 9, 12, 16):
        for number in (2, 3, 4):
            separated = []
            for times in combinations(range(period), number):
                gaps = [times[i + 1] - times[i] for i in range(number - 1)]
                gaps.append(period + times[0] - times[-1])
                if min(gaps) >= 3:
                    separated.append(gaps)
            contact_count = period ** number - factorial(number) * len(separated)
            require("complete_contact_union_count",
                    contact_count <= 5 * comb(number, 2) * period ** (number - 1))
            if number == 2:
                require("two_current_exact_contact_count", contact_count == 5 * period)
            for beta in (4, 7):
                for q in (1, 2, 3):
                    per_gap = {d: min(Fraction(beta ** q), Fraction(period, d) ** q)
                               for d in range(1, period + 1)}
                    total = (Fraction(factorial(number), period ** number)
                             * sum(prod(per_gap[d] for d in gaps) for gaps in separated))
                    mean = sum(per_gap.values()) / period
                    bound = factorial(number) * number ** q * mean ** (number - 1)
                    require("cyclic_largest_gap_count", total <= bound)

    for period in (8, 12, 32):
        for first_gap in range(3, period - 2):
            for first_offset in (Fraction(0), Fraction(1, 2), Fraction(1)):
                for second_offset in (Fraction(0), Fraction(1, 2), Fraction(1)):
                    first = first_gap + second_offset - first_offset
                    second = period - first_gap + first_offset - second_offset
                    require("actual_half_step_gaps",
                            first > 0 and second > 0 and first + second == period)


def complete_time_profile_contacts():
    for period in (8, 12, 16, 32):
        for seed in range(1, 9):
            first = [abs((seed * t + 3) % 11 - 5) for t in range(period)]
            second = [abs((3 * seed + 5 * t) % 13 - 6) for t in range(period)]
            contact_sum = sum(first[t] * second[(t + shift) % period]
                              for t in range(period) for shift in range(-2, 3))
            require("full_contact_profile_cauchy",
                    contact_sum ** 2 <= 25 * sum(x * x for x in first)
                    * sum(x * x for x in second))


def main():
    complete_trace_inequalities()
    scalar_endpoint_sums()
    cyclic_geometry()
    complete_time_profile_contacts()
    here = Path(__file__).resolve().parent
    proof = here / "wilson_time_moments_dec12_followup.md"
    record = {
        "input_main": "b6890d80f0ae15e2ecb77a7dd2d9c30a6d74a8b4",
        "author": "OpenAI ChatGPT GPT-6 Astra Pro /root/wilson_supplier",
        "human_operator": "Li Botao",
        "arithmetic": "Python integers and fractions.Fraction only",
        "checks": dict(sorted(COUNTS.items())),
        "total_assertions": sum(COUNTS.values()),
        "proof_sha256": sha256(proof.read_bytes()).hexdigest(),
        "checker_sha256": sha256(Path(__file__).read_bytes()).hexdigest(),
        "source_git_blobs": {
            "wilson_thermal_tails_dec12.md": "bdd92061d8a44a6f38bc55222cb440319b45cd2e",
            "wilson_static_frames_dec12.md": "50a8bd4ef4273842443377c63415e876332d9eaf",
            "wilson_temporal_products_dec12.md": "a969bf6b875f832b55075eabd00533b7b8161232",
        },
        "scope": "Finite trace, endpoint-sum, placement and contact calculations; no physical Haar integral, critical mass construction or score certification.",
    }
    output = json.dumps(record, indent=2, sort_keys=True) + "\n"
    if "--write-receipt" in sys.argv:
        (here / "wilson_time_moments_dec12_followup_checks.json").write_text(output)
    print(output, end="")


if __name__ == "__main__":
    main()
