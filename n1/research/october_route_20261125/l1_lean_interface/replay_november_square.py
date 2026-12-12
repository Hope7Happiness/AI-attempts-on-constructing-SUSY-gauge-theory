"""Replay November QCD's two pinned square modules into a caller-owned olean directory."""

import argparse
import hashlib
import os
from pathlib import Path
import re
import subprocess
import sys
from tempfile import TemporaryDirectory

REV = "53f81cafe5cb9cd18cd0d5b49b8364cce50a0fe7"
FILES = {
    "Peg": "953d3e764427c32d050f875c495d7d2ccd96e37c5b5ee06147a4ddcc0eaaa215",
    "Ode": "9afda5dd9e5a3d66f6615c32e29a2a67f68acd9c14aebe5932c5900d911766ea",
}
# The November proof package and the October packet share the compiler and Mathlib pin.
# Only the aggregate second import of Peg.lean changes in focused mode.
FOCUSED = [
    "Mathlib.Analysis.Normed.Group.Real",
    "Mathlib.Analysis.Normed.Group.Uniform",
    "Mathlib.Topology.Algebra.Ring.Real",
    "Mathlib.Topology.MetricSpace.Pseudo.Lemmas",
    "Mathlib.Topology.UniformSpace.HeineCantor",
    "Mathlib.Tactic.DeriveFintype",
    "Mathlib.Tactic.FieldSimp",
    "Mathlib.Tactic.Linarith",
    "Mathlib.Tactic.Positivity",
    "Mathlib.Tactic.Push",
    "Mathlib.Tactic.SplitIfs",
    "Mathlib.Tactic.Ring",
    "Mathlib.Tactic.Tauto",
]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source", type=Path, help="November QCD proof directory containing YM/QCD/Sq")
    parser.add_argument("--out", type=Path, required=True, help="output directory for the two oleans")
    parser.add_argument("--lean", default="lean", help="Lean executable with pinned Mathlib visible")
    parser.add_argument("--narrow-imports", action="store_true",
                        help="replace only Peg's aggregate Mathlib.Tactic import")
    args = parser.parse_args()
    output = args.out.resolve()
    package = Path("YM/QCD/Sq")
    (output / package).mkdir(parents=True, exist_ok=True)
    env = dict(os.environ)
    env["LEAN_PATH"] = str(output) + os.pathsep + env.get("LEAN_PATH", "")
    with TemporaryDirectory(dir=output) as tmp:
        src = Path(tmp)
        (src / package).mkdir(parents=True)
        for module, expected in FILES.items():
            relative = package / (module + ".lean")
            source = (args.source / relative).read_bytes()
            digest = hashlib.sha256(source).hexdigest()
            if digest != expected:
                sys.exit(f"Unexpected SHA-256 for {relative}: {digest}")
            if module == "Peg" and args.narrow_imports:
                old = b"import Mathlib.Topology.TietzeExtension\nimport Mathlib.Tactic\n"
                if not source.startswith(old):
                    sys.exit("Unexpected Peg.lean import header")
                imports = ["Mathlib.Topology.TietzeExtension", *FOCUSED]
                source = b"".join(f"import {name}\n".encode() for name in imports) + source[len(old):]
            (src / relative).write_bytes(source)
            print(f"November QCD {REV} {relative} source SHA-256 {digest}; "
                  f"replay SHA-256 {hashlib.sha256(source).hexdigest()}", flush=True)
            subprocess.run([args.lean, "-t", "0", "-R", str(src), "-o", str(output / relative.with_suffix(".olean")),
                            str(src / relative)], env=env, check=True)
        names = ["YM.QCD.Sq.rect", "YM.QCD.Sq.beam"]
        query = "import YM.QCD.Sq.Ode\n" + "".join(f"#print axioms {name}\n" for name in names)
        audit = subprocess.run([args.lean, "-t", "0", "--stdin"], input=query, env=env, capture_output=True,
                               text=True, check=True)
        print(audit.stdout, end="")
        for name in names:
            match = re.search(r"'" + re.escape(name) + r"' depends on axioms:\s*\[([^\]]*)\]", audit.stdout)
            if not match or set(re.findall(r"[\w.]+", match[1])) - {"propext", "Classical.choice", "Quot.sound"}:
                sys.exit(f"Missing or unexpected axiom report for {name}")


if __name__ == "__main__":
    main()
