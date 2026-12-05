#!/bin/bash
# sequential (one process at a time): det checks (2.5)-(2.6) for b = 1, 3, 9, 27, 81, inf
cd "$(dirname "$0")"
for b in 1 3 9 27 81 0; do ./run_guard.sh det_b$b python3 -B w30_check_det.py $b; head -1 log_det_b$b.txt | cut -c1-300; done
