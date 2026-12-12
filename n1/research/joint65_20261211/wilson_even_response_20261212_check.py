"""Exact finite controls for the original-state mass-response inequality.

These finite matrices test the transfer-polynomial algebra. They are not a
replacement for the physical Wilson integral and do not test its continuum
curvature. No floating-point arithmetic or numerical eigensolver is used.
"""

from fractions import Fraction as F
from pathlib import Path
import hashlib
import json


ZERO = ((F(0), F(0)), (F(0), F(0)))
IDENTITY = ((F(1), F(0)), (F(0), F(1)))
counts = {}


def check(condition, group):
    if not condition:
        raise AssertionError(group)
    counts[group] = counts.get(group, 0) + 1


def matrix(a, b, c, d):
    return ((F(a), F(b)), (F(c), F(d)))


def add(a, b):
    return tuple(tuple(a[i][j] + b[i][j] for j in range(2)) for i in range(2))


def scale(a, c):
    return tuple(tuple(c * a[i][j] for j in range(2)) for i in range(2))


def subtract(a, b):
    return add(a, scale(b, -1))


def multiply(a, b):
    return tuple(
        tuple(sum(a[i][k] * b[k][j] for k in range(2)) for j in range(2))
        for i in range(2)
    )


def transpose(a):
    return tuple(tuple(a[j][i] for j in range(2)) for i in range(2))


def trace(a):
    return a[0][0] + a[1][1]


def determinant(a):
    return a[0][0] * a[1][1] - a[0][1] * a[1][0]


def inverse(a):
    return scale(matrix(a[1][1], -a[0][1], -a[1][0], a[0][0]), 1 / determinant(a))


def power(a, n):
    out = IDENTITY
    for _ in range(n):
        out = multiply(out, a)
    return out


def positive(a):
    return (
        a == transpose(a)
        and a[0][0] >= 0
        and a[1][1] >= 0
        and determinant(a) >= 0
    )


def sum_matrices(values):
    out = ZERO
    for value in values:
        out = add(out, value)
    return out


def polynomial_multiply(a, b):
    out = [ZERO] * (len(a) + len(b) - 1)
    for i, left in enumerate(a):
        for j, right in enumerate(b):
            out[i + j] = add(out[i + j], multiply(left, right))
    return out


def polynomial_power(a, n):
    out = [IDENTITY]
    for _ in range(n):
        out = polynomial_multiply(out, a)
    return out


def evaluate(a, x, order=0):
    return sum_matrices(
        scale(coefficient, F(degree**order) * x**degree)
        for degree, coefficient in enumerate(a)
    )


def norm_one_squared(a):
    """Exact identity for an arbitrary real two by two matrix."""
    return trace(multiply(transpose(a), a)) + 2 * abs(determinant(a))


families = [
    [
        matrix(1, 0, 0, 2),
        matrix(2, 1, 1, 1),
        matrix(1, -1, -1, 2),
        matrix(1, 2, 2, 4),
    ],
    [
        matrix(2, 1, 1, 2),
        matrix(1, -2, -2, 4),
        matrix(3, 1, 1, 1),
    ],
    [
        matrix(1, 0, 0, 0),
        matrix(1, 1, 1, 1),
        matrix(0, 0, 0, 2),
    ],
]

for coefficients in families:
    for coefficient in coefficients:
        check(positive(coefficient), "positive_operator_coefficients")
    check(
        any(
            multiply(a, b) != multiply(b, a)
            for a in coefficients
            for b in coefficients
        ),
        "genuinely_noncommuting_families",
    )
    for x in (F(1, 7), F(1, 3), F(2, 3), F(1), F(2), F(5)):
        t = evaluate(coefficients, x)
        first = evaluate(coefficients, x, 1)
        second = evaluate(coefficients, x, 2)
        check(determinant(t) > 0, "strict_transfer_positivity")
        check(
            positive(subtract(second, multiply(multiply(first, inverse(t)), first))),
            "exact_contact_schur_inequality",
        )
        for period in (2, 4, 6, 8, 10, 12):
            expanded = polynomial_power(coefficients, period)
            full = evaluate(expanded, x)
            derivative = evaluate(expanded, x, 1)
            second_derivative = evaluate(expanded, x, 2)
            check(full == power(t, period), "full_ordered_polynomial")

            ordered_first = sum_matrices(
                multiply(multiply(power(t, j), first), power(t, period - 1 - j))
                for j in range(period)
            )
            check(derivative == ordered_first, "ordered_first_product_rule")

            # Independently propagate two derivatives through each full factor.
            jet = (IDENTITY, ZERO, ZERO)
            for _ in range(period):
                value, dvalue, ddvalue = jet
                jet = (
                    multiply(value, t),
                    add(multiply(dvalue, t), multiply(value, first)),
                    add(
                        add(multiply(ddvalue, t), scale(multiply(dvalue, first), 2)),
                        multiply(value, second),
                    ),
                )
            check(second_derivative == jet[2], "ordered_second_product_rule")

            z = trace(full)
            dz = trace(derivative)
            ddz = trace(second_derivative)
            rho = scale(full, 1 / z)
            drho = subtract(scale(derivative, 1 / z), scale(full, dz / z**2))
            log_curvature = ddz / z - dz**2 / z**2

            check(trace(rho) == 1, "physical_normalizer_identity")
            check(trace(drho) == 0, "complete_connected_subtraction")
            check(drho == transpose(drho), "state_derivative_self_adjoint")
            check(
                norm_one_squared(drho) == 2 * trace(multiply(drho, drho)),
                "exact_traceless_norm",
            )
            check(log_curvature >= 0, "logarithmic_convexity")
            check(
                norm_one_squared(drho) <= log_curvature,
                "sharp_full_state_curvature_bound",
            )
            check(
                F(0) <= dz / z <= period * (len(coefficients) - 1),
                "finite_scalar_slope_interval",
            )
            # This scalar identity tests every distinct-slice term and its
            # same-slice contact without computing an inverse half power.
            rhs = period * trace(multiply(power(t, period - 1), second))
            rhs += period * sum(
                trace(
                    multiply(
                        multiply(multiply(power(t, j), first), power(t, period - 2 - j)),
                        first,
                    )
                )
                for j in range(period - 1)
            )
            check(rhs == ddz, "exact_second_trace_contact_identity")


# Midpoint and trapezoid controls with rational powers of a positive transfer.
# Taking transfer eigenvalues u^2 and v^2 keeps the half-step products rational.
for period in (2, 4, 6, 8, 10):
    for u, v in ((1, 2), (2, 3), (1, 4), (3, 3)):
        t = matrix(u * u, 0, 0, v * v)
        full = power(t, period)
        z = trace(full)
        rho = scale(full, 1 / z)
        for raw in (matrix(1, 2, 2, -1), matrix(0, 1, 1, 0), matrix(3, -1, -1, 2)):
            centered = subtract(raw, scale(IDENTITY, trace(multiply(rho, raw))))
            grid = [
                trace(
                    multiply(
                        multiply(multiply(power(t, k), centered), power(t, period - k)),
                        centered,
                    )
                ) / z
                for k in range(period + 1)
            ]
            check(all(value >= 0 for value in grid), "positive_connected_interpolation")
            check(grid[0] == grid[-1], "equal_interpolation_endpoints")
            for k in range(1, period, 2):
                check(2 * grid[k] <= grid[k - 1] + grid[k + 1], "exact_midpoint_convexity")
            check(
                2 * sum(grid[1:period:2]) <= sum(grid[:period]),
                "complete_midpoint_trapezoid_comparison",
            )
            for j in range(period // 2):
                left = matrix(u ** (2 * j + 1), 0, 0, v ** (2 * j + 1))
                right = matrix(
                    u ** (2 * period - 2 * j - 1),
                    0,
                    0,
                    v ** (2 * period - 2 * j - 1),
                )
                product = scale(multiply(multiply(left, centered), right), 1 / z)
                check(
                    norm_one_squared(product) <= grid[2 * j + 1],
                    "exact_schatten_cauchy_schwarz",
                )


for period in (2, 4, 6, 8, 10, 12):
    # T = diag(exp(tau), 1), at tau=0.
    drho = matrix(F(period, 4), 0, 0, -F(period, 4))
    check(
        norm_one_squared(drho) == F(period * period, 4),
        "sharp_constant_equality",
    )
    additive_curvature = F(period * (period - 2), 4)
    scalar_contact = F(period, 2)
    check(
        additive_curvature + scalar_contact == norm_one_squared(drho),
        "restored_scalar_contact",
    )
    check(
        norm_one_squared(drho) > additive_curvature,
        "rejected_contact_free_bound",
    )


root = Path(__file__).resolve().parent
proof = root / "wilson_even_response_20261212.md"


def blob(path):
    data = path.read_bytes()
    return hashlib.sha1(b"blob " + str(len(data)).encode() + b"\0" + data).hexdigest()


receipt = {
    "input_commit": "bd90f3b276f005664e51824c187ce37bf34cb9d9",
    "human_operator": "Li Botao",
    "author": "ChatGPT GPT-6 Astra Pro /root/wilson_mass_response",
    "arithmetic": "fractions.Fraction only",
    "checks_by_group": counts,
    "total_assertions": sum(counts.values()),
    "proof_blob": blob(proof),
    "checker_blob": blob(Path(__file__)),
    "result": "pass",
    "scope": "Finite exact transfer-polynomial identities and inequalities; no physical Haar integration, continuum curvature bound, or score change.",
    "inputs": [
        {
            "path": "n1/research/team_20261124/b08/mass_convexity.md",
            "blob": "fff2a65b9b06e07de6a0fae4e316beab04e764ea",
        },
        {
            "path": "n1/research/stage41_physical_20261125/mass/thermal_state_mass_response.md",
            "blob": "23fdfe029212e1ea07a638a82aeb67a2a63dc7e4",
        },
        {
            "path": "n1/research/november_majorana_transfer_20261201/wilson_signed_pressure_dec12.md",
            "blob": "893f67f7d8ca929e450324d9ac63a467876355fd",
        },
        {
            "path": "n1/research/shaoyang-verified-evidence-20261126/C14/c14_signed_mass_curvature_susceptibility.md",
            "blob": "ec5b43e002138210b8cece18e0f5eb494203df9d",
        },
        {
            "path": "n1/research/november_majorana_transfer_20261201/signed_pressure_dec12_inputs/Runs.lean",
            "blob": "b12a6b350499b95c4c2f7d7b79d8650ce16da347",
        },
    ],
}
(root / "wilson_even_response_20261212_receipt.json").write_text(
    json.dumps(receipt, indent=2, sort_keys=True) + "\n"
)
print(json.dumps({"result": receipt["result"], "assertions": receipt["total_assertions"], "groups": counts}, indent=2))
