#!/usr/bin/env python3
"""W35 constants for shop_inputs.md (regrouping lemma B, Plum constant, (I2) constant).

usage: python3 w35_constants.py ROUTE_DIR [OUT_JSON]
  ROUTE_DIR = claude_donor_transfer/ (read only; only string checks of cited inputs).
mpmath interval arithmetic (mpmath.iv) for every reported inequality; single thread.
"""
import json
import os
import sys
import time

os.environ.setdefault("OMP_NUM_THREADS", "1")
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
import mpmath  # noqa: E402
from mpmath import iv, mp, mpf  # noqa: E402

ROUTE = os.path.abspath(sys.argv[1])
OUT = sys.argv[2] if len(sys.argv) > 2 else "constants_out.json"
mp.dps = 80
iv.dps = 80
T0 = time.time()


def need(fname, *strings):
    with open(os.path.join(ROUTE, fname), encoding="utf-8") as fh:
        txt = fh.read()
    miss = [s for s in strings if s not in txt]
    if miss:
        raise SystemExit("input check failed: %s lacks %r" % (fname, miss))
    return {"file": fname, "strings": list(strings)}


INPUTS = [
    need("adjoint_gap_slack_locality.md", r"r(\rho)=1-\frac{49+\mu-(7+4\rho)^2}{256}", r"\|H\|\le3+4=7"),
    need("blocked_art_safe_certified.md", r"\Delta(0.010)\le0.171681", r"\tilde N(0.01)\le7.725372"),
    need("along_consumers.md", r"N_b(3\times10^{-4})\le0.343838", r"\eta=0.3,\ M=2.4"),
    need("blocked_art_uniform_safe.md", r"\le32M^2"),
]

SQ15 = iv.sqrt(iv.mpf(3) / 2)          # sqrt(1+delta), delta = 1/2
SQ2 = iv.sqrt(iv.mpf(2))


def up(x):
    return mpf(x.b) if isinstance(x, type(iv.mpf(1))) else mpf(x)


def coth(x):
    y = iv.exp(-2 * x)
    return (1 + y) / (1 - y)


def slack_r_from_delta(D):
    """BASC T4 / bus: ||slack art(x)|| <= 1 - (2 - (sqrt(1+delta)+Delta)^2)/256."""
    return 1 - (2 - (SQ15 + D) ** 2) / 256


# ---------------- level inputs ----------------
def level_b1(rho, a):
    rho = iv.mpf(rho); a = iv.mpf(a)
    r = 1 - (iv.mpf(49) + iv.mpf(1) / 2 - (7 + 4 * rho) ** 2) / 256      # AGSL T2(b), mu=1/2 (eps1 dropped)
    K = 6 * iv.exp(a) + 48 * (1 + rho) * iv.exp(2 * a)                    # (R1.1)
    return {"rho": rho, "a": a, "r": r, "Kart": K, "Delta": 4 * rho}


def level_b3(rho, a):
    rho = iv.mpf(rho); a = iv.mpf(a)
    kr = iv.log(1 + rho)
    assert up(a + kr) <= 0.01
    D = kr / iv.log(iv.mpf("1.01")) * iv.mpf("0.171681")                 # convexity of N_3, BASC T4
    r = slack_r_from_delta(D)
    K = 6 * iv.exp(a) * iv.mpf("7.725372")                               # Ntilde_3(a+log(1+rho)) <= Ntilde_3(0.01)
    return {"rho": rho, "a": a, "r": r, "Kart": K, "Delta": D}


ETA = iv.mpf("0.3"); MM = iv.mpf("2.4")


def Nb_bound(k):
    """N_b(k) <= sqrt(32) M (coth^4(eta-k) - 2 coth^4(eta-k/2) + coth^4 eta)^{1/2}  [W32 S4]."""
    s = coth(ETA - k) ** 4 - 2 * coth(ETA - k / 2) ** 4 + coth(ETA) ** 4
    return iv.sqrt(iv.mpf(32)) * MM * iv.sqrt(s)


def Ntb_bound(c):
    return iv.sqrt(iv.mpf(32)) * MM * coth(ETA - c) ** 2


def level_b9(rho, a):
    rho = iv.mpf(rho); a = iv.mpf(a)
    kr = iv.log(1 + rho)
    D = Nb_bound(kr)
    r = slack_r_from_delta(D)
    K = 6 * iv.exp(a) * Ntb_bound(a + kr)
    return {"rho": rho, "a": a, "r": r, "Kart": K, "Delta": D}


# ---------------- regrouping lemma B ----------------
def choose(lv):
    a = mpf(lv["a"].a); r = up(lv["r"]); kap = up(iv.exp(lv["a"]) + lv["Kart"] ** 2 / 256)
    assert r < 1
    lk = mpmath.log(kap)
    L0 = int(mpmath.ceil(mpmath.log(2 * kap / (1 - r)) / a))            # kap e^{-a(L+1)} <= (1-r)/2
    ubar = (1 + r) / 2

    def Lw(w):
        # w kap^w e^{-(a-d)(L+1)} <= 1/8 whenever d <= a/1000
        return max(L0, int(mpmath.ceil((mpmath.log(8) + mpmath.log(w) + w * lk) / (mpf("0.999") * a))) - 1, 2)

    def ok(w):
        L = Lw(w); R = w * (L - 1); B = mpf(2 * R + 1) ** 4
        uw = r + kap * mpmath.exp(-a * (L + 1))                          # <= ubar since L >= L0
        return mpmath.log(12 * mpmath.e) + mpmath.log(B) + w * mpmath.log(uw) <= mpmath.log(mpf(1) / 8)

    hi = 1
    while not ok(hi):
        hi *= 2
    lo = hi // 2
    while hi - lo > 1:
        mid = (lo + hi) // 2
        if ok(mid):
            hi = mid
        else:
            lo = mid
    w = hi; L = Lw(w); R = w * (L - 1); Bn = (2 * R + 1) ** 4
    # interval verification
    B = iv.mpf(Bn); d = 1 / B
    kapI = iv.exp(lv["a"]) + lv["Kart"] ** 2 / 256
    u = lv["r"] + kapI * iv.exp(-lv["a"] * (L + 1))
    far = w * kapI ** w * iv.exp(-(lv["a"] - d) * (L + 1))
    q = 12 * B * iv.exp(d * B) * u ** w + far
    Q = 12 * B * iv.exp(d * B) + far
    assert up(u) < 1 and up(q) <= 0.25 and up(d) <= mpf(lv["a"].a) / 1000
    SigP = iv.exp(d) + (q + (w - 1) * Q) / (1 - q)
    KP = (iv.exp(d) + lv["Kart"] * SigP / 16) / 2
    return {"kappa": kapI, "L0": L0, "w": w, "L": L, "R": R, "B": B, "d": d, "u": u, "far": far,
            "q": q, "Q": Q, "SigmaP": SigP, "KP": KP}


def h_inf(c):
    """sum_{y in Z^4} e^{-c|y|_inf} = (1+76x+230x^2+76x^3+x^4)/(1-x)^4, x=e^{-c}."""
    x = iv.exp(-c); om = c - c ** 2 / 2          # 1-e^{-c} >= c-c^2/2 (upper bound for h)
    return (1 + 76 * x + 230 * x ** 2 + 76 * x ** 3 + x ** 4) / om ** 4


def h_exact(c):
    x = iv.exp(-c)
    return (1 + 76 * x + 230 * x ** 2 + 76 * x ** 3 + x ** 4) / (1 - x) ** 4


def h_direct(c, rmax=400):
    s = mpf(0)
    for rr in range(rmax):
        s += mpf(2 * rr + 1) ** 4 * mpmath.exp(-c * rr)
    return (1 - mpmath.exp(-c)) * s


def lg(x):
    """log10 enclosure [lo, hi] of a positive interval."""
    return [float(mpmath.log10(mpf(x.a))), float(mpmath.log10(mpf(x.b)))]


def fl(x):
    return [float(mpf(x.a)), float(mpf(x.b))]


RES = {"inputs": INPUTS}
# check of closed form for h
RES["h_closed_form_check [exact, upper, direct sum]"] = {
    "c=0.5": [fl(h_exact(iv.mpf("0.5"))), fl(h_inf(iv.mpf("0.5"))), float(h_direct(mpf("0.5")))],
    "c=0.05": [fl(h_exact(iv.mpf("0.05"))), fl(h_inf(iv.mpf("0.05"))), float(h_direct(mpf("0.05"), 4000))]}
# cross-check of the S4 value N_b(3e-4) <= 0.343838
RES["S4_check_Nb(3e-4)"] = fl(Nb_bound(iv.mpf("3e-4")))
RES["S4_check_Ntb(1.5e-4)"] = fl(Ntb_bound(iv.mpf("1.5e-4")))

SCAN = {
    "b1": [("1/1024", x) for x in ("0.1", "0.4", "1.0", "1.5", "2.0", "3.0")],
    "b3": [("0.002", "0.008")],
    "b>=9": [("5e-5", x) for x in ("0.02", "0.05", "0.1", "0.15", "0.2", "0.25")],
}
MAKE = {"b1": level_b1, "b3": level_b3, "b>=9": level_b9}
for lev, cands in SCAN.items():
    best = None; rows = []
    for rho, a in cands:
        rho_v = mpf(1) / 1024 if rho == "1/1024" else rho
        lv = MAKE[lev](rho_v, a)
        ch = choose(lv)
        row = {"rho": rho, "a": a, "log10_KP": lg(ch["KP"]), "w": ch["w"], "L": ch["L"]}
        rows.append(row)
        if best is None or up(ch["KP"]) < up(best[1]["KP"]):
            best = (lv, ch, rho, a)
    lv, ch, rho, a = best
    d = ch["d"]
    hP = h_inf(d / 2)
    RES[lev] = {
        "scan": rows,
        "chosen": {"rho": rho, "a": a},
        "r (sup ||slack art(x)||)": fl(lv["r"]), "1-r": fl(1 - lv["r"]), "Delta": fl(lv["Delta"]),
        "K_art(a)": fl(lv["Kart"]), "kappa": fl(ch["kappa"]),
        "L0": ch["L0"], "w": ch["w"], "L": ch["L"], "R=w(L-1)": ch["R"], "log10|B|": lg(ch["B"]),
        "log10 d": lg(d), "u": fl(ch["u"]), "log10 far": lg(ch["far"]), "log10 (1-u)": lg(1 - ch["u"]), "q": fl(ch["q"]), "log10 Q": lg(ch["Q"]),
        "log10 SigmaP": lg(ch["SigmaP"]), "log10 K_P": lg(ch["KP"]),
        "log10 h(d/2)": lg(hP),
        "log10 Plum factor max(1,12 e^{-d/2} h(d/2)) * K_P^2": lg(12 * iv.exp(-d / 2) * hP * ch["KP"] ** 2),
        "log10 K_q/C'_N = (1/2) K_P max(1,24 e^{-d/2} h(d/2))": lg(ch["KP"] / 2 * 24 * iv.exp(-d / 2) * hP),
        "K_e = 6 e^{d/2}": fl(6 * iv.exp(d / 2)),
    }
RES["elapsed_s"] = time.time() - T0
with open(OUT, "w") as fh:
    json.dump(RES, fh, indent=1)
print(json.dumps(RES, indent=1))
