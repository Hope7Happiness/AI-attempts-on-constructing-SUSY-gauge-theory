"""Emit concrete rows for every CE equation. No runtime interpreter or trusted rank primitive."""

import sys, json, shutil
from pathlib import Path

here = Path(__file__).resolve().parent
sys.path.insert(0, str(here))
from generate_lean import row, emit, join, sha

source = here / "complexes"
digest = "c0853b0688b14ca957734f68580aee99a44f4e91d853af86656278085ba79293"
proof = "d85ce0c803598b4826a79746a55850ef3eb3f11502fee525de50cf8cb95d23ed"


def matrix(name, rows, n):
    text = []
    for i, r in enumerate(rows):
        assert all(type(j) == type(z) == int and z != 0 and 0 <= j < n for j, z in r)
        assert sorted(set(j for j, z in r)) == [j for j, z in r]
        text.append(f"def row{name}{i} : Row := {row(r)}\n")

    def lookup(a, b):
        if a == b:
            return "[]"
        if b == a + 1:
            return "row" + name + str(a)
        m = (a + b) // 2
        return f"(if j < {m} then {lookup(a, m)} else {lookup(m, b)})"

    def pieces(a, b):
        if b - a <= 64:
            key = f"slice{name}_{a}_{b}"
            arg = "j" if b - a > 1 else "_j"
            text.append(f"def {key} ({arg} : Nat) : Row := {lookup(a, b)}\n")
            return f"{key} j"
        m = (a + b) // 2
        return f"(if j < {m} then {pieces(a, m)} else {pieces(m, b)})"

    count = len(rows)
    if count:
        text.append(
            f"def {name} (j : Nat) : Row := if j < {count} then {pieces(0, count)} else []\n"
        )
    else:
        text.append(f"def {name} (_j : Nat) : Row := []\n")
    return "".join(text)


def chunks(cost, limit=340, cap=12):
    start = total = 0
    for j, c in enumerate(cost):
        if j > start and (total + c > limit or j - start >= cap):
            yield start, j, total
            start, total = j, 0
        total += c
    if start < len(cost):
        yield start, len(cost), total


def generate(dest):
    assert sys.platform.startswith("linux") and __debug__
    dest.mkdir()
    assert sha(source / "list.json") == digest and sha(here / "Split.lean") == proof
    info = {}
    shutil.copyfile(here / "Split.lean", dest / "Split.lean")
    info["Split"] = dict(sha256=proof, imports=["CharZero"], kind="core")
    allstat = []
    for meta in json.loads((source / "list.json").read_text()):
        mod = meta["name"]
        f = source / (mod + ".json")
        assert (
            sha(f) == meta["sha256"]
            and sha(source / (mod + ".chart.json")) == meta["chart"]
        )
        v = json.loads(f.read_text())
        a, m, b, d = (v[t] for t in ("a", "m", "b", "d"))
        assert (
            len(v["A"]) == len(v["S"]) == m
            and len(v["H"]) == a
            and len(v["G"]) == b
            and d > 0
            and v["den"] == 1
        )
        ns = "Block" + mod[1:]
        start = "open SparseInverse.Split\nnamespace " + ns + "\n"
        end = "end " + ns + "\n"
        desc = f"sector {v['sector']} denominator {d} source-sha256={sha(f)} chart-sha256={meta['chart']}"
        body = start
        for var, width in zip("AGHS", [a, m, m, b]):
            body += matrix(var, v[var], width)
        body += f"""def testGA := cycleTest {m} A G
def testSplit := splitTest {a} {b} A G H S {d}
def testH := fun j => inside (H j) {m}
"""
        emit(
            dest,
            mod,
            ["Split"],
            body + end,
            desc,
            info,
            kind="rows",
            i=mod,
            a=a,
            m=m,
            b=b,
        )
        costs = {
            "GA": [sum(len(v["A"][j]) for j, _ in r) + len(r) for r in v["G"]],
            "Split": [
                sum(len(v["H"][j]) for j, _ in ar)
                + sum(len(v["G"][j]) for j, _ in sr)
                + len(ar)
                + len(sr)
                for ar, sr in zip(v["A"], v["S"], strict=True)
            ],
            "H": [len(r) for r in v["H"]],
        }
        batches = []
        proofs = {}
        for op, c in costs.items():
            pieces = list(
                chunks(c, limit=380 if op != "H" else 2200, cap=12 if op != "H" else 55)
            )
            terms = []
            for lo, hi, work in pieces:
                key = f"{mod}{op}{lo:04}"
                batches.append(key)
                name = f"check{op}_{lo}"
                body = (
                    start
                    + f"""theorem {name} : On test{op} {lo} {hi} :=
  On.batch_ok (test := test{op}) (lo := {lo}) (n := {hi - lo}) (by decide +kernel)
#print axioms {name}
"""
                    + end
                )
                emit(
                    dest,
                    key,
                    [mod],
                    body,
                    desc,
                    info,
                    kind="batch",
                    op=op,
                    i=mod,
                    lo=lo,
                    hi=hi,
                    work=work,
                )
                terms.append(name)
            proofs[op] = (
                join(terms, "On.join")
                if terms
                else f"(On.batch_ok (test := test{op}) (lo := 0) (n := 0) rfl)"
            )
        wit = f"Witness {a} {m} {b} A G H S {d}"
        body = (
            start
            + f"""theorem witness : {wit} where
  nonzero := by decide +kernel
  square := {proofs["GA"]}
  split := {proofs["Split"]}
  domainH := {proofs["H"]}
theorem exactness {{V : Type _}} (M : ZModule V) (hu : RationalAction M) :
    ExactAt M {m} {b} A G :=
  witness.rational M hu
#print axioms witness
#print axioms exactness
"""
            + end
        )
        emit(dest, mod + "Checked", batches, body, desc, info, kind="block", i=mod)
        allstat.append(
            (
                mod + "Checked",
                f"(ExactAt M {m} {b} {ns}.A {ns}.G)",
                f"({ns}.exactness M hu)",
            )
        )
    assert len(allstat) == 24
    imports, states, terms = zip(*allstat)
    body = "open SparseInverse.Split\n"
    body += (
        "def CEExact {V : Type _} (M : ZModule V) : Prop :=\n  "
        + join(states, "And")
        + "\n"
    )
    body += (
        "theorem ceDirect {V : Type _} (M : ZModule V) (hu : RationalAction M) : CEExact M :=\n  "
        + join(terms, "And.intro")
        + "\n#print axioms ceDirect\n"
    )
    emit(
        dest,
        "Direct",
        list(imports),
        body,
        "All 24 nonempty invariant CE summands",
        info,
        kind="complete",
    )
    (dest / "modules.json").write_text(
        json.dumps(info, sort_keys=True, separators=(",", ":")) + "\n"
    )
    print(
        "modules",
        len(info),
        "max batch work",
        max((v.get("work", 0), k) for k, v in info.items()),
    )


if __name__ == "__main__":
    generate(Path(sys.argv[1]))
