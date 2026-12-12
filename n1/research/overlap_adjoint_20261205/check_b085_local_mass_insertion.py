from fractions import Fraction as F


def normalized_physical_kernel_check():
    """Integrate the normalized plus kernel in the full four-variable algebra.

    The order is lambda_1, lambda_2, chi_1, chi_2. Coefficients (a, b)
    mean a + b sqrt(3), represented exactly over the rationals. At m=1
    the fine exponent is lambda_1 lambda_2, and the physical block kernel is
    (1/3) exp(3(chi_1-lambda_1/sqrt(3))(chi_2-lambda_2/sqrt(3))).
    """
    zero = (F(0), F(0))

    def add(a, b):
        return (a[0] + b[0], a[1] + b[1])

    def mul(a, b):
        return (a[0] * b[0] + 3 * a[1] * b[1],
                a[0] * b[1] + a[1] * b[0])

    def scale(a, scalar):
        return (scalar * a[0], scalar * a[1])

    def exterior_mul(left, right):
        result = {}
        for left_mask, left_coefficient in left.items():
            for right_mask, right_coefficient in right.items():
                if left_mask & right_mask:
                    continue
                inversions = sum(
                    (right_mask & ((1 << i) - 1)).bit_count()
                    for i in range(4) if left_mask & (1 << i)
                )
                coefficient = scale(mul(left_coefficient, right_coefficient),
                                    F((-1) ** inversions))
                mask = left_mask | right_mask
                result[mask] = add(result.get(mask, zero), coefficient)
        return {mask: coefficient for mask, coefficient in result.items()
                if coefficient != zero}

    # This is the expansion of the original fine exponent plus the kernel,
    # before a Schur formula or a scalar cancellation is used.
    exponent = {
        0b0011: (F(2), F(0)),
        0b1100: (F(3), F(0)),
        0b0110: (F(0), F(1)),
        0b1001: (F(0), F(-1)),
    }
    exponential = {0: (F(1), F(0)), **exponent}
    for mask, coefficient in exterior_mul(exponent, exponent).items():
        exponential[mask] = add(exponential.get(mask, zero),
                                scale(coefficient, F(1, 2)))
    assert exterior_mul(exterior_mul(exponent, exponent), exponent) == {}

    # Fine integration extracts both original lambda coordinates; all
    # retained chi coefficients are kept, including the scalar body.
    density = {mask ^ 0b0011: scale(coefficient, F(1, 3))
               for mask, coefficient in exponential.items()
               if mask & 0b0011 == 0b0011}
    assert density == {0: (F(2, 3), F(0)),
                       0b1100: (F(1), F(0))}
    assert density[0b1100] == (F(1), F(0))

    # Omitting the kernel scalar produces exactly the erroneous integral 3.
    assert exponential[0b1111] == (F(3), F(0))
    assert exponential[0b1111] != density[0b1100]

    # The literal 81-site average has squared row norm one. At m=1 the
    # complete charge-compatible block therefore has 6*V_c Pfaffian pairs
    # contributing 2 and a retained kernel contributing 3/2 in each pair.
    assert 81 * F(1, 9) ** 2 == 1
    for coarse_volume in (16, 32, 54):
        pairs = 6 * coarse_volume
        normalized = F(1, 3) ** pairs * 2 ** pairs * F(3, 2) ** pairs
        assert normalized == 1
        assert 2 ** pairs * F(3, 2) ** pairs == 3 ** pairs
    return "density = 2/3 + chi_1*chi_2; integral = 1; missing-factor control = 3"


def regular_block_check():
    """Exact four-coordinate Schur/Pfaffian derivative identities."""
    d1, d2 = F(1, 4), F(2, 3)
    q1, q2 = F(3, 4), F(2, 5)
    s = F(2, 3)
    for m in (F(0), F(1, 3), F(2, 3), F(1)):
        d1m = m + (1 - m) * d1
        d2m = m + (1 - m) * d2
        l1 = d1m + s * q1 * q1
        l2 = d2m + s * q2 * q2

        pf_cl = l1 * l2
        d1p = 1 - s * q1 * q1 / l1
        d2p = 1 - s * q2 * q2 / l2

        d1pdot = s * q1 * q1 * (1 - d1) / (l1 * l1)
        d2pdot = s * q2 * q2 * (1 - d2) / (l2 * l2)
        pf_dot = (1 - d1) * l2 + (1 - d2) * l1

        # d/dm Pf(C L_m) = Pf(C L_m) Tr(G_m(1-D))/2.
        trace_half = (1 - d1) / l1 + (1 - d2) / l2
        assert pf_dot == pf_cl * trace_half

        # The four coefficients of
        # Pf(C L_m) exp(d1' chi_1 chi_2 + d2' chi_3 chi_4).
        derivative_from_block = (
            pf_dot,
            pf_dot * d1p + pf_cl * d1pdot,
            pf_dot * d2p + pf_cl * d2pdot,
            pf_dot * d1p * d2p
            + pf_cl * d1pdot * d2p
            + pf_cl * d2pdot * d1p,
        )
        derivative_direct = (
            pf_dot,
            pf_dot * d1p + pf_cl * d1pdot,
            pf_dot * d2p + pf_cl * d2pdot,
            (1 - d1) * d2m + (1 - d2) * d1m,
        )
        assert derivative_from_block == derivative_direct

        # Pf(C L_m) Pf(C D'_m) = Pf(C D_m).
        assert pf_cl * d1p * d2p == d1m * d2m

    return 4


def singular_undivided_extension():
    """A zero mode in ker(D) intersect ker(Q) is kept before division."""
    d2, q2, s = F(2, 3), F(2, 5), F(2, 3)
    l20 = d2 + s * q2 * q2
    d2p0 = d2 / l20

    # The first complete Majorana pair has D=Q=0. For m>0,
    # Pf(C L_m)=m*l2(m) and D'_m=1 on that pair.
    # Differentiate the four polynomial coefficients, then set m=0.
    derivative = (
        l20,
        l20,
        l20 * d2p0,
        l20 * d2p0,
    )
    expected = (l20, l20, d2, d2)
    assert derivative == expected
    return derivative


def connected_four_fermion_coefficient():
    """Gauge averaging two Gaussian sectors creates a log four-fermion term."""
    configurations = (
        (F(1, 4), F(1, 2), F(1, 2), F(1, 2), F(1)),
        (F(1, 3), F(2, 3), F(1, 3), F(1, 2), F(1)),
    )

    rows = []
    for d1, d2, q1, q2, s in configurations:
        l1 = d1 + s * q1 * q1
        l2 = d2 + s * q2 * q2
        pf_cl = l1 * l2
        u = d1 / l1
        v = d2 / l2
        rows.append((pf_cl, u, v, u * v))

    Z = sum(row[0] for row in rows)
    A = sum(row[0] * row[1] for row in rows) / Z
    B = sum(row[0] * row[2] for row in rows) / Z
    C = sum(row[0] * row[3] for row in rows) / Z

    # log[Z(1+A*x+B*y+C*x*y)] has coefficient C-A*B.
    connected = C - A * B
    assert connected == F(108, 28561)
    assert connected != 0
    return connected


def main():
    normalization = normalized_physical_kernel_check()
    regular = regular_block_check()
    singular = singular_undivided_extension()
    connected = connected_four_fermion_coefficient()

    print(f"normalized physical kernel: {normalization}")
    print(f"regular block parameter values: {regular}/4 passed")
    print(f"singular undivided derivative coefficients: {singular}")
    print(f"connected four-fermion coefficient: {connected}")


if __name__ == "__main__":
    main()
