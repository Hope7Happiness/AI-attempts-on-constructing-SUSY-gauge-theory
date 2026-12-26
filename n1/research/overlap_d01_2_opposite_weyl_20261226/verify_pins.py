"""Check that local source links read the exact frozen upstream tree."""
from pathlib import Path
import re
import subprocess

BASE = "2ceab7367bc3dd79ec7c26d7ad9fa9b5a3629250"
HERE = Path(__file__).resolve().parent


def git(*args):
    return subprocess.check_output(["git", *args], cwd=HERE)


ROOT = Path(git("rev-parse", "--show-toplevel").decode().strip())
inputs = set()
for doc in HERE.glob("*.md"):
    text = doc.read_text(encoding="utf-8")
    if BASE not in text or text.count("$$") % 2 or text.count("$") % 2:
        raise ValueError(f"Check pin or math delimiters in {doc}")
    for href in re.findall(r"\]\(([^)]+)\)", text):
        if href.startswith("https://"):
            continue
        path = (HERE / href.split("#", 1)[0]).resolve(strict=True)
        if path.parent != HERE:
            inputs.add(path.relative_to(ROOT))
print(f"Found {len(inputs)} distinct local upstream references")
for name in ["ledger.json", "workflow.md", "catalog.md", "obstructions.md"]:
    inputs.add(Path("n1/milestones", name))
for name in ["check_overlap_window_border_dec25.py", "check_overlap_occupied_words_dec24.py"]:
    inputs.add(Path("n1/research/overlap_adjoint_20261205", name))
for path in sorted(inputs):
    rev = f"{BASE}:{path.as_posix()}"
    if (ROOT / path).read_bytes() != git("show", rev):
        raise ValueError(f"File differs from {rev}")
    print(git("rev-parse", rev).decode().strip(), path)
print(f"Verified {len(inputs)} input files at {BASE}")
