#!/usr/bin/env python3
"""W27 scratch: check delta(k)=||P_f-W|| (w27_free.delta) under permutations and sign changes of k (hyperoctahedral group)."""
import sys, os, json, itertools
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import w27_free as F
rng = np.random.default_rng(2705)
out = []
for t in range(3):
    k = rng.uniform(-np.pi, np.pi, 4)
    d0 = F.delta(k); dev = 0.0
    for perm in itertools.permutations(range(4)):
        for sg in itertools.product((1, -1), repeat=4):
            dev = max(dev, abs(F.delta(np.array(sg) * k[list(perm)]) - d0))
    out.append({"k": k.tolist(), "delta": d0, "max |delta(gk)-delta(k)| over 384 g": dev})
    print(json.dumps(out[-1]))
k = np.array([0.33553758070748285, 0.33553756431301496, 0.33553742025051075, np.pi])
print(json.dumps({"delta at sup point": F.delta(k)}))
json.dump(out, open(os.path.dirname(os.path.abspath(__file__)) + '/free_sym_out.json', 'w'), indent=1)
