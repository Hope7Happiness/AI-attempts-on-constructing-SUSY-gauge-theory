"""Build direct integer homotopies from the entire invariant domain, without rank inference."""

from pathlib import Path
import math, json, sys
from fractions import Fraction as Q
from collections import defaultdict

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from build_matrix import A, R, IN, axpy
from generate_lean import sha, MATS, LIST

S = A.S
dest = HERE / "complexes"


def norm(row):
    d = math.gcd(*row.values())
    if row[min(row)] < 0:
        d = -d
    return d, tuple(sorted((i, j // d) for i, j in row.items()))


def rows(cols, n):
    out = [{} for _ in range(n)]
    for j, col in enumerate(cols):
        for i, z in col.items():
            assert 0 <= i < n and z != 0
            out[i][j] = z
    return out


def times(row, mat):
    out = {}
    for j, c in row.items():
        axpy(out, c, mat[j])
    return out


def ints(mat, d):
    out = []
    for row in mat:
        u = {k: int(v * d) for k, v in row.items()}
        assert all(u[k] == v * d != 0 for k, v in row.items())
        out.append(u)
    return out


def lcm(mat):
    return math.lcm(*(v.denominator for row in mat for v in row.values()))


def file(name, obj):
    p = dest / name
    with p.open("w") as f:
        json.dump(obj, f, separators=(",", ":"), sort_keys=True)
        f.write("\n")
    return sha(p)


def expand(vs):
    return [[[x, *k] for k, x in sorted(col.items())] for col in vs]


def all_basis(model, parts, record):
    basis = []
    for block, dim in sorted(parts):
        independent = A.Minor()
        for v in model.singlet(block):
            if not independent.insert(len(basis), v):
                continue
            basis.append(v)
            assert all(tuple(model.type_id[i] for i in w) == block for w in v)
            for spin in model.moves:
                assert not R.apply(v, model, spin, False)
            if len(independent.piv) == dim:
                break
        assert len(independent.piv) == dim
    img = [R.apply(col, model, model.D, True) for col in basis]
    if parts:
        assert record["source"] == A.vectors_digest(basis) and record[
            "image"
        ] == A.vectors_digest(img)
        assert record["count"] == len(basis)
        assert record["minor"]["vectors"] == expand(
            [basis[j] for j in record["minor"]["columns"]]
        )
    else:
        assert not record
    return basis, img


def generate(model, data, parts, meta, midkey, index):
    w, g, n, ch = midkey
    prev = (w, g - 1, n, ch)
    tag = "/".join(map(str, midkey))
    left = data["sectors"].get("/".join(map(str, prev)), {})
    right = data["sectors"][tag]
    U, E = all_basis(model, parts.get(prev, ()), left)
    V, D = all_basis(model, parts[midkey], right)
    a, m = len(U), len(V)
    selected = left.get("minor", {}).get("columns", [])
    complement = right["minor"]["columns"]
    tests = [tuple(mono) for mono in right["minor"]["rows"]]
    r, o = len(selected), len(complement)
    assert m == r + o > 0 and o == len(tests)
    span = S.Span()
    for i, v in enumerate(V):
        assert span.append(v, i) is None
    coordinates = [span.coordinates(t) for t in E]
    for j, v in enumerate(coordinates):
        assert times(v, V) == E[j]
    den = lcm(coordinates)
    # A = den * (25200 d incoming in singlet coordinates). Retain every column.
    acols = ints(coordinates, den)
    Amat = rows(acols, m)
    T = defaultdict(dict)
    for j, col in enumerate(D):
        for monomial, v in col.items():
            T[monomial][j] = v
    # Retain the test rows unchanged, append a primitive integer row for
    # every remaining distinct equation, and keep the entire dictionary.
    G = [T[t] for t in tests]
    idx = {}
    for i, row in enumerate(G):
        scale, pr = norm(row)
        assert pr not in idx
        idx[pr] = (i, scale)
    ambient = []
    for word, t in sorted(T.items()):
        coefficient, pr = norm(t)
        if pr not in idx:
            idx[pr] = len(G), 1
            G.append(dict(pr))
        row, scale = idx[pr]
        assert {k: v * scale for k, v in t.items()} == {
            k: v * coefficient for k, v in G[row].items()
        }
        ambient.append([row, coefficient, scale, *word])
    assert len(idx) == len(G) and set(k[0] for k in ambient) == set(range(len(G)))
    for row in G:
        assert times(row, Amat) == {}
    # F = [A_selected  B], B = standard basis vectors for the chosen outgoing columns.
    # H is the first block of F^{-1} embedded in all source coordinates.
    span = S.Span()
    for j in selected:
        assert span.append(acols[j], j) is None
    for j in complement:
        assert span.append({j: 1}, None) is None
    H = rows([span.coordinates({j: 1}) for j in range(m)], a)
    Smat = [{} for _ in range(m)]
    if o:
        rec = meta[tag]
        p = MATS / ("C%03d.json" % rec["id"])
        assert sha(p) == rec["sha256"]
        mat = json.loads(p.read_text())
        assert [
            {k: t[j] for k, j in enumerate(complement) if j in t} for t in G[:o]
        ] == [dict(t) for t in mat["rows"]]
        for j, (d, row) in zip(complement, mat["inverse"], strict=True):
            Smat[j] = {k: Q(v, d) for k, v in row}
    d = math.lcm(lcm(H), lcm(Smat))
    H, Smat = ints(H, d), ints(Smat, d)
    for i in range(m):
        out = times(Amat[i], H)
        axpy(out, 1, times(Smat[i], G))
        assert out == {i: d}, (i, len(out), d)
    mats = dict(A=Amat, H=H, G=G, S=Smat)
    desc = f"L{index:03}"
    chart = file(
        desc + ".chart.json",
        dict(
            sector=tag,
            prev=expand(U),
            mid=expand(V),
            ambient=ambient,
            ambient_order="lexicographic tuples of component indices",
            prev_den=den,
            map_scale=model.den,
            selected=selected,
            complement=complement,
            tests=tests,
        ),
    )
    digest = file(
        desc + ".json",
        dict(
            sector=tag,
            a=a,
            m=m,
            r=r,
            o=o,
            b=len(G),
            d=d,
            den=den,
            chart=chart,
            **{k: [sorted(t.items()) for t in matrix] for k, matrix in mats.items()},
        ),
    )
    cost = [
        sum(len(H[j]) for j in Amat[i]) + sum(len(G[j]) for j in Smat[i])
        for i in range(m)
    ]
    sq = [sum(len(Amat[i]) for i in t) for t in G]
    summary = dict(
        name=desc,
        sector=tag,
        a=a,
        m=m,
        r=r,
        o=o,
        b=len(G),
        ambient=len(ambient),
        d=d,
        den=den,
        entries={k: sum(map(len, v)) for k, v in mats.items()},
        max_cost=max(cost),
        max_sq=max(sq, default=0),
        cost=sum(cost),
        sq=sum(sq),
        sha256=digest,
        chart=chart,
    )
    print(
        desc,
        tag,
        a,
        m,
        r,
        o,
        len(G),
        len(ambient),
        d,
        den,
        "cost",
        max(cost),
        sum(cost),
        max(sq, default=0),
        sum(sq),
        flush=True,
    )
    return summary


def main():
    assert __debug__ and sys.platform.startswith("linux")
    dest.mkdir(exist_ok=False)
    assert sha(MATS / "list.json") == LIST
    meta = {x["sector"]: x for x in json.loads((MATS / "list.json").read_text())}
    data = json.loads((IN / "minors.json").read_text())
    model = A.Model()
    R.verify_generators(model)
    results = R.replay(model, data)
    assert model.den == 25200
    parts = {}
    for w in (-8, -4, 0):
        for g in (1, 2, 4, 5):
            for (n, ch), items in A.profile(model, g, w).items():
                parts[w, g, n, ch] = items
    assert set(parts) == {tuple(map(int, key.split("/"))) for key in data["sectors"]}
    target = sorted(k for k in parts if k[1] in (2, 5))
    records = [generate(model, data, parts, meta, k, i) for i, k in enumerate(target)]
    for (g, weight), expected in results.items():
        subset = [x for k, x in zip(target, records) if k[:2] == (2 * weight, g)]
        assert tuple(sum(x[f] for x in subset) for f in ("m", "r", "o")) == tuple(
            expected
        )
    assert sum(x["m"] for x in records) == 1531
    print(
        "PASS",
        file("list.json", records),
        len(records),
        {
            f: sum(x[f] for x in records)
            for f in ("a", "m", "b", "ambient", "cost", "sq")
        },
        flush=True,
    )


if __name__ == "__main__":
    main()
