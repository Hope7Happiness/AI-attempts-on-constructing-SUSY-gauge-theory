"""Recheck the finite exactness lemmas from source, in an empty build directory."""

import argparse
import hashlib
import os
from pathlib import Path
import re
import shutil
import subprocess
import tempfile

HERE = Path(__file__).resolve().parent
STD = ("SparseInverse", "CharZero", "Split", "SingletCore", "RawCore")
FIELDS = ("Fields", "Chart", "RawFields", "Example")
ALLOWED = {"propext", "Classical.choice", "Quot.sound"}


def audit(source, stdout):
    if re.search(r"warning:|error:|sorryAx|ofReduceBool|Lean\.trustCompiler", stdout):
        raise ValueError(stdout)
    names = re.findall(r"^#print axioms (\S+)$", source, re.M)
    rows = re.findall(
        r"'([^']+)' (?:does not depend on any axioms|depends on axioms: \[([^\]]*)\])",
        stdout,
    )
    if len(rows) != len(names):
        raise ValueError((names, stdout))
    for expected, (name, assumptions) in zip(names, rows):
        if not ("." + name).endswith("." + expected):
            raise ValueError((expected, name))
        used = {s.strip() for s in assumptions.split(",") if s.strip()}
        if not used <= ALLOWED:
            raise ValueError((name, used))
    return len(rows)


def lean_env(build, fields=True):
    env = dict(os.environ)
    libs = [
        str(Path(d).resolve()) for d in env.get("LEAN_PATH", "").split(os.pathsep) if d
    ]
    env["LEAN_PATH"] = os.pathsep.join([str(build)] + (libs if fields else []))
    env["LEAN_NUM_THREADS"] = "1"
    return env


def compiler():
    exe = shutil.which("lean")
    if exe is None:
        raise RuntimeError("Lean 4.19.0 required")
    banner = subprocess.check_output([exe, "--version"], text=True).strip()
    print(banner, flush=True)
    if "version 4.19.0," not in banner or "6caaee842e94" not in banner:
        raise RuntimeError("expected release 4.19.0 (6caaee842e94)")
    prefix = subprocess.check_output([exe, "--print-prefix"], text=True).strip()
    return str(Path(prefix).resolve() / "bin" / "lean")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--std", action="store_true", help="use just Lean and Std")
    args = parser.parse_args()
    exe = compiler()
    with tempfile.TemporaryDirectory(prefix="ward-core-") as tmp:
        build = Path(tmp).resolve()
        count = 0
        for name in STD + (() if args.std else FIELDS):
            f = build / (name + ".lean")
            shutil.copyfile(HERE / f.name, f)
            result = subprocess.run(
                [exe, "-j1", "-s65536", "--trust=0", "-o", name + ".olean", f.name],
                env=lean_env(build, name in FIELDS),
                cwd=build,
                stdout=subprocess.PIPE,
                stderr=subprocess.STDOUT,
                text=True,
                timeout=300,
            )
            if result.returncode:
                raise RuntimeError(result.stdout)
            n = audit(f.read_text(), result.stdout)
            count += n
            print(hashlib.sha256(f.read_bytes()).hexdigest(), f.name, n, flush=True)
        print(f"PASS {count} axiom reports")


if __name__ == "__main__":
    main()
