"""Exact checks for the thermal one-loop angular-force identity, issue #305."""

from collections import Counter
from fractions import Fraction as F


hits = Counter()


def check(label, statement):
    assert statement, label
    hits[label] += 1


def winding_cancellation():
    for n in range(1, 10001):
        coefficient = (-1) ** n - 1
        check("even cancellation", coefficient == (0 if n % 2 == 0 else -2))

    # (1-2^-4) zeta(4) = (15/16)(pi^4/90) = pi^4/96.
    check("odd zeta coefficient", (F(15, 16) * F(1, 90)) == F(1, 96))


def fourier_polynomial():
    # Coefficients of sum_{n odd} cos(nx)/n^4 in powers of x,
    # with pi carried symbolically: pi^4/96-pi^2*x^2/16+pi*x^3/24.
    # Subtracting 1/16 times the all-mode polynomial at 2x cancels x^4.
    all_mode = (F(1, 90), F(0), F(-1, 12), F(1, 12), F(-1, 48))
    even_mode = tuple(F(1, 16) * all_mode[k] * 2**k for k in range(5))
    odd_mode = tuple(all_mode[k] - even_mode[k] for k in range(5))
    check("odd Fourier polynomial", odd_mode == (
        F(1, 96), F(0), F(-1, 16), F(1, 24), F(0)))

    # Delta S_1/pi^2 in the folded variable u.
    action = (F(1, 6), F(0), F(-2), F(8, 3))
    derivative = tuple((k + 1) * action[k + 1] for k in range(3))
    check("action derivative", derivative == (F(0), F(-4), F(8)))
    check("resonance action", action[0] == F(1, 6))
    check("center action", sum(action[k] * F(1, 2) ** k for k in range(4)) == 0)

    for denominator in range(2, 401):
        for numerator in range(denominator // 2 + 1):
            u = F(numerator, denominator)
            drift = 4 * u * (1 - 2 * u)
            check("favorable drift", drift >= 0)
            check("drift factorization", drift == 4 * u - 8 * u * u)
            check("action nonnegative", sum(
                action[k] * u**k for k in range(4)) >= 0)
            check("action monotone", derivative[1] * u + derivative[2] * u * u <= 0)

    check("maximum drift", 4 * F(1, 4) * (1 - 2 * F(1, 4)) == F(1, 2))


def force_budget():
    kernel = F(9, 40)
    residual = F(3, 5)
    prediction = F(1, 200)
    check("force allowance", kernel * residual == F(27, 200))
    check("total allowance", kernel * residual + prediction == F(7, 50))

    # Algebraic one- and two-loop remainder inequality at sample rational data.
    for denominator in range(2, 60):
        coupling = F(1, denominator)
        for two_loop in range(-8, 9):
            for remainder in range(-8, 9):
                negative_total = max(F(0), -coupling * two_loop - remainder)
                separate = coupling * max(F(0), -two_loop) + max(F(0), -remainder)
                check("negative part subadditivity", negative_total <= separate)


if __name__ == "__main__":
    winding_cancellation()
    fourier_polynomial()
    force_budget()
    print(dict(hits))
    print("PASS", sum(hits.values()), "exact checks")
