#!/usr/bin/env bash
set -euo pipefail
umask 077
cd "$(dirname "$0")"
tmp="$(mktemp -d)"
root="$(git rev-parse --show-toplevel)"
dir=n1/research/overlap_d01_2_opposite_weyl_20261226
adj=n1/research/overlap_adjoint_20261205
pr=20cf2742bb4ae8c631640d0029d7f09f6a8c8008
base=6de947949c5d315ea0881985a37ab59bda31f45f
export OPENBLAS_NUM_THREADS=1 LEAN_PATH="$tmp"
echo "Build and replay in $tmp"
git rev-parse HEAD HEAD^{tree}
python3 -I -B -W error verify_inputs.py
python3 -I -B -c 'import sys,numpy,scipy,sympy; print(sys.version,numpy.__version__,scipy.__version__,sympy.__version__)'
lean --version
lean -o "$tmp/RelativeShift.olean" RelativeShift.lean | tee "$tmp/lean.log"
test "$(grep -c 'depends on axioms' "$tmp/lean.log")" = 7
if grep -q 'sorryAx' "$tmp/lean.log"; then exit 1; fi
python3 -I -B -W error check_shift.py
# Replay exact staged inputs in isolation. No branch checkout or source changes.
git -C "$root" archive "$pr" "$dir" | tar -xf - -C "$tmp"
git -C "$root" archive "$base" "$adj" | tar -xf - -C "$tmp"
(
    cd "$tmp/$dir"
    lean -o "$tmp/OppositeWeyl.olean" OppositeWeyl.lean
    lean -o "$tmp/Strip.olean" independent_strip/Strip.lean | tee "$tmp/strip.log"
    test "$(grep -c 'depends on axioms' "$tmp/strip.log")" = 8
    if grep -q 'sorryAx' "$tmp/strip.log"; then exit 1; fi
    python3 -I -B -W error check.py
    python3 -I -B -W error independent_strip/check_prediction.py
    python3 -I -B -W error independent_strip/check_axial.py
    python3 -I -B -W error independent_resonance/check_absolute_wick.py
    python3 -I -B -W error -c 'from runpy import run_path
m=run_path("resolution/check_minor.py")
for part in ("determinant","block_tests","kernel_top","prices","low_counts"):
    m[part]()'
)
(
    cd "$tmp/$adj"
    python3.13 -I -B -W error check_overlap_current_comparison_dec26.py
)
echo "PASS relative_shift replay"
