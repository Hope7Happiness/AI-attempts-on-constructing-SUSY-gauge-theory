#!/usr/bin/env python3
"""W27 scratch. Thresholds of Theorem B from W24's F(e) (float constants, margin 1.01): F(e)<1, delta_c=F/(2-F)."""
import sys, json, math
from fractions import Fraction as Fr
import os; W24 = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'blocked_involution_vs_art') + '/'
sys.path.insert(0, W24)
import w24_assemble as AS
out = {}
for t in (1.0, 2 * (math.sqrt(2) - 1), 0.5, 2.0 / 3.0):
    e = AS.solve(t); eta = AS.ginv(e)
    F, parts = AS.F(e)
    out[f"F={t:.6f}"] = {"e_t": e, "eta_t": eta, "1/eta_t": 1 / eta, "F(e_t)": F, "eps1": parts['eps1'], "KGQ": parts['KGQ'],
                         "delta_c<=F/(2-F)": F / (2 - F)}
for eta in (1e-6, 3e-6, 1e-5, 2e-5):
    e = eta * math.sqrt(4 - eta * eta); F, parts = AS.F(e)
    out[f"eta={eta:g}"] = {"e": e, "F": F, "F/(2-F)": F / (2 - F) if F < 2 else None,
                          "Kato sigma_min=sqrt(1-d^2)": math.sqrt(1 - (F / (2 - F)) ** 2) if F < 1 else None}
# exact: kernel margin and c'' (centre_anchored_block T7) at e=g(1/120), rational
kap2_bound = Fr(4176, 15625)
out["kernel_margin_sq>4176/15625>1/4"] = float(kap2_bound)
# F(e)<1 threshold rounded down as a fraction 1/n for eta
e1 = AS.solve(1.0); eta1 = AS.ginv(e1)
n = math.ceil(1 / eta1)
out["eta<=1/n with F<1"] = {"n": n, "check_F(g(1/n))": AS.F((1 / n) * math.sqrt(4 - 1 / n ** 2))[0]}
print(json.dumps(out, indent=1))
json.dump(out, open('thresholds_out.json', 'w'), indent=1)
