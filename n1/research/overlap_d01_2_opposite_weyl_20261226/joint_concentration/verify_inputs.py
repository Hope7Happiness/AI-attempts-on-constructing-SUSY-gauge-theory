"""Verify the exact original source trees, links and fixed gate, without checkout."""
from hashlib import sha1, sha256
from pathlib import Path
import os
import re
import subprocess

if not __debug__:
    raise RuntimeError("Assertions required")
BASE = "98a760cb80b2d11382b09f824f42670de186bc05"
FREEZE = "2ceab7367bc3dd79ec7c26d7ad9fa9b5a3629250"
R4 = "404dc1c88047cd8331e4091a9d0aa63e80979b41"
PR = "20cf2742bb4ae8c631640d0029d7f09f6a8c8008"
R5 = "4f3c7725c2ea669f925234f5459ad11215e16a2a"
TREES = {
    BASE: "9ca9c9f7ebf893ec152aa146aa5fc5a368c0e33e",
    FREEZE: "a13908134dc7fa3fa1c5d8993ea6e819ed4fe0d5",
    R4: "8249d45b173950cec93494b153cccd8ad6b3bcc2",
    PR: "a91100169a48e213781b40a0d2b4115d3a749842",
    R5: "a0038926007b1537e7c872ed816cb2f3b50761ce",
}
here = Path(__file__).resolve().parent
root = here.parents[3]
directory = str(here.parent.relative_to(root))
adjoint = "n1/research/overlap_adjoint_20261205/"


def git(*args):
    return subprocess.check_output(["git", *args], cwd=root)


def rev(ref):
    return git("rev-parse", "--verify", ref).decode().strip()


def gate(ref):
    return git("show", ref+":n1/milestones/catalog.md").split(
        b"\n#### D01.2\n", 1)[1].split(b"**Part dependencies:**", 1)[0]


def verify(ref, name):
    src = git("show", ref+":"+name)
    blob = sha1(b"blob %d\0" % len(src)+src).hexdigest()
    assert blob == rev(ref+":"+name)
    print("blob", ref, blob, len(src), name)


for ref, tree in TREES.items():
    assert rev(ref+"^{tree}") == tree
    print("tree", ref, tree)
assert gate(BASE) == gate(FREEZE)
assert b"full low-energy contribution" in gate(BASE)
print("PASS D01.2 gate identity SHA256", sha256(gate(BASE)).hexdigest())
git("merge-base", "--is-ancestor", R4, PR)
for ref, subdir, tree, count in (
        (PR, "independent_strip", "5dd5f06e628b653e51d4ba87bf31f10729cb6d2e", 9),
        (R5, "relative_shift", "0e5177b8789bc5fed5c27a40db7f0b355b536f00", 5)):
    path = directory+"/"+subdir
    assert rev(ref+":"+path) == tree
    if ref == PR:
        assert rev(R4+":"+path) == tree
    names = git("ls-tree", "-r", "--name-only", ref, "--", path).decode().splitlines()
    assert len(names) == count
    for name in names:
        verify(ref, name)
for file in ("round4_technical_review_dec27.md", "check.py", "OppositeWeyl.lean",
             "independent_resonance/check_absolute_wick.py"):
    verify(PR, directory+"/"+file)
print("PASS pinned R4, staged PR and original R5")
docs = {"AGENTS.md", "COORDINATION.md", "CONTRIBUTING.md",
        "NOVEMBER-CONSTRUCTION-PRIORITY.md", "n1/AGENTS.md",
        "n1/research/INDEX.md", "coordination/tasks.json"}
for name in ("README.md", "workflow.md", "catalog.md", "obstructions.md",
             "ledger.json", "spectral_sources_1_11.md"):
    docs.add("n1/milestones/"+name)
for name in ("antiperiodic_dec25", "running_witness_dec25", "window_border_dec25"):
    docs.add(adjoint+"check_overlap_"+name+".py")
for doc in sorted(here.glob("*.md")):
    text = re.sub(r"```.*?```", "", doc.read_text(), flags=re.S)
    assert text.count("$") % 2 == text.count("$$") % 2 == 0, doc
    for link in re.findall(r"\]\(([^)]+)\)", text):
        if link.startswith("https://"):
            continue
        path = (here/link.split("#")[0]).resolve()
        if path.parent == here:
            assert path.is_file(), path
        else:
            docs.add(str(path.relative_to(root)))
for name in sorted(docs):
    verify(BASE, name)
print("PASS pinned main documents and scripts", len(docs))
if "NOVEMBER_PDF" in os.environ:
    data = Path(os.environ["NOVEMBER_PDF"]).read_bytes()
    assert len(data) == 9137044
    h = sha256(data).hexdigest()
    assert h == "1b010c933d7fa42ac693b6f3fba27ff1a7b9e32564d811ba5f66e10c814fac24"
    print("PASS November manuscript", h, len(data))
else:
    print("Manuscript bytes skipped, optional NOVEMBER_PDF not set")
