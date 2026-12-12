#!/usr/bin/env python3
"""Exact Berezin/mark replay. All twelve fine coordinates remain present.

These finite fixtures test the universal algebra, not a physical gauge integral.
"""
from collections import defaultdict
from fractions import Fraction as F
from functools import lru_cache
from itertools import product
from math import comb, factorial
from pathlib import Path
import hashlib
import json

ASSERTIONS = 0
EXTERNAL = 6
FINE = 12
FULL_FINE = (1 << FINE) - 1
ONE = {(0, 0): F(1)}


def check(condition, message):
    global ASSERTIONS
    ASSERTIONS += 1
    if not condition:
        raise AssertionError(message)


def clean(p):
    return {m: c for m, c in p.items() if c}


def add(p, q):
    out = defaultdict(F, p)
    for m, c in q.items():
        out[m] += c
    return clean(out)


def scale(p, c):
    return clean({m: c * v for m, v in p.items()})


def wedge_sign(left, right):
    parity = sum((right & ((1 << i) - 1)).bit_count()
                 for i in range(left.bit_length()) if left >> i & 1)
    return -1 if parity % 2 else 1


def mul(p, q):
    out = defaultdict(F)
    for (lo, le), lc in p.items():
        for (ro, re), rc in q.items():
            if lo & ro or le & re:
                continue
            out[(lo | ro, le | re)] += lc * rc * wedge_sign(lo, ro)
    return clean(out)


def exterior(i):
    return {(1 << i, 0): F(1)}


def even(i):
    return {(0, 1 << i): F(1)}


def word(*indices):
    out = ONE
    for i in indices:
        out = mul(out, exterior(EXTERNAL + i))
    return out


def exp_nilpotent(p, order):
    out, term = dict(ONE), dict(ONE)
    for k in range(1, order + 1):
        term = scale(mul(term, p), F(1, k))
        out = add(out, term)
        if not term:
            break
    check(not mul(term, p), "exponential retained every nilpotent order")
    return out


def log_unit(p):
    check(p.get((0, 0), F(0)) == 1, "one common normalized scalar body")
    increment = add(p, scale(ONE, -1))
    out, power = {}, dict(ONE)
    for k in range(1, EXTERNAL + 4):
        power = mul(power, increment)
        out = add(out, scale(power, F((-1) ** (k + 1), k)))
        if not power:
            break
    check(not mul(power, increment), "logarithm retained every mark order")
    return out


def inverse(matrix):
    n = len(matrix)
    rows = [list(matrix[i]) + [F(int(i == j)) for j in range(n)]
            for i in range(n)]
    for col in range(n):
        pivot = next(i for i in range(col, n) if rows[i][col])
        rows[col], rows[pivot] = rows[pivot], rows[col]
        divisor = rows[col][col]
        rows[col] = [x / divisor for x in rows[col]]
        for i in range(n):
            if i == col:
                continue
            divisor = rows[i][col]
            if divisor:
                rows[i] = [x - divisor * y for x, y in zip(rows[i], rows[col])]
    return [r[n:] for r in rows]


def gaussian_fixture(sign):
    precision = [[F(0) for _ in range(FINE)] for _ in range(FINE)]
    for i in range(0, FINE, 2):
        precision[i][i + 1] = sign * F(i // 2 + 1)
        precision[i + 1][i] = -precision[i][i + 1]
    for i in range(FINE - 2):
        precision[i][i + 2] = sign * F((-1) ** i, 7)
        precision[i + 2][i] = -precision[i][i + 2]
    inv = inverse(precision)
    covariance = [[-x for x in row] for row in inv]
    quadratic = {}
    for i in range(FINE):
        for j in range(i + 1, FINE):
            quadratic = add(quadratic, scale(word(i, j), precision[i][j]))
    gaussian = exp_nilpotent(quadratic, FINE // 2)
    pfaffian = gaussian[(FULL_FINE << EXTERNAL, 0)]
    check(pfaffian != 0, "full twelve-coordinate auxiliary scalar")
    rows = [[F(((r + 2) * (i + 1) + r) % 7 - 3, r + 2)
             for i in range(FINE)] for r in range(4)]
    linear = {}
    for r in range(4):
        for i in range(FINE):
            linear = add(linear, scale(mul(exterior(r), word(i)), rows[r][i]))
    source = exp_nilpotent(linear, 4)
    mean = []
    for i in range(FINE):
        mean.append(clean({(1 << r, 0): sum(inv[i][j] * rows[r][j]
                                          for j in range(FINE)) for r in range(4)}))

    @lru_cache(None)
    def shifted_moment(mask):
        if not mask:
            return ONE
        first_bit = mask & -mask
        first = first_bit.bit_length() - 1
        rest = mask ^ first_bit
        out = mul(mean[first], shifted_moment(rest))
        position = 0
        for j in range(FINE):
            if rest >> j & 1:
                out = add(out, scale(shifted_moment(rest ^ (1 << j)),
                                     (-1) ** position * covariance[first][j]))
                position += 1
        return out

    @lru_cache(None)
    def literal_integral(mask):
        complement = FULL_FINE ^ mask
        coefficient = gaussian.get((complement << EXTERNAL, 0), F(0))
        return coefficient * wedge_sign(mask, complement) / pfaffian

    def direct_integrate(p):
        out = defaultdict(F)
        for (odd_mask, even_mask), coefficient in p.items():
            fine_mask = odd_mask >> EXTERNAL
            out[(odd_mask & ((1 << EXTERNAL) - 1), even_mask)] += coefficient * literal_integral(fine_mask)
        return clean(out)

    source_output = direct_integrate(source)
    schur_quadratic = {}
    for r in range(4):
        for s in range(4):
            coefficient = sum(rows[r][i] * inv[i][j] * rows[s][j]
                              for i in range(FINE) for j in range(FINE)) / 2
            schur_quadratic = add(schur_quadratic,
                                  scale(mul(exterior(r), exterior(s)), coefficient))
    check(source_output == exp_nilpotent(schur_quadratic, 2),
          "literal full Berezin source integral equals complete Schur exponential")

    # Odd current, odd cubic descendant, repeated full even stress, quartic contact.
    current = {}
    for i in range(FINE):
        current = add(current, scale(word(i), F((-1) ** i * (i + 1), 13)))
    descendant = add(add(word(0, 4, 8), scale(word(3, 7, 11), F(-2, 3))),
                     add(scale(word(1, 5, 9), F(3, 5)), scale(word(10), F(2, 7))))
    stress = scale(ONE, F(3, 7))
    for i in range(0, FINE, 2):
        stress = add(stress, scale(word(i, i + 1), F(i + 1, 11)))
    stress = add(stress, add(scale(word(0, 5), F(2, 9)),
                            scale(word(7, 10), F(-4, 13))))
    contact = add(scale(ONE, F(-1, 5)),
                  add(word(0, 3, 6, 9),
                      add(scale(word(1, 4, 7, 10), F(-3, 4)),
                          scale(word(2, 5, 8, 11), F(5, 6)))))
    insertions = [current, descendant, stress, stress, contact]
    tags = [exterior(4), exterior(5), even(0), even(1), even(2)]

    direct_full, shifted_full = {}, {}
    direct_subsets = {}
    for subset in range(1 << len(insertions)):
        bare = ONE
        for i in range(len(insertions)):
            if subset >> i & 1:
                bare = mul(bare, mul(tags[i], insertions[i]))
        direct = direct_integrate(mul(source, bare))
        shifted = {}
        for (odd_mask, even_mask), coefficient in bare.items():
            external_mask = odd_mask & ((1 << EXTERNAL) - 1)
            transformed = mul({(external_mask, even_mask): coefficient},
                              shifted_moment(odd_mask >> EXTERNAL))
            shifted = add(shifted, transformed)
        shifted = mul(source_output, shifted)
        for external_mask in range(1 << EXTERNAL):
            for even_mask in range(8):
                key = (external_mask, even_mask)
                check(direct.get(key, F(0)) == shifted.get(key, F(0)),
                      f"complete source/mark coefficient: sign={sign}, subset={subset}, key={key}")
        direct_subsets[subset] = direct
        direct_full = add(direct_full, direct)
        shifted_full = add(shifted_full, shifted)

    check(direct_full == shifted_full, "same complete marked functional")
    logarithm = log_unit(direct_full)
    check(exp_nilpotent(logarithm, EXTERNAL + 3) == direct_full,
          "connected logarithm reconstructs scalar and every moment")

    def restriction(p, retained_occurrences):
        allowed_odd, allowed_even = 15, 0
        for i in range(5):
            if retained_occurrences >> i & 1:
                if i < 2:
                    allowed_odd |= 1 << (4 + i)
                else:
                    allowed_even |= 1 << (i - 2)
        return {m: c for m, c in p.items()
                if not (m[0] & ~allowed_odd or m[1] & ~allowed_even)}

    for subset in range(32):
        check(log_unit(restriction(direct_full, subset)) == restriction(logarithm, subset),
              "restriction to every smaller source family")

    # No extra factorial may be assigned to the square-free two-occurrence coefficient.
    direct_square = direct_integrate(mul(source, mul(stress, stress)))
    tagged_square = direct_subsets[(1 << 2) | (1 << 3)]
    untagged_square = {(o, e ^ 3): c for (o, e), c in tagged_square.items()}
    check(untagged_square == direct_square, "same-support even square retained exactly")
    check(any(e == 7 and o & 48 == 48 and c for (o, e), c in direct_full.items()),
          "nonzero joint odd, repeated even, and quartic contact coefficient")

    def partitions(items):
        if not items:
            yield []
            return
        first, rest = items[0], items[1:]
        for partition in partitions(rest):
            yield [[first]] + partition
            for i in range(len(partition)):
                yield partition[:i] + [[first] + partition[i]] + partition[i + 1:]

    selections = [([4, 5], [0]), ([4, 5], [0, 1]),
                  ([4, 5], [0, 1, 2]), ([0, 1, 4, 5], [0]),
                  ([0, 1], [0, 1, 2])]
    for odd_list, even_list in selections:
        labels = [(0, i) for i in odd_list] + [(1, i) for i in even_list]
        target = (sum(1 << i for i in odd_list), sum(1 << i for i in even_list))
        cumulant = {}
        for partition in partitions(labels):
            term = ONE
            for block in partition:
                mask = (sum(1 << i for kind, i in block if kind == 0),
                        sum(1 << i for kind, i in block if kind == 1))
                term = mul(term, {mask: direct_full.get(mask, F(0))})
            cumulant = add(cumulant,
                           scale(term, (-1) ** (len(partition) - 1) * factorial(len(partition) - 1)))
        check(cumulant.get(target, F(0)) == logarithm.get(target, F(0)),
              "independent graded partition cumulant")
    return {"exponent_sign": sign, "fine_coordinates": FINE,
            "original_odd_source_rows": 4, "occurrence_marks": 5,
            "normalized_polynomial_terms": len(direct_full),
            "connected_polynomial_terms": len(logarithm),
            "full_auxiliary_pfaffian": str(pfaffian)}


def combinatorial_checks():
    for n in range(2, 8):
        total = 0
        for sequence in product(range(n), repeat=n - 2):
            degrees = [1] * n
            for label in sequence:
                degrees[label] += 1
            term = 1
            for degree in degrees:
                term *= factorial(degree)
            total += term
        check(total == factorial(n - 2) * comb(3 * n - 3, n - 2),
              "exact complete tree incidence sum")
        check(total <= factorial(n - 2) * 8 ** (n - 1), "tree geometric majorant")

    for q in range(13):
        for t in (F(0), F(1, 3), F(2), F(7, 2)):
            for precision in (F(1, 16), F(2, 3), F(5)):
                term = (precision * t * t / 4) ** q / factorial(q)
                check(t ** (2 * q) == factorial(q) * (4 / precision) ** q * term,
                      "one fixed precision share, explicit factorial coefficient")
    for n in range(1, 13):
        for length in range(1, 31):
            check(length ** n <= factorial(n) * comb(length + n - 1, n),
                  "all finite contact derivative placements")
    for a in (F(1, 128), F(1, 16), F(1, 2)):
        for af in (F(1), F(17), F(1024)):
            for bf in (F(1, 3), F(9), F(400)):
                for reserve in (F(1, 1000), F(1, 8)):
                    eps = min(1 / (16 * bf), a / (16 * af), reserve / (648 * af))
                    forest = af * eps / (1 - 8 * bf * eps)
                    joined = forest / (1 - 2 * forest / a)
                    check(forest <= 2 * af * eps, "fermionic forest reserve")
                    check(joined <= 4 * af * eps, "same-support regrouping reserve")
                    check(81 * joined <= reserve / 2, "coarse-rooted original C11 primitive reserve")


def pinned_sources():
    manifest_path = Path(__file__).with_name("finite_contact_sources.json")
    if not manifest_path.exists():
        return []
    root = Path(__file__).resolve().parents[3]
    checked = []
    for entry in json.loads(manifest_path.read_text())["sources"]:
        content = (root / entry["path"]).read_bytes()
        digest = hashlib.sha1(b"blob " + str(len(content)).encode() + b"\0" + content).hexdigest()
        check(digest == entry["blob"], f"immutable source {entry['path']}")
        checked.append({"path": entry["path"], "blob": digest})
    return checked


def main():
    sources = pinned_sources()
    fixtures = [gaussian_fixture(1), gaussian_fixture(-1)]
    combinatorial_checks()
    report = {"assertions": ASSERTIONS, "arithmetic": "exact rational and integer",
              "fixtures": fixtures, "pinned_sources": sources,
              "scope": "Finite Berezin, mixed contact, source restriction, connected cumulant, and reserve identities. The uniform compact estimate is analytic, not numerical."}
    output = Path(__file__).with_name("finite_contact_forest_checks.json")
    output.write_text(json.dumps(report, indent=2) + "\n")
    print(json.dumps({"assertions": ASSERTIONS, "fixtures": fixtures,
                      "pinned_sources": len(sources), "report": str(output)}, indent=2))


if __name__ == "__main__":
    main()
