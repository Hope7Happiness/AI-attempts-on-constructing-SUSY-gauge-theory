"""Generate an integer proof, including every empty joint raising kernel.
Large tables are partitioned only in their presentation; equations address one
and the same matrix. No per-batch reindexing of rows, columns or equations.
"""

import sys, json, shutil, collections
from pathlib import Path

here = Path(__file__).resolve().parent
sys.path.insert(0, str(here))
from generate_lean import row, sha, join, emit
from generate_split import chunks
from generate_lean import dump

src = here / "singlets"
src_hash = "43bf7d4676fa1fce76645bc4608bcdff906ddc7cb3fb00851f4a82c7376a1936"
core = "346f5a1bd5aa01d6141988a72fcb3526bc1d67969b2d671c45953c62472e1784"


def lookup(exprs):
    if not exprs:
        return "[]"
    if len(exprs) == 1:
        return exprs[0][1]
    k = len(exprs) // 2
    return f"(if j < {exprs[k][0]} then {lookup(exprs[:k])} else {lookup(exprs[k:])})"


def tables(mod, start, end, desc, arr, width, emitone):
    sources = []
    decl = ""
    for key, n in width.items():
        rows = arr[key]
        for r in rows:
            assert [i for i, z in r] == sorted(set(i for i, z in r))
            assert all(
                type(i) == type(z) == int and 0 <= i < n and z != 0 for i, z in r
            )
        refs = []
        for lo, hi, cost in chunks([len(r) + 1 for r in rows], limit=2300, cap=448):
            name = f"{mod}{key}Data{lo}"
            text = start
            for i in range(lo, hi):
                text += f"def r{key}{i} : Row := {row(rows[i])}\n"
            small = []
            for j in range(lo, hi, 32):
                tail = min(hi, j + 32)
                ex = lookup([(i, f"r{key}{i}") for i in range(j, tail)])
                arg = "j" if tail - j > 1 else "_j"
                text += f"def s{key}{j} ({arg} : Nat) : Row := {ex}\n"
                small.append((j, f"s{key}{j} j"))
            arg = "j"
            text += f"def p{key}{lo} ({arg} : Nat) : Row := {lookup(small)}\n"
            refs.append((lo, f"p{key}{lo} j"))
            emitone(
                name,
                ["SingletCore"],
                text + end,
                desc,
                kind="page",
                op=key,
                lo=lo,
                hi=hi,
                i=mod,
                work=cost,
            )
            sources.append(name)
        if refs:
            decl += f"def {key} (j : Nat) : Row := if j < {len(rows)} then {lookup(refs)} else []\n"
        else:
            decl += f"def {key} (_j : Nat) : Row := []\n"
    return sources, decl


def generate(dest, subset=None):
    assert __debug__ and sys.platform.startswith("linux")
    assert sha(src / "list.json") == src_hash and sha(here / "SingletCore.lean") == core
    dest.mkdir()
    info = {}
    shutil.copyfile(here / "SingletCore.lean", dest / "SingletCore.lean")
    info["SingletCore"] = dict(sha256=core, imports=["Split"], kind="core")

    def write(name, imports, body, desc, **kw):
        assert name not in info
        emit(dest, name, imports, body, desc, info, **kw)

    summary = []
    for rec in json.loads((src / "list.json").read_text()):
        mod = rec["name"]
        if subset is not None and mod not in subset:
            continue
        assert sha(src / (mod + ".json")) == rec["sha256"]
        assert sha(src / (mod + ".words.json")) == rec["word_sha256"]
        v = json.loads((src / (mod + ".json")).read_text())
        a, m, b, d = (v[k] for k in ("a", "m", "b", "d"))
        assert (
            d > 0
            and len(v["A"]) == len(v["S"]) == m
            and len(v["G"]) == b
            and len(v["H"]) == a
        )
        ns = "Weight" + mod[1:]
        start = "open SparseInverse.Split\nnamespace " + ns + "\n"
        end = "end " + ns + "\n"
        desc = f"sector {rec['sector']} coefficients={rec['sha256']} words={rec['word_sha256']}"
        sources, defs = tables(
            mod, start, end, desc, v, dict(A=a, G=m, H=m, S=b), write
        )
        body = (
            start
            + defs
            + f"""def testGA := cycleTest {m} A G
def testSplit := splitTest {a} {b} A G H S {d}
def testH := fun j => inside (H j) {m}
def testInv := fun j => check A (H j) j {d}
"""
        )
        write(mod, sources, body + end, desc, kind="maps", i=mod, a=a, m=m, b=b)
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
            "Inv": [sum(len(v["A"][j]) for j, _ in r) + len(r) for r in v["H"]],
        }
        proofs = {}
        pages = []
        for op, cost in costs.items():
            pieces = list(chunks(cost, limit=495, cap=30))
            terms = []
            for first in range(0, len(pieces), 8):
                page = pieces[first : first + 8]
                key = f"{mod}{op}{page[0][0]}"
                body = start
                for lo, hi, c in page:
                    name = f"check{op}_{lo}"
                    body += f"""theorem {name} : On test{op} {lo} {hi} :=
  On.batch_ok (test := test{op}) (lo := {lo}) (n := {hi - lo}) (by decide +kernel)
#print axioms {name}
"""
                    terms.append(name)
                write(
                    key,
                    [mod],
                    body + end,
                    desc,
                    kind="batch",
                    i=mod,
                    op=op,
                    ranges=page,
                    work=sum(p[2] for p in page),
                )
                pages.append(key)
            proofs[op] = (
                join(terms, "On.join")
                if terms
                else f"(On.batch_ok (test := test{op}) (lo := 0) (n := 0) rfl)"
            )
        out = (
            start
            + f"""theorem frame : Frame {a} {m} {b} A G H S {d} where
  nonzero := by decide +kernel
  square := {proofs["GA"]}
  split := {proofs["Split"]}
  domainH := {proofs["H"]}
  inverse := {proofs["Inv"]}
theorem spanning {{V : Type _}} (M : ZModule V) (hu : RationalAction M) :
    SpansKernel M {a} {m} {b} A G :=
  frame.basis M hu
#print axioms frame
#print axioms spanning
"""
        )
        write(mod + "Exact", pages, out + end, desc, kind="block", i=mod)
        summary.append(
            (
                mod + "Exact",
                f"(SpansKernel M {a} {m} {b} {ns}.A {ns}.G)",
                f"({ns}.spanning M hu)",
            )
        )
    imports, statements, proofs = zip(*summary)
    if subset is None:
        assert len(summary) == 61
    body = "open SparseInverse.Split\n"
    body += (
        "def FullKernels {V : Type _} (M : ZModule V) : Prop :=\n  "
        + join(statements, "And")
        + "\n"
    )
    body += (
        "theorem ceSinglets {V : Type _} (M : ZModule V) (hu : RationalAction M) : FullKernels M :=\n  "
        + join(proofs, "And.intro")
        + "\n#print axioms ceSinglets\n"
    )
    write(
        "Kernels",
        list(imports),
        body,
        "All listed joint raising kernels. These are linear equations on indexed coordinates.",
        kind="complete",
    )
    dump(dest / "modules.json", info)
    print(len(info), collections.Counter(x["kind"] for x in info.values()), flush=True)


if __name__ == "__main__":
    generate(Path(sys.argv[1]), set(sys.argv[2:]) or None)
