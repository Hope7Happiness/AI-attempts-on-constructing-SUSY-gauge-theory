"""Exact character sums for both alias channels, using the pinned sample normalization."""
from fractions import Fraction
from itertools import product

from sympy import Poly, cyclotomic_poly, symbols


def centered(label, n):
    residue = label % n
    return residue if 2 * residue <= n else residue - n


def check_transform(n, modes):
    # Coefficients of powers of a primitive root of unity. Every entry of
    # the four-dimensional internal grid is evaluated before taking the DFT.
    samples = [[0] * n for _ in range(n)]
    for site in product(range(n), repeat=4):
        for external, internal, coefficient in modes:
            phase = sum(i * k for i, k in zip(site, internal))
            for j, powers in enumerate(samples):
                powers[(phase + j * external[0]) % n] += coefficient
    x = symbols("x")
    modulus = Poly(cyclotomic_poly(n, x), x)
    wrapped = 0
    for q in range(n):
        powers = [0] * n
        for j, sample in enumerate(samples):
            for exponent, weight in enumerate(sample):
                powers[(exponent - j * q) % n] += weight
        polynomial = Poly.from_list(powers[::-1], x)
        remainder = polynomial.rem(modulus)
        observed = Fraction(int(remainder.nth(0)), n**5)
        expected = sum(c for external, internal, c in modes
                       if external[0] % n == q and all(k % n == 0 for k in internal))
        assert remainder.degree() <= 0 and observed == expected, (n, q, remainder)
        wrapped -= centered(q, n)**2 * observed / 2
    infinite = Fraction(-sum(external[0]**2 * c for external, internal, c in modes
                             if not any(internal)), 2)
    return wrapped, infinite


def check_tail(n):
    # Independent partial fractions: group each unsigned frequency as h+kn,
    # 1 ≤ h ≤ n. The wrapped square is constant on each residue class.
    z = Fraction(2, 3)
    period = z**n
    unfolded = z * (1 + z) / (1 - z)**3
    folded = sum(centered(h, n)**2 * z**h for h in range(1, n + 1)) / (1 - period)
    half = Fraction(n, 2)
    f = half - n // 2
    folding_cost = (2 * n * z**(n // 2 + 1) / (1 - period)
                    * ((1 - f) / (1 - z) + z / (1 - z)**2))
    assert folding_cost == unfolded - folded
    for ell in range(-250, 251):
        hinge_sum = sum(max(0, 2 * abs(ell) - (2 * j + 1) * n)
                        for j in range(abs(ell) // n + 1))
        assert ell**2 - centered(ell, n)**2 == n * hinge_sum


def main():
    zero = (0, 0, 0, 0)
    for n in range(1, 9):
        check_transform(n, [
            ((1, 3, -2, 1), zero, 3), ((1, 5, 4, -3), zero, -2),
            ((n + 1, 0, 0, 0), zero, 2), ((-n - 1, 0, 0, 0), zero, -3),
            ((-2, 1, 0, 0), (n, -n, 0, 2 * n), 5),
            ((3, 0, 0, 0), (0, 0, 0, 1), -1),
            ((0, 0, 0, 0), (0, 0, 0, n), 2),
        ])
        # Twice (cos(low*t) - cos(high*t)) vanishes at every external sample.
        high, low = n // 2 + 1, n - (n // 2 + 1)
        modes = [((sign * freq, 0, 0, 0), zero, weight)
                 for sign in (-1, 1) for freq, weight in ((low, 1), (high, -1))]
        assert check_transform(n, modes) == (0, high**2 - low**2)
    # Twice cos(5t) on n=8, then four times cos(t)cos(8k_3).
    external_alias = [((s * 5, 0, 0, 0), zero, 1) for s in (-1, 1)]
    internal_winding = [((s, 0, 0, 0), (0, 0, 0, v * 8), 1)
                        for s, v in product((-1, 1), repeat=2)]
    assert check_transform(8, external_alias) == (-9, -25)
    assert check_transform(8, internal_winding) == (-2, 0)
    for n in range(1, 65):
        check_tail(n)
    print("Exact cyclotomic DFT passed for n=1..8, including separate external and internal aliases.")
    print("Exact folding-tail identity passed for n=1..64 and 501 signed frequencies per period.")


if __name__ == "__main__":
    main()
