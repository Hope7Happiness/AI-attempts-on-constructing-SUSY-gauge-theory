"""Check explicit sparse witnesses without singlet enumeration, search for minors or modular lifting."""

import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import itertools
import json
import math
from collections import Counter, defaultdict
from fractions import Fraction
import audit as A
import spin as S


def exterior_product(t, odd):
    """Signed permutation of odd factors; independent of the insertion sorter."""
    exterior = [u for u in t if odd[u]]
    if len(set(exterior)) != len(exterior):
        return 0
    return (-1) ** sum(u > v for u, v in itertools.combinations(exterior, 2))


def apply(v, model, table, is_odd, keep=None):
    """Insert the new string at the old position with the usual left Leibniz sign."""
    out = defaultdict(int)
    for word, x in v.items():
        coeff = x
        for i, u in enumerate(word):
            for term in table[u]:
                new = word[:i] + term[:-1] + word[i + 1 :]
                k = tuple(sorted(new))
                if keep is None or k in keep:
                    out[k] += coeff * term[-1] * exterior_product(new, model.odd)
            if is_odd and model.odd[u]:
                coeff = -coeff
    return {k: c for k, c in out.items() if c}


def verify_generators(model):
    squares = commutators = 0
    for i, w in enumerate(model.weights):
        if w > 11:
            continue
        v = {(i,): 1}
        d = apply(v, model, model.D, True)
        for table in model.moves:
            moved = apply(v, model, table, False)
            assert apply(d, model, table, False) == apply(moved, model, model.D, True)
            commutators += 1
        if w <= 9:
            assert not apply(d, model, model.D, True)
            squares += 1
    print("PASS prefix-sign D^2", squares, "and ladder commutators", commutators)


def char_tensors():
    """Use a difference of free characters before taking graded powers.
    No gradient matrices or spin decomposition are used in this count."""
    weights = Counter()

    def add(f, n, tag, sign):
        for c in S.components(tag, n):
            l, r = S.weight(c)
            w = S.BASE[f] + 2 * (n - int(sign < 0))
            weights[w, S.CHG[f], l, r, int(f in "JK")] += sign

    for f in S.FIELDS:
        for n in range(S.MIN[f], (9 - S.BASE[f]) // 2 + 1):
            add(f, n, f, 1)
            if f in "TJK":
                add(f, n + 1, dict(T="x", J="e", K="E")[f], -1)
    assert min(weights.values()) >= 0
    tensors = Counter({(0, 0, 0, 0, 0): 1})
    for (w, q, a, b, odd), m in sorted(weights.items(), reverse=True):
        if m == 0:
            continue
        for (s, k, ch, l, r), count in list(tensors.items()):
            for j in range(1, (9 - s) // w + 1):
                fact = math.comb(m, j) if odd else math.comb(m + j - 1, j)
                if fact:
                    tensors[s + j * w, k + j, ch + j * q, l + j * a, r + j * b] += (
                        count * fact
                    )
    return tensors


def n_singlets(tensors, g, w):
    answer = Counter()
    zbits = list(itertools.product((-1, 1), repeat=2))
    for z in range(min(g, 4) + 1):
        field_weight = w + g + z
        if field_weight < 0:
            continue
        for ext in itertools.combinations(zbits, z):
            xl = sum(a for a, b in ext)
            xr = sum(b for a, b in ext)
            for n in range(g - z + 1):
                m = g - z - n
                for u in range(-n, n + 1, 2):
                    for v in range(-m, m + 1, 2):
                        for k in range(field_weight // 2 + 1):
                            for charge in range(-2 * k, 2 * k + 1):
                                if (charge + m - n) % 4:
                                    continue

                                # Use the negative chamber for both factors.
                                def count(a, b):
                                    return tensors[
                                        field_weight, k, charge, a - u - xl, b - v - xr
                                    ]

                                answer[k, charge + m - n] += (
                                    count(0, 0)
                                    + count(-2, -2)
                                    - count(-2, 0)
                                    - count(0, -2)
                                )
    assert all(c >= 0 for c in answer.values())
    return +answer


def determinant(rows):
    """Rational row elimination, unit pivots. No reduction of the full CE matrix."""
    value = Fraction(1)
    for i, row in enumerate(rows):
        pivot = row.get(i)
        assert pivot, ("singular leading minor", i)
        value *= pivot
        tail = {j: Fraction(v, pivot) for j, v in row.items() if j > i}
        for k in range(i + 1, len(rows)):
            c = rows[k].pop(i, None)
            if c:
                for j, v in tail.items():
                    new = rows[k].get(j, 0) - c * v
                    if new:
                        rows[k][j] = new
                    else:
                        rows[k].pop(j, None)
    assert value.denominator == 1
    return value.numerator


def verify_column(model, terms, sector):
    w, g, n, ch = sector
    polynomial = {}
    for c, *data in terms:
        assert type(c) is int and c != 0
        assert all(type(u) is int and 0 <= u < len(model.odd) for u in data)
        word = tuple(data)
        assert word not in polynomial and tuple(sorted(word)) == word
        assert exterior_product(word, model.odd) == 1
        assert len(word) == n + g and sum(i < 8 for i in word) == g
        assert sum(model.weights[i] for i in word) == w
        assert sum(model.charge[i] for i in word) == ch and ch % 4 == 0
        assert not any(map(sum, zip(*(model.coords[i] for i in word))))
        polynomial[word] = c
    assert polynomial
    for table in model.moves:
        assert not apply(polynomial, model, table, False), "not an invariant column"
    return polynomial


def witness(model, sector, rec):
    size = rec["n"]
    cols = rec["columns"]
    rows = list(map(tuple, rec["rows"]))
    assert len(rows) == size == len(rec["vectors"]) == len(cols)
    assert len(set(rows)) == size == len(set(cols))
    positions = {r: i for i, r in enumerate(rows)}
    matrix = [{} for _ in rows]
    for j, terms in enumerate(rec["vectors"]):
        polynomial = verify_column(model, terms, sector)
        projected = apply(polynomial, model, model.D, True, positions)
        for r, c in projected.items():
            matrix[positions[r]][j] = c
    result = determinant(matrix)
    assert result and str(result) == rec["det"], ("wrong determinant", sector)
    return size


def replay(model, data):
    assert (data["blob"], data["pin"]) == (S.BLOB, S.PIN)
    assert data["denominator"] == model.den and data["D"] == A.digest(model.D)
    assert A.digest(data["jets"]) == A.digest(model.jet_report)
    assert A.digest(data["spin"]) == A.digest(model.types)
    tensors = char_tensors()
    records = {tuple(map(int, k.split("/"))): v for k, v in data["sectors"].items()}
    assert len(records) == len(data["sectors"])
    dims, ranks, result = {}, {}, {}
    for w, mid in itertools.product((-8, -4, 0), (2, 5)):
        for g in (mid - 1, mid):
            for (n, ch), m in n_singlets(tensors, g, w).items():
                key = w, g, n, ch
                dims[key] = m
                assert records[key]["count"] == m
                rec = records[key]["minor"]
                assert all(0 <= c < m for c in rec["columns"])
                ranks[key] = witness(model, key, rec)
                A.memory()
        d = a = b = 0
        for n, ch in {
            (n, ch) for t, g, n, ch in dims if t == w and g in (mid - 1, mid)
        }:
            c = dims.get((w, mid, n, ch), 0)
            i = ranks.get((w, mid - 1, n, ch), 0)
            j = ranks.get((w, mid, n, ch), 0)
            assert i + j == c, (
                "insufficient or impossible minors",
                w,
                mid,
                n,
                ch,
                c,
                i,
                j,
            )
            d += c
            a += i
            b += j
        print(
            "PASS rational replay H",
            mid,
            "weight",
            w // 2,
            "middle",
            d,
            "in",
            a,
            "out",
            b,
        )
        result[mid, w // 2] = d, a, b
    assert set(records) == set(dims)
    A.compare(result)
    print(
        "PASS sectors",
        len(records),
        "nonempty minors",
        sum(u > 0 for u in ranks.values()),
        "selected source columns",
        sum(ranks.values()),
        "max order",
        max(ranks.values()),
        "peak MiB",
        A.memory(),
    )
    return result


if __name__ == "__main__":
    model = A.Model()
    verify_generators(model)
    data = json.loads((HERE / "minors.json").read_text())
    replay(model, data)
