"""Replay the sheet packet in a Git checkout with the parent object present."""
from concurrent.futures import ThreadPoolExecutor
import hashlib
import json
from pathlib import Path
import re
import subprocess as sp
import sys
import tempfile

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]
PIN = "67aea1b299a523e7915c2d114ba5f2188f0dc623"
BASE = "2ceab7367bc3dd79ec7c26d7ad9fa9b5a3629250"
OLDER = "n1/research/overlap_adjoint_20261205/"
TESTS = {
    "surface_trace": "972548 exact checks",
    "frequency_trim": "PASS 53405",
    "terminal_ends": "PASS 5465",
    "terminal_relative": "PASS 2687",
    "terminal_minors": "PASS 678",
    "terminal_bands": "PASS 6138",
    "frequency_gauge": "PASS 21956",
    "frequency_offsets": "PASS 33127",
    "frequency_pressure": "PASS 73720",
    "frequency_mass": "PASS 40653",
    "frequency_minors": "PASS 11623",
    "frequency_mixture": "PASS 5255",
    "frequency_sources": "PASS 5679",
    "terminal_vacuum": "PASS 8488",
}


def require(ok, name):
    if not ok:
        raise RuntimeError(name)


def run(*args, cwd=HERE):
    return sp.check_output(args, cwd=cwd, text=True).strip()


def verify():
    pins = json.loads((HERE / "pins.json").read_text())
    require(pins["commit"] == PIN and pins["base"] == BASE, "input pins")
    require(run("git", "rev-parse", PIN+"^") == BASE, "input ancestry")
    for path, blob in pins["inputs"].items():
        require(run("git", "rev-parse", PIN+":"+path) == blob, path)
        require(run("git", "cat-file", "-t", blob) == "blob", path)
    for doc in HERE.glob("*.md"):
        for link in re.findall(r"\]\(([^)]+)\)", doc.read_text()):
            if link.startswith("https://"):
                continue
            ref = (HERE / link.split("#")[0]).resolve()
            if ref.parent == HERE:
                require(ref.is_file(), link)
            else:
                require(str(ref.relative_to(ROOT)) in pins["inputs"], link)
    print("Git input", PIN, "over", BASE, flush=True)
    print(len(pins["inputs"]), "pinned blobs verified", flush=True)
    return pins["inputs"]


def main():
    blobs = verify()
    lean = run("lean", "--version")
    require("4.19.0" in lean and "6caaee842e94" in lean, lean)
    print(lean, flush=True)
    with tempfile.TemporaryDirectory() as tmp:
        out = Path(tmp) / "Sheet.olean"
        ax = run("lean", "-o", str(out), "Sheet.lean")
        require(out.is_file() and out.stat().st_size > 0, "no olean")
        require(ax == (HERE / "axioms.txt").read_text().strip(), ax)
        require("sorry" not in ax and "warning" not in ax, ax)
        print(ax, flush=True)
    py = (sys.executable, "-I", "-B")
    data = json.loads(run(*py, "check_sheet.py"))
    require(data == json.loads((HERE / "exact.json").read_text()), "fixtures changed")
    print(json.dumps(data, sort_keys=True), flush=True)

    with tempfile.TemporaryDirectory() as tmp:
        def check_test(key):
            name = "check_overlap_" + key + "_dec20.py"
            content = sp.check_output(["git", "cat-file", "blob", blobs[OLDER+name]], cwd=ROOT)
            (Path(tmp) / name).write_bytes(content)
            result = run(*py, name, cwd=tmp).splitlines()[-1].strip()
            require(result == TESTS[key], name + " " + result)
            return name + " " + result

        with ThreadPoolExecutor(max_workers=3) as workers:
            for answer in workers.map(check_test, TESTS):
                print(answer, flush=True)

    for name in ("cuts.md", "split.md", "folds.md", "mass.md", "Sheet.lean",
                 "axioms.txt", "check_sheet.py", "exact.json", "pins.json", "replay.py"):
        print(hashlib.sha256((HERE / name).read_bytes()).hexdigest(), name)
    print("PASS. No analytic or continuum conclusion is inferred from the fixtures.")


if __name__ == "__main__":
    main()
