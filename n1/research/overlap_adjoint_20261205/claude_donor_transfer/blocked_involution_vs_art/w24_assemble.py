"""W24 scratch. Assemble the constants of Theorem 1 (blocked_involution_vs_art.md) from the free-kernel outputs; solve for the region.
Numerical inputs (uncertified, float64 FFT): free_s_N40.json, free_y_N32_n32.json, free_g_Nc12.json; margin factor MARGIN; F(e), regions, Combes-Thomas (Lemma 6), convergence tables.
"""
import json, itertools, math
from fractions import Fraction as Fr
import os; D = os.path.dirname(os.path.abspath(__file__)) + '/'
MARGIN = 1.01
S = json.load(open(D + 'free_s_N40.json'))
Y = json.load(open(D + 'free_y_N32_n32.json'))
G = json.load(open(D + 'free_g_Nc12.json'))
EX = json.load(open(D + 'exact_out.json'))
def load_reps(Gd):
    import numpy as np
    reps = {}
    for k, r in Gd['cols'].items():
        o = eval(k, {"np": np}); d = sum(1 for x in o if x != 0)
        if tuple(int(x) for x in o) in [tuple([1] * j + [0] * (4 - j)) for j in range(5)] or d not in reps:
            reps[d] = r
    return reps
O = list(itertools.product((-1, 0, 1), repeat=4))
def nz(o): return sum(1 for x in o if x != 0)
def sig2(o): d = nz(o); return d * (d - 1) / 2


def composites(Gd, s_sig, s_star):
    reps = load_reps(Gd)
    def Gnu_of(o):
        r = reps[nz(o)]
        gin = r['Gnu'][0]; gout = r['Gnu'][3]
        return [gin if o[m] != 0 else gout for m in range(4)]
    def G0_of(o): return reps[nz(o)]['G0']
    K_g = max(r['G0'] for r in reps.values())
    R_gd = max(0.25 * s_sig * r['G0'] + 0.75 * s_star * r['G1'] for r in reps.values())
    maxGmu = max(max(Gnu_of(o)) for o in O)
    C_gd = 0.25 * s_sig * K_g + 0.75 * s_star * 4 * maxGmu
    R_gp = max(r['Pgp_R'] for r in reps.values())
    def C_gp_row(ox):
        tot = 0.0
        for o2 in O:
            dd = tuple(o2[m] - ox[m] for m in range(4))
            s2 = sum(abs(dd[m]) * abs(dd[n]) for m in range(4) for n in range(m + 1, 4))
            gnu = Gnu_of(o2)
            cr = sum(abs(dd[m]) * gnu[n] for m in range(4) for n in range(4) if n != m)
            tot += (0.5 * s2 * G0_of(o2) + 0.5 * cr) / 81
        return tot
    C_gp = max(C_gp_row(o) for o in O)
    R_Bg = sum(0.5 * sig2(o) * G0_of(o) + 0.5 * sum(abs(o[m]) * Gnu_of(o)[n] for m in range(4) for n in range(4) if n != m) for o in O) / 9
    C_Bg = max(r['PBg_C'] for r in reps.values())
    return dict(K_g=K_g, R_gd=R_gd, C_gd=C_gd, Pi_gd=math.sqrt(R_gd * C_gd), R_gp=R_gp, C_gp=C_gp, Pi_gp=math.sqrt(R_gp * C_gp),
                R_Bg=R_Bg, C_Bg=C_Bg, Pi_Bg=math.sqrt(R_Bg * C_Bg), Pi_BgB=Gd['gB']['PBgB'], beta=Gd['gB']['schur'],
                R_beta=Gd['gB']['R'], C_beta=Gd['gB']['C'])


s_sig, s_star = S['ssig'], S['s_star']
CG = composites(G, s_sig, s_star)
K_g, R_gd, C_gd, Pi_gd = CG['K_g'], CG['R_gd'], CG['C_gd'], CG['Pi_gd']
R_gp, C_gp, Pi_gp = CG['R_gp'], CG['C_gp'], CG['Pi_gp']
R_Bg, C_Bg, Pi_Bg = CG['R_Bg'], CG['C_Bg'], CG['Pi_Bg']
Pi_BgB, beta = CG['Pi_BgB'], CG['beta']
Pi_pp = float(Fr(EX['Pi_pp']))
Sigma_s = Y['Sigma_s']
raw = dict(s_sig=s_sig, s_star=s_star, K_g=K_g, R_gd=R_gd, C_gd=C_gd, Pi_gd=Pi_gd, R_gp=R_gp, C_gp=C_gp, Pi_gp=Pi_gp,
           R_Bg=R_Bg, C_Bg=C_Bg, Pi_Bg=Pi_Bg, Pi_BgB=Pi_BgB, beta=beta, Pi_pp=Pi_pp, Sigma_s=Sigma_s)
c = {k: (v * MARGIN if k != 'Pi_pp' else v) for k, v in raw.items()}

def gam(e): return 1 - 8 * e / 3 + 222 * e * e / 81
def F(e, c=c):
    a = math.sqrt(1 - 30 * e)
    dM = 0.5 * c['Sigma_s'] * e / a + (1 - gam(e)) + c['Pi_pp'] * e
    eps1 = (c['Pi_gd'] + c['Pi_gp']) * e + c['K_g'] * dM
    KGQ = math.sqrt(116) if eps1 >= 1 else min(math.sqrt(116), (c['beta'] + c['Pi_Bg'] * e) / (1 - eps1))
    tA = 2 * (1 - math.sqrt(gam(e)))
    tB = KGQ * ((c['Pi_gd'] + c['Pi_gp']) * e + (c['beta'] + c['Pi_Bg'] * e) * dM)
    tC = (c['Pi_Bg'] + c['Pi_BgB']) * e
    return 4 * (tA + tB + tC), dict(a=a, dM=dM, eps1=eps1, KGQ=KGQ, tA=tA, tB=tB, tC=tC)
def solve(target):
    lo, hi = 0.0, 1e-3
    for _ in range(200):
        mid = (lo + hi) / 2
        if F(mid)[0] <= target: lo = mid
        else: hi = mid
    return lo
def ginv(e):
    lo, hi = 0.0, 1.0
    for _ in range(200):
        mid = (lo + hi) / 2
        if mid * math.sqrt(4 - mid * mid) <= e: lo = mid
        else: hi = mid
    return lo
lin = 4 * (8 / 3 + c['beta'] * (c['Pi_gd'] + c['Pi_gp'] + c['beta'] * (0.5 * c['Sigma_s'] + 8 / 3 + c['Pi_pp'])) + c['Pi_Bg'] + c['Pi_BgB'])
lin_parts = {"4*(8/3) [Y_A]": 32 / 3, "4*beta*(Pi_gd+Pi_gp) [E_L]": 4 * c['beta'] * (c['Pi_gd'] + c['Pi_gp']),
             "4*beta^2*Sigma_s/2 [sgn]": 4 * c['beta'] ** 2 * 0.5 * c['Sigma_s'],
             "4*beta^2*(8/3+Pi_pp) [P'']": 4 * c['beta'] ** 2 * (8 / 3 + c['Pi_pp']),
             "4*(Pi_Bg+Pi_BgB) [Y_C]": 4 * (c['Pi_Bg'] + c['Pi_BgB'])}


KAPPA_CA = math.sqrt(14) + math.sqrt(222) / 9          # [ca 123]
def c2(e):                                            # c'' of [ca 125]
    return ((1 - KAPPA_CA * e) ** 2 / 2 - 1 + 1 / math.sqrt(2)) / 14
def ct_den(kap, e, cpp):
    """Combes-Thomas: Re(D_k + P''_k) >= cpp - sigma(k)/2 - alpha(2+alpha)."""
    a = math.sqrt(1 - 30 * e); bet = 4 * (math.exp(kap) - 1)
    if bet >= a: return -1.0, {}
    sig = (bet / math.pi) * 2 * math.acos(-bet / a) / math.sqrt(a * a - bet * bet)
    al = math.exp(4 * kap) - 1
    return cpp - sig / 2 - al * (2 + al), dict(beta_CT=bet, sigma=sig, alpha=al)
def ct_half(e, cpp):
    lo, hi = 0.0, 0.1
    for _ in range(200):
        mid = (lo + hi) / 2
        if ct_den(mid, e, cpp)[0] >= cpp / 2: lo = mid
        else: hi = mid
    return lo


def main():
    out = {"raw": raw, "margin": MARGIN, "used": c, "linear_coefficient": lin, "linear_parts": lin_parts}
    out["beta_RC"] = [CG['R_beta'], CG['C_beta']]
    out["convergence_g"] = {}
    for f in ('free_g_Nc8_all.json', 'free_g_Nc10.json', 'free_g_Nc11.json', 'free_g_Nc12.json'):
        Gd = json.load(open(D + f))
        out["convergence_g"][Gd['N']] = composites(Gd, s_sig, s_star)
    out["convergence_s"] = {n: {k: json.load(open(D + f'free_s_N{n}.json'))[k] for k in ('s0', 's_star', 'ssig')} for n in (16, 24, 32, 40)}
    out["convergence_Sigma_s"] = {f: json.load(open(D + f))['Sigma_s'] for f in ('free_y_N16_n16.json', 'free_y_N24_n24.json', 'free_y_N24_n40.json', 'free_y_N32_n32.json')}
    for name, tgt in (("safe_def", 1 - math.sqrt(0.5)), ("safe_buysafe", math.sqrt(1.5) - 1), ("half", 0.5), ("tenth", 0.1)):
        e_s = solve(tgt); val, parts = F(e_s)
        out[name] = {"target": tgt, "e_star": e_s, "eta_star": ginv(e_s), "1/eta_star": 1 / ginv(e_s), "F": val, "parts": parts}
    es = out["safe_def"]["e_star"]
    out["combes_thomas"] = {}
    for lab, e, cpp in (("Adm_c=1/116", (1 / 120) * math.sqrt(4 - (1 / 120) ** 2), 1 / 116), ("e*_c=1/116", es, 1 / 116), ("e*_c''(e*)", es, c2(es))):
        k = ct_half(e, cpp); den, parts = ct_den(k, e, cpp)
        out["combes_thomas"][lab] = {"e": e, "c''": cpp, "kappa": k, "den": den, "prefactor": 1 / den, "parts": parts}
    out["c''(0)"] = c2(0.0); out["c''(1/60)"] = c2(1 / 60)
    for e in (1e-7, 1e-6, 1e-5, 1e-4, 1e-3, (1 / 120) * math.sqrt(4 - (1 / 120) ** 2)):
        out[f"F({e})"] = F(e)[0]; out[f"F({e})/e"] = F(e)[0] / e
    print(json.dumps(out, indent=1))
    json.dump(out, open(D + 'assemble_out.json', 'w'), indent=1)


if __name__ == "__main__":
    main()
