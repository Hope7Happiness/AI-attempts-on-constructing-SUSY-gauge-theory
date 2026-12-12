"""W32: Combes-Thomas constants for P_f = projector(art_b), every level b (Theorem S4).
usage: python3 -I w32_locality.py <route folder claude_donor_transfer/>  -> locality_out.json (cwd)
b>=9: [bus] Lemma P (eta=0.3, M=2.4, certified T7); contour of [BASC] T5 (delta=1/2).
b=1:  [biva] Lemma 6 (ii) sigma(kappa) on Adm (eta<=1/120), a=sqrt(1-30 g(1/120)).
Interval arithmetic: mpmath.iv (60 digits) for b>=9; b=1: mpmath 60 digits + outward margin 1e-40.
"""
import sys, os, json, hashlib
import mpmath
from mpmath import iv, mp, mpf

route = sys.argv[1]
cited = ["blocked_art_uniform_safe.md", "blocked_art_safe_certified.md",
         "blocked_involution_vs_art.md", "along_all_levels.md", "along_uniform_inverse.md"]
sha = {f: hashlib.sha256(open(os.path.join(route, f), "rb").read()).hexdigest() for f in cited}

iv.dps = 60; mp.dps = 60

def coth_iv(x):
    t = iv.exp(-2 * x)
    return (1 + t) / (1 - t)

# contour, delta = 1/2 ([BASC] T5)
s_m = iv.sqrt(iv.mpf(1) / 2); s_p = iv.sqrt(iv.mpf(3) / 2)
c = (s_m + s_p) / 2; dG = s_m
eta = iv.mpf("0.3"); M = iv.mpf("2.4"); r32 = iv.sqrt(iv.mpf(32))

def N_up(k):          # N(kappa) <= sqrt32 M sqrt(coth^4(eta-k) - 2 coth^4(eta-k/2) + coth^4 eta)
    k = iv.mpf(k)
    s = coth_iv(eta - k) ** 4 - 2 * coth_iv(eta - k / 2) ** 4 + coth_iv(eta) ** 4
    return r32 * M * iv.sqrt(s)

def Nt_up(a):         # Ntilde(a) <= sqrt32 M coth^2(eta-a)
    return r32 * M * coth_iv(eta - iv.mpf(a)) ** 2

def S_up(a):          # sum_w e^{-a d_1(y,w)} = coth(a/2)^4
    return coth_iv(iv.mpf(a) / 2) ** 4

half_dG = dG / 2
# bisection (midpoints) for kappa_* : N_up(kappa_*) = d_Gamma/2
lo, hi = mpf("1e-6"), mpf("1e-2")
for _ in range(200):
    mid = (lo + hi) / 2
    if N_up(mid).b < half_dG.a: lo = mid
    else: hi = mid
kstar = lo
k9 = mpf("3.0e-4")
N9 = N_up(k9); assert N9.b < half_dG.a
pref9 = c / (dG - N9)                                # ||P_f(y,y')|| <= pref9 e^{-k9 d_1}
field9 = 2 * c * S_up(k9 / 2) * Nt_up(k9 / 2) / (dG * (dG - N9))   # e^{-k9 r/2}

# b = 1: sigma(kappa) = (2 beta/pi) arccos(-beta/a)/sqrt(a^2-beta^2), beta = 4(e^kappa - 1)
g = lambda t: t * mpmath.sqrt(4 - t * t)
a1 = mpmath.sqrt(1 - 30 * g(mpf(1) / 120)) - mpf("1e-40")
def sigma(k):
    k = mpf(k); beta = 4 * (mpmath.e ** k - 1)
    assert beta < a1
    return 2 * beta / mpmath.pi * mpmath.acos(-beta / a1) / mpmath.sqrt(a1 ** 2 - beta ** 2) + mpf("1e-40")
b1 = {str(k): {"beta": float(4 * (mpmath.e ** mpf(k) - 1)), "sigma_up": float(sigma(k)),
               "prefactor_up": float(1 + sigma(k) / 2)} for k in ["0.02", "0.05", "0.1"]}

out = {
    "route_sha256": sha,
    "contour": {"c": [float(c.a), float(c.b)], "d_Gamma": [float(dG.a), float(dG.b)],
                "d_Gamma_half_lower": float(half_dG.a), "two_c_over_dG_upper": float((2 * c / dG).b)},
    "b_ge_9": {"eta": 0.3, "M": 2.4, "kappa_star_bisect": float(kstar), "kappa_9": float(k9),
               "N_kappa9_upper": float(N9.b), "prefactor_upper": float(pref9.b),
               "Ntilde_kappa9_half_upper": float(Nt_up(k9 / 2).b),
               "S_kappa9_half_upper": float(S_up(k9 / 2).b),
               "field_constant_upper": float(field9.b), "field_rate": float(k9 / 2)},
    "b_eq_1": {"a_lower": float(a1), "kappa_max_beta_lt_a": float(mpmath.log(1 + a1 / 4)), "rows": b1},
    "mpmath": mpmath.__version__,
}
json.dump(out, open("locality_out.json", "w"), indent=1)
print(json.dumps(out, indent=1))
