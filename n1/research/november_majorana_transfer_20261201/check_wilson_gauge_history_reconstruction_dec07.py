#!/usr/bin/env python3
"""Exact finite controls for the physical Wilson gauge-history reconstruction.

Standard library only. No finite fixture represents an interacting Haar
integral or proves the analytic limit. Optional --source-root verifies the
immutable inputs listed in the adjacent source manifest.
"""
from __future__ import annotations

import argparse
import hashlib
import itertools
import json
from dataclasses import dataclass
from fractions import Fraction
from pathlib import Path


@dataclass(frozen=True)
class Gaussian:
    real: Fraction = Fraction(0)
    imag: Fraction = Fraction(0)

    def __post_init__(self):
        object.__setattr__(self, "real", Fraction(self.real))
        object.__setattr__(self, "imag", Fraction(self.imag))

    @staticmethod
    def cast(value):
        return value if isinstance(value, Gaussian) else Gaussian(value)

    def __add__(self, other):
        other = self.cast(other)
        return Gaussian(self.real + other.real, self.imag + other.imag)

    __radd__ = __add__

    def __neg__(self):
        return Gaussian(-self.real, -self.imag)

    def __sub__(self, other):
        return self + (-self.cast(other))

    def __rsub__(self, other):
        return self.cast(other) + (-self)

    def __mul__(self, other):
        other = self.cast(other)
        return Gaussian(self.real * other.real - self.imag * other.imag,
                        self.real * other.imag + self.imag * other.real)

    __rmul__ = __mul__

    def __truediv__(self, other):
        other = self.cast(other)
        denominator = other.real ** 2 + other.imag ** 2
        assert denominator
        numerator = self * other.conjugate()
        return Gaussian(numerator.real / denominator,
                        numerator.imag / denominator)

    def conjugate(self):
        return Gaussian(self.real, -self.imag)


ZERO = Gaussian()
ONE = Gaussian(1)


def matrix(rows):
    return tuple(tuple(Gaussian.cast(x) for x in row) for row in rows)


def identity(size):
    return matrix([[int(i == j) for j in range(size)] for i in range(size)])


def diagonal(entries):
    return matrix([[entries[i] if i == j else 0
                    for j in range(len(entries))] for i in range(len(entries))])


def multiply(left, right):
    size = len(left)
    return tuple(tuple(sum((left[i][k] * right[k][j] for k in range(size)), ZERO)
                       for j in range(size)) for i in range(size))


def adjoint(value):
    return tuple(tuple(value[j][i].conjugate() for j in range(len(value)))
                 for i in range(len(value)))


def power(value, exponent):
    assert isinstance(exponent, int) and exponent >= 0
    result = identity(len(value))
    while exponent:
        if exponent & 1:
            result = multiply(result, value)
        value = multiply(value, value)
        exponent >>= 1
    return result


def trace(value):
    return sum((value[i][i] for i in range(len(value))), ZERO)


def determinant(value):
    size = len(value)
    total = ZERO
    for permutation in itertools.permutations(range(size)):
        inversions = sum(permutation[i] > permutation[j]
                         for i in range(size) for j in range(i + 1, size))
        term = Gaussian((-1) ** inversions)
        for i, j in enumerate(permutation):
            term *= value[i][j]
        total += term
    return total


def principal_minor(value, positions):
    return determinant(tuple(tuple(value[i][j] for j in positions)
                             for i in positions))


def half_history(transfer, period, word):
    """Equation (7), independent of the chronological trace below."""
    result = identity(len(transfer))
    previous = 0
    for when, observable in word:
        assert previous < when < period // 2
        result = multiply(result, power(transfer, when - previous))
        result = multiply(result, observable)
        previous = when
    return multiply(result, power(transfer, period // 2 - previous))


def chronological_trace(transfer, period, entries):
    """Direct full-circle ordered trace; combine all simultaneous gauge marks."""
    if not entries:
        return trace(power(transfer, period))
    at_time = {}
    for when, observable in entries:
        when %= period
        at_time[when] = multiply(at_time.get(when, identity(len(transfer))),
                                 observable)
    times = sorted(at_time)
    result = at_time[times[0]]
    for before, after in zip(times, times[1:]):
        result = multiply(result, power(transfer, after - before))
        result = multiply(result, at_time[after])
    result = multiply(result, power(transfer, period + times[0] - times[-1]))
    return trace(result)


def reflected_entries(first, second):
    return [(-t, adjoint(observable)) for t, observable in reversed(first)] + list(second)


def run_transfer_checks():
    transfers = [
        matrix([[Fraction(3, 4), Fraction(1, 8)],
                [Fraction(1, 8), Fraction(1, 2)]]),
        matrix([[Fraction(3, 4), Fraction(1, 4)],
                [Fraction(1, 4), Fraction(3, 4)]]),
        matrix([[Fraction(1, 2), Fraction(1, 12), 0],
                [Fraction(1, 12), Fraction(2, 3), Fraction(1, 10)],
                [0, Fraction(1, 10), Fraction(3, 5)]]),
    ]
    counts = {"transfer_positive_principal_minors": 0,
              "full_circle_half_history_equalities": 0,
              "reflected_gram_principal_minors": 0,
              "complex_reflection_hermiticity": 0,
              "unit_vector_normalizations": 0}
    for transfer in transfers:
        size = len(transfer)
        for degree in range(1, size + 1):
            for positions in itertools.combinations(range(size), degree):
                value = principal_minor(transfer, positions)
                assert value.imag == 0 and value.real > 0
                counts["transfer_positive_principal_minors"] += 1
        observables = [
            diagonal([Fraction((-1) ** i, i + 1) for i in range(size)]),
            diagonal([Gaussian(Fraction(i + 1, size + 1),
                               Fraction((-1) ** i, size + 2)) for i in range(size)]),
            diagonal([Fraction(2 * i - 1, size + 2) for i in range(size)]),
        ]
        assert multiply(transfer, observables[0]) != multiply(observables[0], transfer)
        words = [[], [(1, observables[0])], [(2, observables[1])],
                 [(1, observables[1]), (3, observables[0])],
                 [(1, observables[2]), (2, observables[1]), (3, observables[2])]]
        for period in (10, 12, 14):
            normalization = trace(power(transfer, period))
            assert normalization.imag == 0 and normalization.real > 0
            half_words = [half_history(transfer, period, word) for word in words]
            gram = []
            for i, first in enumerate(words):
                row = []
                for j, second in enumerate(words):
                    split = trace(multiply(adjoint(half_words[i]), half_words[j]))
                    direct = chronological_trace(transfer, period,
                                                  reflected_entries(first, second))
                    assert split == direct
                    counts["full_circle_half_history_equalities"] += 1
                    row.append(direct / normalization)
                gram.append(tuple(row))
            gram = tuple(gram)
            assert gram[0][0] == ONE
            counts["unit_vector_normalizations"] += 1
            for i in range(len(words)):
                for j in range(i):
                    assert gram[i][j] == gram[j][i].conjugate()
                    counts["complex_reflection_hermiticity"] += 1
            for degree in range(1, len(words) + 1):
                for positions in itertools.combinations(range(len(words)), degree):
                    value = principal_minor(gram, positions)
                    assert value.imag == 0 and value.real >= 0
                    counts["reflected_gram_principal_minors"] += 1
    return counts


def run_dyadic_checks():
    eigenvalues = tuple(map(Fraction, ("1/4", "1/2", "3/4", "1")))
    weights = [(Fraction(1), Fraction(0), Fraction(0), Fraction(0)),
               (Fraction(0), Fraction(1, 3), Fraction(2, 5), Fraction(0)),
               (Fraction(1, 7), Fraction(2, 7), Fraction(3, 7), Fraction(1, 7)),
               (Fraction(2), Fraction(3), Fraction(5), Fraction(7))]
    one_step = 0
    iterated = 0
    for weight in weights:
        def square_norm(time):
            return sum(w * u ** (2 * time) for w, u in zip(weight, eigenvalues))
        for time in (1, 2, 3):
            assert square_norm(time) ** 2 <= square_norm(0) * square_norm(2 * time)
            one_step += 1
            for depth in (1, 2, 3, 4):
                exponent = 2 ** depth
                assert (square_norm(time) ** exponent
                        <= square_norm(0) ** (exponent - 1)
                        * square_norm(exponent * time))
                iterated += 1
    return {"dyadic_one_step_squared_norm_checks": one_step,
            "dyadic_iterated_squared_norm_checks": iterated}


def tent(x):
    return max(Fraction(0), Fraction(1) - abs(x))


def tent_difference_integral(displacement):
    points = sorted(set([Fraction(-1), Fraction(0), Fraction(1),
                         displacement - 1, displacement, displacement + 1,
                         displacement / 2]))
    result = Fraction(0)
    for left, right in zip(points, points[1:]):
        f_left = tent(left) - tent(left - displacement)
        f_right = tent(right) - tent(right - displacement)
        assert f_left * f_right >= 0
        result += (right - left) * (abs(f_left) + abs(f_right)) / 2
    return result


def run_shift_controls():
    # W^{1,1} controls independently check the L1 inequality used for smooth tests.
    displacements = [Fraction(x) for x in
                     ("-3", "-2", "-3/2", "-1", "-1/2", "-1/7", "0",
                      "1/7", "1/2", "1", "3/2", "2", "3")]
    for displacement in displacements:
        value = tent_difference_integral(displacement)
        length = abs(displacement)
        expected = 2 * length - length * length / 2 if length <= 2 else Fraction(2)
        assert value == expected and value <= 2 * length
    return {"exact_L1_shift_controls": len(displacements)}


def finite_period_negative_control():
    transfer = matrix([[Fraction(3, 4), Fraction(1, 4)],
                       [Fraction(1, 4), Fraction(3, 4)]])
    observable = diagonal([1, -1])
    normalization = trace(power(transfer, 8))
    values = []
    for time in (2, 3):
        word = [(time, observable)]
        value = chronological_trace(transfer, 8, reflected_entries(word, word)) / normalization
        assert value.imag == 0
        values.append(value.real)
    assert values == [Fraction(32, 257), Fraction(68, 257)]
    assert values[1] > values[0]
    return {"period_in_lattice_steps": 8,
            "positive_slice_times": [2, 3],
            "reflected_squared_norms": [str(value) for value in values],
            "conclusion": "finite thermal reflection positivity does not imply forward-shift contraction"}


def verify_sources(source_root):
    manifest_path = Path(__file__).with_name("wilson_gauge_history_reconstruction_dec07_sources.json")
    manifest = json.loads(manifest_path.read_text())
    audited = []
    for entry in manifest["sources"]:
        data = (source_root / entry["cache_file"]).read_bytes()
        blob = hashlib.sha1(b"blob " + str(len(data)).encode() + b"\0" + data).hexdigest()
        digest = hashlib.sha256(data).hexdigest()
        assert blob == entry["git_blob_sha1"]
        assert digest == entry["sha256"]
        audited.append({"cache_file": entry["cache_file"], "git_blob_sha1": blob})
    return audited


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--source-root", type=Path)
    args = parser.parse_args()
    counts = run_transfer_checks()
    counts.update(run_dyadic_checks())
    counts.update(run_shift_controls())
    result = {"status": "passed", "arithmetic": "exact Gaussian rationals, Python standard library",
              "finite_check_counts": counts,
              "finite_check_total": sum(counts.values()),
              "finite_period_negative_control": finite_period_negative_control(),
              "source_audit": verify_sources(args.source_root) if args.source_root else "not requested",
              "scope": "Finite trace, positivity, dyadic and L1 controls only; no interacting Haar integral, continuum numerical evaluation or Lean build."}
    print(json.dumps(result, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
