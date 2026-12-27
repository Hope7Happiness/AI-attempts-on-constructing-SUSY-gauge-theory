"""Specialize the full uncompressed word-coordinate problem to every characteristic-zero field."""

import sys, json, shutil, re
from pathlib import Path

here = Path(__file__).resolve().parent
sys.path.insert(0, str(here))
from ambient_panel import adir, adigest, load, src, src_hash, sha, emit, join


def generate(dest):
    assert __debug__ and sys.platform.startswith("linux")
    dest.mkdir()
    core = here / "RawFields.lean"
    h = "734b6a7c572ca5da7b4472facf148183a99646b5335c8a2285fef4dbe0387280"
    assert sha(core) == h
    shutil.copyfile(core, dest / core.name)
    info = {
        "RawFields": dict(
            sha256=h,
            kind="core",
            imports=re.findall(r"^import (\S+)$", core.read_text(), re.M),
        )
    }
    weights = {x["name"]: x for x in load(src / "list.json", src_hash)}
    terms = []
    used = set()
    for r in load(adir / "list.json", adigest):
        p = "Weight" + r["left"][1:]
        q = "Weight" + r["mid"][1:]
        ns = "Raw" + r["name"][1:]
        n, m, t = (r[k] for k in ("u", "v", "t"))
        e, f = weights[r["left"]]["b"], weights[r["mid"]]["b"]
        assert sha(adir / (r["name"] + ".json")) == r["sha256"]
        used.update((r["left"], r["mid"]))
        terms.append(
            (
                f"(NormalizedExact K {n} {m} {t} {e} {f} {p}.G {q}.G {ns}.X {ns}.Y)",
                f"(({ns}.exactness (overField K) (charZero_action K)).normalized {p}.frame.insideG)",
            )
        )
    assert len(terms) == 24 and len(used) == 48
    for name, r in weights.items():
        if name in used:
            continue
        assert not r["a"]
        q = "Weight" + name[1:]
        m, b = r["m"], r["b"]
        terms.append((f"(ZeroDomain K {m} {b} {q}.G)", f"({q}.frame.empty K)"))
    assert len(terms) == 37 and len(weights) == 61
    goals, args = zip(*terms)
    body = f"""open SparseInverse.Split
universe u
def AllWords (K : Type u) [Field K] : Prop :=
  {join(goals, "And")}
theorem ceWordExact (K : Type u) [Field K] [CharZero K] : AllWords K :=
  {join(args, "And.intro")}
theorem ceWordQ : AllWords ℚ := ceWordExact ℚ
theorem ceWordC : AllWords ℂ := ceWordExact ℂ
#print axioms ceWordExact
#print axioms ceWordQ
#print axioms ceWordC
"""
    emit(
        dest,
        "FullComplex",
        ["RawFields", "Kernels", "WordExact"],
        body,
        "All word matrices and empty raising kernels with the physical table divisor.",
        info,
        kind="complete",
    )
    (dest / "modules.json").write_text(
        json.dumps(info, sort_keys=True, separators=(",", ":")) + "\n"
    )


if __name__ == "__main__":
    generate(Path(sys.argv[1]))
