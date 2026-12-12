"""W29. Certified constants of Theorem 1 (blocked_involution_vs_art.md) and certified F(e), thresholds.
Inputs (this folder): skernel_N128.json (s_sig, s_star), gnorm_Nc15_*.json + gres_Nc15_*_b3.json + tmp_cols/n_Nc15_*.npy
(g, k = g B^dag), sigma_s.json (Sigma_s).  Every JSON number is an upper bound already rounded up (common29.dump).
Exact arithmetic: Fractions; square roots and F: mpmath interval arithmetic (mp.iv), outward rounding.
usage: assemble29.py [Nc] [b]
"""
from common29 import *

iv = mp.iv
iv.dps = 50
NC = int(sys.argv[1]) if len(sys.argv) > 1 else 15
BB = int(sys.argv[2]) if len(sys.argv) > 2 else 3
REPS = [tuple([1] * d + [0] * (4 - d)) for d in range(5)]
O81 = list(itertools.product((-1, 0, 1), repeat=4))


def nz(o):
    return sum(1 for x in o if x != 0)


def sig2(o):
    d = nz(o); return Fr(d * (d - 1), 2)


def Q(x):
    return Fr(float(x))


def sqrt_up(x):
    return Fr(fup(mp.sqrt(mpf_of(Fr(x)))))


def hi(x):
    """upper endpoint (mp.mpf, exact) of an mp.iv interval."""
    return mp.make_mpf(x._mpi_[1])


def lo(x):
    return mp.make_mpf(x._mpi_[0])


def ivq(q):
    q = Fr(q); return iv.mpf(q.numerator) / q.denominator


def name(o):
    return 'o' + ''.join(str(x) for x in o)


# ------------------------------------------------------------------ hypercubic covariance (exact symmetry used for reps)
def check_symmetry():
    """Reflections R_mu = gamma_mu chir: H(P_mu p) = -R H(p) R^dag, d(P_mu p) = R d(p) R^dag.
    V = (gamma_mu - gamma_nu)/sqrt2: H(q) = -V H(p) V^dag, d(q) = V d(p) V^dag, q = (p_mu <-> -p_nu, other p_l -> -p_l).
    W = gamma_0 gamma_2: H(-p) = W H(p)^* W^dag (gives sigma_{-y} = sigma_y).  Checks that
    d(p) = (1 + a/rho)/2 + (i/2) gamma.sin p/rho transforms covariantly up to the same conjugation."""
    G = W24C.GAMMA; CH = W24C.CHIR
    rng = np.random.default_rng(0)
    def H(p):
        a = 3 - np.cos(p).sum(); return CH @ (a * np.eye(4) + 1j * sum(G[m] * np.sin(p[m]) for m in range(4)))
    def dsym(p):
        a = 3 - np.cos(p).sum(); rho = np.sqrt(a * a + (np.sin(p) ** 2).sum())
        return 0.5 * (1 + a / rho) * np.eye(4) + 0.5j * sum(G[m] * np.sin(p[m]) for m in range(4)) / rho
    err = 0.0
    for _ in range(20):
        p = rng.uniform(-np.pi, np.pi, 4)
        for m in range(4):
            Rm = G[m] @ CH
            q = p.copy(); q[m] = -q[m]
            err = max(err, np.abs(H(q) + Rm @ H(p) @ Rm.conj().T).max())
            # d = (1 + chir H/rho)/2 ; chir -> -chir under R: d(Pp) = R d(p) R^dag
            err = max(err, np.abs(dsym(q) - Rm @ dsym(p) @ Rm.conj().T).max())
            for n in range(m + 1, 4):
                V = (G[m] - G[n]) / np.sqrt(2)
                q = -p.copy(); q[m], q[n] = -p[n], -p[m]      # V gamma_l V^dag = -gamma_l (l != m,n): transposition x full reflection
                # V chir V^dag = -chir, V gamma_m V^dag = -gamma_n, V gamma_n V^dag = -gamma_m: H(q) = -V H(p) V^dag, d(q) = V d(p) V^dag
                err = max(err, np.abs(H(q) + V @ H(p) @ V.conj().T).max())
                err = max(err, np.abs(dsym(q) - V @ dsym(p) @ V.conj().T).max())
    # r_{-y}(z) = W r_y(z)^* W^dag, W = gamma_0 gamma_2: H(-p) = W H(p)^* W^dag
    W = G[0] @ G[2]
    for _ in range(20):
        p = rng.uniform(-np.pi, np.pi, 4)
        err = max(err, np.abs(H(-p) - W @ H(p).conj() @ W.conj().T).max())
    return float(err)


# ------------------------------------------------------------------ Pi_pp (exact)
def pi_pp():
    def X(o, o2):
        cross = sum(abs(o[m]) * abs(o2[n]) for m in range(4) for n in range(4) if m != n)
        return Fr(1, 2) * min(sig2(o), sig2(o2)) + Fr(1, 2) * cross
    rows = {o: sum(Fr(1, 81) * X(o, o2) for o2 in O81) for o in O81}
    byd = {}
    for o, v in rows.items():
        byd.setdefault(nz(o), set()).add(v)
    return max(rows.values()), {d: sorted(str(v) for v in s) for d, s in byd.items()}


# ------------------------------------------------------------------ class sums of g~ columns (offset classes of x)
def class_sums(nm, col_o):
    meta = json.load(open(os.path.join(HERE, 'tmp_cols', f"meta_Nc{NC}_{nm}.json")))
    nn = np.load(os.path.join(HERE, 'tmp_cols', f"n_Nc{NC}_{nm}.npy"))
    N = meta["N"]; L = meta["L"]
    out = {}
    for oc in O81:
        ws = []
        for m in range(4):
            t = L[m] + np.arange(N)
            ox = np.mod(1 + col_o[m] + t, 3) - 1
            ws.append((ox == oc[m]).astype(float))
        v = np.einsum('abcd,a,b,c,d->', nn, *ws)
        out[oc] = Fr(fup(F(v) * (1 + gam(nn.size + 8) + 32 * Fr(U))))
    return out


def g_constants(s_sig, s_star):
    gt = {}; ge = {}
    for o in REPS:
        gt[o] = json.load(open(os.path.join(HERE, f"gnorm_Nc{NC}_{name(o)}.json")))
        ge[o] = json.load(open(os.path.join(HERE, f"gres_Nc{NC}_{name(o)}_b{BB}.json")))
    gB = json.load(open(os.path.join(HERE, f"gnorm_Nc{NC}_B.json")))
    eB = json.load(open(os.path.join(HERE, f"gres_Nc{NC}_B_b{BB}.json")))
    eps = {o: Q(ge[o]["eps"]) for o in REPS}
    epsn = {o: [Q(x) for x in ge[o]["eps_nu"]] for o in REPS}
    G0t = {o: Q(gt[o]["G0"]) for o in REPS}
    Gnt = {o: [Q(x) for x in gt[o]["Gnu"]] for o in REPS}
    Pgpt = {o: Q(gt[o]["Pgp_R"]) for o in REPS}
    PBgt = {o: Q(gt[o]["PBg_C"]) for o in REPS}
    ebar = max(eps.values())
    assert ebar < 1
    # (G3) Gbar0 = sup_z sum_x ||g(x,z)|| < oo (Combes-Thomas: proof of Lemma 6 with (D, P'', c'') -> (d, p, c''(0))) ; g = g~ - g E
    Gbar0 = max(G0t.values()) / (1 - ebar)
    Gbarn = (max(max(v) for v in Gnt.values()) + max(max(v) for v in epsn.values()) * Gbar0) / (1 - ebar)
    G0 = {o: G0t[o] + eps[o] * Gbar0 for o in REPS}
    Gn = {o: [Gnt[o][m] + eps[o] * Gbarn + epsn[o][m] * Gbar0 for m in range(4)] for o in REPS}
    Gin = {o: max([Gn[o][m] for m in range(4) if o[m] != 0], default=None) for o in REPS}
    Gout = {o: max([Gn[o][m] for m in range(4) if o[m] == 0], default=None) for o in REPS}
    se = {o: sum(epsn[o]) for o in REPS}
    Pbar_gp = (max(Pgpt.values()) + Fr(3, 2) * max(se.values()) * Gbar0) / (1 - ebar)
    Pgp = {o: Pgpt[o] + eps[o] * Pbar_gp + Fr(3, 2) * se[o] * Gbar0 for o in REPS}
    Pbar_Bg = (max(PBgt.values()) + Fr(1, 6) * max(se.values()) * Gbar0) / (1 - ebar)
    PBg = {o: PBgt[o] + eps[o] * Pbar_Bg + Fr(1, 6) * se[o] * Gbar0 for o in REPS}
    # class-restricted column sums: Gbar_cls = sup_{z, o'} sum_{x: o(x) = o'} ||g(x,z)||
    cls_t = {o: class_sums(name(o), o) for o in REPS}
    Gbar_cls = max(max(v.values()) for v in cls_t.values()) / (1 - ebar)
    # k = g B^dag column:  k = k~ - g E_k
    epk = Q(eB["eps"]); epkn = [Q(x) for x in eB["eps_nu"]]
    C_beta = Q(gB["G0"]) + epk * Gbar0
    R_beta = Q(gB["R_class_max"]) + epk * Gbar_cls
    Pi_BgB = Q(gB["PBg_C"]) + epk * Pbar_Bg + Fr(1, 6) * sum(epkn) * Gbar0
    # composites (blocked_involution_vs_art.md section 5); G0(o), G_nu(o) via orbit representative d(o)
    def G0_of(o):
        return G0[REPS[nz(o)]]
    def Gnu_of(o):
        r = REPS[nz(o)]
        return [Gin[r] if o[m] != 0 else Gout[r] for m in range(4)]
    K_g = max(G0.values())
    R_gd = max(Fr(1, 4) * s_sig * G0[o] + Fr(3, 4) * s_star * sum(Gn[o]) for o in REPS)
    maxGnu = max(max(Gn[o]) for o in REPS)
    C_gd = Fr(1, 4) * s_sig * K_g + 3 * s_star * maxGnu
    R_gp = max(Pgp.values())
    def C_gp_row(ox):
        tot = Fr(0)
        for o2 in O81:
            dd = tuple(o2[m] - ox[m] for m in range(4))
            s2 = sum(abs(dd[m]) * abs(dd[n]) for m in range(4) for n in range(m + 1, 4))
            gnu = Gnu_of(o2)
            cr = sum(abs(dd[m]) * gnu[n] for m in range(4) for n in range(4) if n != m)
            tot += (Fr(1, 2) * s2 * G0_of(o2) + Fr(1, 2) * cr) / 81
        return tot
    C_gp = max(C_gp_row(o) for o in O81)
    R_Bg = sum(Fr(1, 2) * sig2(o) * G0_of(o) + Fr(1, 2) * sum(abs(o[m]) * Gnu_of(o)[n] for m in range(4) for n in range(4) if n != m)
               for o in O81) / 9
    C_Bg = max(PBg.values())
    out = {"eps_bar": ebar, "Gbar0": Gbar0, "Gbar_nu": Gbarn, "Pbar_gp": Pbar_gp, "Pbar_Bg": Pbar_Bg, "Gbar_cls": Gbar_cls,
           "eps_k": epk, "eps_k_nu": epkn,
           "per_rep": {name(o): {"G0~": G0t[o], "G0": G0[o], "Gnu~": Gnt[o], "Gnu": Gn[o], "Pgp~": Pgpt[o], "Pgp": Pgp[o],
                                 "PBg~": PBgt[o], "PBg": PBg[o], "eps": eps[o], "eps_nu": epsn[o],
                                 "class_max~": max(cls_t[o].values())} for o in REPS},
           "k~": {"C": Q(gB["G0"]), "R": Q(gB["R_class_max"]), "PBgB": Q(gB["PBg_C"])},
           "K_g": K_g, "R_gd": R_gd, "C_gd": C_gd, "R_gp": R_gp, "C_gp": C_gp, "R_Bg": R_Bg, "C_Bg": C_Bg,
           "R_beta": R_beta, "C_beta": C_beta, "Pi_BgB": Pi_BgB}
    out["Pi_gd"] = sqrt_up(R_gd * C_gd); out["Pi_gp"] = sqrt_up(R_gp * C_gp); out["Pi_Bg"] = sqrt_up(R_Bg * C_Bg)
    out["beta"] = sqrt_up(R_beta * C_beta)
    return out


# ------------------------------------------------------------------ F(e) (Theorem 1), interval evaluation
def F_iv(e, c):
    """upper end of an enclosure of F(e) for e = rational (Fraction) and constants c (Fractions, upper bounds)."""
    E = ivq(e)
    gamma = 1 - ivq(Fr(8, 3)) * E + ivq(Fr(222, 81)) * E * E
    a = iv.sqrt(1 - 30 * E)
    dM = ivq(c["Sigma_s"]) / 2 * E / a + (1 - gamma) + ivq(c["Pi_pp"]) * E
    P = ivq(c["Pi_gd"]) + ivq(c["Pi_gp"])
    eps1 = P * E + ivq(c["K_g"]) * dM
    s116 = iv.sqrt(iv.mpf(116))
    KGQ_hi = hi(s116)
    if hi(eps1) < 1:
        KGQ_hi = min(KGQ_hi, hi((ivq(c["beta"]) + ivq(c["Pi_Bg"]) * E) / (1 - eps1)))
    tA = 2 * (1 - iv.sqrt(gamma))
    tB = iv.mpf(KGQ_hi) * (P * E + (ivq(c["beta"]) + ivq(c["Pi_Bg"]) * E) * dM)
    tC = (ivq(c["Pi_Bg"]) + ivq(c["Pi_BgB"])) * E
    return hi(4 * (tA + tB + tC)), {"dM": float(hi(dM)), "eps1": float(hi(eps1)), "KGQ": float(KGQ_hi)}


def g_of(eta):
    """enclosure of e = g(eta) = eta sqrt(4 - eta^2)."""
    H = ivq(eta)
    return H * iv.sqrt(4 - H * H)


def F_of_eta_hi(eta, c):
    e = g_of(eta)
    # F increasing in e: evaluate at a rational e_hi >= g(eta)
    ehi = Fr(fup(hi(e)))
    return F_iv(ehi, c)[0], ehi


def threshold(c, target):
    """largest n-grid point: smallest integer n with F(g(1/n)) < target certified (F increasing in e, g increasing)."""
    tgt = (mp.mpf(target) if not isinstance(target, Fr) else mpf_of(target)) * (1 - mp.mpf(10) ** -40)   # below the exact target
    nlo, nhi = 120, 10 ** 9       # F(g(1/nhi)) < tgt <= F(g(1/nlo)) (eta = 1/120: Adm cap, e < 1/30)
    assert F_of_eta_hi(Fr(1, nlo), c)[0] >= tgt and F_of_eta_hi(Fr(1, nhi), c)[0] < tgt
    while nhi - nlo > 1:
        mid = (nlo + nhi) // 2
        v, _ = F_of_eta_hi(Fr(1, mid), c)
        if v < tgt:
            nhi = mid
        else:
            nlo = mid
    v, ehi = F_of_eta_hi(Fr(1, nhi), c)
    assert v < tgt
    # e-threshold: 60 bisection steps on [0, 1/30); F(e_t) < tgt certified at the returned (rounded-down) e_t
    elo, ehi2 = Fr(0), Fr(1, 30) - Fr(1, 10 ** 12)
    for _ in range(60):
        m = (elo + ehi2) / 2
        if F_iv(m, c)[0] < tgt:
            elo = m
        else:
            ehi2 = m
    el = Fr(fdn(elo))
    E = ivq(el)
    eta_t = iv.sqrt(2 - iv.sqrt(4 - E * E))          # g^{-1}(e) ; g increasing on [0, sqrt2]
    return {"n": nhi, "eta_le": f"1/{nhi}", "F(g(1/n))_upper": float(v), "e_t_lower": float(el),
            "eta_t_lower": fdn(lo(eta_t)), "1/eta_t_lower": fup(1 / lo(eta_t))}


def lin_coef(c):
    b = c["beta"]
    return 4 * (Fr(8, 3) + b * (c["Pi_gd"] + c["Pi_gp"] + b * (c["Sigma_s"] / 2 + Fr(8, 3) + c["Pi_pp"])) + c["Pi_Bg"] + c["Pi_BgB"])


def main():
    t0 = time.time()
    SK = json.load(open(os.path.join(HERE, 'skernel_N128.json')))
    s_sig = Q(SK["moments"]["s_sig"]["upper"]); s_star = Q(SK["moments"]["s_star"]["upper"])
    G = g_constants(s_sig, s_star)
    Ppp, rows = pi_pp()
    out = {"symmetry_check_max_err": check_symmetry(), "s_sig": s_sig, "s_star": s_star, "Pi_pp": str(Ppp), "Pi_pp_rows": rows}
    out.update(G)
    sigf = os.path.join(HERE, 'sigma_s.json')
    if os.path.exists(sigf):
        SS = json.load(open(sigf))
        c = {"Sigma_s": Q(SS["Sigma_s_upper"]), "Pi_pp": Ppp}
        for k in ("K_g", "Pi_gd", "Pi_gp", "Pi_Bg", "Pi_BgB", "beta"):
            c[k] = G[k]
        out["Sigma_s"] = c["Sigma_s"]
        lin = lin_coef(c)
        out["linear_coefficient"] = lin
        b = c["beta"]
        out["linear_parts"] = {"4beta(Pi_gd+Pi_gp)": 4 * b * (c["Pi_gd"] + c["Pi_gp"]), "2beta^2 Sigma_s": 2 * b * b * c["Sigma_s"],
                               "4beta^2(8/3+Pi_pp)": 4 * b * b * (Fr(8, 3) + Ppp), "4(Pi_Bg+Pi_BgB)": 4 * (c["Pi_Bg"] + c["Pi_BgB"]),
                               "32/3": Fr(32, 3)}
        out["F/e"] = {}
        for e in (Fr(1, 10 ** 7), Fr(1, 10 ** 6), Fr(1, 10 ** 5), Fr(1, 10 ** 4)):
            v, parts = F_iv(e, c)
            out["F/e"][str(e)] = float(v / mpf_of(e))
        # comparison: same evaluation with the W24 float constants x 1.01 (blocked_involution_vs_art/assemble_out.json "used")
        WU = json.load(open(os.path.join(W24DIR, 'assemble_out.json')))["used"]
        cw = {k: Q(WU[k]) for k in ("Sigma_s", "K_g", "Pi_gd", "Pi_gp", "Pi_Bg", "Pi_BgB", "beta")}
        cw["Pi_pp"] = Fr(16, 3)
        out["w24_used_linear_coefficient"] = lin_coef(cw)
        out["thresholds"] = {}; out["thresholds_w24_used"] = {}
        for lab, tgt in (("1", Fr(1)), ("1-2^-1/2", 1 - 1 / mp.sqrt(2)), ("sqrt(3/2)-1", mp.sqrt(mp.mpf(3) / 2) - 1),
                         ("1/2", Fr(1, 2)), ("1/10", Fr(1, 10))):
            out["thresholds"][lab] = threshold(c, tgt)
            out["thresholds_w24_used"][lab] = threshold(cw, tgt)
    out["time_s"] = time.time() - t0
    dump(out, f"assemble_Nc{NC}.json")
    show = {k: v for k, v in out.items() if k not in ("per_rep",)}
    print(json.dumps(show, indent=1, default=lambda o: fup(o) if isinstance(o, (Fr, mp.mpf)) else str(o)))


if __name__ == "__main__":
    main()
