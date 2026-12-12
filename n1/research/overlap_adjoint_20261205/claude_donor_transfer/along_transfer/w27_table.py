#!/usr/bin/env python3
"""W27 scratch: read lattice_out_all.json (w27_lattice.py all), add proven bound sigma_min(X0) >= kappa0 s_f s_c
(kappa0:=1 if ker D = 0) and residual maxima, write lattice_table.json, print compact table."""
import json, os, math
H = os.path.dirname(os.path.abspath(__file__)) + '/'
cases = json.load(open(H + 'lattice_out_all.json'))["cases"]
def g(c, k):
    return c.get(k)
def mx(d):
    return max(d.values()) if isinstance(d, dict) else None
ex_keys = ["||QQ^dag-1||", "||Q chi - chi_c Q||", "||eps^2-1||", "||eps-eps^*||", "||D+D*-2D*D||", "||D eps - chi D||",
           "||D'' Q - Q G D||", "||Q^dag D'' - D G Q^dag||", "T6 ||D''+D''*-4D''*D''||", "||chi_c D'' chi_c - D''*||",
           "||Dc eps'' - chi_c Dc||", "||epsW^2-1||", "||Dfrak epsW - chi Dfrak||", "||X0 eps - epsW X0||"]
rows = []
for c in cases:
    kf = c["dim ker D"]
    k0 = c["kappa0=sigma_min(Q|ker D)"] if kf else 1.0
    pb = k0 * c["s_f (min nonzero sv D)"] * c["s_c (min nonzero sv Dc)"]
    c["proven bound kappa0*s_f*s_c"] = pb
    c["sigma_min(X0) >= proven bound"] = bool(c["sigma_min(X0)"] >= pb * (1 - 1e-9))
    exact = [c[k] for k in ex_keys if c.get(k) is not None]
    al = [mx(c.get("Along u=+")), mx(c.get("Along u=-"))]
    c["max Along_art residual"] = mx(c.get("Along_art u=+"))
    c["max exact-identity residual (A)"] = max(exact)
    c["max Along residual"] = max(a for a in al if a is not None and not (isinstance(a, float) and math.isnan(a)))
    rows.append(c)
OUT = {"lattice": [3, 3, 3, 6], "source": "lattice_out_all.json", "cases": rows}
json.dump(OUT, open(H + 'lattice_table.json', 'w'), indent=1)
cols = [("label", "label"), ("eta", "eta_fund"), ("c''", "c''=lam_min(D*D+P'')"), ("kerD", "dim ker D"), ("kerDc", "dim ker Dc"),
        ("chir D", "chir counts ker D (+,-,dev)"), ("chir Dc", "chir counts ker Dc (+,-,dev)"), ("tr eps", "tr eps"), ("tr eps''", "tr eps''"),
        ("k0", "kappa0=sigma_min(Q|ker D)"), ("s_f", "s_f (min nonzero sv D)"), ("s_c", "s_c (min nonzero sv Dc)"),
        ("smin X0", "sigma_min(X0)"), ("kappa0 s_f s_c", "proven bound kappa0*s_f*s_c"), ("s_f min(s_c,k0)", "bound s_f*min(s_c,kappa0)"),
        ("||X0||", "||X0||"), ("||pine||", "||pine||"), ("resA", "max exact-identity residual (A)"), ("resAlong", "max Along residual"), ("resAlongArt", "max Along_art residual"),
        ("Kato", "Kato ||P_f - W||"), ("smin XK", "sigma_min(X_K)"), ("||Delta||", "||Delta||=||eps''-art_3||"),
        ("delta_c", "delta_c=||Pi_art-Pi''||"), ("DK", "DK bound ||Delta||/(2-||Delta||)"), ("Kato art", "Kato ||P_f - W_art||"),
        ("trW", "tr W"), ("trWart", "tr W_art"), ("lam_min(1-S2)", "lam_min(1-(Pi''-Pi_art)^2)"), ("Kato step", "Kato step")]
def f(v):
    if isinstance(v, float):
        return "%.4g" % v
    if isinstance(v, list):
        return "/".join(f(x) for x in v)
    return str(v)
for c in rows:
    print(" | ".join("%s=%s" % (a, f(c.get(k))) for a, k in cols))


def e(v, nd=3):
    if v is None:
        return "—"
    if isinstance(v, str):
        return v
    if isinstance(v, float) and math.isnan(v):
        return "nan"
    if v == 0:
        return "0"
    if abs(v) < 1e-3 or abs(v) >= 1e4:
        return ("%." + str(nd - 1) + "e") % v
    return ("%." + str(nd + 1) + "g") % v


print()
print("| field | \\(\\eta\\) | \\(c''\\) | \\(\\ker D\\to\\ker D_c\\) \\((n_+/n_-)\\) | \\(\\mathrm{tr}\\,\\varepsilon,\\mathrm{tr}\\,\\varepsilon''\\) | \\(\\kappa_0\\) | \\(s_f\\) | \\(s_c\\) | \\(\\sigma_{\\min}(X_0)\\) | \\(\\kappa_0s_fs_c\\) | \\(\\|\\mathrm{pine}\\|\\) | res. (3.2)–(3.8) | res. (3.11) | \\(\\delta\\) | \\(\\sigma_{\\min}(X_K)\\) | \\(\\|\\Delta\\|\\) | \\(\\delta_c\\) | \\(\\frac{\\|\\Delta\\|}{2-\\|\\Delta\\|}\\) | res. §4 | \\(\\mathrm{tr}\\,W,\\mathrm{tr}\\,W_{\\rm art}\\) |")
print("|" + "---|" * 20)
for c in rows:
    cf, cc = c["chir counts ker D (+,-,dev)"], c["chir counts ker Dc (+,-,dev)"]
    ker = "%d/%d → %d/%d" % (cf[0], cf[1], cc[0], cc[1])
    tr = "%d, %d" % (round(c["tr eps"]), round(c["tr eps''"]))
    dk = c.get("DK bound ||Delta||/(2-||Delta||)")
    art_res = None
    if c.get("Along_art u=+") is not None:
        art_res = max(mx(c["Along_art u=+"]), c["||X eps - eps_art X||"], c["||Uc Pi'' Uc^* - Pi_art||"], c["||Ufrak^*Ufrak-1||"])
    trw = "%d, %s" % (round(c["tr W"]), ("%d" % round(c["tr W_art"])) if c.get("tr W_art") is not None else "—")
    print("| " + " | ".join([c["label"], e(c["eta_fund"]), e(c["c''=lam_min(D*D+P'')"]), ker, tr,
                             e(c["kappa0=sigma_min(Q|ker D)"]) if c["dim ker D"] else "—", e(c["s_f (min nonzero sv D)"]),
                             e(c["s_c (min nonzero sv Dc)"]), e(c["sigma_min(X0)"]), e(c["proven bound kappa0*s_f*s_c"]),
                             e(c["||pine||"]), e(c["max exact-identity residual (A)"], 2), e(c["max Along residual"], 2),
                             e(c["Kato ||P_f - W||"]), e(c["sigma_min(X_K)"]), e(c["||Delta||=||eps''-art_3||"]),
                             e(c["delta_c=||Pi_art-Pi''||"]), e(dk) if dk is not None else "—",
                             (e(art_res, 2) if art_res is not None else "undef."), trw]) + " |")
