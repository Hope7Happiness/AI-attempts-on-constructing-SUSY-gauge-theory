"""Re-prove exactness on the unprojected word coordinates, all output rows included."""

import json, shutil, sys, collections
from pathlib import Path

here = Path(__file__).resolve().parent
sys.path.insert(0, str(here))
from generate_lean import join, sha, emit
from generate_split import chunks, source, digest
from singlet_panel import src, src_hash, tables
from generate_lean import dump

adir = here / "ambient"
adigest = "a7cee4d2e82139753e748df408cd8d613dc698163196942018393741f3b19298"
core = "fb774a12755c3011782f525f287e10e37c4b10dd35414958749413eb3354c7e3"


def load(p, h):
    assert sha(p) == h
    return json.loads(p.read_bytes())


def generate(dest, subset=None):
    assert __debug__ and sys.platform.startswith("linux")
    assert sha(here / "RawCore.lean") == core
    dest.mkdir()
    info = {}
    shutil.copyfile(here / "RawCore.lean", dest / "RawCore.lean")
    info["RawCore"] = dict(sha256=core, imports=["SingletCore"], kind="core")

    def write(name, imports, body, desc, **kw):
        assert name not in info
        emit(dest, name, imports, body, desc, info, **kw)

    weights = {x["name"]: x for x in load(src / "list.json", src_hash)}
    singlet = {x["name"]: x for x in load(source / "list.json", digest)}
    parts = []
    for r in load(adir / "list.json", adigest):
        mod = r["name"]
        if subset and mod not in subset:
            continue
        ce, left, mid = r["ce"], r["left"], r["mid"]
        a, m, u, v, t, d = (r[k] for k in ("a", "m", "u", "v", "t", "d"))
        e, f = weights[left]["b"], weights[mid]["b"]
        ns = "Raw" + mod[1:]
        p = "Weight" + left[1:]
        q = "Weight" + mid[1:]
        z = "Block" + ce[1:]
        U = load(src / (left + ".json"), weights[left]["sha256"])["A"]
        V = load(src / (mid + ".json"), weights[mid]["sha256"])["A"]
        L = load(source / (ce + ".json"), singlet[ce]["sha256"])
        data = load(adir / (mod + ".json"), r["sha256"])
        assert len(U) == u and len(V) == v == len(data["X"]) and len(data["Y"]) == t
        assert weights[mid]["sector"] == r["sector"] == singlet[ce]["sector"]
        assert (
            weights[left]["chart"] == ce == weights[mid]["chart"]
            and weights[left]["part"] == "prev"
        )
        assert weights[left]["a"] == a and weights[mid]["a"] == m
        start = "open SparseInverse.Split\nnamespace " + ns + "\n"
        end = "end " + ns + "\n"
        desc = f"sector {r['sector']} basis {left} {mid} original-source-sha256={r['sha256']}"
        pages, defs = tables(mod, start, end, desc, data, dict(X=u, Y=v), write)
        body = (
            start
            + defs
            + f"""def testIn := incomingTest {u} {p}.A {q}.A X {z}.A
def testOut := outgoingTest {v} {m} {q}.A Y {z}.A
def testLift := splitTest {a} {t} {z}.A (compose Y {q}.A) {z}.H {z}.S {d}
"""
        )
        write(
            mod,
            pages + [left + "Exact", mid + "Exact", ce + "Checked", "RawCore"],
            body + end,
            desc,
            kind="maps",
            i=mod,
        )

        def cost(mat, r):
            return sum(len(mat[i]) + 1 for i, _ in r)

        def active(r):
            s = collections.defaultdict(int)
            for j, y in r:
                for i, x in V[j]:
                    s[i] += x * y
            return [(j, y) for j, y in s.items() if y]

        projectCost = [cost(V, row) for row in data["Y"]]
        costs = {
            "In": [
                cost(U, x) + cost(L["A"], w) + 1
                for x, w in zip(data["X"], V, strict=True)
            ],
            "Out": [
                p0 + cost(L["A"], active(y)) + 1
                for p0, y in zip(projectCost, data["Y"], strict=True)
            ],
            "Lift": [
                cost(L["H"], am) + sum(projectCost[i] + 1 for i, _ in rr) + 1
                for rr, am in zip(L["S"], L["A"], strict=True)
            ],
        }
        proofs = {}
        proofs_deps = []
        for op, work in costs.items():
            pieces = list(chunks(work, limit=525, cap=24))
            terms = []
            perPage = 8 if op != "Lift" else 5
            for first in range(0, len(pieces), perPage):
                page = pieces[first : first + perPage]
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
                proofs_deps.append(key)
            proofs[op] = (
                join(terms, "On.join")
                if terms
                else f"(On.batch_ok (test := test{op}) (lo := 0) (n := 0) rfl)"
            )
        stmt = f"AmbientExact M {u} {v} {t} {e} {f} {p}.G {q}.G"
        out = (
            start
            + f"""theorem square : SparseInverse.Split.Square {u} {v} {a} {m} {t}
    {p}.A {q}.A X Y {z}.A {z}.H {z}.S {d} where
  incoming := {proofs["In"]}
  outgoing := {proofs["Out"]}
  splitRows := {proofs["Lift"]}
  domainH := {z}.witness.domainH
  nonzero := {z}.witness.nonzero

theorem exactness {{W : Type _}} (M : ZModule W) (hu : RationalAction M) :
    {stmt} X Y :=
  square.transfer M hu ({p}.spanning M hu) ({q}.spanning M hu) {q}.frame.insideA
#print axioms square
#print axioms exactness
"""
        )
        write(mod + "Raw", proofs_deps, out + end, desc, kind="block", i=mod)
        parts.append((mod + "Raw", f"({stmt} {ns}.X {ns}.Y)", f"({ns}.exactness M hu)"))
    imports, statements, proofs = zip(*parts)
    if not subset:
        assert len(parts) == 24
    body = "open SparseInverse.Split\n"
    body += (
        "def OriginalKernels {W : Type _} (M : ZModule W) : Prop :=\n  "
        + join(statements, "And")
        + "\n"
    )
    body += (
        "theorem ceOriginal {W : Type _} (M : ZModule W) (hu : RationalAction M) : OriginalKernels M :=\n  "
        + join(proofs, "And.intro")
        + "\n#print axioms ceOriginal\n"
    )
    write(
        "WordExact",
        list(imports),
        body,
        "Raw coordinate theorem. The differential is multiplied throughout by 25200.",
        kind="complete",
    )
    dump(dest / "modules.json", info)
    print(len(info), collections.Counter(x["kind"] for x in info.values()), flush=True)


if __name__ == "__main__":
    generate(Path(sys.argv[1]), set(sys.argv[2:]) or None)
