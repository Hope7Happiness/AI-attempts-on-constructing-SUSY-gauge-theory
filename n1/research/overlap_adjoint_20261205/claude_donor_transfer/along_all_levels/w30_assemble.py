"""W30 (Issue #305, adjoint_overlap, C15 'coarse-level gaps', route `massive`, all block factors).
Assemble the level-b Neumann bound of along_all_levels.md (step level b -> 3b; b = 1 fine eps = S, b = 3^k fine eps = sgn art_b):
  rho_b(e)     = K1_b e + (1/4) M2_b^2 e^2                     ([BASC] Thm 1.4; [bus] Theorem)
  phi(r)       = r/(1 + sqrt(1-r))                              (||sgn A - A|| for A = A^*, ||A^2-1|| <= r < 1)
  Phi_eps(e)   = phi(rho_b(e))  (b >= 3);  Sigma_s e/sqrt(1-30e)  (b = 1, [biva] L2.6)
  Phi_W(e,e')  = 2(1-gam^1/2) + phi(rho_3b(e')) + (1-gam) + Pi_pp e + e (Pi_BE(3b) + Pi_BEB(3b))
  Pi_BE, Pi_BEB from m0, S1 = 4 m1 of E_3b ([along_uniform_inverse] (3.5))
  Phi_X        = (1/2)[Phi_W + (1+Phi_W) Phi_eps + e Pi(w,s)_b],   y_b = e Pi(xK,b)_b + Phi_X B_b(e),  B = min(B1,B2,B3)
  thresholds: e_** = sup{e: y <= 1/2, rho_b(e) <= 1/2, rho_3b(e') <= 1/2},  (J) e' = e,  (R) e' = 9 e.
Inputs: kernels_b{b}_Nc{Nc}.json (this folder), free_b{b}.json, W26 mom_*.json (blocked_art_uniform_safe/), W24 w24_assemble (gam, ginv,
Sigma_s; float, margin 1.01).  Free kernel constants: geometric tail extrapolation from the last three Nc, times MARGIN_K.
"""
import os, sys, json, math, glob
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import w30_sym as S
sys.path.insert(0, S.route_dir("blocked_involution_vs_art"))
import w24_assemble as AS                                          # noqa: E402  (reads its own json files only)

MARGIN_K = 1.05
MARGIN_E = 1.01
BS = [1, 3, 9, 27, 81, 0]                                           # 0 = infinity
NAME = lambda b: "inf" if b == 0 else str(b)
up = lambda b: 0 if b == 0 else 3 * b
GET = {"[[b]]": lambda d: d["schur"]["b"]["schur"], "[[c]]": lambda d: d["schur"]["c"]["schur"],
       "[[c2]]": lambda d: d["schur"]["c2"]["schur"], "[[xK]]": lambda d: d["schur"]["xK"]["schur"],
       "[[w]]": lambda d: d["schur"]["w"]["schur"], "[[s]]": lambda d: d["schur"]["s"]["schur"],
       "Pi(xK,b)": lambda d: d["Pi(xK,b)"]["Pi"], "Pi(w,s)": lambda d: d["Pi(w,s)"]["Pi"],
       "Pi(bdag,b)": lambda d: d["Pi(bdag,b)"]["Pi"], "Pi(c,c)": lambda d: d["Pi(c,c)"]["Pi"]}
KEYS_Y = ["[[b]]", "[[c]]", "[[c2]]", "Pi(xK,b)", "Pi(w,s)", "Pi(bdag,b)", "Pi(c,c)"]


RMAX = 0.9                                                          # geometric tail used only for last ratio r in (0, RMAX)


def extrap(vals):
    """returns (extrapolated value, last ratio r, converged flag); not converged: value = last raw value (flagged)."""
    if len(vals) < 3:
        return vals[-1], float("nan"), False
    a1, a2, a3 = vals[-3:]
    d1, d2 = a2 - a1, a3 - a2
    r = d2 / d1 if d1 != 0 else float("nan")
    if 0 < r < RMAX:
        return a3 + d2 * r / (1 - r), r, True
    if abs(d2) <= 1e-6 * abs(a3):
        return a3, r, True
    return a3, r, False


FREE = {}
for b in BS:
    KS = {}
    for f in glob.glob(os.path.join(HERE, "kernels_b%d_Nc*.json" % b)):
        tag = os.path.basename(f)[len("kernels_b%d_Nc" % b):-5]
        if tag.isdigit():
            KS[int(tag)] = json.load(open(f))
    if b == 1:                                                    # b = 1: W28 constants (N = 12..36), [aui] section 6; kernels_b1_Nc4 = W28 to 1.5e-15
        A28 = json.load(open(os.path.join(S.route_dir("along_uniform_inverse"), "assemble_out.json")))
        U28 = A28["used (extrapolated x 1.05)"]
        fr = os.path.join(HERE, "free_b1.json")
        FREE[1] = {"N": A28["N"], "table": {k: A28["table"][k] for k in GET}, "raw": {k: A28["raw_last"][k] for k in GET},
                   "ratio_last": {k: A28["ratio_last"][k] for k in GET}, "used": {k: U28[k] for k in GET},
                   "conv": {k: bool(0 < A28["ratio_last"][k] < RMAX) for k in GET},
                   "free_sup": json.load(open(fr))["sup"] if os.path.exists(fr) else None, "src": "W28 along_uniform_inverse/assemble_out.json"}
        continue
    if not KS:
        continue
    NCS = sorted(KS)
    tab, used, raw, ratio, conv = {}, {}, {}, {}, {}
    for k, g in GET.items():
        vals = [g(KS[n]) for n in NCS]
        tab[k] = dict(zip([str(3 * n) for n in NCS], vals))
        ext, r, cv = extrap(vals)
        raw[k] = vals[-1]; ratio[k] = r; conv[k] = cv; used[k] = max(ext, vals[-1]) * MARGIN_K
    fr = os.path.join(HERE, "free_b%d.json" % b)
    sup = json.load(open(fr))["sup"] if os.path.exists(fr) else None
    FREE[b] = {"Nc": NCS, "N": [3 * n for n in NCS], "table": tab, "raw": raw, "ratio_last": ratio, "used": used, "conv": conv,
               "free_sup": sup}

# E-kernel moments (level L = b or 3b); float from W26 w26_moments.py outputs, certified from [BASC T2(e)], [bus Theorem]
MD = S.route_dir("blocked_art_uniform_safe")
MOMF = {3: ["mom_b3_N32.json"], 9: ["mom_b9_N32.json", "mom_b9_N24.json"], 27: ["mom_b27_N32.json", "mom_b27_N24.json"],
        "inf": ["mom_inf_K8_N32.json", "mom_inf_K8_N24.json", "mom_inf_K12_N24.json", "mom_inf_K16_N24.json"]}
MOMRAW = {}
for L, fl in MOMF.items():
    ds = [json.load(open(os.path.join(MD, f))) for f in fl]
    MOMRAW[L] = {k: max(d[k] for d in ds) for k in ("m0", "m1", "M2", "six_m1sq", "K1_ball6")}


def mom_float(L):
    """level L in {3, 9, 27, 81, 243, ..., 0=inf}; L >= 81 and inf: max of the b -> inf runs (moments increase with b [bus 225])."""
    key = L if L in (3, 9, 27) else "inf"
    m = MOMRAW[key]
    m0, m1, M2 = m["m0"] * MARGIN_E, m["m1"] * MARGIN_E, m["M2"] * MARGIN_E
    return {"m0": m0, "S1": 4 * m1, "K1": 6 * m1 * m1, "M2sq4": 0.25 * M2 * M2, "src": "W26 mom (%s) x%.2f" % (key, MARGIN_E)}


def mom_cert(L):
    if L == 3:
        return {"m0": 7.553504, "S1": 16.879503, "K1": 81.1088, "M2sq4": 81.4684, "src": "[BASC T2(e), 98-99]"}
    return {"m0": 159.981, "S1": 4 * 371.481, "K1": 827989.0, "M2sq4": 3.39254e6, "src": "[bus Theorem], k>=2"}


def pi_E(m):
    m0, S1 = m["m0"], m["S1"]
    R1 = (3 * m0 + 4.5 * S1) / 9; C1 = 12 * m0 + 27 * S1; R2 = 16 / 3 * m0 + 3 * S1; C2 = 7 * m0 + 4.5 * S1
    return math.sqrt(R1 * C1) + math.sqrt(R2 * C2), math.sqrt(R1 * C1), math.sqrt(R2 * C2)


PI_PP = 16.0 / 3.0
SIG = AS.c["Sigma_s"]
gam = AS.gam


def phi(r):
    return r / (1 + math.sqrt(1 - r)) if r < 1 else float("inf")


def rho(m, e):
    return m["K1"] * e + m["M2sq4"] * e * e


def bset_auto(conv):
    """B_i used only if its constants converged (ratio < RMAX): B1 [[b]]; B2 [[c]], Pi(bdag,b); B3 [[c2]], Pi(c,c), [[c]], Pi(bdag,b)."""
    need = {1: ["[[b]]"], 2: ["[[c]]", "Pi(bdag,b)"], 3: ["[[c2]]", "Pi(c,c)", "[[c]]", "Pi(bdag,b)"]}
    return tuple(i for i in (1, 2, 3) if all(conv[k] for k in need[i]))


class Model:
    def __init__(self, b, C, mf, mc, label, bset=(1, 2, 3)):
        self.b, self.C, self.mf, self.mc, self.label, self.bset = b, C, mf, mc, label, tuple(bset)
        self.piE = pi_E(mc)[0] if mc is not None else None

    def phi_eps(self, e):
        if self.b == 1:
            return SIG * e / math.sqrt(1 - 30 * e)
        return phi(rho(self.mf, e))

    def phi_W(self, e, ec):
        g = gam(e)
        return 2 * (1 - math.sqrt(g)) + phi(rho(self.mc, ec)) + (1 - g) + PI_PP * e + e * self.piE

    def phi_X(self, e, ec):
        pw = self.phi_W(e, ec)
        return 0.5 * (pw + (1 + pw) * self.phi_eps(e) + e * self.C["Pi(w,s)"])

    def B(self, e):
        C = self.C
        t = e * C["Pi(bdag,b)"]
        Bs = {1: C["[[b]]"], 2: math.sqrt(C["[[c]]"] + t), 3: (C["[[c2]]"] + e * C["Pi(c,c)"] + 2 * C["[[c]]"] * t + t * t) ** 0.25}
        return min(Bs[i] for i in self.bset)

    def y(self, e, ec):
        return e * self.C["Pi(xK,b)"] + self.phi_X(e, ec) * self.B(e)

    def ok(self, e, fac):
        ec = fac * e
        safe_f = True if self.b == 1 else rho(self.mf, e) <= 0.5
        return safe_f and rho(self.mc, ec) <= 0.5 and self.y(e, ec) <= 0.5 and (self.b != 1 or 30 * e < 1)

    def solve(self, fac):
        lo, hi = 0.0, 1e-2
        for _ in range(200):
            mid = (lo + hi) / 2
            if self.ok(mid, fac):
                lo = mid
            else:
                hi = mid
        return lo

    def report(self, fac):
        eK = self.solve(fac); ec = fac * eK
        lin = self.y(1e-12, fac * 1e-12) / 1e-12
        C = self.C; B0 = self.B(0.0)
        dW = (self.phi_W(1e-12, fac * 1e-12)) / 1e-12
        de = self.phi_eps(1e-12) / 1e-12
        parts = {"Pi(xK,b)": C["Pi(xK,b)"], "(1/2)Phi_W'(0) B(0)": 0.5 * dW * B0, "(1/2)Phi_eps'(0) B(0)": 0.5 * de * B0,
                 "(1/2)Pi(w,s) B(0)": 0.5 * C["Pi(w,s)"] * B0}
        r = {"B_used": "min(%s)" % ",".join("B%d" % i for i in self.bset), "e_**": eK, "eta_**": AS.ginv(eK), "1/eta_**": 1 / AS.ginv(eK) if eK > 0 else None, "y'(0)": lin,
             "y'(0) parts": parts, "Phi_W'(0)": dW, "Phi_eps'(0)": de,
             "binding": ("rho_b<=1/2" if (self.b != 1 and rho(self.mf, eK * (1 + 1e-9)) > 0.5) else
                         ("rho_3b<=1/2" if rho(self.mc, ec * (1 + 1e-9)) > 0.5 else "y<=1/2")),
             "rho_b(e_**)": (rho(self.mf, eK) if self.b != 1 else None), "rho_3b(e'_**)": rho(self.mc, ec),
             "y(e_**)": self.y(eK, ec), "B(0)": B0, "B(e_**)": self.B(eK)}
        rows = []
        for f in (1.0, 0.5, 0.1, 0.0):
            e = f * eK; yy = self.y(e, fac * e); BB = self.B(e); Xi = BB / (1 - yy)
            rows.append({"e/e_**": f, "e": e, "y": yy, "B": BB, "||X_K^-1||<=": Xi, "delta<=": math.sqrt(max(0.0, 1 - 1 / Xi ** 2)),
                         "sigma_min>=": 1 / Xi})
        r["rows"] = rows
        return r


OUT = {"margins": {"free kernels": MARGIN_K, "E moments (float)": MARGIN_E, "Sigma_s (W24)": 1.01},
       "Sigma_s": SIG, "Pi_pp": PI_PP, "free": FREE, "E_moments_float_raw": {str(k): v for k, v in MOMRAW.items()}}
lev = {}
for b in FREE:
    mf_f = None if b == 1 else mom_float(b); mc_f = mom_float(up(b))
    mf_c = None if b == 1 else mom_cert(b); mc_c = mom_cert(up(b))
    lev[NAME(b)] = {"E_fine_float": mf_f, "E_coarse_float": mc_f, "E_fine_cert": mf_c, "E_coarse_cert": mc_c,
                    "Pi_BE+Pi_BEB (float E)": pi_E(mc_f), "Pi_BE+Pi_BEB (cert E)": pi_E(mc_c)}
    bs = bset_auto(FREE[b]["conv"])
    lev[NAME(b)]["B_auto"] = bs
    lev[NAME(b)]["y-constants converged"] = all(FREE[b]["conv"][k] for k in ("Pi(xK,b)", "Pi(w,s)"))
    for lab, mf, mc in (("floatE", mf_f, mc_f), ("certE", mf_c, mc_c)):
        M = Model(b, FREE[b]["used"], mf, mc, lab, bs)
        for tag, fac in (("J", 1.0), ("R", 9.0)):
            lev[NAME(b)]["%s_%s" % (lab, tag)] = M.report(fac)
        if bs != (1, 2, 3):                                       # sensitivity: B3 with the unconverged constants (raw x 1.05, x 100)
            for sl, mul in (("B123", 1.0), ("B123_Picc_x100", 100.0)):
                C2 = dict(FREE[b]["used"]); C2["Pi(c,c)"] *= mul
                for tag, fac in (("J", 1.0), ("R", 9.0)):
                    lev[NAME(b)]["%s_%s_%s" % (lab, tag, sl)] = Model(b, C2, mf, mc, lab).report(fac)
OUT["levels"] = lev
# uniform constants over b = 3^k (k >= 1): max over the computed b (3, 9, 27, 81, inf) of every free constant
bk = [b for b in FREE if b != 1]
if bk:
    CU = {k: max(FREE[b]["used"][k] for b in bk) for k in KEYS_Y}
    argmax = {k: NAME(max(bk, key=lambda b: FREE[b]["used"][k])) for k in KEYS_Y}
    mfu = mom_float(0); mcu = mom_float(0)
    convu = {k: all(FREE[b]["conv"][k] for b in bk) for k in KEYS_Y}
    bsu = bset_auto(convu)
    uni = {"constants": CU, "argmax_b": argmax, "b_included": [NAME(b) for b in bk], "E_float": mfu, "conv": convu, "B_auto": bsu,
           "y-constants converged": all(convu[k] for k in ("Pi(xK,b)", "Pi(w,s)"))}
    for lab, mf, mc in (("floatE", mfu, mcu), ("certE", mom_cert(9), mom_cert(9))):
        M = Model(3, CU, mf, mc, lab, bsu)
        for tag, fac in (("J", 1.0), ("R", 9.0)):
            uni["%s_%s" % (lab, tag)] = M.report(fac)
        if bsu != (1, 2, 3):
            for sl, mul in (("B123", 1.0), ("B123_Picc_x100", 100.0)):
                C2 = dict(CU); C2["Pi(c,c)"] *= mul
                for tag, fac in (("J", 1.0), ("R", 9.0)):
                    uni["%s_%s_%s" % (lab, tag, sl)] = Model(3, C2, mf, mc, lab).report(fac)
    OUT["uniform_b>=3"] = uni
    # one threshold for all block factors: min of b = 1 and uniform b >= 3
    OUT["all_levels"] = {}
    for t in ("floatE_J", "floatE_R", "certE_J", "certE_R"):
        r1, ru = lev["1"][t], uni[t]
        eA = min(r1["e_**"], ru["e_**"])
        OUT["all_levels"][t] = {"e_**": eA, "eta_**": AS.ginv(eA), "1/eta_**": 1 / AS.ginv(eA), "from": "b=1" if r1["e_**"] <= ru["e_**"] else "b>=3",
                                "||X_K^-1||<= (b=1, b>=3) at e_**(b)": [r1["rows"][0]["||X_K^-1||<="], ru["rows"][0]["||X_K^-1||<="]],
                                "delta<= (b=1, b>=3) at e_**(b)": [r1["rows"][0]["delta<="], ru["rows"][0]["delta<="]]}
OUT["compare"] = {"W28 e_K (b=1, coarse eps'')": 1.8956e-5, "W28 eta_K": 9.4784e-6, "e_* [bus] (eta threshold, certified Safe)": 3.01e-7,
                  "g(e_*)": 3.01e-7 * math.sqrt(4 - 3.01e-7 ** 2)}
json.dump(OUT, open(os.path.join(HERE, "assemble_out.json"), "w"), indent=1)
# short print
for b in FREE:
    L = lev[NAME(b)]
    print("b=%s N=%s" % (NAME(b), FREE[b]["N"]), {k: round(v, 3) for k, v in FREE[b]["used"].items() if k in KEYS_Y},
          "sup|b_hat|=%s" % (FREE[b]["free_sup"]["sup||b_hat||"] if FREE[b]["free_sup"] else None))
    print("   conv", {k: v for k, v in FREE[b]["conv"].items() if not v}, "B_auto", L["B_auto"])
    for t in [x for x in L if x.startswith(("floatE_", "certE_"))]:
        r = L[t]
        print("   %-26s e_**=%.4e eta_**=%.4e y'(0)=%.1f B(0)=%.4f binding=%s ||X^-1||(e_**)<=%.4f delta<=%.5f delta(0)<=%.5f" % (
            t, r["e_**"], r["eta_**"], r["y'(0)"], r["B(0)"], r["binding"], r["rows"][0]["||X_K^-1||<="], r["rows"][0]["delta<="],
            r["rows"][-1]["delta<="]))
if bk:
    print("uniform b>=3:", {k: round(v, 3) for k, v in CU.items()}, argmax, "conv", convu, "B_auto", bsu)
    print("all levels:", json.dumps(OUT["all_levels"]))
    for t in [x for x in uni if x.startswith(("floatE_", "certE_"))]:
        r = uni[t]
        print("   %-26s e_**=%.4e eta_**=%.4e y'(0)=%.1f B(0)=%.4f binding=%s ||X^-1||(e_**)<=%.4f delta<=%.5f delta(0)<=%.5f" % (
            t, r["e_**"], r["eta_**"], r["y'(0)"], r["B(0)"], r["binding"], r["rows"][0]["||X_K^-1||<="], r["rows"][0]["delta<="],
            r["rows"][-1]["delta<="]))
