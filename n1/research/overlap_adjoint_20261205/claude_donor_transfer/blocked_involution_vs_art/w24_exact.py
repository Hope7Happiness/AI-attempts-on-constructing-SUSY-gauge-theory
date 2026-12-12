"""W24 scratch. Exact rational pieces: Pi_pp (B^dag B product defect), P1 table, gamma(e), rational helpers."""
import itertools, json
from fractions import Fraction as Fr
O = list(itertools.product((-1, 0, 1), repeat=4))
def nz(o): return sum(1 for x in o if x != 0)
def sig2(o): d = nz(o); return Fr(d * (d - 1), 2)
def X(o, o2):
    # cost of Theta_{-o} Theta_{o2} vs Theta_{o2-o}: (1/2) min(sigma_2) + (1/2) sum_{mu!=nu} |o_mu||o2_nu|
    cross = sum(abs(o[m]) * abs(o2[n]) for m in range(4) for n in range(4) if m != n)
    return Fr(1, 2) * min(sig2(o), sig2(o2)) + Fr(1, 2) * cross
rows = {o: sum(Fr(1, 81) * X(o, o2) for o2 in O) for o in O}
Pi_pp = max(rows.values())
byd = {}
for o, v in rows.items(): byd.setdefault(nz(o), set()).add(v)
P1 = {o: sum(Fr(abs(a - o)) for a in (-1, 0, 1)) / 3 for o in (-1, 0, 1)}
out = {"Pi_pp": str(Pi_pp), "Pi_pp_float": float(Pi_pp), "row_by_d": {d: [str(v) for v in sorted(s)] for d, s in byd.items()},
       "P1": {k: str(v) for k, v in P1.items()}}
print(json.dumps(out, indent=1))
import os; json.dump(out, open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'exact_out.json'), 'w'), indent=1)
