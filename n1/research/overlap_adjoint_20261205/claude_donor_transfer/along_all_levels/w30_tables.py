"""W30: markdown tables of along_all_levels.md sections 5-7 from assemble_out.json and lattice_*.json (formatting only, no computation)."""
import os, json, glob
HERE = os.path.dirname(os.path.abspath(__file__))
A = json.load(open(os.path.join(HERE, "assemble_out.json")))
F, L = A["free"], A["levels"]
NAMES = [n for n in ("1", "3", "9", "27", "81", "0") if n in F]
LAB = lambda n: "\\(\\infty\\)" if n in ("0", "inf") else n
LNAME = lambda n: "inf" if n == "0" else n
KEYS = ["[[b]]", "[[c]]", "[[c2]]", "Pi(xK,b)", "Pi(w,s)", "Pi(bdag,b)", "Pi(c,c)"]
HDR = {"[[b]]": "\\(\\llbracket b_b\\rrbracket\\)", "[[c]]": "\\(\\llbracket c\\rrbracket\\)", "[[c2]]": "\\(\\llbracket c^2\\rrbracket\\)",
       "Pi(xK,b)": "\\(\\Pi(x_K,b_b)\\)", "Pi(w,s)": "\\(\\Pi(w_b,s_b)\\)", "Pi(bdag,b)": "\\(\\Pi(b_b^\\dagger,b_b)\\)", "Pi(c,c)": "\\(\\Pi(c,c)\\)"}


def sci(x, d=4):
    if x is None:
        return "—"
    m, e = ("%.*e" % (d, x)).split("e")
    return "\\(%s\\times10^{%d}\\)" % (m, int(e))


def g4(x):
    return "%.6g" % x


print("=== (6.1) free kernel constants: raw by N, last ratio, used ===\n")
print("| \\(b\\) | constant | " + " | ".join("\\(N=%d\\)" % n for n in (12, 18, 24, 30, 36)) + " | ratio | used | conv |")
print("|---" * 10 + "|")
for n in NAMES:
    f = F[n]
    for k in KEYS:
        tab = f["table"][k]
        key = (lambda N: str(N // 3)) if n == "1" else str                # b = 1 (W28 table): keys are Nc
        cells = [g4(tab[key(N)]) if key(N) in tab else "" for N in (12, 18, 24, 30, 36)]
        print("| %s | %s | %s | %.3f | %s | %s |" % (LAB(n), HDR[k], " | ".join(cells), f["ratio_last"][k], g4(f["used"][k]),
                                                    "yes" if f["conv"][k] else "no"))
print()
print("=== (6.2) E moments, Pi_E ===\n")
print("| level \\(b\\) | \\(L\\) | \\(m_0\\) f / c | \\(S_1\\) f / c | \\(K_1\\) f / c | \\(\\frac14M_2^2\\) f / c | \\(\\Pi_{BE}+\\Pi_{BEB}\\) (at \\(3b\\)) f / c |")
print("|---|---|---|---|---|---|---|")
for n in NAMES:
    l = L[LNAME(n)]
    for which, Lname in (("fine", n), ("coarse", "3b")):
        mf, mc = l["E_%s_float" % which], l["E_%s_cert" % which]
        if mf is None:
            continue
        pe = "%.2f / %.2f" % (l["Pi_BE+Pi_BEB (float E)"][0], l["Pi_BE+Pi_BEB (cert E)"][0]) if which == "coarse" else ""
        print("| %s | %s | %.4f / %s | %.4f / %s | %.4g / %s | %.4g / %s | %s |" % (
            LAB(n), "\\(b\\)" if which == "fine" else "\\(3b\\)", mf["m0"], g4(mc["m0"]), mf["S1"], g4(mc["S1"]), mf["K1"], g4(mc["K1"]),
            mf["M2sq4"], g4(mc["M2sq4"]), pe))
print()
print("=== (5.x) thresholds ===\n")
print("| \\(b\\) | moments | coarse | \\(B\\) | \\(y'(0)\\) | \\(e_{**}\\) | \\(\\eta_{**}\\) | \\(\\|X_K^{-1}\\|\\le\\) at \\(e_{**}\\) | "
      "\\(\\delta_b\\le\\) at \\(e_{**}\\) | \\(\\|X_K^{-1}\\|\\le\\), \\(\\delta_b\\le\\) at \\(e=0\\) |")
print("|---" * 10 + "|")
rows = [(LAB(n), L[LNAME(n)]) for n in NAMES]
if "uniform_b>=3" in A:
    rows.append(("\\(C_U\\) (\\(b\\ge3\\))", A["uniform_b>=3"]))
for lab, l in rows:
    for mom in ("floatE", "certE"):
        for tg in ("J", "R"):
            r = l["%s_%s" % (mom, tg)]
            print("| %s | %s | %s | %s | %.5g | %s | %s | %.4f | %.5f | %.4f, %.5f |" % (
                lab, "float" if mom == "floatE" else "certified", "(J)" if tg == "J" else "(R)", r["B_used"].replace("B", "B_").replace("min", "\\min").join(["\\(", "\\)"]),
                r["y'(0)"], sci(r["e_**"]), sci(r["eta_**"]), r["rows"][0]["||X_K^-1||<="], r["rows"][0]["delta<="],
                r["rows"][-1]["||X_K^-1||<="], r["rows"][-1]["delta<="]))
print()
if "uniform_b>=3" in A:
    u = A["uniform_b>=3"]
    print("=== uniform: constants, argmax, conv ===")
    print({k: g4(v) for k, v in u["constants"].items()}, u["argmax_b"], u["conv"], u["B_auto"])
    print("\n=== y'(0) parts (uniform, and b=1) ===\n")
    print("| | moments | coarse | \\(\\Pi(x_K,b_b)\\) | \\(\\frac12\\Phi_W'(0)B(0)\\) | \\(\\frac12\\Phi_\\varepsilon'(0)B(0)\\) | \\(\\frac12\\Pi(w_b,s_b)B(0)\\) | \\(y'(0)\\) |")
    print("|---" * 8 + "|")
    for lab, l in (("\\(C_U\\)", u), ("\\(b=1\\)", L["1"])):
        for mom in ("floatE", "certE"):
            for tg in ("J", "R"):
                r = l["%s_%s" % (mom, tg)]; p = r["y'(0) parts"]
                print("| %s | %s | %s | %.1f | %.1f | %.1f | %.1f | %.1f |" % (
                    lab, "float" if mom == "floatE" else "certified", "(J)" if tg == "J" else "(R)", p["Pi(xK,b)"], p["(1/2)Phi_W'(0) B(0)"],
                    p["(1/2)Phi_eps'(0) B(0)"], p["(1/2)Pi(w,s) B(0)"], r["y'(0)"]))
    print("\n=== rows e/e_** (uniform) ===\n")
    print("| moments | coarse | \\(e/e_{**}\\) | \\(e\\) | \\(y\\) | \\(B\\) | \\(\\|X_K^{-1}\\|\\le\\) | \\(\\delta_b\\le\\) |")
    print("|---" * 8 + "|")
    for mom in ("floatE", "certE"):
        for tg in ("J", "R"):
            for row in u["%s_%s" % (mom, tg)]["rows"]:
                print("| %s | %s | %g | %s | %.6f | %.4f | %.4f | %.6f |" % ("float" if mom == "floatE" else "certified", "(J)" if tg == "J" else "(R)",
                      row["e/e_**"], sci(row["e"]), row["y"], row["B"], row["||X_K^-1||<="], row["delta<="]))
    print("\n=== sensitivity (C_U, B3 kept) ===\n")
    print("| moments | coarse | \\(\\Pi(c,c)\\) | \\(B(0)\\) | \\(e_{**}\\) | \\(\\eta_{**}\\) | \\(\\|X_K^{-1}\\|\\le\\) at \\(e_{**}\\) |")
    print("|---" * 7 + "|")
    for mom in ("floatE", "certE"):
        for tg in ("J", "R"):
            for sl, lab in (("", "— (\\(B_3\\) dropped)"), ("_B123", "used (6.1)"), ("_B123_Picc_x100", "\\(100\\times\\) used")):
                r = u["%s_%s%s" % (mom, tg, sl)]
                print("| %s | %s | %s | %.4f | %s | %s | %.4f |" % ("float" if mom == "floatE" else "certified", "(J)" if tg == "J" else "(R)", lab,
                      r["B(0)"], sci(r["e_**"]), sci(r["eta_**"]), r["rows"][0]["||X_K^-1||<="]))
    print("\n=== all levels ===")
    print(json.dumps(A["all_levels"], indent=0))
    for k in ("floatE_J", "floatE_R", "certE_J", "certE_R"):
        r = u[k]
        print(k, "binding", r["binding"], "rho_b", r["rho_b(e_**)"], "rho_3b", r["rho_3b(e'_**)"])
print()
for f in sorted(glob.glob(os.path.join(HERE, "lattice_b*_R*_Nc*.json"))):
    d = json.load(open(f))
    print("===", os.path.basename(f), "R", d["R"], "Nc", d["Nc"], "RA", d["RA"], "RC", d["RC"], "NE", d["NE"], "time %.0f" % d["time_s"])
    print("E tails", json.dumps({k: {kk: (float("%.3g" % vv) if isinstance(vv, float) else vv) for kk, vv in v.items() if kk != "tau_l1"}
                                 for k, v in d["E_kernels"].items()}))
    print("free symbol V=1", d["free_symbol_V=1"])
    print("| field | \\(\\eta_b\\) | \\(\\eta'/\\eta_b\\) | \\(\\|\\mathrm{art}_b^2-1\\|\\) | \\(\\|\\mathrm{art}_{3b}^2-1\\|\\) | \\(\\delta_b\\) | "
          "\\(\\sigma_{\\min}(X_K)\\) | \\(\\|X_K^{-1}\\|\\) | \\(\\|\\mathrm{pine}\\|\\) | \\(\\|Y_R\\|\\) | \\(\\|Y_R(V)-Y_R(V_0)\\|/e\\) | "
          "\\(\\|\\mathrm{art}_b^2-1\\|/e\\) | \\(\\|\\mathrm{art}_{3b}^2-1\\|/e'\\) | Along, max |")
    print("|---" * 14 + "|")
    for c in d["cases"]:
        al = c["Along residuals [pine lake-P_f, lake pine-W, P_f pine-pine, pine W-pine, X_K P_f X_K^-1-W]"]
        q = lambda k: ("%.3g" % c[k]) if c.get(k) is not None else "—"
        print("| %s | %s | %s | %.3g | %.3g | %.6f | %.6f | %.4f | %.4f | %.4f | %s | %s | %s | %.1e |" % (
            c["label"], q("eta_b"), q("eta_3b/eta_b"), c["||art_b^2-1||"], c["||art_3b^2-1||"], c["delta=||P_f-W||"], c["sigma_min(X_K)"],
            c["||X_K^-1||"], c["||pine||"], c["||Y_R||"], q("||Y_R(V)-Y_R(V_0)||/e"), q("||art_b^2-1||/e"), q("||art_3b^2-1||/e'"), max(al)))
    mx = lambda k: max(c[k] for c in d["cases"])
    print("max over fields:", {k: "%.2e" % mx(k) for k in ("||X_K X_K^*-X_K^* X_K||", "||X_K^-1 + X_K^-* - 2||", "||eps_W^2-1||", "||art_b-art_b^*||")},
          "|delta - free| V=1: %.2e" % abs(d["cases"][0]["delta=||P_f-W||"] - d["free_symbol_V=1"]["delta"]),
          "|sigma_min-sqrt(1-delta^2)| max %.2e" % max(abs(c["sigma_min(X_K)"] - c["sqrt(1-delta^2)"]) for c in d["cases"]),
          "||C_R||max %.4f" % mx("||C_R||"), "lam_min(A) min %.6f" % min(c["lam_min(A)"] for c in d["cases"]))
