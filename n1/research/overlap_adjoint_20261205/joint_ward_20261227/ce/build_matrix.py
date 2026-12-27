"""Run on an isolated CPU node. Rebuild the characteristic-zero minors and integer left inverses."""

from pathlib import Path
import hashlib, json, math, sys
from fractions import Fraction as Q

HERE = Path(__file__).resolve().parent
IN = HERE
sys.path.insert(0, str(IN))
assert (
    hashlib.sha256((IN / "minors.json").read_bytes()).hexdigest()
    == "884afa923efe6a92cf9a07f719cb82d964f34b69bf056afe7f578806d66885ee"
)
import replay as R
import audit as A


def axpy(out, scale, row):
    for j, v in row.items():
        x = out.get(j, 0) + scale * v
        if x:
            out[j] = x
        else:
            out.pop(j, None)


def inv(rows, det):
    # Gauss-Jordan in Q with the prescribed row and column order. Never reduce mod p.
    n = len(rows)
    a = [{j: Q(v) for j, v in row.items()} for row in rows]
    b = [{j: Q(1)} for j in range(n)]
    d = Q(1)
    for j in range(n):
        v = a[j][j]
        assert v
        d *= v
        a[j] = {i: z / v for i, z in a[j].items()}
        b[j] = {i: z / v for i, z in b[j].items()}
        for i in range(n):
            if i == j or j not in a[i]:
                continue
            t = -a[i][j]
            axpy(a[i], t, a[j])
            axpy(b[i], t, b[j])
    assert d == det and a == [{i: 1} for i in range(n)]
    result = []
    for i, row in enumerate(b):
        factor = math.lcm(*(x.denominator for x in row.values()))
        w = {j: int(t * factor) for j, t in row.items()}
        z = {}
        for j, u in w.items():
            axpy(z, u, rows[j])
        assert z == {i: factor} and factor > 0
        result.append([factor, sorted(w.items())])
    return result


def main():
    assert sys.platform.startswith("linux") and __debug__
    model = A.Model()
    data = json.loads((IN / "minors.json").read_text())
    R.verify_generators(model)
    R.replay(model, data)
    out = HERE / "matrices"
    out.mkdir(exist_ok=True)
    summary = []
    for idx, (sector, entry) in enumerate(sorted(data["sectors"].items())):
        rec = entry["minor"]
        n = rec["n"]
        if not n:
            continue
        pos = {tuple(k): j for j, k in enumerate(rec["rows"])}
        assert len(pos) == len(rec["vectors"]) == n
        rows = [{} for i in range(n)]
        for j, v in enumerate(rec["vectors"]):
            src = R.verify_column(model, v, tuple(map(int, sector.split("/"))))
            for k, c in R.apply(src, model, model.D, True, pos).items():
                assert type(c) == int
                rows[pos[k]][j] = c
        det = int(rec["det"])
        inverse = inv(rows, det)
        body = dict(
            n=n,
            id=idx,
            sector=sector,
            rows=[sorted(r.items()) for r in rows],
            inverse=inverse,
            det=det,
        )
        f = out / ("C%03d.json" % idx)
        text = json.dumps(body, sort_keys=True, separators=(",", ":")) + "\n"
        f.write_text(text)
        meta = dict(
            id=idx,
            n=n,
            sector=sector,
            sha256=hashlib.sha256(text.encode()).hexdigest(),
            entries=sum(map(len, rows)),
            inverse_entries=sum(len(w) for d, w in inverse),
            max_row=max(len(w) for d, w in inverse),
            max_factor=max(d for d, w in inverse),
            bytes=len(text),
        )
        print(meta, flush=True)
        summary.append(meta)
    assert len(summary) == 47 and sum(i["n"] for i in summary) == 1531
    (out / "list.json").write_text(json.dumps(summary, sort_keys=True, indent=2) + "\n")
    print(
        "PASS 47 nonempty integer minors, 1531 positive diagonal multipliers, all inverse products exact"
    )


if __name__ == "__main__":
    main()
