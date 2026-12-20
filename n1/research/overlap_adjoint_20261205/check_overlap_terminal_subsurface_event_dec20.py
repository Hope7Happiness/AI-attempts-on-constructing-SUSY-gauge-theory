"""Exact checks for the physical terminal sub-surface event."""

from fractions import Fraction as Q


def lower_probability(h, upper, theta):
    return (1 - theta) * h / (upper - theta * h)


def check():
    # The extremal expectation envelope is exact; saturation is approached
    # from below on the complement because the event uses a closed threshold.
    for upper in (Q(2), Q(7, 3), Q(16)):
        for h in (Q(1, 10), Q(1, 2), upper / 2):
            for theta in (Q(1, 4), Q(1, 2), Q(3, 4)):
                q = lower_probability(h, upper, theta)
                assert 0 < q <= 1
                assert q * upper + (1 - q) * theta * h == h

    # Pfaffian threshold: product >= h^2/4 and every other singular value
    # is at most M, hence s_min >= h^2/(4 M^(r-1)).
    for r in (2, 4, 8, 12):
        for M in (Q(3, 2), Q(7, 4), Q(2)):
            for h in (Q(1, 16), Q(1, 4), Q(1, 2)):
                delta = h * h / (4 * M ** (r - 1))
                assert delta * M ** (r - 1) == h * h / 4
                assert delta >= h * h / 2 ** (r + 1)

    # Replacing h by its lower bound and M by 2 has the correct direction.
    for r in (2, 4, 8, 12):
        for k in range(1, 20):
            h0 = Q(1, 2**k)
            exact = h0 / (2 * Q(2) ** (Q(r, 2)) - h0)
            simple = h0 / Q(2) ** (Q(r, 2) + 1)
            assert exact >= simple

    # 3/50 - 1/15 = -1/150, the scale comparison in equation (6).
    assert Q(3, 50) - Q(1, 15) == -Q(1, 150)

    # The scalar blocker has mean h0 but no fixed-threshold probability.
    for k in range(1, 20):
        loss = Q(1, 2**k)
        upper = Q(2)
        probability = loss / upper
        assert probability * upper == loss
        assert probability == Q(1, 2 ** (k + 1))

    print("PASS exact terminal sub-surface event and scale checks.")


if __name__ == "__main__":
    check()
