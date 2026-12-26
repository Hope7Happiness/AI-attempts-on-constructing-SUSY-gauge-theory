#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export LC_ALL=C.UTF-8
python3 -I -B audit_inputs.py
lean --version
out=$(mktemp -d)
lean -DwarningAsError=true -o "$out/FluxArithmetic.olean" FluxArithmetic.lean
test -s "$out/FluxArithmetic.olean"
printf '%s\n' 'Built FluxArithmetic.olean'
python3 -I -B check_flux.py
(
  cd ../../overlap_adjoint_20261205
  for check in check_nonabelian_center_index.py check_overlap_corner_frames_dec19.py \
    check_overlap_vertical_trace_dec19.py check_overlap_pressure_variation_dec19.py \
    check_overlap_corner_pressure_dec19.py check_overlap_rectangle_moments_dec13.py \
    check_overlap_binary_averages_dec13.py check_overlap_color_resolution_dec13.py \
    check_overlap_resolution_fourth_dec13.py check_overlap_all_rank_inverse_dec13.py
  do
    printf '%s\n' "$check"
    python3 -I -B "$check"
  done
)
