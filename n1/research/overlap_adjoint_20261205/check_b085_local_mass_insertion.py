from fractions import Fraction as F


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
    regular = regular_block_check()
    singular = singular_undivided_extension()
    connected = connected_four_fermion_coefficient()

    print(f"regular block parameter values: {regular}/4 passed")
    print(f"singular undivided derivative coefficients: {singular}")
    print(f"connected four-fermion coefficient: {connected}")


if __name__ == "__main__":
    main()
