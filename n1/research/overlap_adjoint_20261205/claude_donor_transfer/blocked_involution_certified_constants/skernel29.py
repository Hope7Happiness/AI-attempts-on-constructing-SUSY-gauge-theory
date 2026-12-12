"""W29. Certified moments of the free sign kernel s = sgn h on Z^4 and marginals of ||d(u)||, d = (1 + chir s)/2.
s(z) = chir(A(z) + c(z).gamma), A, c real; ||s(z)|| = |A(z)| + |c(z)|_2.
Finite part: periodic grid N (half-grid cosine/sine transforms, transform4), symbol enclosed by intervals;
alias + tail: ||s(z)|| <= avg_s e^{-eta |z|_1}, avg_s from strip29 (eta = 11/32); per site the smaller of the two bounds.
usage: skernel29.py N stripfile.json
"""
from common29 import *


def symbols_half(N):
    """interval symbols on the half grid n in [0, N/2]^4, p_n = 2 pi n / N: f_A = a/rho, f_c = sin p_0 / rho.
    Returns midpoint arrays and max radii (upper bounds)."""
    H = N // 2
    c, s = trig_table(N)
    c = IA(c.lo[:H + 1], c.hi[:H + 1]); s = IA(s.lo[:H + 1], s.hi[:H + 1])
    u1 = 1.0 - c
    sh = (H + 1,) * 3
    fA = np.empty((H + 1,) * 4); fc = np.empty((H + 1,) * 4)
    rA = 0.0; rc = 0.0
    U1 = IA(u1.lo[:, None, None] * np.ones(sh), u1.hi[:, None, None] * np.ones(sh))
    U2 = IA(u1.lo[None, :, None] * np.ones(sh), u1.hi[None, :, None] * np.ones(sh))
    U3 = IA(u1.lo[None, None, :] * np.ones(sh), u1.hi[None, None, :] * np.ones(sh))
    e23 = U1 * U2 + U1 * U3 + U2 * U3
    s123 = U1 + U2 + U3
    for n0 in range(H + 1):
        u0 = IA(u1.lo[n0], u1.hi[n0])
        rho2 = 1.0 + 2.0 * (u0 * s123 + e23)
        rho = rho2.sqrt()
        a = u0 + s123 - 1.0
        A = a / rho
        C0 = IA(s.lo[n0], s.hi[n0]) / rho
        fA[n0] = A.mid(); fc[n0] = C0.mid()
        rA = max(rA, float(A.rad_up().max())); rc = max(rc, float(C0.rad_up().max()))
    return fA, fc, rA, rc


def main():
    N = int(sys.argv[1]); stripfile = sys.argv[2]
    t0 = time.time()
    ST = json.load(open(os.path.join(HERE, stripfile)))
    eta = mp.mpf(ST["eta"][0]) / ST["eta"][1]
    avg = mp.mpf(ST["avg_s_upper"])
    H = N // 2; R = H - 1
    C, S, L1C, L1S = half_mats(N, H)
    fA, fc, rA, rc = symbols_half(N)
    A, eA = transform4(fA, [(C, L1C)] * 4, rA); del fA
    c0, ec = transform4(fc, [(S, L1S), (C, L1C), (C, L1C), (C, L1C)], rc); del fc
    sl = (slice(0, R + 1),) * 4
    A = np.ascontiguousarray(A[sl]); c0 = np.ascontiguousarray(c0[sl])
    cc = c0 * c0
    for mu in (1, 2, 3):
        cc += np.swapaxes(c0, 0, mu) ** 2
    del c0
    ns = np.abs(A) + np.sqrt(cc)          # computed: relative error <= 4u w.r.t. |A| + |c|_2 of the doubles A, c
    del A, cc
    shift = Fr(eA) + 2 * Fr(ec)           # uniform: ||s_N(z)|| <= |Ahat| + |chat|_2 + eA + 2 ec
    # per site z in the box [-R,R]^4 (orthant [0,R]^4 with multiplicity prod m1):
    #   ||s(z)|| <= Bz = min( ns(z)(1+8u) + shift + avg alias(z),  avg e^{-eta |z|_1} ),
    #   alias(z) = sum_{m != 0} e^{-eta|z + N m|_1} = prod_mu a(z_mu) - prod_mu e(z_mu) <= sum_mu al(z_mu) prod_{nu != mu} a(z_nu),
    #   e(t) = e^{-eta t}, al(t) = a(t) - e(t) = (e^{-eta(N-t)} + e^{-eta(N+t)})/(1 - e^{-eta N}), 0 <= t <= R.
    # outside the box (some |z_mu| > R): ||s(z)|| <= avg e^{-eta|z|_1} (strip bound), summed in closed form.
    eu = np.array([fup(mp.e ** (-eta * k)) for k in range(R + 1)])
    alu = np.array([fup((mp.e ** (-eta * (N - k)) + mp.e ** (-eta * (N + k))) / (1 - mp.e ** (-eta * N))) for k in range(R + 1)])
    au = up(eu + alu)
    avgu = fup(avg); sh = fup(shift)
    BL = 1.0 + 2.0 ** -40                # covers the <= 20 roundings (each <= u, all terms >= 0) in Bz
    t = np.arange(R + 1, dtype=float)
    m1 = np.where(t == 0, 1.0, 2.0)
    one = np.ones(R + 1)
    a3 = au[:, None, None] * au[None, :, None] * au[None, None, :]
    e3 = eu[:, None, None] * eu[None, :, None] * eu[None, None, :]
    al3 = (alu[:, None, None] * au[None, :, None] * au[None, None, :] + au[:, None, None] * alu[None, :, None] * au[None, None, :]
           + au[:, None, None] * au[None, :, None] * alu[None, None, :])
    M3 = m1[:, None, None] * m1[None, :, None] * m1[None, None, :]
    T1 = t[:, None, None] * np.ones((1, R + 1, R + 1))
    acc = {"s0": 0.0, "s_star": 0.0, "s_sig": 0.0}
    w3 = np.empty(R + 1); w3p = np.empty(R + 1)
    nfloor = 0
    for k in range(R + 1):
        alias = alu[k] * a3 + au[k] * al3
        b1 = ns[k] * (1 + 8 * U) + sh + avgu * alias
        b2 = avgu * eu[k] * e3
        Bz = np.minimum(b1, b2) * BL
        nfloor += int((b2 < b1).sum())
        S0 = float(np.sum(M3 * Bz)); S1 = float(np.sum(M3 * T1 * Bz))
        w3[k] = S0; w3p[k] = S1
        acc["s0"] += m1[k] * S0
        acc["s_star"] += m1[k] * k * S0
        acc["s_sig"] += m1[k] * k * S1
    del a3, e3, al3, M3, T1
    npts = ns.size
    RB = 1 + gam(npts + 64) + 64 * Fr(U)   # float sums of nonnegative products (<= 6 factors, exact integer weights)
    E0 = expsum_box(eta, R, 0); E1 = expsum_box(eta, R, 1)
    F0, F1 = expsum_all(eta, 0), expsum_all(eta, 1)
    tl = {"s0": F0 ** 4 - E0 ** 4, "s_star": F1 * F0 ** 3 - E1 * E0 ** 3, "s_sig": 6 * (F1 ** 2 * F0 ** 2 - E1 ** 2 * E0 ** 2)}
    res = {}
    for name in ("s0", "s_star", "s_sig"):
        box = F(acc[name]) * RB * (6 if name == "s_sig" else 1)
        tot = mpf_of(box) + avg * tl[name]
        res[name] = {"upper": fup(tot), "box_part": fup(box), "tail_part": fup(avg * tl[name])}
    # marginals of ||d(u)|| <= (delta_{u,0} + ||s(u)||)/2 :  m(t) = sum_{u: u_0 = t}, mp(t) = sum_{u: u_0 = t} ||d(u)|| |u_1|
    marg = []; margp = []
    for k in range(R + 1):
        box = F(w3[k]) * RB; boxp = F(w3p[k]) * RB
        tlk = eu[k] * (F0 ** 3 - E0 ** 3); tlkp = eu[k] * (F1 * F0 ** 2 - E1 * E0 ** 2)
        marg.append(fup((mpf_of(box) + avg * tlk + (1 if k == 0 else 0)) / 2))
        margp.append(fup((mpf_of(boxp) + avg * tlkp) / 2))
    out = {"N": N, "R": R, "eta": ST["eta"], "avg_s": float(avg), "eA": eA, "ec": ec, "rA": rA, "rc": rc, "shift": sh,
           "sites_using_strip_bound": nfloor,
           "moments": res, "s_star_note": "sum_z ||s(z)|| |z_nu| (any fixed nu)",
           "d_marg": marg, "d_marg_perp": margp,
           "d_marg_tail_beyond_R": {"m(t)<=": "avg_s/2 e^{-eta t} F0^3", "mp(t)<=": "avg_s/2 e^{-eta t} F1 F0^2",
                                    "F0": float(F0), "F1": float(F1)},
           "ns_small": {str(z): float(ns[z]) for z in [(0, 0, 0, 0), (1, 0, 0, 0), (1, 1, 0, 0), (2, 0, 0, 0)]},
           "time_s": time.time() - t0}
    print(json.dumps({k: v for k, v in out.items() if k not in ("d_marg", "d_marg_perp")}, indent=1))
    dump(out, f"skernel_N{N}.json")


if __name__ == "__main__":
    main()
