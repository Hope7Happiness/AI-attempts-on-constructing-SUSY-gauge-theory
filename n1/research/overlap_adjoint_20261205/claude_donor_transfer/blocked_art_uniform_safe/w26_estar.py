"""Rigorous final arithmetic (mpmath interval, 60 digits) for the uniform Safe threshold.
usage: python3 -I w26_estar.py eta M [a_star_num a_star_den]
eta: the binary double used in w26_cert.py; M: certified upper bound of sup_{x,sigma} |c(x+i eta sigma)|_2 over all b=3^k>=9.
Parseval (Lemma P): sum ||E||^2 e^{2 eta|z|_1} <= 32 M^2;
m0 <= sqrt32 M A0^2, m1 <= sqrt32 M sqrt(A2 A0^3), M2 <= sqrt32 M sqrt(6A2^2A0^2+24A2A1^2A0+6A1^4), K1 <= 6 m1^2,
A0=coth eta, A1=1/(2 sinh^2 eta), A2=cosh eta/(2 sinh^3 eta)."""
import sys, json
from fractions import Fraction
from mpmath import iv, mp
iv.dps = 60
eta = iv.mpf(float(sys.argv[1])); M = iv.mpf(float(sys.argv[2]))
E = iv.exp(eta); ch = (E+1/E)/2; sh = (E-1/E)/2
A0 = ch/sh; A1 = 1/(2*sh**2); A2 = ch/(2*sh**3)
s32 = iv.sqrt(32)
m0 = s32*M*A0**2
m1 = s32*M*iv.sqrt(A2*A0**3)
M2 = s32*M*iv.sqrt(6*A2**2*A0**2+24*A2*A1**2*A0+6*A1**4)
K1 = 6*m1**2
c = M2**2/4
e_root = (-K1+iv.sqrt(K1**2+2*c))/(2*c)
if len(sys.argv) > 4:
    a = Fraction(int(sys.argv[3]), int(sys.argv[4]))
else:
    x = float(e_root.a)/2; d = 1
    while x*d < 100: d *= 10
    a = Fraction(int(x*d), d)
A = iv.mpf(a.numerator)/a.denominator
g = A*iv.sqrt(4-A**2)
delta = K1*g+c*g**2
out = dict(eta=float(sys.argv[1]), M=float(sys.argv[2]),
           A0_up=float(A0.b), A1_up=float(A1.b), A2_up=float(A2.b),
           m0_up=float(m0.b), m1_up=float(m1.b), M2_up=float(M2.b), K1_up=float(K1.b), quarterM2sq_up=float(c.b),
           e_root_lo=float(e_root.a), a_star=str(a), a_star_float=float(a), g_a_up=float(g.b), delta_up=float(delta.b),
           safe=bool(delta.b <= 0.5), a_star_le_1_327=bool(a <= Fraction(1, 327)),
           art_norm_up=float(iv.sqrt(1+delta).b), art_sq_lo=float((1-delta).a))
print(json.dumps(out))
