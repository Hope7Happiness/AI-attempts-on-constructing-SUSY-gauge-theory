"""W31 (Issue #305, adjoint_overlap, C15 'coarse-level gaps', route `massive`, uniformity in b).  Float64 sanity
checks of along_levels_uniform.md; NOT part of any proof (the note's statements are qualitative and exact).
  usage: python3 -B w31_sanity.py ROUTE_DIR [sections]      ROUTE_DIR = .../claude_donor_transfer   sections: S1..S6
  S1  Lemma G constants (mpmath) at eta0 = 1/10, tau_inf = 7 pi/6; b = 1 strip constant.
  S2  regular representation (alpha, beta) of c^(eps) [bus (2.1)-(2.2)] vs W30 w30_sym.v_direct at real p.
  S3  bounds (2.4)-(2.5) of the note: eps|g(t_n)| <= C_g, |beta_eps(t_mu)| |n_mu| <= C_beta on complex p in A_{1/10}.
  S4  X_K(0) = 1 (+) D_b(2 pi l/3);  ||H_b(0)|| = max_{l != 0} |v_b(2 pi l/3)|;  my X_K vs W30 dense X_K at real k.
  S5  f = Sigma + (b theta)^2 N~ on real grid (min) and on |Im p| = 0.05, 0.1 samples (min |f|).
  S6  sigma_min(X_K(x + i y)) at a few points, y in {0, 0.03, 0.06, 0.1} sigma.
Imports W30 w30_sym (and through it W28 w28_sym) from ROUTE_DIR read-only.
"""
import os
for _v in ("OPENBLAS_NUM_THREADS", "OMP_NUM_THREADS", "VECLIB_MAXIMUM_THREADS"):
    os.environ[_v] = "1"
import sys, json, time, itertools, math
import numpy as np

ROUTE = os.path.abspath(sys.argv[1])
SECTIONS = sys.argv[2:] or ["S1", "S2", "S3", "S4", "S5", "S6"]
sys.path.insert(0, os.path.join(ROUTE, "along_all_levels"))
sys.path.insert(0, os.path.join(ROUTE, "along_uniform_inverse"))
import w30_sym as S                                                   # noqa: E402

GAMMA, CHIR, I4, LS, slash = S.GAMMA, S.CHIR, S.I4, S.LS, S.slash
TP = 2 * np.pi
OUT = {}


def sinc(z):
    z = np.asarray(z, complex)
    zz = np.where(z == 0, 1.0, z)
    return np.where(z == 0, 1.0, np.sin(zz) / zz)


def nbox(h):
    r = np.arange(-h, h + 1)
    n = np.array(list(itertools.product(r, repeat=4)), float)
    return n[np.any(n != 0, axis=1)]


def F_terms(eps, q):
    """eps w(t_n) g(t_n) in the form [bus (2.1)], q = p + 2 pi n (...,4) complex; eps = 0: limit."""
    if eps == 0:
        w = np.prod(sinc(q / 2) ** 2, -1)
        U = np.sum(q * q, -1) / 2
        return (w / U)[..., None] * q
    uh = (q * q / 2) * sinc(eps * q / 2) ** 2
    Uh = np.sum(uh, -1)
    eh = Uh * Uh - np.sum(uh * uh, -1)
    om = np.sqrt(1 + eps ** 4 * eh)
    den = Uh + eps ** 2 * eh / (om + 1)
    w = np.prod((sinc(q / 2) / sinc(eps * q / 2)) ** 2, -1)
    return (w / den)[..., None] * q * sinc(eps * q)


def rep(eps, p, KT=None, chunk=200_000):
    """(alpha, beta, f) of c^(eps) at complex p (m,4): [bus (2.2)] with full rho (all n != 0, |n|_inf <= h)."""
    p = np.atleast_2d(np.asarray(p, complex))
    h = KT if eps == 0 else int(round((1 / eps - 1) / 2))
    if KT is not None:
        h = min(h, KT)
    bth = 2 / (1 + eps)
    P = p * sinc(eps * p)
    Sig = np.sum(P * P, -1)
    t0 = eps * p
    u = 1 - np.cos(t0)
    U = np.sum(u, -1)
    e0 = U * U - np.sum(u * u, -1)
    a = np.prod((sinc(p / 2) / sinc(eps * p / 2)) ** 2, -1) * (np.sqrt(1 + e0) - (U - 1))
    rho = np.zeros_like(p)
    if h > 0:
        ns = nbox(h)
        step = max(1, chunk // len(p))
        for s in range(0, len(ns), step):
            q = p[:, None, :] + TP * ns[None, s:s + step, :]
            rho += F_terms(eps, q).sum(1)
    N = a[:, None] * P + Sig[:, None] * rho
    Nt = a * a + 2 * a * np.sum(P * rho, -1) + Sig * np.sum(rho * rho, -1)
    f = Sig + bth ** 2 * Nt
    return (Sig - bth ** 2 * Nt) / f, 2 * bth * N / f[:, None], f


def cmat(alpha, beta):
    """c = alpha chi + sum beta_mu i chi gamma_mu = chi (alpha + i beta.gamma)."""
    return np.einsum('ab,...bc->...ac', CHIR, alpha[..., None, None] * I4 + 1j * slash(beta))


def c_b1(p):
    p = np.atleast_2d(np.asarray(p, complex))
    a = -1 + np.sum(1 - np.cos(p), -1)
    s = np.sin(p)
    r = np.sqrt(a * a + np.sum(s * s, -1))
    return cmat(a / r, s / r[:, None])


def c_of(eps, p, KT):
    if eps == 1:
        return c_b1(p)
    al, be, _ = rep(eps, p, KT)
    return cmat(al, be)


def XK(eps, kappa, KT=None):
    """X_K^(eps)(kappa) = (1 + eps_W c_hat)/2 in the alias basis, complex kappa (4,)."""
    kappa = np.asarray(kappa, complex)
    Pl = (kappa[None, :] + TP * LS) / 3.0
    cf = c_of(eps, Pl, KT)                                            # (81,4,4)
    cc = c_of(eps / 3, kappa[None, :], KT)[0]
    b3 = np.prod((1 + 2 * np.cos(Pl)) / 3, -1)
    q = np.exp(1j * Pl.sum(-1)) * b3
    qn = np.exp(-1j * Pl.sum(-1)) * b3
    Q = np.kron(q[None, :], I4)                                       # 4 x 324
    Qn = np.kron(qn[:, None], I4)                                     # 324 x 4
    chi = np.kron(np.eye(81), CHIR)
    eW = Qn @ cc @ Q + chi @ (np.eye(324) - Qn @ Q)
    C = np.zeros((324, 324), complex)
    for l in range(81):
        C[4 * l:4 * l + 4, 4 * l:4 * l + 4] = cf[l]
    return 0.5 * (np.eye(324) + eW @ C)


def smin(A):
    return float(np.linalg.svd(A, compute_uv=False)[-1])


def s1():
    import mpmath as mp
    mp.mp.dps = 30
    eta = mp.mpf(1) / 10
    tinf = 7 * mp.pi / 6
    ustar = (mp.sin(tinf / 2) / (tinf / 2)) ** 2 / 2
    dl = eta / 3
    lam = 2 * eta / mp.pi
    c = mp.cosh(dl) - 1; sh2 = mp.sinh(dl) ** 2
    gam = 1 - 6 * c * mp.cosh(dl) - 6 * sh2 - 2 * lam ** 2 * mp.cosh(dl) / ustar
    hm = 1 - 8 * (6 * c * mp.cosh(dl) + 6 * sh2)
    kap = 2 + 4 * lam ** 2 * mp.cosh(dl) ** 2 / ustar
    Cg = 2 * mp.sqrt(kap) / (mp.pi * mp.sqrt(ustar) * gam)                # |Re q| >= pi/2 for n != 0
    Cb = 4 * mp.cosh(eta / 2) / (mp.pi * mp.sin(tinf / 2) / (tinf / 2))  # |Re q_mu| >= (pi/2)|n_mu|
    c1 = mp.cosh(eta) - 1
    hm1 = 1 - 8 * (6 * c1 * mp.cosh(eta) + 6 * mp.sinh(eta) ** 2)
    r = {k: float(v) for k, v in dict(u_star=ustar, gamma=gam, h_minus=hm, kappa=kap, C_g=Cg, C_beta=Cb,
                                        h_minus_b1_eta_0p1=hm1).items()}
    OUT["S1"] = r
    print("S1", json.dumps(r), flush=True)
    return r


def s2():
    rng = np.random.default_rng(20261205 + 31)
    res = {}
    pts = np.concatenate([rng.uniform(-1.5 * np.pi, 1.5 * np.pi, size=(12, 4)),
                          [[1e-3, 0, 0, 0], [1e-5, 2e-5, 0, -1e-5], [np.pi, 0, 0, 0], [1.5 * np.pi, 1.5 * np.pi, 0.3, -1.4]]])
    for b, KT in ((3, None), (9, None), (27, None), (0, 13)):
        eps = 0.0 if b == 0 else 1.0 / b
        al, be, f = rep(eps, pts, KT)
        v = S.v_direct(pts, b, KT=KT)
        vv = np.sum(v * v, -1)
        aw = (1 - vv) / (1 + vv); bw = 2 * v / (1 + vv)[:, None]
        d = float(max(np.abs(al - aw).max(), np.abs(be - bw).max()))
        res["b=%s" % ("inf(KT13)" if b == 0 else b)] = {"max|(alpha,beta)-W30|": d, "max|Im|": float(max(np.abs(al.imag).max(), np.abs(be.imag).max())),
                                                       "min f": float(f.real.min())}
    al, be, f = rep(1 / 3, np.zeros((1, 4)))
    res["c^(eps)(0), eps=1/3"] = [float(al[0].real), float(np.abs(be).max())]
    al, be, f = rep(0.0, np.zeros((1, 4)), 13)
    res["c^(0)(0)"] = [float(al[0].real), float(np.abs(be).max()), float(f[0].real)]
    OUT["S2"] = res
    print("S2", json.dumps(res), flush=True)


def s3(r1):
    rng = np.random.default_rng(20261205 + 32)
    eta = 0.1
    m = 100
    p = rng.uniform(-1.5 * np.pi, 1.5 * np.pi, size=(m, 4)) + 1j * rng.uniform(-eta, eta, size=(m, 4))
    p = np.concatenate([p, np.array([[1.5 * np.pi] * 4, [-1.5 * np.pi, 1.5 * np.pi, 0, 0]]) + 1j * eta * np.array([[1, -1, 1, -1], [1, 1, 1, 1]])])
    res = {}
    for b in (3, 9, 27, 81, 243):
        eps = 1.0 / b
        h = (b - 1) // 2
        ns = nbox(min(h, 5))
        if h > 5:                                                    # add extreme aliases |n_mu| = h
            extra = np.array([[h, 0, 0, 0], [-h, 0, 0, 0], [h, h, h, h], [-h, 1, 0, 0], [h, -h, 2, 0], [-h, -h, -h, -h]], float)
            ns = np.concatenate([ns, extra])
        mg = mb = 0.0; mh = np.inf; mt = 0.0
        for s0 in range(0, len(ns), 1500):
            nn = ns[s0:s0 + 1500]
            q = p[:, None, :] + TP * nn[None]
            t = eps * q
            s = np.sin(t); uu = 1 - np.cos(t); U = uu.sum(-1); k = U - 1
            hh = k * k + np.sum(s * s, -1)
            om = np.sqrt(hh)
            g = s / (om + k)[..., None]
            epsg = eps * np.sqrt(np.sum(np.abs(g) ** 2, -1))
            beta = np.sin(q / 2) / (b * np.sin(t / 2))
            rb = np.where(nn[None] != 0, np.abs(beta) * np.abs(nn[None]), 0.0)
            mg = max(mg, float(epsg.max())); mb = max(mb, float(rb.max())); mh = min(mh, float(hh.real.min()))
            mt = max(mt, float(np.abs(t.real).max()))
            del q, t, s, uu, g, beta, rb
        res["b=%d" % b] = {"max eps|g|/C_g": mg / r1["C_g"], "max |beta||n|/C_beta (n_mu!=0)": mb / r1["C_beta"],
                           "min Re h": mh, "max |tau_mu|/(7pi/6)": mt / (7 * np.pi / 6), "n count": int(len(ns))}
    OUT["S3"] = res
    print("S3", json.dumps(res), flush=True)


def s4():
    res = {}
    W30_tab = {1: 0.577372, 3: 0.866059, 9: 1.039270, 27: 1.113504, 81: 1.140637, 0: 1.154719}
    PL0 = TP * LS[1:] / 3.0
    for b in (1, 3, 9, 27, 81, 0):
        KT = 13 if b in (81, 0) else None
        v = S.v_direct(PL0, b, KT=KT)
        res["b=%s" % ("inf" if b == 0 else b)] = {"max_{l!=0}|v_b(2 pi l/3)|": float(np.sqrt(np.sum(v * v, -1)).max()),
                                                  "W30 (7.2) ||H_b|| at |k|=1e-4": W30_tab[b]}
        print("S4", b, res["b=%s" % ("inf" if b == 0 else b)], flush=True)
    for eps, lab in ((1.0, "b=1"), (1 / 3, "b=3"), (1 / 9, "b=9")):
        X0 = XK(eps, np.zeros(4))
        blk0 = float(np.abs(X0[:4, :4] - I4).max())
        off = float(np.abs(X0[:4, 4:]).max() + np.abs(X0[4:, :4]).max())
        hn0 = math.sqrt(max(0.0, 1 / smin(X0) ** 2 - 1))
        sm = [smin(XK(eps, np.array([0, 0, 0, d]))) for d in (1e-2, 1e-4, 1e-6)]
        b = int(round(1 / eps))
        LV = S.Level(b)
        kr = np.array([[0.1, 0.2, 0.3, 0.4], [0.33554, 0.33554, 0.33554, np.pi], [0, 0, 0, 1e-3]])
        A = LV.alias_from_k(kr)
        dmax = max(float(np.abs(XK(eps, kr[i]) - S.dense(A, i)['XK']).max()) for i in range(len(kr)))
        res[lab + " X_K(0)"] = {"|block_0 - 1|": blk0, "|offdiag block_0|": off, "||H(0)|| from sigma_min": hn0,
                                "sigma_min at |k|=1e-2,1e-4,1e-6": sm, "sigma_min(X_K(0))": smin(X0),
                                "max|X_K(mine) - X_K(W30 dense)| (3 real k)": dmax}
        print("S4", lab, res[lab + " X_K(0)"], flush=True)
    OUT["S4"] = res


def s5():
    rng = np.random.default_rng(20261205 + 33)
    res = {}
    g1 = np.linspace(0, 1.5 * np.pi, 7)
    reps = np.array(list(itertools.combinations_with_replacement(g1, 4)))
    for b, KT in ((3, None), (9, None), (27, None), (0, 8)):
        eps = 0.0 if b == 0 else 1.0 / b
        _, _, f = rep(eps, reps, KT)
        r = {"min f real grid (7^4 sym)": float(f.real.min()), "max |Im f| real": float(np.abs(f.imag).max())}
        for y in (0.05, 0.1):
            pc = rng.uniform(-1.5 * np.pi, 1.5 * np.pi, size=(150, 4)) + 1j * y * rng.choice([-1, 1], size=(150, 4))
            pc = np.concatenate([pc, 1j * y * np.array([[1, 1, 1, 1], [1, -1, 0, 0], [1, 0, 0, 0]])])
            _, _, fc = rep(eps, pc, KT)
            r["min |f|, |Im p_mu|=%.2f" % y] = float(np.abs(fc).min())
        res["b=%s" % ("inf(KT8)" if b == 0 else b)] = r
        print("S5", b, r, flush=True)
    OUT["S5"] = res


def s6():
    res = {}
    pts = {"0": np.zeros(4), "k*": np.array([0.33554, 0.33554, 0.33554, np.pi]), "(0,0,0,2.78)": np.array([0, 0, 0, 2.78]),
           "pi1": np.pi * np.ones(4), "(0.1,0.2,0.3,0.4)": np.array([0.1, 0.2, 0.3, 0.4])}
    sig = np.array([1, -1, 1, 1])
    for eps, lab, KT in ((1.0, "b=1", None), (1 / 3, "b=3", None), (1 / 9, "b=9", None), (0.0, "b=inf(KT6)", 6)):
        r = {}
        for nm, x in pts.items():
            r[nm] = [smin(XK(eps, x + 1j * y * sig, KT)) for y in (0.0, 0.03, 0.06, 0.1)]
        res[lab] = r
        print("S6", lab, r, flush=True)
    OUT["S6"] = res


if __name__ == "__main__":
    t0 = time.time()
    r1 = s1() if "S1" in SECTIONS or "S3" in SECTIONS else None
    if "S2" in SECTIONS:
        s2()
    if "S3" in SECTIONS:
        s3(r1)
    if "S4" in SECTIONS:
        s4()
    if "S5" in SECTIONS:
        s5()
    if "S6" in SECTIONS:
        s6()
    OUT["time_s"] = time.time() - t0
    tag = "_".join(SECTIONS)
    with open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "sanity_%s.json" % tag), "w") as fh:
        json.dump(OUT, fh, indent=1)
    print("done %.1f s" % OUT["time_s"])
