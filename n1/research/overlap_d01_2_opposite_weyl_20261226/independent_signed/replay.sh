#!/usr/bin/env bash
set -euo pipefail
umask 077
cd "$(dirname "$0")"
export OPENBLAS_NUM_THREADS=1
tmp=$(mktemp -d)
echo "Build directory $tmp"
git rev-parse HEAD HEAD^{tree}
python3 -I -B -W error verify_inputs.py
python3 -I -B -c 'import sys,sympy,numpy,scipy; print(sys.version, sympy.__version__, numpy.__version__, scipy.__version__)'
lean --version
lean -o "$tmp/Signed.olean" Signed.lean | tee "$tmp/lean.log"
test "$(grep -c 'depends on axioms' "$tmp/lean.log")" = 8
if grep -q sorryAx "$tmp/lean.log"; then exit 1; fi
for script in check_opening.py check_fourier.py check_ap.py check_mutations.py
do
    python3 -I -B -W error "$script"
done
root=$(git rev-parse --show-toplevel)
p=n1/research/overlap_d01_2_opposite_weyl_20261226
git -C "$root" archive 20cf2742bb4ae8c631640d0029d7f09f6a8c8008 "$p" | tar -xf - -C "$tmp"
(
    cd "$tmp/$p"
    python3 -I -B -W error check_quartet.py
    python3 -I -B -W error independent_resonance/check_absolute_wick.py
    python3 -I -B -W error independent_resonance/check_resonance.py
)
echo "PASS two opening quartets and signed interference"
