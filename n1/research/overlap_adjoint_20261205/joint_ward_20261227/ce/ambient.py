"""The unprojected CE differential, on every zero-weight word in every summand.
No assumption that distinct target equations are independent or proportional.
"""

import sys, json
from pathlib import Path
from collections import defaultdict

here = Path(__file__).resolve().parent
sys.path.insert(0, str(here))
from homotopy import A, R, times, sha, file
from singlet_panel import src, src_hash
from generate_split import source, digest


def load(f, h):
    assert sha(f) == h
    return json.loads(f.read_bytes())


def read_weight(r):
    n = r["name"]
    v = load(src / (n + ".json"), r["sha256"])
    coords = load(src / (n + ".words.json"), r["word_sha256"])
    assert coords["sector"] == r["sector"] == v["sector"]
    return [tuple(w) for w in coords["words"]], [dict(x) for x in v["A"]]


def raw(M, words):
    out = defaultdict(dict)
    for j, w in enumerate(words):
        col = R.apply({w: 1}, M, M.D, True)
        assert col == M.deriv({w: 1})
        for k, c in col.items():
            out[k][j] = c
    return out


def gen(r, previous, middle, M, dest):
    def read(z):
        return {k: v for k, v in z}

    name = r["name"]
    L = load(source / (name + ".json"), r["sha256"])
    labels = load(source / (name + ".chart.json"), r["chart"])
    assert r["a"] == previous["a"] and r["m"] == middle["a"] and r["den"] == 1
    wd, U = read_weight(previous)
    wc, V = read_weight(middle)
    ain = [dict(z) for z in L["A"]]
    q = raw(M, wd)
    assert set(q) <= set(wc)
    incoming = [q.get(w, {}) for w in wc]
    for z, row in zip(incoming, V, strict=True):
        assert times(z, U) == times(row, ain)
    assert all(max(z, default=-1) < r["o"] for z in map(dict, L["S"]))
    t = raw(M, wc)
    tests = list(map(tuple, labels["tests"]))
    assert len(tests) == r["o"] == len(set(tests)) and set(tests) <= set(t)
    targets = tests + sorted(t.keys() - set(tests))
    outgoing = [t[k] for k in targets]
    images = [times(j, V) for j in outgoing]
    assert images[: r["o"]] == list(map(dict, L["G"][: r["o"]]))
    assert not any(times(g, ain) for g in images)
    amb = {tuple(k): (j, c, s) for j, c, s, *k in labels["ambient"]}
    assert set(amb) == {k for k, y in zip(targets, images, strict=True) if y}
    assert len(amb) == r["ambient"]
    rawcoeff = []
    gamma = list(map(dict, L["G"]))
    first = {}
    for i, (k, y) in enumerate(zip(targets, images, strict=True)):
        if y:
            j, c, s = amb[k]
            assert (
                c
                and s
                and {p: c * v for p, v in gamma[j].items()}
                == {p: s * v for p, v in y.items()}
            )
            first.setdefault(j, i)
            rawcoeff.append((j, c, s))
        else:
            rawcoeff.append((0, 0, 1))
    assert set(first) == set(range(r["b"]))
    assert all(
        rawcoeff[j] == (j, rawcoeff[j][1], rawcoeff[j][1]) for j in range(r["o"])
    )

    def unroll(x):
        return [sorted(z.items()) for z in x]

    idx = "D" + name[1:]
    destjson = file(
        dest / (idx + ".json"),
        dict(
            X=unroll(incoming),
            Y=unroll(outgoing),
            targets=targets,
            multipliers=rawcoeff,
            representatives=[first[j] for j in range(r["b"])],
        ),
    )
    cost = [
        sum(len(V[j]) for j in y) + sum(len(ain[j]) for j in g)
        for y, g in zip(outgoing, images, strict=True)
    ]
    term = dict(
        name=idx,
        sha256=destjson,
        sector=r["sector"],
        ce=name,
        left=previous["name"],
        mid=middle["name"],
        a=r["a"],
        m=r["m"],
        b=r["b"],
        o=r["o"],
        u=len(U),
        v=len(V),
        t=len(images),
        nonzero=len(amb),
        d=r["d"],
        nnzX=sum(map(len, incoming)),
        nnzY=sum(map(len, outgoing)),
        nnzZ=sum(map(len, images)),
        cV=sum(sum(len(V[j]) for j in y) for y in outgoing),
        cA=sum(sum(len(ain[j]) for j in g) for g in images),
        maxcost=max(cost, default=0),
        peak=max(map(len, outgoing), default=0),
    )
    print(
        "raw",
        idx,
        term["sector"],
        *(
            term[k]
            for k in (
                "u",
                "v",
                "t",
                "nonzero",
                "nnzX",
                "nnzY",
                "nnzZ",
                "cV",
                "cA",
                "maxcost",
                "peak",
            )
        ),
        flush=True,
    )
    return term


def main():
    assert __debug__ and sys.platform.startswith("linux")
    dest = here / "ambient"
    dest.mkdir()
    weights = load(src / "list.json", src_hash)
    ce = load(source / "list.json", digest)
    used = {(r["chart"], r["part"]): r for r in weights if r["a"]}
    assert len(used) == 48
    M = A.Model()
    R.verify_generators(M)
    assert M.den == 25200
    tables = [
        gen(r, used[r["name"], "prev"], used[r["name"], "mid"], M, dest) for r in ce
    ]
    assert sum(x["nonzero"] for x in tables) == 111604
    print(
        "PASS",
        file(dest / "list.json", tables),
        {
            k: sum(x[k] for x in tables)
            for k in ("u", "v", "t", "nonzero", "nnzX", "nnzY", "nnzZ", "cV", "cA")
        },
    )


if __name__ == "__main__":
    main()
