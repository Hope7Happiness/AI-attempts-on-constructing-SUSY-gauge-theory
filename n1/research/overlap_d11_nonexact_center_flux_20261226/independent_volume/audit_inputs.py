"""Verify cited local input blobs from the original commit, including side checks."""
import re
import subprocess
import sys
from pathlib import Path

BASE = "2ceab7367bc3dd79ec7c26d7ad9fa9b5a3629250"
HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]
PINS = HERE / "input_blobs.tsv"
inputs = {Path(name) for name in (
    "AGENTS.md", "AGENT_BRIEFING.md", "NOVEMBER-CONSTRUCTION-PRIORITY.md",
    "COORDINATION.md", "CONTRIBUTING.md", "n1/AGENTS.md", "lean/lean-toolchain",
    "n1/milestones/README.md", "n1/milestones/workflow.md", "n1/milestones/ledger.json",
    "n1/milestones/obstructions.md", "n1/milestones/catalog.md", "n1/research/INDEX.md",
)}
for doc in HERE.glob("*.md"):
    for link in re.findall(r"\]\(([^)]+)\)", doc.read_text()):
        if link.startswith(("https://", "#")):
            continue
        p = (HERE / link.split("#")[0]).resolve()
        if not p.is_file():
            raise ValueError(f"broken local link {doc.name}: {link}")
        if p.parent != HERE:
            inputs.add(p.relative_to(ROOT))
for check in re.findall(r"check_\w+\.py", (HERE / "replay.sh").read_text()):
    if check != "check_flux.py":
        inputs.add(Path("n1/research/overlap_adjoint_20261205") / check)


def git(*cmd):
    return subprocess.check_output(["git", *cmd], cwd=ROOT, text=True).strip()


rows = []
for path in sorted(inputs):
    pin = git("rev-parse", BASE + ":" + path.as_posix())
    if git("hash-object", str(path)) != pin:
        raise ValueError(f"worktree differs from base: {path}")
    rows.append(f"{pin}\t{path}\n")

if sys.argv[1:] == ["--emit"]:
    sys.stdout.writelines(rows)
elif PINS.read_text() != "".join(rows):
    raise ValueError("input list or per-file pin differs from manifest")
else:
    print(len(inputs), "cited local input and replay blobs match", BASE)
