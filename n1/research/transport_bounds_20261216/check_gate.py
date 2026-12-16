"""Finite rational and Clifford checks for gate.md, no simulation of a gauge law."""

from fractions import Fraction as F
from itertools import product


def reciprocal_test():
    count = 0
    for exponent in (7, 9, 12, 20):
        for power in (0, 1, 2):
            costs = []
            for j in range(15):
                costs.append(1 + sum(
                    F((n + 1) ** power, 2 ** ((exponent - 6) * (j - n)))
                    for n in range(j + 1)))
                assert costs[j] <= 1 + F((j + 1) ** power) / (
                    1 - F(1, 2 ** (exponent - 6)))
            for start in range(8):
                for stop in range(start + 1, len(costs) + 1):
                    indices = range(start, stop)
                    total = sum(1 / costs[j] for j in indices)
                    weights = {j: 1 / (costs[j] * total) for j in indices}
                    assert sum(weights.values()) == 1
                    assert sum(weights[j] ** 2 * costs[j] for j in indices) == 1 / total
                    gram_bound = sum(
                        weights[i] * weights[j] * costs[max(i, j)]
                        / 2 ** (3 * abs(j - i)) for i in indices for j in indices)
                    assert gram_bound <= F(16, 7) / total
                    uniform_cost = sum(costs[j] for j in indices) / len(indices) ** 2
                    assert uniform_cost * total >= 1
                    count += 1
    return count


def euclidean_test():
    # Exact dyadic time propagation for finite positive transfer spectra.
    count = 0
    for m in (7, 10, 15):
        for eigen in (F(1, 3), F(3, 4), F(31, 32), F(1)):
            cost = F(1)
            for j in range(9):
                cost = 1 + (cost - 1) / (2 ** (m - 6)) + 2 ** (6 * j) * eigen ** (2 ** j)
                extracted = 1 + 2 ** (6 * j) * sum(
                    eigen ** (2 ** (j - offset)) / 2 ** (m * offset)
                    for offset in range(j + 1))
                assert cost == extracted
                count += 1
    return count


def bin_test():
    # Noninteger radii, endpoint atoms, empty bins and nonuniform positive weights.
    count = 0
    delta = F(1, 4)
    for y in (F(0), F(1, 8192), F(1, 64), F(1, 7), F(1), F(17, 3)):
        for j in range(10):
            size = 2 ** j
            data = [(size * (1 + F(q, 13)), F((q + 1) * (j + 2), 100000))
                    for q in range(13) if (q + j) % 3 and j != 3]
            if not data:
                continue
            weight = sum(w for _, w in data)
            if size * y <= delta / 2:
                assert all(b * y <= delta for b, _ in data)
                assert sum(b**3 * w for b, w in data) >= size**3 * weight
            else:
                bins = -((-size * y) // delta)
                parts = {}
                for b, w in data:
                    key = (b - size) * bins // size
                    assert 0 <= key < bins
                    parts.setdefault(key, []).append((b, w))
                best = max(parts, key=lambda key: sum(w for _, w in parts[key]))
                center = size * (1 + F(2 * best + 1, 2 * bins))
                assert all(abs(b - center) * y <= delta for b, _ in parts[best])
                lower = size**3 * weight / (1 + size * y / delta)
                assert sum(b**3 * w for b, w in parts[best]) >= lower
            count += 1
    return count


def clifford_test():
    # Realify a complex 4x4 matrix as an 8x8 integer matrix using 2x2 blocks.
    def matrix(entry):
        return tuple(tuple(entry(i, j) for j in range(8)) for i in range(8))

    def multiply(left, right):
        columns = tuple(zip(*right))
        return tuple(tuple(sum(x * y for x, y in zip(row, col)) for col in columns)
                     for row in left)

    def trace(a):
        return sum(a[i][i] for i in range(8))

    def pauli(i, j, which):
        if which == 1:
            return int(i != j), 0
        if which == 2:
            return 0, i - j
        return (1 - 2 * i) * int(i == j), 0

    def alpha(row, col, which):
        if row // 4 == col // 4:
            return 0
        real, imag = pauli((row // 2) % 2, (col // 2) % 2, which)
        return real if row % 2 == col % 2 else imag * (row % 2 - col % 2)

    alphas = [matrix(lambda i, j: alpha(i, j, which)) for which in (1, 2, 3)]
    time = matrix(lambda i, j: (1 - 2 * (i // 4)) * int(i == j))
    for a in alphas + [time]:
        assert a == tuple(zip(*a))
        assert trace(a) == 0
    count = 0
    for p in product(range(-2, 3), repeat=3):
        sq = sum(x * x for x in p)
        momentum = matrix(lambda i, j: sum(x * a[i][j] for x, a in zip(p, alphas)))
        square = multiply(momentum, momentum)
        assert square == matrix(lambda i, j: sq * int(i == j))
        for mass in range(3):
            spin = matrix(lambda i, j: momentum[i][j] + mass * time[i][j])
            assert multiply(spin, spin) == matrix(
                lambda i, j: (sq + mass**2) * int(i == j))
            # Coefficients of E and 1 in tr_real(A (E + spin) A) / (4 E).
            # The extra two in the denominator removes realification doubling.
            assert trace(square) == 8 * sq
            assert trace(multiply(square, spin)) == 0
            count += 1
    return count


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Use Python with assertions enabled")
    print("reciprocal intervals", reciprocal_test())
    print("dyadic transfers", euclidean_test())
    print("radius bins", bin_test())
    print("spin traces", clifford_test())
