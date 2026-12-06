# Rigorous (mpmath.iv) recomputation of the T3(c) constants of coupling_flow_exact_sign.md lines 165-220,
# and the certified F_free from the certified E_1, E_2, E_2' (read from receipt_parts.json if present).
import mpmath as mp, json, sys, itertools
from fractions import Fraction
iv = mp.iv; iv.dps = 40
pi = iv.pi
N0 = 32
p = 2 * pi / N0                      # largest p for N >= 32
# Z(5) = sum_{m in L, |m| <= 5} |m|^{-2}, L = (Z+1/2) x Z^3 ; exact rational
Z5 = Fraction(0); cnt = 0
for n0 in range(-6, 6):
    a = Fraction(2 * n0 + 1, 2)
    for n1, n2, n3 in itertools.product(range(-5, 6), repeat=3):
        m2 = a * a + n1 * n1 + n2 * n2 + n3 * n3
        if m2 <= 25:
            Z5 += 1 / m2; cnt += 1
Z5i = iv.mpf(Z5.numerator) / Z5.denominator
wbar = iv.sqrt(19) / 4
A_core = 7 * wbar / (4 * pi ** 2) * Z5i
c_E1 = 2 / (2 * pi) ** 4 * iv.mpf(25) / 16 * pi ** 2 * (2 * pi + p) ** 2
c_E2 = pi ** 2 * (iv.mpf(5) / 4) ** 6 / 9 / (6 * (2 * pi) ** 4)
c_E2p = p ** 2 / 6
A_riem = 32 / (4 * pi ** 2) * (iv.mpf(5) / 3) ** 5 / 3
A_int = 2 / pi ** 2 * (iv.log(iv.mpf(5) / 3) + iv.log(2 * pi + p))
r = 1 / (6 * pi ** 2)
A_r = r * iv.log(8 * pi)
const = A_core + A_riem + A_int + A_r
import numpy as np
def up(x): return float(np.nextafter(float(x.b), np.inf))  # >= x.b >= true value
out = dict(Z5=str(Z5), Z5_points=cnt, Z5_float=float(Z5), A_core_up=up(A_core), c_E1_up=up(c_E1), c_E2_up=up(c_E2),
           c_E2p_up=up(c_E2p), A_riem_up=up(A_riem), A_int_up=up(A_int), A_r_up=up(A_r), const_up=up(const))
try:
    E = json.load(open('receipt_parts.json'))
    E1 = iv.mpf(E['E1']); E2 = iv.mpf(E['E2']); E2p = iv.mpf(E['E2p'])
    Ff = const + c_E1 * E1 + c_E2 * E2 + c_E2p * E2p
    out.update(E1=E['E1'], E2=E['E2'], E2p=E['E2p'], F_free_up=up(Ff), F_maj_up=up(4 * Ff))
    # value of the T3(c) right side at the lower bounds 7pi^2/8, 438.92, 290.49 (lower limit of the method)
    Flow = const + c_E1 * 7 * pi ** 2 / 8 + c_E2 * iv.mpf('438.92') + c_E2p * iv.mpf('290.49')
    out.update(F_free_at_lower_bounds=float(Flow.a))
except FileNotFoundError:
    pass
print(json.dumps(out, indent=1))
json.dump(out, open('consts.json', 'w'), indent=1)
