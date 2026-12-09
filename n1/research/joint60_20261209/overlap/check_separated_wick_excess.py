"""Exact finite checks for the contact-fixed separated Wick excess.

These rational matrices check the full Majorana algebra and source strata.
They are not gauge samples and do not establish a continuum lower margin.
All 24 coordinates of two site/spin/color blocks remain in every Pfaffian.
"""

from functools import lru_cache
from itertools import combinations
from pathlib import Path
import hashlib
import json

import sympy as sp


ASSERTIONS = 0


def require(statement, label):
    global ASSERTIONS
    if not statement:
        raise AssertionError(label)
    ASSERTIONS += 1


SIZE = 24
IDENTITY = sp.eye(SIZE)
CHARGE = sp.zeros(SIZE)
REALITY = sp.zeros(SIZE)
CHIRALITY = sp.zeros(SIZE)
LINES = {1: [], -1: []}
for site in range(2):
    for sign, offset in ((1, 0), (-1, 6)):
        for color in range(3):
            first = 12 * site + offset + color
            second = first + 3
            LINES[sign].append((first, second))
            REALITY[first, second] = 1
            REALITY[second, first] = -1
            CHARGE[first, second] = -sign
            CHARGE[second, first] = sign
            CHIRALITY[first, first] = sign
            CHIRALITY[second, second] = sign


def rotate_lines(first, second, cosine, sine, quaternion):
    result = sp.eye(SIZE)
    for a in range(2):
        for b in range(2):
            result[first[a], first[b]] = cosine * int(a == b)
            result[second[a], second[b]] = cosine * int(a == b)
            result[first[a], second[b]] = sine * quaternion[a, b]
            result[second[a], first[b]] = -sine * quaternion.T[a, b]
    return result


def frame():
    result = sp.eye(SIZE)
    quaternion = sp.Matrix([[0, 1], [-1, 0]])
    for sign in (1, -1):
        result = rotate_lines(LINES[sign][0], LINES[sign][3],
                              sp.Rational(3, 5), sp.Rational(4, 5),
                              sp.eye(2)) * result
        result = rotate_lines(LINES[sign][1], LINES[sign][4],
                              sp.Rational(5, 13), sp.Rational(12, 13),
                              quaternion) * result
    require(result.T * result == IDENTITY, "complete real frame is orthogonal")
    require(result * REALITY == REALITY * result, "quaternionic frame")
    require(result * CHIRALITY == CHIRALITY * result, "frame preserves grading")
    return result


def full_operator(frame_matrix, zero_lines):
    result = sp.eye(SIZE)
    for sign, line in zero_lines:
        for i in LINES[sign][line]:
            result[i, i] = 0
    first, second = LINES[1][2], LINES[-1][2]
    require((1, 2) not in zero_lines and (-1, 2) not in zero_lines,
            "hard mixed quartet is retained")
    for a in range(2):
        result[first[a], first[a]] = sp.Rational(16, 25)
        result[second[a], second[a]] = sp.Rational(16, 25)
        result[first[a], second[a]] = -sp.Rational(12, 25)
        result[second[a], first[a]] = sp.Rational(12, 25)
    result = frame_matrix * result * frame_matrix.T
    require(result + result.T == 2 * result.T * result, "half-overlap circle")
    require(result.T == CHIRALITY * result * CHIRALITY, "chiral Hermiticity")
    require(result * REALITY == REALITY * result, "full quaternionic symmetry")
    require((CHARGE * result).T == -CHARGE * result, "full Majorana skewness")
    require(sp.trace(CHIRALITY) == 0, "balanced full original spin grading")
    return result


def complete_berezin(skew):
    @lru_cache(None)
    def pfaffian(indices):
        if not indices:
            return sp.S.One
        first, rest = indices[0], indices[1:]
        return sum(((-1) ** position * skew[first, other]
                    * pfaffian(rest[:position] + rest[position + 1:])
                    for position, other in enumerate(rest)
                    if skew[first, other] != 0), sp.S.Zero)

    def raw(indices):
        indices = tuple(int(i) for i in indices)
        if len(set(indices)) != len(indices):
            return sp.S.Zero
        ordered = sorted(indices)
        exponent = sum(i - position for position, i in enumerate(ordered))
        exponent += sum(int(a > b) for position, a in enumerate(indices)
                        for b in indices[position + 1:])
        kept = tuple(i for i in range(SIZE) if i not in indices)
        return (-1) ** exponent * pfaffian(kept)

    return raw


def bilinear_pair(raw, sign):
    first, second = LINES[sign][:3], LINES[sign][3:]
    body = raw(())
    one_first = sum(CHARGE[a, b] * raw((a, b)) for a, b in first)
    one_second = sum(CHARGE[a, b] * raw((a, b)) for a, b in second)
    four = sum(CHARGE[a, b] * CHARGE[c, d] * raw((a, b, c, d))
               for a, b in first for c, d in second)
    return sp.factor(four - 3 * one_first - 3 * one_second + 9 * body)


def covariance(raw):
    return sp.Matrix(SIZE, SIZE, lambda i, j: raw((i, j)) if i != j else 0)


def wick_raw(covariance_matrix):
    def raw(indices):
        if not indices:
            return sp.S.One
        if len(indices) == 2:
            return covariance_matrix[indices[0], indices[1]]
        a, b, c, d = indices
        return (covariance_matrix[a, b] * covariance_matrix[c, d]
                - covariance_matrix[a, c] * covariance_matrix[b, d]
                + covariance_matrix[a, d] * covariance_matrix[b, c])
    return raw


def run():
    require(complete_berezin(CHARGE)(()) == 1, "fixed two-site orientation")
    frame_matrix = frame()
    cases = {
        "invertible": (),
        "positive_quartet": ((1, 0), (1, 1)),
        "negative_quartet": ((-1, 0), (-1, 1)),
        "paired_zero_index": ((1, 0), (-1, 0)),
        "positive_eight": ((1, 0), (1, 1), (1, 3), (1, 4)),
    }
    fields = {}
    for name, zeros in cases.items():
        operator = full_operator(frame_matrix, zeros)
        raw = complete_berezin(CHARGE * operator)
        body, two = raw(()), covariance(raw)
        require(body >= 0, "one global positive orientation " + name)
        if zeros:
            require(body == 0, "singular vacuum is zero " + name)
            for i, j in combinations(range(SIZE), 2):
                require(two[i, j] == 0, "all singular two-source entries " + name)
        else:
            require(body > 0, "actual fixture vacuum margin")
            require(two / body == -operator.inv() * CHARGE.inv(),
                    "ordered positive-exponent covariance sign")
        for sign in (1, -1):
            indices = tuple(i for line in LINES[sign] for i in line)
            for i, j in combinations(indices, 2):
                require(two[i, j] == (-CHARGE.inv()[i, j]) * body,
                        "pointwise same-Weyl contact including singular strata")
            pair = bilinear_pair(raw, sign)
            expected_positive = name == ("positive_quartet" if sign == 1
                                         else "negative_quartet")
            require(pair > 0 if expected_positive else pair == 0,
                    "complete centered site-pair support " + name)
        fields[name] = (body, two, raw)

    mixtures = []
    for weights in ((2, 3, 5, 7, 11), (13, 2, 19, 3, 5), (1, 17, 2, 29, 7)):
        ordered = list(fields.values())
        scalar = sum(weight * field[0] for weight, field in zip(weights, ordered))
        two = sum((weight * field[1] for weight, field in zip(weights, ordered)),
                  sp.zeros(SIZE)) / scalar
        require(scalar > 0, "whole mixture has positive original body")
        predictions = []
        for sign in (1, -1):
            actual = sum(weight * bilinear_pair(field[2], sign)
                         for weight, field in zip(weights, ordered)) / scalar
            gaussian = bilinear_pair(wick_raw(two), sign)
            require(gaussian == 0, "complete matching-Wick prediction")
            require(actual > 0, "undivided saturated source Wick excess")
            vacuum_only = bilinear_pair(ordered[0][2], sign) / ordered[0][0]
            require(vacuum_only == 0, "vacuum-only covariance mixture misses excess")
            for a, b in LINES[sign][:3]:
                for c, d in LINES[sign][3:]:
                    require(two[a, c] * two[b, d] == 0,
                            "first cross contraction vanishes")
                    require(two[a, d] * two[b, c] == 0,
                            "second cross contraction vanishes")
            predictions.append(str(actual))
        mixtures.append({"positive_weights": list(weights),
                         "body": str(scalar),
                         "positive_chirality_excess": predictions[0],
                         "negative_chirality_excess": predictions[1],
                         "complete_wick_predictions": ["0", "0"]})

    # A genuinely Gaussian fixture can have nonzero connected composites.
    # D05 must subtract all Wick pairings, not only the one-point product.
    gaussian_covariance = -CHARGE.inv()
    a, b = LINES[1][0]
    c, d = LINES[1][3]
    gaussian_covariance[a, c] = sp.Rational(1, 3)
    gaussian_covariance[c, a] = -sp.Rational(1, 3)
    gaussian_covariance[b, d] = sp.Rational(2, 5)
    gaussian_covariance[d, b] = -sp.Rational(2, 5)
    gaussian_four = wick_raw(gaussian_covariance)((a, b, c, d))
    gaussian_berezin = complete_berezin(-gaussian_covariance.inv())
    gaussian_body = gaussian_berezin(())
    require(gaussian_body != 0, "independent Gaussian negative-control denominator")
    actual_gaussian_four = gaussian_berezin((a, b, c, d)) / gaussian_body
    require(actual_gaussian_four == gaussian_four,
            "independent full Gaussian Berezin coefficient matches all Wick pairings")
    connected_composite = (actual_gaussian_four
                           - gaussian_berezin((a, b)) * gaussian_berezin((c, d))
                           / gaussian_body ** 2)
    require(connected_composite == -sp.Rational(2, 15),
            "nonzero connected composite is not an interaction proof")
    require(actual_gaussian_four - wick_raw(gaussian_covariance)((a, b, c, d)) == 0,
            "full Wick subtraction rejects Gaussian false positive")
    return {"assertions": ASSERTIONS, "matrix_dimension": SIZE,
            "coordinate_content": "two complete four-spin, three-color site blocks",
            "kernel_strata": list(cases), "mixtures": mixtures,
            "gaussian_connected_composite_false_positive": "-2/15",
            "scope": "Exact finite source algebra only; no lattice gauge integration or continuum estimate."}


if __name__ == "__main__":
    receipt = run()
    receipt["verifier_sha256"] = hashlib.sha256(Path(__file__).read_bytes()).hexdigest()
    print(json.dumps(receipt, indent=2, sort_keys=True))
