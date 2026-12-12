"""Replay the pinned October or November QCD scalar reset and check its six theorem axiom reports."""

import argparse
import hashlib
from pathlib import Path
import re
import subprocess
import sys


SOURCES = {
    "53bd70a7217f1bc9cd62bcf037a481a58c2acbd15695f36a6cd09f44d914ff11": "October YM b379615",
    "d0f7851e66527c73180f67b3abae631c915845bb7b39cc2b3b0d6e2a9b60b3d4": "November QCD 53f81ca",
}
NAMESPACE = "YM.UVNext.CouplingReset."
THEOREMS = ["Response.inverse", "Response.posterior", "Response.continuous", "solve",
            "Response.balance", "Response.balance_solve"]
ALLOWED_AXIOMS = {"propext", "Classical.choice", "Quot.sound"}
NARROW_IMPORTS = [
    "Mathlib.Topology.Order.IntermediateValue",
    "Mathlib.Analysis.Normed.Group.Real",
    "Mathlib.Analysis.Normed.Group.Continuity",
    "Mathlib.Tactic.Linarith",
    "Mathlib.Tactic.WLOG",
    "Mathlib.Tactic.Choose",
]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source", type=Path, help="original YM/UVNext/COUPLING_RESET/Root.lean")
    parser.add_argument("--lean", default="lean", help="Lean executable in the pinned environment")
    parser.add_argument("--narrow-imports", action="store_true",
                        help="replace only the first import, keeping every subsequent byte")
    args = parser.parse_args()
    source = args.source.read_bytes()
    digest = hashlib.sha256(source).hexdigest()
    if digest not in SOURCES:
        sys.exit(f"Unexpected SHA-256 for upstream source: {digest}")
    first, body = source.split(b"\n", 1)
    if first != b"import Mathlib":
        sys.exit("Unexpected opening import")
    if args.narrow_imports:
        source = b"".join(f"import {module}\n".encode() for module in NARROW_IMPORTS) + body
    print(f"upstream {SOURCES[digest]} SHA-256 {digest}", flush=True)
    print(f"replay import mode {'narrow' if args.narrow_imports else 'original'}", flush=True)
    names = [NAMESPACE + name for name in THEOREMS]
    audit = "".join(f"#print axioms {name}\n" for name in names)
    run = subprocess.run([args.lean, "--stdin"], input=source + b"\n" + audit.encode(),
                         stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
    output = run.stdout.decode()
    print(output, end="")
    if run.returncode:
        return run.returncode
    for name in names:
        match = re.search(r"'" + re.escape(name) + r"' depends on axioms: \[([^\]]*)\]", output)
        if not match or not {axiom.strip() for axiom in match[1].split(",")} <= ALLOWED_AXIOMS:
            sys.exit(f"Missing or unexpected axiom report for {name}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
