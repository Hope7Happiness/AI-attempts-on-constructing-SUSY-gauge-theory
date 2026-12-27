"""Check the two consecutive differentials on *all* ambient zero-weight words.

Use the same data directory as run.py. With a CUDA binary supplied, also send
the full matrices to an independent signed-integer product implementation.
"""
import argparse
from hashlib import sha256
import json
from pathlib import Path
import subprocess


INDEX = "a7cee4d2e82139753e748df408cd8d613dc698163196942018393741f3b19298"


def read(path, digest):
    data = path.read_bytes()
    if sha256(data).hexdigest() != digest:
        raise ValueError(f"wrong file digest: {path.name}")
    return json.loads(data)


def check(rows, width, height, nnz):
    assert len(rows) == height and sum(map(len, rows)) == nnz
    for row in rows:
        last = -1
        for j, x in row:
            assert type(j) is type(x) is int
            assert last < j < width and 0 < abs(x) < 2**31
            last = j


def product(x, y):
    paths = 0
    mutated = 0
    bound = 0
    for row in y:
        sums = {}
        total = 0
        for k, b in row:
            for j, a in x[k]:
                sums[j] = sums.get(j, 0) + b * a
                total += abs(b * a)
                paths += 1
        assert not any(sums.values())
        # This absolute bound works for every column and every order
        # of summation, also after the single +1 alteration in the row.
        bound = max(bound, total + 2**31)
        if sums:
            k = next(k for k, b in row if x[k])
            j, a = x[k][0]
            assert sums[j] + a != 0
            mutated += 1
    assert bound < 2**63
    return paths, mutated, bound


def send(rows, pipe):
    for row in rows:
        pipe.write(str(len(row)))
        pipe.write("".join(f" {j} {x}" for j, x in row))
        pipe.write("\n")


def main():
    if not __debug__:
        raise RuntimeError("checks require assertions")
    args = argparse.ArgumentParser(description=__doc__)
    args.add_argument("ambient", type=Path)
    args.add_argument("--cuda", type=Path, help="compiled square.cu")
    opt = args.parse_args()
    blocks = read(opt.ambient / "list.json", INDEX)
    assert [q["name"] for q in blocks] == [f"D{i:03}" for i in range(24)]
    p = None
    if opt.cuda:
        p = subprocess.Popen([str(opt.cuda.resolve())], text=True,
                             stdin=subprocess.PIPE, stdout=subprocess.PIPE)
    totals = [0] * 5
    expected = []
    for q in blocks:
        data = read(opt.ambient / (q["name"] + ".json"), q["sha256"])
        x, y = data["X"], data["Y"]
        u, v, t = q["u"], q["v"], q["t"]
        check(x, u, v, q["nnzX"])
        check(y, v, t, q["nnzY"])
        paths, mutated, bound = product(x, y)
        if p:
            p.stdin.write(f"{q['name']} {u} {v} {t}\n")
            send(x, p.stdin)
            send(y, p.stdin)
            expected.append(f"{q['name']} {u*t} {paths} {mutated}")
        print(q["name"], q["sector"], "tests", t*u, "paths", paths,
              "row controls", mutated, "bound", bound, flush=True)
        for k, z in enumerate([u, v, t, t*u, paths]):
            totals[k] += z
    if p:
        p.stdin.close()
        got = p.stdout.read().splitlines()
        p.stdout.close()
        assert p.wait() == 0 and got == expected, (got, expected)
    assert totals[:4] == [5713, 31630, 140204, 138224728]
    print("PASS", "CPU+CUDA" if p else "CPU", "u v t products paths", *totals)


if __name__ == "__main__":
    main()
