#!/bin/bash
# sequential (one process at a time): level-b kernels, usage: run_batch_kernels.sh "b1 b2 ..." "Nc1 Nc2 ..."
cd "$(dirname "$0")"
for b in $1; do for n in $2; do
  if [ -e kernels_b${b}_Nc${n}.json ]; then continue; fi
  ./run_guard.sh k_b${b}_Nc${n} python3 -B w30_kernels.py $b $n
  grep -h "schur\|Pi(" log_k_b${b}_Nc${n}.txt | tr '\n' ' ' | cut -c1-400; echo
  if [ -e guard_k_b${b}_Nc${n}.txt ]; then cat guard_k_b${b}_Nc${n}.txt; grep -q KILLED guard_k_b${b}_Nc${n}.txt && exit 1; fi
done; done
