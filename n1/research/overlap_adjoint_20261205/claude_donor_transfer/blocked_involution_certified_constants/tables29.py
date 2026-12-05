"""W29. Markdown tables of blocked_involution_certified_constants.md from the output JSONs (numbers rounded up at 7 significant
digits for upper bounds, down for lower bounds)."""
import os, json, math
from decimal import Decimal, ROUND_CEILING, ROUND_FLOOR

HERE = os.path.dirname(os.path.abspath(__file__))
J = lambda f: json.load(open(os.path.join(HERE, f)))


def up(x, d=7):
    if x == 0:
        return "0"
    e = math.floor(math.log10(abs(x))) - d + 1
    q = Decimal(1).scaleb(e)
    return str(Decimal(repr(x)).quantize(q, rounding=ROUND_CEILING)) if -6 < e + d < 9 else f"{x:.{d}e}"


def dn(x, d=7):
    e = math.floor(math.log10(abs(x))) - d + 1
    q = Decimal(1).scaleb(e)
    return str(Decimal(repr(x)).quantize(q, rounding=ROUND_FLOOR))


A = J("assemble_Nc15.json"); SK = J("skernel_N128.json"); SS = J("sigma_s.json")
W = J(os.path.join("..", "blocked_involution_vs_art", "assemble_out.json"))
raw, used = W["raw"], W["used"]
rows = [("s_sigma", "s_sig", SK["moments"]["s_sig"]["upper"], ":235", "skernel29"),
        ("s_*", "s_star", SK["moments"]["s_star"]["upper"], ":235", "skernel29"),
        ("Sigma_s", "Sigma_s", SS["Sigma_s_upper"], ":236", "sigma29"),
        ("K_g", "K_g", A["K_g"], ":239", "gcol29, assemble29"),
        ("R_gd", "R_gd", A["R_gd"], ":242", "assemble29"), ("C_gd", "C_gd", A["C_gd"], ":242", "assemble29"),
        ("Pi_gd", "Pi_gd", A["Pi_gd"], ":262", "assemble29"),
        ("R_gp", "R_gp", A["R_gp"], ":245", "assemble29"), ("C_gp", "C_gp", A["C_gp"], ":248", "assemble29"),
        ("Pi_gp", "Pi_gp", A["Pi_gp"], ":262", "assemble29"),
        ("R_Bg", "R_Bg", A["R_Bg"], ":251", "assemble29"), ("C_Bg", "C_Bg", A["C_Bg"], ":251", "assemble29"),
        ("Pi_Bg", "Pi_Bg", A["Pi_Bg"], ":262", "assemble29"),
        ("R_beta", None, A["R_beta"], ":254", "gcol29, assemble29"), ("C_beta", None, A["C_beta"], ":254", "gcol29, assemble29"),
        ("beta", "beta", A["beta"], ":254", "assemble29"),
        ("Pi_BgB", "Pi_BgB", A["Pi_BgB"], ":257", "gcol29, assemble29")]
print("| constant | [W24] | float raw | used x1.01 | certified <= | cert/raw - 1 | script |")
print("|---|---|---|---|---|---|---|")
rb = W["beta_RC"]
for nm, k, v, ln, sc in rows:
    r = raw.get(k) if k else (rb[0] if nm == "R_beta" else rb[1])
    u = used.get(k) if k else None
    print(f"| {nm} | {ln} | {r:.6g} | {'' if u is None else f'{u:.6g}'} | {up(v)} | {100 * (v / r - 1):+.3f}% | {sc} |")
print(f"| Pi_pp | :260 | 16/3 | 16/3 | {A['Pi_pp']} (exact) | 0 | assemble29 |")
print()
print("| d(o) | G0~ | G0 | G_nu~ in/out | G_nu in/out | eps | eps_nu in/out | Pgp | PBg |")
print("|---|---|---|---|---|---|---|---|---|")
for d in range(5):
    o = (1,) * d + (0,) * (4 - d); nmo = 'o' + ''.join(map(str, o))
    r = A["per_rep"][nmo]
    gi = [r["Gnu"][m] for m in range(4) if o[m]]; go = [r["Gnu"][m] for m in range(4) if not o[m]]
    ti = [r["Gnu~"][m] for m in range(4) if o[m]]; to = [r["Gnu~"][m] for m in range(4) if not o[m]]
    ei = [r["eps_nu"][m] for m in range(4) if o[m]]; eo = [r["eps_nu"][m] for m in range(4) if not o[m]]
    f = lambda L: up(max(L)) if L else "-"
    print(f"| {d} | {up(r['G0~'])} | {up(r['G0'])} | {f(ti)} / {f(to)} | {f(gi)} / {f(go)} | {up(r['eps'], 4)} | "
          f"{f(ei)} / {f(eo)} | {up(r['Pgp'])} | {up(r['PBg'])} |")
print()
print({k: up(A[k]) for k in ("eps_bar", "Gbar0", "Gbar_nu", "Pbar_gp", "Pbar_Bg", "Gbar_cls", "eps_k")}, "eps_k_nu", up(max(A["eps_k_nu"])))
print("k~", {k: up(v) for k, v in A["k~"].items()})
print()
print("lin", up(A["linear_coefficient"]), "w24-used lin (same code)", up(A["w24_used_linear_coefficient"]))
print({k: up(v) for k, v in A["linear_parts"].items()})
print("F/e", {k: up(v) for k, v in A["F/e"].items()})
print("| t | e_t >= | eta_t >= | eta <= (cert) | eta <= (W24 used, same code) |")
print("|---|---|---|---|---|")
for k, v in A["thresholds"].items():
    w = A["thresholds_w24_used"][k]
    print(f"| {k} | {dn(v['e_t_lower'], 6)} | {dn(v['eta_t_lower'], 6)} | {v['eta_le']} | {w['eta_le']} |")
print()
print("Sigma_s", {k: SS[k] for k in ("Sigma_s_upper", "body_upper", "tail_upper", "Y", "nodes")})
