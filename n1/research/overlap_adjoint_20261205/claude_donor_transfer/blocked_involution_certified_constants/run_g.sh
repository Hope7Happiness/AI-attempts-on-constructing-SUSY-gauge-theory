#!/bin/sh
# W29: certified g-columns at Nc (default 15), b (default 3); one process at a time; peak RSS via /usr/bin/time -l.
cd "$(dirname "$0")"
export OPENBLAS_NUM_THREADS=2 OMP_NUM_THREADS=2 VECLIB_MAXIMUM_THREADS=2
NC=${1:-15}; B=${2:-3}
for COL in 0,0,0,0 1,0,0,0 1,1,0,0 1,1,1,0 1,1,1,1 B; do
  NAME=$(python3 -c "import sys; c=sys.argv[1]; print('B' if c=='B' else 'o'+c.replace(',',''))" $COL)
  for STEP in solve norms resid; do
    if [ $STEP = resid ]; then ARGS="$NC $COL $B"; else ARGS="$NC $COL"; fi
    /usr/bin/time -l python3 gcol29.py $STEP $ARGS > log_g_Nc${NC}_${NAME}_${STEP}.txt 2>&1 || { echo "FAIL $COL $STEP"; exit 1; }
    grep "maximum resident" log_g_Nc${NC}_${NAME}_${STEP}.txt | sed "s/^/$NAME $STEP /"
  done
  rm -f tmp_cols/g_Nc${NC}_${NAME}_*.bin
done
