"""W29. Certified upper bound of Sigma_s = (1/pi) int_R sigma_y dy/sqrt(1+y^2) (blocked_involution_vs_art.md section 5).
sigma_y = sigma(r_y), sigma(K) = sum_z sum_{nu,+-} ||K(z) h(+-nu)|| (1/2) sum_{mu != nu} |z_mu|, r_y = (h - i y)^{-1}.

(S1) sigma_{-y} = sigma_y  (H(-p) = W H(p)^* W^dag, W = gamma_0 gamma_2; assemble29.check_symmetry):  Sigma_s = (2/pi) int_0^oo.
(S2) Kernels K = alpha + chir(beta + c.gamma), alpha imaginary, beta, c real (r, i r^2, r^3 and real combinations):
     sum_{+-} ||K(z) h(+-nu)|| <= T_nu = sqrt((beta - c_nu)^2 + (|c_perp| + |alpha|)^2) + sqrt((beta + c_nu)^2 + (|c_perp| + |alpha|)^2)
     (h(+-nu) = -chir P^-+_nu; equality checked numerically in explore/sig_probe.py).
(S3) r_{y+d} = sum_n (i d)^n r^{n+1}, |d| ||r||_1 < 1;  sigma(K L) <= ||K||_1 sigma(L) + 3 ||K||_{1,|z|_1} ||L||_1;
     sigma(r_{y+d}) <= phi(d) = sigma(r + i d r^2) + d^2 sigma(r^3)/(1-q) + 3 ||r||_{1,|z|_1} ||r^3||_1 |d|^3/(1-q)^2,
     q = |d| ||r||_1;  phi convex on [-D, D].
(S4) int_A^B sigma_y w dy <= c_+ phi(d_B) + c_- phi(d_A) (chord of convex phi; w = (1+y^2)^{-1/2}; c_+-  >= 0 exact integrals).
(S5) y >= Y: sigma_y <= 24/(y^2(1-11/y)^2)  =>  (2/pi) int_Y^oo sigma_y w dy <= 24/(pi (1-11/Y)^2 Y^2)  (W24 section 5).
Kernels: periodic grid N (half-grid transforms, transform4), symbols enclosed by intervals; per site the smaller of
(computed + uniform error + alias) and the strip bound ||K(z)|| <= avg_K e^{-eta|z|_1}, avg_K = mean over the strip boxes
of (hs + y)^k / ((m + y^2)^2 + i^2)^{k/2} (r^k), outside the box the strip bound in closed form.
usage: sigma29.py run [h] [Y] [J] [Nm] [N3]     (resumable: one JSON per node in sig_nodes/)
       sigma29.py sum                           -> sigma_s.json
       sigma29.py node y_c Delta [Nm] [N3]      (single node, diagnostics)
"""
from common29 import *

STRIP = 'strip_11_32_K64'
NODEDIR = os.path.join(HERE, 'sig_nodes')
os.makedirs(NODEDIR, exist_ok=True)
CACHE = {}


def strip_data():
    if 'strip' not in CACHE:
        ST = json.load(open(os.path.join(HERE, STRIP + '.json')))
        B = np.load(os.path.join(HERE, STRIP + '.npy'))
        CACHE['strip'] = (ST, B)
    return CACHE['strip']


def avg_rk(y, k):
    """upper bound of the strip mean of (hs + y)^k / ((m + y^2)^2 + i^2)^{k/2} (outward rounded per op)."""
    ST, B = strip_data()
    w, hs, m, i = B[:, 0], B[:, 1], B[:, 2], B[:, 3]
    y2 = dn(y * y)
    d1 = dn(m + y2)
    assert d1.min() > 0
    den = dn(np.sqrt(dn(dn(d1 * d1) + dn(i * i))))
    num = up(hs + y)
    q = up(num / den)
    t = q.copy()
    for _ in range(k - 1):
        t = up(t * q)
    t = up(w * t)
    tot = F(np.sum(t)) * (1 + gam(len(t)))
    wt = Fr(int(round(float(np.sum(w)))))
    assert Fr(float(np.sum(w))) == wt          # integer weights, exact sum
    return mpf_of(tot / wt) * (1 + mp.mpf(10) ** -30)


def grid_setup(N):
    if ('grid', N) in CACHE:
        return CACHE[('grid', N)]
    H = N // 2; R = H - 1
    C, S, L1C, L1S = half_mats(N, H)
    c, s = trig_table(N)
    c = IA(c.lo[:H + 1], c.hi[:H + 1]); s = IA(s.lo[:H + 1], s.hi[:H + 1])
    ST, _ = strip_data()
    eta = mp.mpf(ST["eta"][0]) / ST["eta"][1]
    eu = np.array([fup(mp.e ** (-eta * k)) for k in range(R + 1)])
    alu = np.array([fup((mp.e ** (-eta * (N - k)) + mp.e ** (-eta * (N + k))) / (1 - mp.e ** (-eta * N))) for k in range(R + 1)])
    E0 = expsum_box(eta, R, 0); E1 = expsum_box(eta, R, 1)
    F0, F1 = expsum_all(eta, 0), expsum_all(eta, 1)
    g = dict(N=N, H=H, R=R, C=C, S=S, L1C=L1C, L1S=L1S, c=c, s=s, eta=eta, eu=eu, alu=alu, au=up(eu + alu),
             tl0=F0 ** 4 - E0 ** 4, tl1=4 * (F1 * F0 ** 3 - E1 * E0 ** 3))
    CACHE[('grid', N)] = g
    return g


def symbols(g, y, kind):
    """mid arrays on the half grid of f (scalar, alpha = i f), b a, b sin p_0 (B = b, H-coefficient) and radii.
    kind 'r': f = y/D, b = 1/D ; 'ir2': f = (P - y^2)/D^2, b = -2y/D^2 ; 'r3': f = (3yP - y^3)/D^3, b = (P - 3y^2)/D^3;
    P = rho^2, D = P + y^2."""
    H = g["H"]; c = g["c"]; s = g["s"]
    u1 = 1.0 - c
    sh = (H + 1,) * 3
    U1 = IA(u1.lo[:, None, None] * np.ones(sh), u1.hi[:, None, None] * np.ones(sh))
    U2 = IA(u1.lo[None, :, None] * np.ones(sh), u1.hi[None, :, None] * np.ones(sh))
    U3 = IA(u1.lo[None, None, :] * np.ones(sh), u1.hi[None, None, :] * np.ones(sh))
    e23 = U1 * U2 + U1 * U3 + U2 * U3
    s123 = U1 + U2 + U3
    del U1, U2, U3
    yy = Fr(y) * Fr(y)
    Y2 = IA(fdn(yy), fup(yy)); Y = IA(y, y)
    out = [np.empty((H + 1,) * 4) for _ in range(3)]
    rad = [0.0, 0.0, 0.0]
    for n0 in range(H + 1):
        u0 = IA(u1.lo[n0], u1.hi[n0])
        P = 1.0 + 2.0 * (u0 * s123 + e23)
        a = u0 + s123 - 1.0
        D = P + Y2
        iD = D.inv()
        if kind == 'r':
            f = Y * iD; b = iD
        elif kind == 'ir2':
            iD2 = iD.sqr()
            f = (P - Y2) * iD2; b = -2.0 * (Y * iD2)
        elif kind == 'r3':
            iD3 = iD.sqr() * iD
            f = (3.0 * (Y * P) - Y * Y2) * iD3; b = (P - 3.0 * Y2) * iD3
        else:
            raise ValueError(kind)
        s0 = IA(s.lo[n0], s.hi[n0])
        for j, X in enumerate((f, b * a, b * s0)):
            out[j][n0] = X.mid(); rad[j] = max(rad[j], float(X.rad_up().max()))
    return out, rad


def kernel(g, y, kind):
    """transformed components on [0,R]^4 (orthant): Fk (|alpha|), beta, c0 ; uniform errors."""
    (f, ba, bs), (rf, rb, rs) = symbols(g, y, kind)
    C, S, L1C, L1S = g["C"], g["S"], g["L1C"], g["L1S"]
    R = g["R"]; sl = (slice(0, R + 1),) * 4
    Fk, eF = transform4(f, [(C, L1C)] * 4, rf); del f
    Fk = np.ascontiguousarray(Fk[sl])
    be, eb = transform4(ba, [(C, L1C)] * 4, rb); del ba
    be = np.ascontiguousarray(be[sl])
    c0, ec = transform4(bs, [(S, L1S), (C, L1C), (C, L1C), (C, L1C)], rs); del bs
    c0 = np.ascontiguousarray(c0[sl])
    return dict(F=Fk, b=be, c0=c0, eF=Fr(eF), eb=Fr(eb), ec=Fr(ec),
                mF=F(np.abs(Fk).max()), mb=F(np.abs(be).max()), mc=F(np.abs(c0).max()))


def site_bound_sums(g, comps, avg, kind, weights):
    """comps: list of (coef, K) with K from kernel(); combination sum coef K (coef exact doubles).
    kind 'sigma': returns upper bound of sigma(K); kind 'l1': returns (||K||_1, ||K||_{1,|z|_1}) upper bounds."""
    R = g["R"]; eu, alu, au = g["eu"], g["alu"], g["au"]
    t = np.arange(R + 1, dtype=float)
    m1 = np.where(t == 0, 1.0, 2.0)
    # uniform error of the combined components (transform errors + combination rounding)
    eF = sum(abs(Fr(cf)) * (K["eF"] + 2 * Fr(U) * K["mF"]) for cf, K in comps)
    eb = sum(abs(Fr(cf)) * (K["eb"] + 2 * Fr(U) * K["mb"]) for cf, K in comps)
    ec = sum(abs(Fr(cf)) * (K["ec"] + 2 * Fr(U) * K["mc"]) for cf, K in comps)
    avgu = fup(avg)
    if kind == 'sigma':
        shift = fup(2 * (eF + eb + 3 * ec) + 4 * len(comps) * Fr(TINY))
    else:
        shift = fup(eF + eb + 2 * ec + 4 * len(comps) * Fr(TINY))
    BL = 1.0 + 2.0 ** -40
    a3 = au[:, None, None] * au[None, :, None] * au[None, None, :]
    e3 = eu[:, None, None] * eu[None, :, None] * eu[None, None, :]
    al3 = (alu[:, None, None] * au[None, :, None] * au[None, None, :] + au[:, None, None] * alu[None, :, None] * au[None, None, :]
           + au[:, None, None] * au[None, :, None] * alu[None, None, :])
    M3 = m1[:, None, None] * m1[None, :, None] * m1[None, None, :]
    T = [None, t[:, None, None] * np.ones((1, R + 1, R + 1)), t[None, :, None] * np.ones((R + 1, 1, R + 1)),
         t[None, None, :] * np.ones((R + 1, R + 1, 1))]
    S3 = T[1] + T[2] + T[3]
    acc0 = 0.0; acc1 = 0.0
    for k in range(R + 1):
        Fz = sum(cf * K["F"][k] for cf, K in comps)
        bz = sum(cf * K["b"][k] for cf, K in comps)
        cz = [sum(cf * (K["c0"][k] if nu == 0 else np.swapaxes(K["c0"], 0, nu)[k]) for cf, K in comps) for nu in range(4)]
        alias = alu[k] * a3 + au[k] * al3
        if kind == 'sigma':
            l1z = k + S3                                     # |z|_1 on the slab
            tot = 0.0
            aF = np.abs(Fz)
            strip_b = 2 * avgu * eu[k] * e3
            for nu in range(4):
                cp = np.sqrt(sum(cz[m] ** 2 for m in range(4) if m != nu))
                q = cp + aF
                Tn = np.sqrt((bz - cz[nu]) ** 2 + q * q) + np.sqrt((bz + cz[nu]) ** 2 + q * q)
                b1 = Tn * (1 + 16 * U) + shift + 2 * avgu * alias
                Bz = np.minimum(b1, strip_b) * BL
                wnu = 0.5 * (l1z - (k if nu == 0 else T[nu]))
                tot += float(np.sum(M3 * wnu * Bz))
            acc0 += m1[k] * tot
        else:
            nz_ = np.abs(Fz) + np.abs(bz) + np.sqrt(sum(x * x for x in cz))
            b1 = nz_ * (1 + 8 * U) + shift + avgu * alias
            Bz = np.minimum(b1, avgu * eu[k] * e3) * BL
            S0 = float(np.sum(M3 * Bz))
            acc0 += m1[k] * S0
            acc1 += m1[k] * (k * S0 + float(np.sum(M3 * S3 * Bz)))
    RB = 1 + gam((R + 1) ** 4 + 64) + 64 * Fr(U)
    if kind == 'sigma':
        # outside the box: sum_z 2 sum_nu w_nu avg e^{-eta|z|_1} = 3 avg sum |z|_1 e^{..} = 3 avg tl1
        return mpf_of(F(acc0) * RB) + 3 * avg * g["tl1"]
    return (mpf_of(F(acc0) * RB) + avg * g["tl0"], mpf_of(F(acc1) * RB) + avg * g["tl1"])


def weight_coefs(A, B):
    """c_+ , c_- for the chord on [A, B] (exact rationals): c_+- = int_A^B w(y) (1 +- (y-m)/d)/2 dy, w = (1+y^2)^{-1/2}."""
    A = mpf_of(Fr(A)); B = mpf_of(Fr(B))
    m = (A + B) / 2; d = (B - A) / 2
    W0 = mp.asinh(B) - mp.asinh(A)
    W1 = mp.sqrt(1 + B * B) - mp.sqrt(1 + A * A) - m * W0
    return fup(W0 / 2 + W1 / (2 * d)), fup(max(W0 / 2 - W1 / (2 * d), mp.mpf(0)) + mp.mpf(10) ** -45)


def node(yc, Dl, J=4, Nm=112, N3=80):
    """bound of int_{yc-Dl}^{yc+Dl} sigma_y w dy;  yc double, Dl Fraction (exact)."""
    t0 = time.time()
    gm = grid_setup(Nm); g3 = grid_setup(N3)
    a1 = avg_rk(yc, 1); a2 = avg_rk(yc, 2); a3 = avg_rk(yc, 3)
    Kr = kernel(gm, yc, 'r')
    n1, n1w = site_bound_sums(gm, [(1.0, Kr)], a1, 'l1', None)
    K2 = kernel(gm, yc, 'ir2')
    ds = [Fr(-1) * Dl + 2 * Dl * Fr(i, J) for i in range(J + 1)]
    sig = {}
    for d in ds:
        dd = float(d); assert Fr(dd) == d
        sig[d] = site_bound_sums(gm, [(1.0, Kr), (dd, K2)], a1 + abs(mpf_of(d)) * a2, 'sigma', None)
    s0 = sig[Fr(0)] if Fr(0) in sig else None
    del Kr, K2
    K3 = kernel(g3, yc, 'r3')
    s3 = site_bound_sums(g3, [(1.0, K3)], a3, 'sigma', None)
    n3, _ = site_bound_sums(g3, [(1.0, K3)], a3, 'l1', None)
    del K3
    phi = {}
    for d in ds:
        ad = abs(mpf_of(d)); q = ad * n1
        assert q < 1
        phi[d] = sig[d] + ad ** 2 * s3 / (1 - q) + 3 * n1w * n3 * ad ** 3 / (1 - q) ** 2
    tot = mp.mpf(0)
    for i in range(J):
        cp, cm = weight_coefs(Fr(yc) + ds[i], Fr(yc) + ds[i + 1])
        tot += cp * phi[ds[i + 1]] + cm * phi[ds[i]]
    return {"yc": yc, "Delta": float(Dl), "Delta_frac": str(Dl), "J": J, "Nm": Nm, "N3": N3,
            "avg_r": fup(a1), "avg_r2": fup(a2), "avg_r3": fup(a3), "r_l1": fup(n1), "r_l1w": fup(n1w),
            "sigma_r3": fup(s3), "r3_l1": fup(n3), "sigma_Kd": {str(d): fup(v) for d, v in sig.items()},
            "phi": {str(d): fup(v) for d, v in phi.items()}, "sigma_center": fup(s0) if s0 is not None else None,
            "integral_upper": fup(tot), "time_s": time.time() - t0}


def ygrid(h, Y):
    """breakpoints y_j = fl(sinh(j h)) (h Fraction), last one >= Y; nodes [y_j, y_{j+1}]."""
    ys = [0.0]; j = 0
    while ys[-1] < Y:
        j += 1
        ys.append(float(mp.sinh(mpf_of(Fr(h) * j))))
    return ys


def node_params(ya, yb):
    yc = 0.5 * ya + 0.5 * yb
    Dl = Fr(fup(max(Fr(yc) - Fr(ya), Fr(yb) - Fr(yc))))
    # Dl/2 exact in binary for J = 4 (Dl double): d_i = -Dl + Dl i/2
    return yc, Dl


def run(h, Y, J, Nm, N3):
    ys = ygrid(h, Y)
    plan = {"h": str(h), "Y": Y, "J": J, "Nm": Nm, "N3": N3, "ys": ys, "strip": STRIP}
    json.dump(plan, open(os.path.join(NODEDIR, 'plan.json'), 'w'), indent=1)
    for j in range(len(ys) - 1):
        fn = os.path.join(NODEDIR, f"node_{j:03d}.json")
        if os.path.exists(fn):
            continue
        yc, Dl = node_params(ys[j], ys[j + 1])
        res = node(yc, Dl, J, Nm, N3)
        res.update({"j": j, "ya": ys[j], "yb": ys[j + 1]})
        dump(res, os.path.join('sig_nodes', f"node_{j:03d}.json"))
        print(j, f"y=[{ys[j]:.4f},{ys[j+1]:.4f}]", f"sigma_c={res['sigma_center']:.5f}", f"int={res['integral_upper']:.6f}",
              f"r3={res['sigma_r3']:.3f}", f"t={res['time_s']:.1f}s", flush=True)


def total():
    plan = json.load(open(os.path.join(NODEDIR, 'plan.json')))
    ys = plan["ys"]
    s = Fr(0)
    rows = []
    for j in range(len(ys) - 1):
        r = json.load(open(os.path.join(NODEDIR, f"node_{j:03d}.json")))
        assert r["ya"] == ys[j] and r["yb"] == ys[j + 1]
        yc = r["yc"]; Dl = Fr(r["Delta_frac"])
        assert Fr(yc) - Dl <= Fr(ys[j]) and Fr(yc) + Dl >= Fr(ys[j + 1])     # node covers [y_j, y_{j+1}]
        s += Fr(r["integral_upper"])
        rows.append([ys[j], ys[j + 1], r["sigma_center"], r["integral_upper"]])
    Yl = mpf_of(Fr(ys[-1]))
    tail = 24 / (mp.pi * (1 - 11 / Yl) ** 2 * Yl ** 2)
    body = 2 * mpf_of(s) / mp.pi
    out = {"Sigma_s_upper": fup(body + tail), "body_upper": fup(body), "tail_upper": fup(tail), "Y": ys[-1],
           "nodes": len(ys) - 1, "plan": {k: v for k, v in plan.items() if k != 'ys'}, "rows": rows}
    dump(out, 'sigma_s.json')
    print(json.dumps({k: v for k, v in out.items() if k != 'rows'}, indent=1))


if __name__ == "__main__":
    cmd = sys.argv[1]
    if cmd == 'run':
        h = Fr(sys.argv[2]) if len(sys.argv) > 2 else Fr(3, 40)
        Y = float(sys.argv[3]) if len(sys.argv) > 3 else 50.0
        J = int(sys.argv[4]) if len(sys.argv) > 4 else 4
        Nm = int(sys.argv[5]) if len(sys.argv) > 5 else 112
        N3 = int(sys.argv[6]) if len(sys.argv) > 6 else 80
        run(h, Y, J, Nm, N3)
    elif cmd == 'sum':
        total()
    elif cmd == 'node':
        yc = float(sys.argv[2]); Dl = Fr(sys.argv[3])
        Nm = int(sys.argv[4]) if len(sys.argv) > 4 else 112
        N3 = int(sys.argv[5]) if len(sys.argv) > 5 else 80
        r = node(yc, Dl, 4, Nm, N3)
        print(json.dumps(r, indent=1, default=float))
