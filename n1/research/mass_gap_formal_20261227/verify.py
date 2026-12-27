"""Replay the exact proof modules and compute the independent Xu rubric."""
import csv
import json
import os
from pathlib import Path
import re
import runpy
import subprocess
import sys
import tempfile

HERE = Path(__file__).resolve().parent
BASE = HERE.parents[2] / "lean"
CORE = runpy.run_path(str(BASE / "verify_lean_suite.py"))
CLEAN = CORE["strip_lean_comments_and_strings"]
DECL = re.compile(
    r"(?m)^\s*(?:@\[[^\]]*\]\s*)*(?:protected\s+|noncomputable\s+)*"
    r"(?:theorem|lemma)\s+([A-Za-z0-9_'.]+)\b"
)
AUDIT = re.compile(r"'([^']+)' (?:does not depend on any axioms|depends on axioms: \[([^\]]*)\])")
EXTRA = re.compile(r"\b(?:native_decide|run_tac|axioms|opaque)\b")
REVISION = "c44e0c8ee63ca166450922a373c7409c5d26b00b"


def require(condition, message):
    if not condition:
        raise ValueError(message)


def run(*cmd, env=None):
    proc = subprocess.run(cmd, cwd=HERE, env=env, capture_output=True, text=True, timeout=360)
    if proc.returncode or proc.stderr.strip():
        raise RuntimeError(f"{cmd} exited {proc.returncode}\n{proc.stdout}\n{proc.stderr}")
    return proc.stdout.strip()


def blob(path, expected):
    require(run("git", "hash-object", str(path)) == expected, f"changed evidence {path}")


def read_inputs():
    with (HERE / "rubric.tsv").open(encoding="utf-8") as stream:
        rows = list(csv.DictReader(stream, delimiter="\t"))
    ids = [r["id"] for r in rows]
    require(len(set(ids)) == len(rows) and all(int(r["weight"]) > 0 for r in rows), "gate IDs or weights")
    require(sum(int(r["weight"]) for r in rows) == 100, "weights must total 100")
    data = json.loads((HERE / "evidence.json").read_text())
    require(set(data["evidence"]) <= set(ids), "unrecognized gate")
    require("H1" not in data["evidence"] or set(ids) == set(data["evidence"]), "missing predecessors")
    for tag, item in data["reviews"].items():
        page = HERE / item["file"]
        blob(page, item["blob"])
        content = page.read_text()
        require(item["input"] in content and "ACCEPT" in content, f"unmatched review {tag}")
    require((HERE / "lean-toolchain").read_text().strip() == "leanprover/lean4:v4.19.0", "toolchain")
    pinned = json.loads((HERE / "lake-manifest.json").read_text())["packages"]
    require([p["rev"] for p in pinned if p["name"] == "mathlib"] == [REVISION], "Mathlib pin")
    for p in pinned:
        directory = HERE / ".lake" / "packages" / p["name"]
        require(run("git", "-C", str(directory), "rev-parse", "HEAD") == p["rev"], p["name"])
    return rows, data


def audit(text, code, tag):
    flat = re.sub(r"\n[ \t]+", " ", text)
    names = set()
    for line in flat.splitlines():
        match = AUDIT.fullmatch(line)
        require(match is not None, f"{tag} unaudited compiler message {line!r}")
        name, ax = match.groups()
        found = set(ax.split(", ")) if ax else set()
        require(found <= CORE["ALLOWED_AXIOMS"], f"{tag} {name} {found}")
        require(name not in names, f"{tag} repeated declaration {name}")
        names.add(name)
    prefix = tag.split(".")[0] + "."
    public = {prefix + name for name in DECL.findall(code)}
    require(public == names and names, f"{tag} audit mismatch {public ^ names}")
    return names


def replay(data):
    require("version 4.19.0," in run("lean", "--version"), "unexpected compiler")
    expected = {tag for tag in data["modules"] if tag.startswith("XuGap.")}
    require(expected == {"XuGap." + f.stem for f in (HERE / "XuGap").glob("*.lean")}, "module list")
    checked = set()
    with tempfile.TemporaryDirectory(prefix="xu-check-") as scratch:
        out = Path(scratch)
        paths = run("lake", "env", "printenv", "LEAN_PATH").split(os.pathsep)
        local = (HERE / ".lake/build/lib/lean").resolve()
        paths = [f for f in paths if (HERE / f).resolve() != local]
        env = dict(os.environ, LEAN_PATH=os.pathsep.join([str(out), *paths]), LEAN_NUM_THREADS="2")
        for tag, pin in data["modules"].items():
            root = HERE if tag in expected else BASE
            rel = Path(*tag.split(".")).with_suffix(".lean")
            src = root / rel
            blob(src, pin)
            code = CLEAN(src.read_text(encoding="utf-8"))
            require(not CORE["FORBIDDEN_TOKENS"].search(code), f"forbidden code {tag}")
            require(not EXTRA.search(re.sub(r"#print\s+axioms", "", code)), f"extra trust {tag}")
            obj = out / rel.with_suffix(".olean")
            obj.parent.mkdir(exist_ok=True, parents=True)
            log = run("lean", "-j2", "--trust=0", "-R", str(root), "-o", str(obj), str(src), env=env)
            names = audit(log, code, tag)
            require(not names.intersection(checked), f"duplicate {tag}")
            checked.update(names)
            print(f"{tag}  {len(names)} checked", flush=True)
        umbrella = (HERE / "XuGap.lean").read_text().splitlines()
        require(umbrella and all(line.startswith("import ") and line[7:] in expected for line in umbrella),
                "unexpected umbrella content")
        require(not run("lean", "-j2", "--trust=0", "XuGap.lean", env=env), "umbrella warnings")
    return checked


def score(rows, data, checked):
    tags = set()
    for gate, record in data["evidence"].items():
        review, *theorems = record
        require(review in data["reviews"] and theorems, f"missing evidence {gate}")
        require(set(theorems) <= checked, f"{gate} unchecked {set(theorems) - checked}")
        require(not tags.intersection(theorems), f"duplicate theorem credit {gate}")
        tags.update(theorems)
    return sum(int(r["weight"]) for r in rows if r["id"] in data["evidence"])


def report(rows, data, total):
    lines = [
        "# Xu conditional mass-gap formalization",
        "",
        f"Rubric {data['version']} · **{total}/100** · SU(2) · [paper v2](https://arxiv.org/abs/2612.20720v2)",
        "",
        "This measures verified steps of the conditional deduction. The lattice construction has a separate ledger.",
        "See [scope and assumptions](README.md) and [proof pins](evidence.json).",
        "",
        "| Gate | Points | Source | Decision | Required proof |",
        "|---|---:|---|---|---|",
    ]
    for row in rows:
        evidence = data["evidence"].get(row["id"])
        decision = f'[Checked]({data["reviews"][evidence[0]]["file"]})' if evidence else "Open"
        lines.append(f'| {row["id"]} | {row["weight"]} | {row["source"]} | {decision} | {row["criterion"]} |')
    return "\n".join(lines) + "\n"


if __name__ == "__main__":
    require(sys.argv[1:] in ([], ["--render"]), "usage: verify.py [--render]")
    rows, data = read_inputs()
    checked = replay(data)
    total = score(rows, data, checked)
    page = report(rows, data, total)
    dst = HERE / "SCORE.md"
    if sys.argv[1:]:
        dst.write_text(page)
    require(dst.read_text() == page, "stale rubric page")
    print(f"Xu conditional deduction {total}/100  ({len(checked)} audited declarations)")
