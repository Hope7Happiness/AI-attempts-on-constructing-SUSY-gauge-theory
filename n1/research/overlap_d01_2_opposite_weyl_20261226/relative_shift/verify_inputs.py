"""Read immutable inputs from Git. Optionally compare the original R4 archive."""
import hashlib
import os
from pathlib import Path
import re
import subprocess
import tarfile

if not __debug__:
    raise RuntimeError("Assertions required")

BASE = "6de947949c5d315ea0881985a37ab59bda31f45f"
FREEZE = "2ceab7367bc3dd79ec7c26d7ad9fa9b5a3629250"
OLD = "c26ffd1ab7b04d2df1a0c359c62a289902d50b93"
R3 = "401b93a46be8d11768580f10574b1cfeed9b24ca"
R4 = "404dc1c88047cd8331e4091a9d0aa63e80979b41"
PR = "20cf2742bb4ae8c631640d0029d7f09f6a8c8008"
TREES = {
    BASE: "123ddd8fb8ffd0a741d273526eb334aa47f3a702",
    FREEZE: "a13908134dc7fa3fa1c5d8993ea6e819ed4fe0d5",
    OLD: "407defd6f637070af641600f3103f4477cff6bb9",
    R3: "8994e44c91fcf14588991987bb406b87bf1f3bae",
    R4: "8249d45b173950cec93494b153cccd8ad6b3bcc2",
    PR: "a91100169a48e213781b40a0d2b4115d3a749842",
}
here = Path(__file__).resolve().parent
root = here.parents[3]
directory = str(here.parent.relative_to(root))
adjoint = "n1/research/overlap_adjoint_20261205/"
strip = directory+"/independent_strip"


def git(*args):
    return subprocess.check_output(["git", *args], cwd=root)


def rev(name):
    return git("rev-parse", "--verify", name).decode().strip()


def names(ref, prefix):
    return git("ls-tree", "-r", "--name-only", ref, "--", prefix).decode().splitlines()


def blob(data):
    return hashlib.sha1(b"blob %d\0" % len(data)+data).hexdigest()


def gate(ref):
    return git("show", ref+":n1/milestones/catalog.md").split(
        b"\n#### D01.2\n", 1)[1].split(b"**Part dependencies:**", 1)[0]


for sha, tree in TREES.items():
    assert rev(sha+"^{tree}") == tree
    print("tree", sha, tree)
assert gate(FREEZE) == gate(BASE)
assert b"full low-energy contribution" in gate(BASE)
print("PASS identical D01.2 gate sha256", hashlib.sha256(gate(BASE)).hexdigest())
git("merge-base", "--is-ancestor", R4, PR)
assert rev(PR+":"+strip) == rev(R4+":"+strip) == "5dd5f06e628b653e51d4ba87bf31f10729cb6d2e"
original = names(R4, strip)
assert len(original) == 9
if "R4_ARCHIVE" in os.environ:
    archive = Path(os.environ["R4_ARCHIVE"])
    h = hashlib.sha256(archive.read_bytes()).hexdigest()
    assert h == "babf9f930602357d44c64747d70251a6d6488a13ed49d6a4d779ebafef862d25"
    with tarfile.open(archive) as src:
        assert sorted(m.name for m in src if m.isfile()) == sorted(original)
        for name in original:
            assert src.extractfile(name).read() == git("show", R4+":"+name)
    print("PASS R4 archive", h, archive.stat().st_size, "bytes")
else:
    print("R4 private archive omitted, original Git subtree verified")
r3 = names(R3, directory+"/independent_resonance")+names(R3, directory+"/resolution")
for name in r3+original:
    src = R4 if name in original else R3
    assert rev(src+":"+name) == rev(PR+":"+name)
    print("preserved", rev(src+":"+name), name)
for f in ("round3_technical_review_dec26.md", "round4_technical_review_dec27.md",
          "independent_resonance/check_absolute_wick.py", "check.py", "OppositeWeyl.lean"):
    print("PR", rev(PR+":"+directory+"/"+f), f)
print("PASS preserved R3 files", len(r3), "and R4 files", len(original))
text = (here/"README.md").read_text()
assert text.count("$") % 2 == 0 and text.count("$$") % 2 == 0
docs = {"AGENTS.md", "n1/AGENTS.md", "NOVEMBER-CONSTRUCTION-PRIORITY.md",
        "COORDINATION.md", "CONTRIBUTING.md", "n1/research/INDEX.md",
        adjoint+"check_overlap_current_comparison_dec26.py"}
for f in ("README.md", "catalog.md", "workflow.md", "obstructions.md",
          "ledger.json", "spectral_sources_1_11.md"):
    docs.add("n1/milestones/"+f)
for link in re.findall(r"\]\(([^)]+)\)", text):
    if link.startswith("https://"):
        continue
    path = (here/link.split("#")[0]).resolve()
    if path.parent != here:
        docs.add(str(path.relative_to(root)))
for name in sorted(docs):
    data = git("show", BASE+":"+name)
    assert blob(data) == rev(BASE+":"+name)
    print("base", blob(data), name)
print("PASS", len(docs), "pinned main inputs")
# Identify changes, if any, in files at the R4 base read for R5.
for name in sorted(docs):
    if name.startswith(adjoint) and name in names(OLD, name):
        if rev(OLD+":"+name) != rev(BASE+":"+name):
            print("different at R4 base", name)
