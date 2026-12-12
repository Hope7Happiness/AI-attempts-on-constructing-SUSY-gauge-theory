"""W28 (Issue #305, adjoint_overlap, C15 'coarse-level gaps', route Along uniformity).
Assemble Theorem 1 / Theorem 2 of along_uniform_inverse.md:
  Phi_eps(e) = Sigma_s e/a,  a = sqrt(1-30e)                                   ([biva] L2.6)
  Phi_W(e)   = 2(1-gam^1/2) + F(e) + (1-gam) + Pi_pp e + e (Pi_BE + Pi_BEB)      (eq. (3.4))
  Phi_X(e)   = (1/2)[Phi_W + (1+Phi_W) Phi_eps + e Pi(w,s)]                      (eq. (3.6))
  y(e)       = e Pi(xK,b) + Phi_X(e) B(e)                                       (eq. (4.2))
  B1 = [[b]],  B2 = ([[c]] + e Pi(b^dag,b))^1/2,  B3 = ([[c^2]] + e Pi(c,c) + 2[[c]] e Pi(b^dag,b) + e^2 Pi(b^dag,b)^2)^1/4   (eq. (4.3))
  e_K = sup{e : y(e) <= 1/2},  eta_K = g^-1(e_K);  Combes-Thomas (eq. (5.1)-(5.4)).
Inputs: kernels2_Nc*.json (float64, torus N=3Nc), epi_N32.json, W24 w24_assemble (F, gam, c'', Sigma_s; float, margin 1.01).
Free kernel constants: geometric tail extrapolation from the last three Nc, times MARGIN_K.
"""
import os, sys, json, math, glob
HERE = os.path.dirname(os.path.abspath(__file__))
R = os.path.join(HERE, "..") if os.path.isdir(os.path.join(HERE, "..", "blocked_involution_vs_art")) else os.path.join(HERE, "route")
sys.path.insert(0, os.path.join(R, "blocked_involution_vs_art"))
import w24_assemble as AS

MARGIN_K = 1.05
ETAS = (0.05, 0.1, 0.15, 0.2, 0.3)
KS = {}
for f in glob.glob(os.path.join(HERE, "kernels2_Nc*.json")):
    tag = os.path.basename(f)[len("kernels2_Nc"):-5]
    if tag.isdigit():
        KS[int(tag)] = json.load(open(f))
NCS = sorted(KS)
GET = {"[[b]]": lambda d: d["schur"]["b"]["schur"], "[[c]]": lambda d: d["schur"]["c"]["schur"],
       "[[c2]]": lambda d: d["schur"]["c2"]["schur"], "[[xK]]": lambda d: d["schur"]["xK"]["schur"],
       "[[w]]": lambda d: d["schur"]["w"]["schur"], "[[s]]": lambda d: d["schur"]["s"]["schur"],
       "Pi(xK,b)": lambda d: d["Pi(xK,b)"]["Pi"], "Pi(w,s)": lambda d: d["Pi(w,s)"]["Pi"],
       "Pi(bdag,b)": lambda d: d["Pi(bdag,b)"]["Pi"], "Pi(c,c)": lambda d: d["Pi(c,c)"]["Pi"]}
for eta in ETAS:
    GET["[[b]]_exp%g" % eta] = (lambda et: (lambda d: d["schur"]["b"]["schur_exp_%g" % et]))(eta)
    GET["[[b]]_exp%g-[[b]]" % eta] = (lambda et: (lambda d: math.sqrt(
        max(r["Mexp_%g" % et] - r["M0"] for r in d["kernels"]["b"]["reps"].values()) *
        max(r["Mexp_%g" % et] - r["M0"] for r in d["kernels"]["bdag"]["reps"].values()))))(eta)


def extrap(vals):
    a1, a2, a3 = vals[-3:]
    d1, d2 = a2 - a1, a3 - a2
    r = d2 / d1 if d1 != 0 else float("nan")
    ext = a3 + d2 * r / (1 - r) if 0 < r < 1 else a3
    return ext, r


TABLE, RAW, USED, RATIO = {}, {}, {}, {}
for k, g in GET.items():
    vals = [g(KS[n]) for n in NCS]
    TABLE[k] = dict(zip([str(n) for n in NCS], vals))
    ext, r = extrap(vals)
    RAW[k] = vals[-1]; RATIO[k] = r; USED[k] = max(ext, vals[-1]) * MARGIN_K
EPI = json.load(open(os.path.join(HERE, "epi_N32.json")))
PI_BE, PI_BEB = EPI["certified"]["Pi(Bdag,E)<="], EPI["certified"]["Pi(BdagE,B)<="]
SIG = AS.c["Sigma_s"]
PI_PP = 16.0 / 3.0


def phi_eps(e):
    return SIG * e / math.sqrt(1 - 30 * e)


def phi_W(e):
    g = AS.gam(e)
    return 2 * (1 - math.sqrt(g)) + AS.F(e)[0] + (1 - g) + PI_PP * e + e * (PI_BE + PI_BEB)


def phi_X(e, C):
    pw = phi_W(e)
    return 0.5 * (pw + (1 + pw) * phi_eps(e) + e * C["Pi(w,s)"])


def Bopt(e, C, which):
    if which == "B1":
        return C["[[b]]"]
    if which == "B2":
        return math.sqrt(C["[[c]]"] + e * C["Pi(bdag,b)"])
    t = e * C["Pi(bdag,b)"]
    return (C["[[c2]]"] + e * C["Pi(c,c)"] + 2 * C["[[c]]"] * t + t * t) ** 0.25


def y(e, C, which):
    return e * C["Pi(xK,b)"] + phi_X(e, C) * Bopt(e, C, which)


def solve(C, which, target=0.5):
    lo, hi = 0.0, 1e-3
    for _ in range(200):
        mid = (lo + hi) / 2
        if y(mid, C, which) <= target:
            lo = mid
        else:
            hi = mid
    return lo


def sigma_CT(kap, e):
    a = math.sqrt(1 - 30 * e); bet = 4 * (math.exp(kap) - 1)
    if bet >= a:
        return float("inf")
    return (2 * bet / math.pi) * math.acos(-bet / a) / math.sqrt(a * a - bet * bet)


def deltas_CT(kap, e):
    sig = sigma_CT(kap, e); lam = AS.c2(e); dk = sig / 2
    if dk >= lam:
        return sig, float("inf"), float("inf")
    dW = 4 * dk / (lam - dk)
    dX = 0.5 * (sig + (1 + sig) * dW)
    return sig, dW, dX


def kappa_CT(e, Xinv, target=0.5):
    lo, hi = 0.0, 0.1
    for _ in range(200):
        mid = (lo + hi) / 2
        if Xinv * deltas_CT(mid, e)[2] <= target:
            lo = mid
        else:
            hi = mid
    return lo


def report(C):
    res = {}
    for which in ("B1", "B2", "B3"):
        eK = solve(C, which); etaK = AS.ginv(eK)
        B = Bopt(eK, C, which)
        lin = y(1e-10, C, which) / 1e-10
        r = {"e_K": eK, "eta_K": etaK, "1/eta_K": 1 / etaK, "linear coeff y(e)/e (e->0)": lin,
             "Phi_W(e_K)/e_K": phi_W(eK) / eK, "F(e_K)/e_K": AS.F(eK)[0] / eK, "Phi_eps(e_K)/e_K": phi_eps(eK) / eK,
             "Phi_X(e_K)": phi_X(eK, C), "B(e_K)": B, "B(0)": Bopt(0.0, C, which), "y(e_K)": y(eK, C, which)}
        rows = []
        for fr in (1.0, 0.5, 0.1, 0.01, 0.0):
            e = fr * eK; yy = y(e, C, which); BB = Bopt(e, C, which)
            Xinv = BB / (1 - yy)
            dl = math.sqrt(max(0.0, 1 - 1 / Xinv ** 2))
            row = {"e/e_K": fr, "e": e, "y": yy, "B": BB, "||X_K^-1||<=": Xinv, "delta<=": dl, "sigma_min(X_K)>=": 1 / Xinv}
            if e > 0:
                kap = kappa_CT(e, Xinv)
                sig, dW, dX = deltas_CT(kap, e)
                pref = Xinv / (1 - Xinv * dX)
                row.update({"c''(e)": AS.c2(e), "kappa_CT": kap, "sigma(kappa)": sig, "Delta_W": dW, "Delta_X": dX,
                            "||X_K^-1(x,y)|| <= A e^{-kappa|X-Y|_1}, A": pref,
                            "||pine(x,y)|| <= A' e^{-kappa|X-Y|_1}, A'": pref * (1 + sig / 2) * (1 + dW / 2)})
            rows.append(row)
        r["rows"] = rows
        res[which] = r
    return res


def main():
    out = {"Nc": NCS, "N": [3 * n for n in NCS], "table": TABLE, "ratio_last": RATIO, "raw_last": RAW,
           "used (extrapolated x %.2f)" % MARGIN_K: USED, "Pi_BE_cert": PI_BE, "Pi_BEB_cert": PI_BEB,
           "Pi_BE_float": EPI["Pi(Bdag,E)"]["Pi"], "Pi_BEB_float": EPI["Pi(BdagE,B)"]["Pi"],
           "Sigma_s (W24 used)": SIG, "Pi_pp": PI_PP, "W24 margin": AS.MARGIN}
    # (O1) Parseval-route factor: min_eta e^{8 eta/3} coth^2(eta); lower value of 648 e^{8eta/3} coth^2(eta) * 2.150290
    grid = [0.01 * i for i in range(5, 300)]
    fmin, emin = min((math.exp(8 * t / 3) / math.tanh(t) ** 2, t) for t in grid)
    out["parseval_route"] = {"min_eta e^{8eta/3}coth^2": fmin, "eta_at_min": emin, "648*min*2.150290": 648 * fmin * 2.150290}
    # decay of b: least-squares slope of log max-entry profile on |z|_1 in [12, N] at the largest Nc
    import numpy as np
    prof = np.array(KS[NCS[-1]]["kernels"]["b"]["decay_profile_max"]); n = np.arange(len(prof))
    sel = (n >= 12) & (n <= 3 * NCS[-1]) & (prof > 0)
    slope = np.polyfit(n[sel], np.log(prof[sel]), 1)[0]
    out["b decay: -d log(max entry)/d|z|_1 (fit |z|_1 in [12,N])"] = float(-slope)
    out["used"] = report(USED)
    out["raw_last_Nc"] = report(RAW)
    print(json.dumps({k: v for k, v in out.items() if k not in ("used", "raw_last_Nc")}, indent=1))
    for lab in ("used", "raw_last_Nc"):
        for which, r in out[lab].items():
            print(lab, which, json.dumps({k: (round(v, 8) if isinstance(v, float) else v) for k, v in r.items() if k != "rows"}))
            for row in r["rows"]:
                print("   ", json.dumps({k: (float("%.6g" % v) if isinstance(v, float) else v) for k, v in row.items()}))
    json.dump(out, open(os.path.join(HERE, "assemble_out.json"), "w"), indent=1)


if __name__ == "__main__":
    main()
