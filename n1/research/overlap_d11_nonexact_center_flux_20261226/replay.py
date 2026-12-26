"""Read-only replay from the packet or the repository root. Requires Git, Lean and SymPy."""
import hashlib
import json
from pathlib import Path
import re
import subprocess as sp
import sys
import tempfile

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
PIN = "2ceab7367bc3dd79ec7c26d7ad9fa9b5a3629250"
OLDER = HERE.parent / "overlap_adjoint_20261205"


def run(*args, cwd=HERE):
    result = sp.run(args, cwd=cwd, text=True, stdout=sp.PIPE, check=True)
    return result.stdout.strip()


def check(ok, msg):
    if not ok:
        raise RuntimeError(msg)


def main():
    pins = json.loads((HERE / "pins.json").read_text())
    check(pins["commit"] == PIN, "incorrect input pin")
    check(run("git", "rev-parse", PIN + "^{commit}") == PIN, "missing input")
    pinned_scripts = {}
    for name, blob in pins["inputs"].items():
        check(run("git", "rev-parse", PIN + ":" + name) == blob, name)
        check(run("git", "cat-file", "-t", blob) == "blob", name)
        if name.endswith(".py"):
            pinned_scripts[name] = sp.check_output(["git", "cat-file", "blob", blob], cwd=ROOT)
    for file in HERE.glob("*.md"):
        for link in re.findall(r"\]\(([^)]+)\)", file.read_text()):
            if link.startswith("https://"):
                continue
            path = (HERE / link.split("#")[0]).resolve()
            if path.parent == HERE:
                check(path.is_file(), link)
            else:
                check(str(path.relative_to(ROOT)) in pins["inputs"], link)
    print(f"Git input {PIN}, {len(pins['inputs'])} local blobs verified", flush=True)
    # Direct upstream GitHub blob receipts are recorded in pins.json.
    # Their remote retrieval is intentionally not required for offline replay.
    lean = run("lean", "--version")
    check("4.19.0" in lean and "6caaee842e94" in lean, lean)
    print(lean, flush=True)
    with tempfile.TemporaryDirectory() as td:
        out = Path(td) / "Flux.olean"
        audit = run("lean", "-o", str(out), "Flux.lean")
        check(out.is_file() and out.stat().st_size > 0, "no olean")
        check(audit == (HERE / "axioms.txt").read_text().strip(), audit)
        check("sorry" not in audit and "warning" not in audit, audit)
    print(audit, flush=True)
    py = (sys.executable, "-I", "-B")
    result = json.loads(run(*py, "check_flux.py"))
    check(result == json.loads((HERE / "exact.json").read_text()), "exact output changed")
    print("Projective and resonant direct sums, integral lifts, moving minor, skew sources passed")
    with tempfile.TemporaryDirectory() as td:
        for name, contents in pinned_scripts.items():
            dest = Path(td) / name
            check(dest.resolve().is_relative_to(Path(td).resolve()), name)
            dest.parent.mkdir(parents=True, exist_ok=True)
            dest.write_bytes(contents)
        older = Path(td) / OLDER.relative_to(ROOT)
        for script, expected in (
            ("check_overlap_corner_frames_dec19.py", "90678 exact assertions passed"),
            ("check_overlap_corner_pressure_dec19.py", "21332 exact assertions passed"),
            ("check_overlap_clover_dec23.py", "PASS 7347 exact checks in 45 groups"),
        ):
            output = run(*py, script, cwd=older)
            check(output.endswith(expected), output)
            print(script, expected)
    for name in ("Flux.lean", "check_flux.py", "exact.json", "axioms.txt", "pins.json"):
        print(hashlib.sha256((HERE / name).read_bytes()).hexdigest(), name)
    print("PASS. The analytic and uniform estimates require mathematical review.")


if __name__ == "__main__":
    main()
