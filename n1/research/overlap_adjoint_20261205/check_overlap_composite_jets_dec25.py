"""Rational finite tests for overlap_composite_{jets,collisions}_dec25.md.

Use nontrivial numerical mixing, independently generated diagonal derivatives
and the full multi-index sets. These tests do not construct the RG step.
"""
from collections import Counter
from fractions import Fraction as Q
from itertools import combinations_with_replacement, product
from math import factorial, prod

axes = range(4)
nu = Q(9, 10)


def indices(k, order):
    for j in range(order + 1):
        yield from combinations_with_replacement(range(4 * k), j)


def factorials(word):
    return prod(factorial(n) for n in Counter(word).values())


def residual(alpha, gamma):
    a, g = Counter(alpha), Counter(gamma)
    if any(a[i] < n for i, n in g.items()):
        return None
    return tuple(sorted((a - g).elements()))


def projected(word):
    return tuple(sorted(i % 4 for i in word))


def diag_derivatives(k, gamma, derivative):
    # Apply the ordinary chain rule one derivative at a time.
    counts = Counter({gamma: 1})
    for axis in derivative:
        out = Counter()
        for i in range(k):
            for word, value in counts.items():
                out[tuple(sorted(word + (i * 4 + axis,)))] += value
        counts = out
    return counts


def mixture(d, e, derivative):
    if d == e:
        assert not derivative
        return Q(7 + d, 11)
    return Q((-1)**(d + e + sum(derivative)) * (3 + d + 2 * e + sum(derivative)), 47)


def check_joint_map(k, top):
    """Row-by-row comparison with (8) of jets; dimension here is offset from w0."""
    order = sorted(((d, a) for d in range(top + 1) for a in indices(k, top - d)),
                   key=lambda row: (len(row[1]), row[0], row[1]))
    direct = {}
    # Use L = 3^10 for a rational L^(-9/10).
    step = Q(1, 3**9)
    for i, (d, gamma) in enumerate(order):
        for e in range(d + 1):
            for derivative in indices(1, d - e if d > e else 0):
                for alpha, count in diag_derivatives(k, gamma, derivative).items():
                    direct[(e, alpha), i] = (step**len(gamma) * count
                                             * mixture(d, e, derivative))
    row_width = 0
    direct_rows = {}
    gram = {}
    mixed_orders = 0
    for j, (e, alpha) in enumerate(order):
        row, reading = {}, {}
        for i, (d, gamma) in enumerate(order):
            leftover = residual(alpha, gamma)
            if leftover is None:
                continue
            axis_word = projected(leftover)
            # Restricted divided monomial in (6). Include all allowed off-diagonal terms.
            if d == e and not leftover:
                reading[i] = 1
            elif d < e or (leftover and (e >= d or len(leftover) > d - e)):
                reading[i] = (Q(1 + i + 2 * j, 97)
                              * Q(factorials(axis_word), factorials(leftover)))
                if d > e:
                    mixed_orders += 1
            if e == d and not leftover:
                row[i] = step**len(gamma) * mixture(d, d, ())
            if e < d and len(leftover) <= d - e:
                row[i] = (step**len(gamma) * Q(factorials(axis_word), factorials(leftover))
                          * mixture(d, e, axis_word))
        assert reading[j] == 1 and all(i <= j for i in reading)
        assert all(row.get(i, 0) == direct.get(((e, alpha), i), 0) for i in range(len(order)))
        assert len(reading) <= 4 * (top + 1)
        gram[j] = reading
        direct_rows[j] = row
        row_width = max(row_width, len(row))
    if top == 2:
        assert mixed_orders  # a higher d can occur in a lower e row with extra profile derivatives

    def solve(rows, sequence, b):
        x = {}
        for i in sequence:
            row = rows[i]
            rest = sum(value * x[j] for j, value in row.items() if i != j)
            x[i] = (b[i] - rest) / row[i]
        return x

    n = len(order)
    outer = sorted(range(n), key=lambda i: -order[i][0])
    rhs = {i: Q(2 * i - 1, i + 3) for i in range(n)}
    for rows, sequence in ((gram, range(n)), (direct_rows, outer)):
        got = solve(rows, sequence, rhs)
        assert all(sum(v * got[j] for j, v in rows[i].items()) == rhs[i] for i in range(n))
    return n, row_width
def check_phases():
    # Use powers of i modulo 4. Conjugation negates the exponent.
    for n in range(13):
        field = n + n * (n - 1)
        assert field % 4 == n % 2
        for k in range(n % 2, 13, 2):
            centered_field_coefficient = (n % 2 - k) % 4
            assert (centered_field_coefficient + k - field) % 4 == 0
            reversal = k * (k - 1)
            assert (k - k % 2 - reversal) % 4 == 0
            if n == 1 and k == 3:
                assert centered_field_coefficient == 2
        for m in range(13):
            assert ((n + m) % 2 + 2 * n * m - n % 2 - m % 2) % 4 == 0
        # A_(Theta I) = i^(n mod 2) Theta A_I, including odd-label reversal.
        assert (n % 2 + n * (n - 1) - (n % 2 - n % 2 + n)) % 4 == 0


def check_powers():
    margins = []
    for b, w, w0 in ((Q(1, 2), 4, 3), (Q(1, 2), Q(9, 2), Q(7, 2)),
                     (1, 5, 3), (1, Q(9, 2), Q(7, 2))):
        xi = w0 + nu * (1 + w - w0) - 4
        growth = Q(26, 25) * b
        assert w - 4 + Q(1, 100) < growth
        margins.append(xi - growth - Q(1, 20) - Q(1, 20))
    assert min(margins) == Q(4, 25)
    assert 4 + Q(26, 25) + Q(1, 20) - 6 * nu == -Q(31, 100)
    assert Q(109, 100) - 2 == -Q(91, 100)
    for p in (1, 2, 3, 5, 10, 32):
        delta = Q(1, 40 * p)
        for k in range(1, p + 1):
            assert (2 * k - 1) * delta < Q(1, 20)
            assert 6 * k + 2 <= 8 * k
            for m in range(2, k + 1):
                assert (m - 1) * delta + (2 * k - m) * delta == (2 * k - 1) * delta
                assert 4 * k - 2 * m + (m - 1) <= 4 * k - 2 - (m - 1)
                assert 2 * p * m <= 4 * p * (m - 1)
        assert 2 * 8 * p + 6 * p + 4 * p == 26 * p
        assert 10 * p + 2 - 6 * p > 4 * p
    return margins


def check_subsets():
    # Enumerate all ways up to size 6 to group sets of old, 9/2 and 5 labels.
    # A mask violates (1) exactly when it contains a forbidden pair or triple.
    checked = 0
    for size in range(1, 7):
        for labels in product((0, 1, 2), repeat=size):
            bad = any(sum(labels[i] for i in mask) > 2
                      for mask in combinations_of_two_or_three(size))
            assert bad == (sum(labels) > 2)
            checked += 1
    return checked


def combinations_of_two_or_three(n):
    for i in range(n):
        for j in range(i):
            yield j, i
            for k in range(j):
                yield k, j, i


def main():
    if not __debug__:
        raise RuntimeError("Run with assertions enabled")
    cases = [check_joint_map(k, top) for k in (1, 2, 3, 5) for top in (1, 2)]
    check_phases()
    print("PASS rational triangular solves (size, max transfer row width)", cases)
    print("PASS label and slot phases, separation lists", check_subsets())
    print("Contraction margins with comparison loss", *(str(v) for v in check_powers()))


if __name__ == "__main__":
    main()
