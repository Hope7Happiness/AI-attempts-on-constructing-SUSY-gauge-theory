#!/usr/bin/env python3
"""Exact arithmetic checks for the prescribed-clock Wilson response theorem.

No physical gauge integral or cutoff-uniform statement is tested here.
The measure argument is proved analytically in the companion note.
"""

from fractions import Fraction


checks = 0


def require(statement):
    global checks
    if not statement:
        raise AssertionError("exact prescribed-clock assertion failed")
    checks += 1


def test_full_affine_band():
    for t in range(16, 257):
        slope = 1 + Fraction(9, 4 * t**2)
        offset = Fraction(21, 2 * t**4) + Fraction(1347, 8 * t**6)
        for divisor in (2, 3, t, t**2, t**3):
            eta = Fraction(1, divisor * t**4)
            lower = (-offset - eta) / slope
            upper = (-offset + eta) / slope
            require(Fraction(-12, t**4) <= lower < upper < 0)
            require(upper <= Fraction(-10, t**4))
            require(Fraction(-1, 2592) < lower)
            require(slope * lower + offset == -eta)
            require(slope * upper + offset == eta)
            require(upper - lower == 2 * eta / slope)
            require(1 - Fraction(1131, 8 * t**2) > 0)
            # log(x) >= 2(x-1)/(x+1), x >= 1. The remaining
            # comparison with the mass length is rational and exact.
            ratio = (1 + upper) / (1 + lower)
            logarithm_lower = 2 * (ratio - 1) / (ratio + 1)
            require(logarithm_lower >= upper - lower)
            require(logarithm_lower == 2 * eta / (slope - offset))
            for numerator in range(9):
                mass = lower + (upper - lower) * Fraction(numerator, 8)
                require(abs(slope * mass + offset) <= eta)
                # Complete remainder can have either sign.
                remainder_bound = Fraction(7, t**7) + Fraction(3, t**8)
                for sign in (-1, 1):
                    fitted = slope * mass + offset + sign * remainder_bound
                    require(abs(fitted) <= eta + remainder_bound)


def test_determinant_margin():
    for t in range(16, 513):
        center = Fraction(81, 2) + Fraction(6561, 16 * t**2)
        for fraction in (Fraction(0), Fraction(1, 7), Fraction(1, 2), Fraction(1)):
            error = Fraction(81, 4) * fraction
            require(Fraction(81, 4) <= center - error)
            require(center + error <= 81)
            for eta in (Fraction(1, 2 * t**4), Fraction(1, t**5)):
                remainder = Fraction(13, t**7)
                for sign in (-1, 1):
                    determinant = (center + sign * error) / t**9
                    numerator = determinant * (eta + remainder)
                    require(abs(numerator) <= Fraction(81, t**9) * (eta + remainder))


def test_response_tradeoff():
    for t in range(16, 129):
        slope = 1 + Fraction(9, 4 * t**2)
        eta = Fraction(1, t**5)
        for A in (Fraction(1), Fraction(3, 2), Fraction(11)):
            for L in (Fraction(1), Fraction(7, 3)):
                # Assume exactly the stated finite inequality t^5 beta^-a <= 1.
                for fraction in (Fraction(1, 11), Fraction(1, 3), Fraction(1)):
                    pressure_error = fraction / t**5
                    log_length_lower = 2 * eta / slope
                    threshold_from_endpoints = 2 * L + 4 * A * pressure_error / log_length_lower
                    threshold_in_note = 2 * L + 2 * A * slope * pressure_error / eta
                    require(threshold_from_endpoints == threshold_in_note)
                    require(threshold_in_note <= 2 * L + 3 * A)
                    # The Chebyshev/Markov threshold leaves at least half:
                    # threshold * (interval/2) = the endpoint integral budget.
                    endpoint_budget = L * log_length_lower + 2 * A * pressure_error
                    require(threshold_from_endpoints * log_length_lower / 2 == endpoint_budget)


def test_secant_exponents_and_integer_clocks():
    require(Fraction(221, 220) - Fraction(221, 440) == Fraction(221, 440))
    require(Fraction(221, 440) - Fraction(111, 440) == Fraction(1, 4))
    require(Fraction(5, 200) - Fraction(1, 20) == -Fraction(1, 40))
    require(1 - Fraction(8, 16) == Fraction(1, 2))
    require(Fraction(221, 440) < 1)
    require(Fraction(1, 4) - Fraction(4, 200) == Fraction(23, 100))
    for L in (Fraction(1), Fraction(5, 2), Fraction(37, 3)):
        for C in (Fraction(1), Fraction(9, 2)):
            for m1 in (Fraction(1, 2592), Fraction(1, 2), Fraction(2)):
                require(L / 2 + 2 * C + C * (1 + m1) == L / 2 + C * (3 + m1))
    for base in range(2, 9):
        # Exact family: beta = base^200 and epsilon = base^-32.
        # The prescribed floor/min clock is exactly base.
        beta = base**200
        epsilon = Fraction(1, base**32)
        t = base
        require(t**8 * epsilon <= Fraction(1, base**16))
        require(Fraction(t**5, base**10) == Fraction(1, base**5))
        require(Fraction(1, base**5) <= 1)
        require(beta > 1)
    for N in range(36, 1093, 3):
        t = N // 3
        require(t**7 * Fraction(1, N**4) == Fraction(N**3, 3**7))


def test_complex_disk_constants():
    require(Fraction(3, 12) == Fraction(1, 4))
    require(Fraction(1, 2) - Fraction(1, 4) == Fraction(1, 4))
    require(Fraction(12, 96) == Fraction(1, 8))
    require(1 / (1 - Fraction(1, 8)) == Fraction(8, 7))
    require(Fraction(8, 7) * Fraction(1, 16) / (1 - Fraction(1, 4)) == Fraction(2, 21))
    require(1 - Fraction(2, 21) == Fraction(19, 21))
    require(Fraction(8, 7) / Fraction(19, 21) == Fraction(24, 19))
    # The power-one coefficient vanishes after exact pressure centering.
    for power in range(2, 41):
        partial_sum = sum(Fraction(1, 4**k) for k in range(2, power + 1))
        require(Fraction(8, 7) * partial_sum < Fraction(2, 21))
    for t in range(16, 257):
        require(1 + Fraction(9, 4 * t**2) < Fraction(3, 2))


def test_physical_clock_multiplier_and_products():
    for N in (12, 15, 18, 36, 48, 96):
        t = N // 3
        require(Fraction(N, 3) - 1 >= Fraction(N, 4))
        for numerator, denominator in ((2, 1), (3, 2), (7, 6), (9, 10), (1, 2)):
            # exp(E) is a sixth power so both thermal and N|E|/6
            # envelopes are exact rational numbers, even at odd N.
            base = Fraction(numerator, denominator)
            exponential = base**6
            thermal = exponential ** (N - t) / (1 + exponential**N)
            derivative = N * (1 / (1 + exponential**N) - Fraction(1, 3)) * thermal
            cosh = (exponential + 1 / exponential) / 2
            sinh = (exponential - 1 / exponential) / 2
            difference_derivative = cosh * thermal + sinh * derivative
            envelope = min(base, 1 / base)**N
            require(abs(derivative) <= Fraction(2 * N, 3) * envelope)
            require(abs(difference_derivative) <= 8 * envelope)
            reverse = exponential**t / (1 + exponential**N)
            require(reverse / thermal == exponential ** (2 * t - N))
    for C in (Fraction(1), Fraction(3, 2), Fraction(11)):
        for eta in (Fraction(1, 100), Fraction(1, 3), Fraction(1)):
            single_value_product = Fraction(26, 3) * C * eta + Fraction(16, 3) * eta**2
            two_difference_products = 32 * C * eta + 128 * eta**2
            require(2 * single_value_product <= 28 * C * eta)
            require(two_difference_products <= 160 * C * eta)
            for c in (Fraction(1, 2), Fraction(1), Fraction(2)):
                qualified_eta = min(eta, c / (56 * C))
                require(c - 28 * C * qualified_eta >= c / 2)
                quotient_budget = 160 * C * qualified_eta / (c / 2) + C * 28 * C * qualified_eta / ((c / 2) * c)
                require(quotient_budget == (320 * C / c + 56 * C**2 / c**2) * qualified_eta)


def main():
    test_full_affine_band()
    test_determinant_margin()
    test_response_tradeoff()
    test_secant_exponents_and_integer_clocks()
    test_complex_disk_constants()
    test_physical_clock_multiplier_and_products()
    print(f"PASS: {checks} exact rational assertions")


if __name__ == "__main__":
    main()
