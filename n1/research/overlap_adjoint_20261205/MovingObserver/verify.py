#!/usr/bin/env python3
"""Authenticate the written inputs and replay the original positive law and observer."""
import argparse
from hashlib import sha256
from pathlib import Path
import re
import runpy
import subprocess

HERE = Path(__file__).resolve().parent
RESEARCH = HERE.parents[1]
ROOT = RESEARCH.parents[1]
BASE = "ba64a1944b343e59a89f1c3bd82b450d1ce49f5e"
PRIOR = HERE.parent / "ObserverRank"
TREE = "127a69ece5ab1920c99989cee68e51602b76899b"
PROOF = "d773030182e7375a5b4a6ad6c15dd214901c8e85"
WRITTEN = "c89a1586bed9ecb136b0304e766b4fbfb15a6313"
REVIEW = "1126c0f794d408e088c49ca812295c9ef03367d6d80814b244286a341272a2d5"
MODULES = ["Moving" + name for name in (
    "Cut Kernel Gram Variance Loss Height Trace Local Tilt Edges Data Probability Stage "
    "Polar Solve Filter Inverse Rows Source Choice Words").split()]
IMPORT = re.compile(r"^import ([\w.]+)$", re.M)
LINK = re.compile(r"\]\(([^)#]+)")
THEOREM = re.compile(r"^theorem ([a-zA-Z0-9_]+)\b", re.M)


def git(*args):
    return subprocess.check_output(["git", *args], cwd=ROOT)


def from_git(path, commit=BASE):
    return git("show", commit + ":" + path.relative_to(ROOT).as_posix())


def pinned_files(path, revision, tree, expected):
    key = path.relative_to(ROOT).as_posix()
    if git("rev-parse", revision + ":" + key).decode().strip() != tree:
        raise ValueError("Unexpected tree for " + key)
    names = git("ls-tree", "--name-only", "-r", revision, "--", key).decode().splitlines()
    if len(names) != expected:
        raise ValueError("Changed file roster in " + key)
    result = {}
    for name in names:
        target = ROOT / name
        data = from_git(target, revision)
        disk = target.read_bytes()
        if disk != data and not (target == HERE / "README.md" and disk.startswith(data + b"\n")):
            raise ValueError("Changed source " + name)
        result[target] = data
    return result


def inputs():
    pinned_files(PRIOR, BASE, TREE, 19)
    written = pinned_files(HERE, PROOF, WRITTEN, 6)
    if sha256((HERE / "REVIEW.md").read_bytes()).hexdigest() != REVIEW:
        raise ValueError("Changed proof review")
    paths = [(HERE / edge).resolve() for data in written.values()
             for edge in LINK.findall(data.decode()) if not edge.startswith("https://")]
    external = {p for p in paths if p not in written}
    if (len(paths), len(set(paths)), len(external)) != (65, 39, 33):
        raise ValueError("Written link inventory")
    for path in external:
        path.relative_to(RESEARCH)
        if path.read_bytes() != from_git(path):
            raise ValueError("Changed proof input " + str(path))
    print("PASS 19 ObserverRank files, six reviewed texts, signed review, "
          "65 internal links including 33 distinct external inputs.", flush=True)


def sources():
    inputs()
    earlier = runpy.run_path(str(PRIOR / "verify.py"))
    replay, checker, modules, names = earlier["sources"]()
    audit = runpy.run_path(str(checker["PRIOR"] / "verify.py"))["audit_names"]
    if (len(modules), len(names)) != (185, 1159):
        raise ValueError("Donor coverage")
    if {path.stem for path in HERE.glob("*.lean")} != set(MODULES):
        raise ValueError("MovingObserver module list mismatch")
    for name in MODULES:
        data = (HERE / (name + ".lean")).read_bytes()
        code = data.decode()
        deps = IMPORT.findall(code)
        if not deps or any(dep not in modules for dep in deps):
            raise ValueError("Unresolved imports in " + name)
        reports = audit(code)
        goals = {"XuGap.MovingObserver." + theorem for theorem in THEOREM.findall(code)}
        if goals != reports or not reports or reports.intersection(names) or name in modules:
            raise ValueError("Missing or colliding theorem reports for " + name)
        names.update(reports)
        modules[name] = data, reports
    if (len(modules), len(names)) != (206, 1250):
        raise ValueError("MovingObserver scope mismatch")
    print("PASS 21 new modules / 91 theorem reports, 206 total / 1250 reports.", flush=True)
    return replay, checker, modules, names


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--sources-only", action="store_true")
    parser.add_argument("--project", type=Path, default=RESEARCH / "mass_gap_formal_20261227")
    args = parser.parse_args()
    rebuild, checked, files, declarations = sources()
    if not args.sources_only:
        rebuild(args.project.resolve(), checked, files, declarations)
