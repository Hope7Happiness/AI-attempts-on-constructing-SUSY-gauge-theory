#!/usr/bin/env bash
set -euo pipefail
umask 077
cd "$(dirname "$0")"
tmp="$(mktemp -d)"
root="$(git rev-parse --show-toplevel)"
dir=n1/research/overlap_d01_2_opposite_weyl_20261226
adj=n1/research/overlap_adjoint_20261205
pr=20cf2742bb4ae8c631640d0029d7f09f6a8c8008
base=98a760cb80b2d11382b09f824f42670de186bc05
r5=4f3c7725c2ea669f925234f5459ad11215e16a2a
export OPENBLAS_NUM_THREADS=1 LEAN_PATH="$tmp"
echo "Temporary build and isolated input copies $tmp"
git rev-parse HEAD HEAD^{tree}
git status --porcelain -- .
python3 -I -B -W error verify_inputs.py
python3 -I -B -c 'import sys,numpy,scipy,sympy,mpmath; print(sys.version,numpy.__version__,scipy.__version__,sympy.__version__,mpmath.__version__)'
lean --version
check_lean() {
    lean -o "$tmp/$1.olean" "$2" | tee "$tmp/$1.log"
    test "$(grep -c 'depends on axioms' "$tmp/$1.log")" = "$3"
    if grep -q 'sorryAx' "$tmp/$1.log"; then exit 1; fi
}
check_lean Coherence Coherence.lean 8
python3 -I -B -W error check.py
python3 -I -B -W error polynomial.py
git -C "$root" archive "$pr" "$dir" | tar -xf - -C "$tmp"
git -C "$root" archive "$r5" "$dir/relative_shift" | tar -xf - -C "$tmp"
git -C "$root" archive "$base" "$adj" | tar -xf - -C "$tmp"
(
    cd "$tmp/$dir"
    lean -o "$tmp/OppositeWeyl.olean" OppositeWeyl.lean
    check_lean Strip independent_strip/Strip.lean 8
    check_lean RelativeShift relative_shift/RelativeShift.lean 7
    for script in check.py independent_strip/check_prediction.py independent_strip/check_axial.py \
                  independent_resonance/check_absolute_wick.py relative_shift/check_shift.py
    do
        echo "Pinned input $script"
        python3 -I -B -W error "$script"
    done
)
(
    cd "$tmp/$adj"
    for script in check_overlap_{antiperiodic_dec25,running_witness_dec25,window_border_dec25}.py
    do
        echo "Pinned main $script"
        python3 -I -B -W error "$script"
    done
)
echo "PASS joint_concentration replay"
