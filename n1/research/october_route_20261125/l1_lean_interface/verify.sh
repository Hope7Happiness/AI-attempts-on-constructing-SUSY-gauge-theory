#!/usr/bin/env bash
# Usage: bash verify.sh OCTOBER_SUBMISSION original NOVEMBER_QCD_PROOF
#        bash verify.sh MATHLIB topology NOVEMBER_QCD_PROOF
#        bash verify.sh MATHLIB focused
set -euo pipefail
packet=$(cd "$(dirname "$0")" && pwd)
project=$(cd "${1:-$packet/.runtime/october}" && pwd)
mode=${2:-original}
qcd=${3:-$packet/.runtime/qcd-original}
case "$mode" in original|topology|focused) ;; *) echo "Use original, topology, or focused" >&2; exit 2;; esac
if [[ -f "$packet/.runtime/env.sh" ]]; then source "$packet/.runtime/env.sh"; fi
if [[ "$mode" == original ]]; then
  (cd "$project" && sha256sum --check --status <<'HASHES'
e44b412c7ae23a576ff70ca0962f3ab0c6c929c5358ba81a86a8552a4cba0c17  YM/Shoot/Criteria.lean
ab604669cec205cd92020d34e4e672417ab40a0f484621067803548ba7bf81f6  YM/RG/History.lean
389c72d12e69c19b8a699df76405b2b1538f8f46ae77837fd2e972dda52724c3  lake-manifest.json
HASHES
  )
fi
mkdir -p "$packet/.runtime"
scratch=$(mktemp -d "$packet/.runtime/replay.XXXXXX")
trap 'rm -r -- "$scratch"' EXIT
base_path=$(cd "$project" && lake env printenv LEAN_PATH)
lean_bin=$(cd "$project" && lake env sh -c 'command -v lean')
export LEAN_PATH="$scratch:$base_path"
cd "$packet"
"$lean_bin" --version
modules=(Shooting Stability PhysicalWard OctoberInterface)
if [[ "$mode" != focused ]]; then
  python3 -I -B replay_november_square.py "$qcd" --out "$scratch" --lean "$lean_bin" --narrow-imports
  modules+=(Extensions Miranda)
fi
if [[ "$mode" == original ]]; then
  # Lean resolves a module root in one search directory. The two distinct
  # projects both use YM; combine their compiled children in the replay tree.
  for child in "$project/.lake/build/lib/lean/YM"/*; do
    ln -s "$child" "$scratch/YM/$(basename "$child")"
  done
  modules+=(OctoberBindings)
fi
for module in "${modules[@]}"; do
  "$lean_bin" -DwarningAsError=true -o "$scratch/$module.olean" "$module.lean"
done
# Query the kernel's transitive axiom reports for the exported proof declarations.
python3 -I -B - "$lean_bin" "${modules[@]}" <<'PY'
from pathlib import Path
import re
import subprocess
import sys

lean, *modules = sys.argv[1:]
declarations = {
    "Shooting": ["L1Shooting." + s for s in (
        "ordered_gain_of_quadratic", "faces_of_balance", "Bounds.coordinate_bounds",
        "FirstRow.exists_root_on_graph", "Bounds.fiber_root", "Bounds.selector", "Bounds.reduced_gain", "Bounds.exists_root",
        "Bounds.existsUnique_root")],
}
for module in modules:
    if module not in declarations:
        declarations[module] = []
    for name in re.findall(r"^#print axioms ([^\s]+)", Path(module + ".lean").read_text(), re.M):
        if name not in declarations[module]:
            declarations[module].append(name)
names = [name for module in modules for name in declarations[module]]
query = "".join(f"import {m}\n" for m in modules)
query += "\n".join(f"#print axioms {name}" for name in names)
out = subprocess.run([lean, "--stdin"], input=query, capture_output=True, text=True, check=True).stdout
approved = {"propext", "Classical.choice", "Quot.sound"}
for name in names:
    if f"'{name}' does not depend on any axioms" in out:
        continue
    report = re.search(rf"'{re.escape(name)}' depends on axioms:\s*\[([^\]]*)\]", out)
    if not report or set(re.findall(r"[\w.]+", report.group(1))) - approved:
        raise SystemExit(f"Unexpected axiom report for {name}\n{out}")
print(f"{len(names)} exported proof declarations passed the transitive axiom check.")
PY
python3 -I -B check_exact.py
