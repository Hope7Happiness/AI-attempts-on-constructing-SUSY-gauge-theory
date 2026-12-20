"""Exact checks for the finite-colour thermal two-loop force, issue #305."""

from collections import Counter
from fractions import Fraction as F


hits = Counter()


def check(label, statement):
    assert statement, label
    hits[label] += 1


def polynomial_value(coefficients, value):
    return sum(coefficient * value**power
               for power, coefficient in enumerate(coefficients))


def bernoulli_reduction():
    # B_j coefficients in ascending powers on 0 <= x <= 1.
    bernoulli_1 = (F(-1, 2), F(1))
    bernoulli_2 = (F(1, 6), F(-1), F(1))
    bernoulli_3 = (F(0), F(1, 2), F(-3, 2), F(1))

    for denominator in range(2, 501):
        for numerator in range(denominator // 2 + 1):
            q = F(numerator, denominator)
            shifted = q + F(1, 2)

            d2 = F(1, 2) * (
                polynomial_value(bernoulli_2, q)
                - polynomial_value(bernoulli_2, shifted))
            d3_over_pi = F(2, 3) * (
                polynomial_value(bernoulli_3, q)
                - polynomial_value(bernoulli_3, shifted))
            # Source convention: B1(0)=0; for 0<q<=1/2, B1(q)=q-1/2.
            b1_over_pi_inverse = (F(0) if q == 0 else
                                  -F(1, 4) * polynomial_value(bernoulli_1, q))

            check("D2 reduction", d2 == F(1, 8) - q / 2)
            check("D3 reduction", d3_over_pi == -q * (2 * q - 1) / 2)
            if q == 0:
                check("B1 endpoint convention", b1_over_pi_inverse == 0)
                check("B1D3 endpoint product", b1_over_pi_inverse * d3_over_pi == 0)
            else:
                check("B1 interior reduction",
                      b1_over_pi_inverse == (F(1, 2) - q) / 4)

            d20 = F(1, 8)
            v2 = (d2 + d20)**2 - d20**2 + 4 * b1_over_pi_inverse * d3_over_pi
            expected_v2 = q**3 - F(3, 4) * q**2 + F(3, 64)
            check("two-loop polynomial", v2 == expected_v2)


def folded_proportionality():
    # Coefficients after center subtraction in u=1/2-q.
    one_loop_over_pi_squared = (F(1, 6), F(0), F(-2), F(8, 3))
    two_loop = (F(-1, 16), F(0), F(3, 4), F(-1))

    check("coefficient proportionality", all(
        two_loop[power] == -F(3, 8) * one_loop_over_pi_squared[power]
        for power in range(4)))

    derivative_1 = tuple((power + 1) * one_loop_over_pi_squared[power + 1]
                         for power in range(3))
    derivative_2 = tuple((power + 1) * two_loop[power + 1]
                         for power in range(3))
    check("one-loop derivative", derivative_1 == (F(0), F(-4), F(8)))
    check("two-loop derivative", derivative_2 == (F(0), F(3, 2), F(-3)))

    for denominator in range(2, 701):
        for numerator in range(denominator // 2 + 1):
            u = F(numerator, denominator)
            action_1 = polynomial_value(one_loop_over_pi_squared, u)
            action_2 = polynomial_value(two_loop, u)
            force_1 = 4 * u * (1 - 2 * u)
            force_2 = -F(3, 2) * u * (1 - 2 * u)

            check("action proportionality", action_2 == -F(3, 8) * action_1)
            check("force proportionality", force_2 == -F(3, 8) * force_1)
            check("one-loop action nonnegative", action_1 >= 0)
            check("one-loop favorable force", force_1 >= 0)

            # Rational surrogate c for 3*g_t^2/(8*pi^2), 0 <= c < 1/36.
            for c in (F(0), F(1, 1000), F(1, 100), F(1, 37)):
                check("two-loop favorable force", (1 - c) * force_1 >= 0)
                check("uniform force margin", (1 - c) * force_1 > F(35, 36) * force_1
                      or force_1 == 0)

    check("resonance action", polynomial_value(one_loop_over_pi_squared, F(0))
          == F(1, 6))
    check("center action", polynomial_value(one_loop_over_pi_squared, F(1, 2)) == 0)


def force_interface():
    kernel_bound = F(9, 40)
    # For favorable drift a >= 0 and arbitrary residual derivative b,
    # K*(-a-b)_+ <= (9/40)*(-b)_+.
    for denominator in range(1, 80):
        for drift_numerator in range(0, 80):
            favorable = F(drift_numerator, denominator)
            for residual_numerator in range(-80, 81):
                residual = F(residual_numerator, denominator)
                left = kernel_bound * max(F(0), -favorable - residual)
                right = kernel_bound * max(F(0), -residual)
                check("force negative-part inequality", left <= right)


if __name__ == "__main__":
    bernoulli_reduction()
    folded_proportionality()
    force_interface()
    print(dict(hits))
    print("PASS", sum(hits.values()), "exact checks")
