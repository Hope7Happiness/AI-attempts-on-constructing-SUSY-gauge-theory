#!/bin/sh
# W29 full chain (one compute process at a time; /usr/bin/time -l per run)
cd "$(dirname "$0")"
export OPENBLAS_NUM_THREADS=2 OMP_NUM_THREADS=2 VECLIB_MAXIMUM_THREADS=2
T="/usr/bin/time -l"
$T python3 strip29.py 11 32 64 > log_strip_11_32_K64.txt 2>&1 || exit 1
$T python3 skernel29.py 128 strip_11_32_K64.json > log_skernel_N128.txt 2>&1 || exit 1
./run_g.sh 15 3 || exit 1
rm -f sig_nodes/node_*.json sig_nodes/plan.json
$T python3 sigma29.py run 1/20 100 4 112 80 > log_sigma_run.txt 2>&1 || exit 1
$T python3 sigma29.py sum > log_sigma_sum.txt 2>&1 || exit 1
$T python3 assemble29.py 15 3 > log_assemble.txt 2>&1 || exit 1
python3 receipt29.py
