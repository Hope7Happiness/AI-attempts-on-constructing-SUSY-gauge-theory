"""W30: v_b composition (v_3b = t sum |q_l|^2 v_b(p_l)) vs direct v_3b; b=1 vs W28 w28_sym; KT=13 truncation at b=81; vtable vs direct."""
import os, sys, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
import w30_sym as S
S28 = S.S28
rng = np.random.default_rng(1)
k = rng.uniform(-np.pi, np.pi, size=(5, 4))
# (i) b=1: v_c = W28 v
A28 = S28.alias_data(k); v28 = S28.v_of(A28)
L1 = S.Level(1); A1 = L1.alias_from_k(k)
print("b=1 vc vs W28 v:", np.abs(A1['vc'] - v28).max())
print("b=1 vc vs v_direct(k,3):", np.abs(A1['vc'] - S.v_direct(k, 3)).max())
for b, b3 in ((3, 9), (9, 27)):
    t0 = time.time()
    A = S.Level(b).alias_from_k(k)
    vd = S.v_direct(k, b3)
    print("b=%d: t v-composition vs direct v_%d:" % (b, b3), np.abs(A['vc'] - vd).max(), "rel", np.abs(A['vc'] - vd).max() / np.abs(vd).max(), "%.1fs" % (time.time() - t0))
# b=27 -> 81 truncated: compare with v_direct(k,81,KT=13)
t0 = time.time()
A = S.Level(27).alias_from_k(k[:2]); vd = S.v_direct(k[:2], 81, KT=13); vd40 = S.v_direct(k[:2], 81, KT=None)
print("b=27->81: comp vs KT13", np.abs(A['vc'] - vd).max(), "comp vs exact81", np.abs(A['vc'] - vd40).max(), "KT13 vs exact", np.abs(vd - vd40).max(), "|v|", np.abs(vd40).max(), "%.1fs" % (time.time() - t0))
# vtable vs direct
for b in (3, 9):
    N = 12
    T = S.vtable(b, N)
    m = rng.integers(0, N, size=(6, 4)); p = 2 * np.pi * (m + 0.5) / N
    print("vtable b=%d N=%d err" % (b, N), np.abs(T[m[:, 0], m[:, 1], m[:, 2], m[:, 3]] - S.v_direct(p, b)).max())
