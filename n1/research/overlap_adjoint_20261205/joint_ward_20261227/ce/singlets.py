"""Exact splitting of the two raising maps on every relevant Cartan-zero word.

Each block is one (weight, degree, tensor
count, integral charge). No decomposition by Weyl character and no division
in a finite field. The input chart order is the order used for the invariant blocks.
"""

import json, sys, math
from collections import defaultdict
from itertools import combinations_with_replacement
from pathlib import Path

here = Path(__file__).resolve().parent
sys.path.insert(0, str(here))
from homotopy import A, R, S, sha, axpy, times, rows, ints, lcm, file
from generate_split import digest, source


def raw_files():
    assert sha(source / "list.json") == digest
    domain = {}
    for r in json.loads((source / "list.json").read_text()):
        p = source / (r["name"] + ".chart.json")
        assert sha(p) == r["chart"]
        ch = json.loads(p.read_text())
        assert ch["prev_den"] == 1 and ch["map_scale"] == 25200
        w, g, n, q = map(int, ch["sector"].split("/"))
        for deg, key in [(g - 1, "prev"), (g, "mid")]:
            assert (w, deg, n, q) not in domain
            domain[w, deg, n, q] = [r["name"], key, ch[key]]
    return domain


def cartan(m):
    assert min(m.weights[8:]) >= 2 and all(abs(c) <= 2 for c in m.charge[8:])
    pool = sorted(range(8, len(m.odd)), key=lambda i: (m.weights[i], i))
    fm = defaultdict(list)

    def extend(start, w, q, l, r, v):
        fm[w, q, l, r].append(tuple(sorted(v)))
        for j in range(start, len(pool)):
            t = pool[j]
            h = w + m.weights[t]
            if h > 9:
                break
            a, b = m.coords[t]
            extend(j + m.odd[t], h, q + m.charge[t], l + a, r + b, v + (t,))

    extend(0, 0, 0, 0, 0, ())
    groups = defaultdict(list)
    for g in (1, 2, 4, 5):
        for ghost in combinations_with_replacement(range(8), g):
            if any(m.odd[t] and t == u for t, u in zip(ghost, ghost[1:])):
                continue
            v = sum(m.weights[i] for i in ghost)
            charge = sum(m.charge[i] for i in ghost)
            a = sum(m.coords[i][0] for i in ghost)
            b = sum(m.coords[i][1] for i in ghost)
            for w in (-8, -4, 0):
                budget = w - v
                if budget < 0:
                    continue
                assert budget <= 9
                for c in range(-budget, budget + 1):
                    if (c + charge) % 4:
                        continue
                    for t in fm.get((budget, c, -a, -b), ()):
                        groups[w, g, len(t), charge + c].append(ghost + t)
    assert sum(len(v) for v in groups.values()) == 37398
    return {k: sorted(v) for k, v in groups.items()}


def right_split(A, G, a, m, b):
    # Extract coordinates by choosing sparse point evaluations on the singlet image.
    E = S.Span()
    for i, y in sorted(enumerate(A), key=lambda p: (len(p[1]), p[0])):
        if y:
            E.append(y, i)
        if len(E.p) == a:
            break
    assert len(E.p) == a
    H = [E.coordinates({i: 1}) for i in range(a)]
    for i, h in enumerate(H):
        assert times(h, A) == {i: 1}
    # Rows of I-AH annihilate every basis column. Explicitly lift each to
    # the span of the FULL joint raising system, including all zero-singlet sectors.
    F = S.Span()
    for j, y in sorted(enumerate(G), key=lambda p: (len(p[1]), p[0])):
        F.append(y, j)
        if len(F.p) == m - a:
            break
    assert len(F.p) == m - a
    SS = []
    for i, row in enumerate(A):
        residue = {i: 1}
        axpy(residue, -1, times(row, H))
        s = F.coordinates(residue)
        assert times(s, G) == residue
        SS.append(s)
    d = math.lcm(lcm(H), lcm(SS))
    return ints(H, d), ints(SS, d), d


def build(i, sector, words, record, M, dest):
    n = len(words)
    assert n and len(set(words)) == n
    chart, part, basis = record
    a = len(basis)
    pos = {w: j for j, w in enumerate(words)}
    cols = []
    for vec in basis:
        z = {pos[tuple(u)]: v for v, *u in vec}
        assert len(z) == len(vec) > 0
        cols.append(z)
    B = rows(cols, n)
    by = defaultdict(dict)
    for j, w in enumerate(words):
        for hand in (0, 2):
            step = R.apply({w: 1}, M, M.moves[hand], False)
            assert step == M.deriv({w: 1}, hand)
            for target, v in step.items():
                by[(hand,) + target][j] = v
    keys = sorted(by)
    G = [by[k] for k in keys]
    assert not any(times(r, B) for r in G)
    b = len(G)
    H, T, d = right_split(B, G, a, n, b)
    for k, r in enumerate(H):
        assert times(r, B) == {k: d}
    for k, (r, t) in enumerate(zip(B, T, strict=True)):
        out = times(r, H)
        axpy(out, 1, times(t, G))
        assert out == {k: d}
    name = f"W{i:03d}"
    tag = "/".join(map(str, sector))
    arrays = {
        s: [sorted(r.items()) for r in tab] for s, tab in zip("AGHS", [B, G, H, T])
    }
    nnz = {s: sum(map(len, arr)) for s, arr in arrays.items()}
    label = file(
        dest / (name + ".words.json"),
        dict(sector=tag, chart=chart, part=part, words=words, ladders=keys),
    )
    q = dict(a=a, m=n, b=b, d=d, sector=tag, word_sha256=label, **arrays)
    h = file(dest / (name + ".json"), q)
    cost = sum(sum(len(G[k]) for k in r) for r in T)
    print(name, tag, chart, part, a, n, b, "d", d, "cost", cost, "nnz", nnz, flush=True)
    return dict(
        name=name,
        sector=tag,
        sha256=h,
        word_sha256=label,
        chart=chart,
        part=part,
        a=a,
        m=n,
        b=b,
        d=d,
        nnz=nnz,
        cost=cost,
    )


def main():
    assert __debug__ and sys.platform.startswith("linux")
    dest = here / "singlets"
    dest.mkdir()
    records = raw_files()
    model = A.Model()
    R.verify_generators(model)
    blocks = cartan(model)
    assert all(key in blocks or not record[-1] for key, record in records.items())
    print("inventory", len(blocks), "blocks", len(records), "named", flush=True)
    terms = [
        build(i, key, v, records.get(key, ("none", "none", [])), model, dest)
        for i, (key, v) in enumerate(sorted(blocks.items()))
    ]
    assert sum(r["a"] for r in terms) == 1977
    assert sum(r["a"] > 0 for r in terms) == 48
    assert sum(r["m"] for r in terms) == 37398
    at = file(dest / "list.json", terms)
    print(
        "PASS",
        at,
        len(terms),
        {k: sum(x[k] for x in terms) for k in ("a", "m", "b", "cost")},
        {k: sum(x["nnz"][k] for x in terms) for k in "AGHS"},
        flush=True,
    )


if __name__ == "__main__":
    main()
