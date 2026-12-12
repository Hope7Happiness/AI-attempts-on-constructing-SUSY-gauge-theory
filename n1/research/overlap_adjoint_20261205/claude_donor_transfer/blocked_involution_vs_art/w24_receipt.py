#!/usr/bin/env python3
"""W24 scratch: receipt JSON (source and script hashes, runs with peak RSS, key outputs). Not committed."""
import hashlib, json, re
import os; W = os.path.dirname(os.path.abspath(__file__)) + '/'
SRC = ("/Users/libotao/Documents/Codex/2026-11-22/nathaniel-craig-gpt-6-astra-2610/outputs/wt-ovl-b02/n1/research/"
       "overlap_adjoint_20261205/claude_donor_transfer/")


def sha(p):
    return hashlib.sha256(open(p, "rb").read()).hexdigest()


def rss(log):
    m = re.search(r"(\d+)\s+maximum resident set size", open(W + log).read())
    return int(m.group(1))


def real(log):
    m = re.search(r"([\d.]+)\s+real", open(W + log).read())
    return float(m.group(1))


runs = [
    ("w24_free.py s 40", "log_s40.txt", ["free_s_N40.json"]),
    ("w24_free.py y 24 24", "log_y24_24.txt", ["free_y_N24_n24.json"]),
    ("w24_free.py y 24 40", "log_y24_40.txt", ["free_y_N24_n40.json"]),
    ("w24_free.py y 32 32", "log_y32_32.txt", ["free_y_N32_n32.json"]),
    ("w24_free.py g 8 all  [part_g revision A, non-separable weights]", "log_g8_all.txt", ["free_g_Nc8_all.json"]),
    ("w24_free.py g 10     [part_g revision A]", "log_g10.txt", []),
    ("w24_free.py g 10", "log_g10b.txt", ["free_g_Nc10.json"]),
    ("w24_free.py g 11", "log_g11.txt", ["free_g_Nc11.json"]),
    ("w24_free.py g 12", "log_g12.txt", ["free_g_Nc12.json"]),
    ("w24_exact.py", "log_exact.txt", ["exact_out.json"]),
    ("w24_assemble.py", "log_assemble.txt", ["assemble_out.json"]),
    ("w24_ekernel.py 24 12", "log_e24.txt", ["ekernel_N24_R12.json"]),
    ("w24_ekernel.py 48 24", "log_e48.txt", ["ekernel_N48_R24.json", "ekernel_N48_R24.npz"]),
    ("w24_lattice.py", "log_lattice.txt", ["lattice_out.json"]),
]
A = json.load(open(W + "assemble_out.json"))
L = json.load(open(W + "lattice_out.json"))
rec = {
    "issue": 305, "route": "adjoint_overlap", "row": "C15 painter (exact blocked involution vs art)",
    "author": "Claude subagent W24 (Anthropic)", "note": "blocked_involution_vs_art.md",
    "sources_sha256": {f: sha(SRC + f) for f in [
        "blocked_art_safe.md", "blocked_art_safe_certified.md", "blocked_art_centre_block.md",
        "centre_anchored_block.md", "centre_block_c05_c06_transfer.md", "adjoint_gap_slack_locality.md",
        "fine_block_gap.md"]},
    "scripts_sha256": {f: sha(W + f) for f in ["w24_common.py", "w24_gcol.py", "w24_free.py", "w24_exact.py",
                                              "w24_assemble.py", "w24_ekernel.py", "w24_lattice.py", "w24_receipt.py"]},
    "runs": [{"cmd": "/usr/bin/time -l python3 -I " + c, "log": lg, "max_rss_bytes": rss(lg), "real_s": real(lg),
              "outputs_sha256": {o: sha(W + o) for o in outs}} for c, lg, outs in runs],
    "part_g_revisions": "revision A (log_g8_all, log_g10) and current (log_g10b, g11, g12) agree on Nc=10 to 1.7e-13",
    "constants_raw": A["raw"], "margin": A["margin"], "constants_used": A["used"],
    "linear_coefficient": A["linear_coefficient"], "linear_parts": A["linear_parts"],
    "regions": {k: {kk: A[k][kk] for kk in ("target", "e_star", "eta_star", "1/eta_star")}
                for k in ("safe_def", "safe_buysafe", "half", "tenth")},
    "combes_thomas": A["combes_thomas"],
    "lattice_cases": [{k: r[k] for k in ("label", "eta_fund", "e_adj", "||Delta||", "||Delta||/e", "F(e)", "||YA||",
                                         "||YBC||", "||Q''GQ''^T||", "||GQ''^T||", "mu^-1/2", "||GQ'^T||", "K_GQ(e)",
                                         "||sgn(art)-eps''||")} for r in L["cases"]],
    "E_kernel_truncation_tau": L["E_kernel"],
    "certified": False,
    "float_checks_replace_proofs": False,
}
json.dump(rec, open(W + "w24_receipt.json", "w"), indent=1)
print(json.dumps({k: rec[k] for k in ("sources_sha256", "scripts_sha256")}, indent=1))
print({r["log"]: r["max_rss_bytes"] for r in rec["runs"]})
print("max", max(r["max_rss_bytes"] for r in rec["runs"]))
