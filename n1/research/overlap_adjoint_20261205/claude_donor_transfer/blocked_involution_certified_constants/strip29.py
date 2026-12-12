"""W29. Interval box covering of the polystrip {x + i eta (1,1,1,1): x in [-pi,pi]^4} for the free symbol.
Per box: hs >= ||a + i gamma.S|| (S = sin p, a = -1 + sum u, u = 1 - cos p), m_lo <= Re rho^2, i_lo <= |Im rho^2|,
r2lo <= |rho^2|, rho^2 = 1 + 2 sum_{mu<nu} u_mu u_nu.  Boxes: grid K per axis, sorted indices with multiplicity
(permutation symmetry), refined (2^4 children) while Re rho^2 lower bound <= target.
usage: strip29.py eta_num eta_den K [min_m]
"""
import sys
from common29 import *


def cs_level(K):
    """exact enclosures of cos, sin at grid points x_j = -pi + 2 pi j/K, j = 0..K."""
    c, s = trig_table(K)
    idx = [(j - K // 2) % K for j in range(K + 1)]
    return IA(c.lo[idx], c.hi[idx]), IA(s.lo[idx], s.hi[idx])


def eval_boxes(J, K, tabs, ch, sh):
    """J: int array (nb,4) of box indices at grid K (box = [x_j, x_{j+1}] per axis)."""
    cK, sK = tabs[K]
    u = []; S = []
    for m in range(4):
        j = J[:, m]
        cx = IA(np.minimum(cK.lo[j], cK.lo[j + 1]), np.maximum(cK.hi[j], cK.hi[j + 1]))   # cos monotone on grid cells (K%4==0)
        sx = IA(np.minimum(sK.lo[j], sK.lo[j + 1]), np.maximum(sK.hi[j], sK.hi[j + 1]))
        # cos(x+i e) = cos x ch - i sin x sh ; sin(x+i e) = sin x ch + i cos x sh
        u.append(CI(1.0 - cx * ch, sx * sh))
        S.append(CI(sx * ch, cx * sh))
    e = None
    for m in range(4):
        for n in range(m + 1, 4):
            t = u[m] * u[n]; e = t if e is None else e + t
    r2 = 1.0 + 2.0 * e
    a = u[0] + u[1] + u[2] + u[3] - 1.0
    reS = up(np.sqrt(up(sum(up(x.re.mag() ** 2) for x in S))))
    imS = up(np.sqrt(up(sum(up(x.im.mag() ** 2) for x in S))))
    hs = up(up(a.absup() + reS) + imS)
    m_lo = r2.re.lo
    i_lo = r2.im.mig()
    r2lo = dn(np.sqrt(np.maximum(dn(dn(np.maximum(m_lo, 0.0) ** 2) + dn(i_lo ** 2)), 0.0)))
    r2lo = np.where(np.maximum(m_lo, 0.0) > 0, np.maximum(r2lo, dn(m_lo)), r2lo)
    return hs, m_lo, i_lo, r2lo


def mult_of(J):
    from math import factorial
    out = np.empty(len(J), dtype=np.int64)
    for k, row in enumerate(J):
        _, cnt = np.unique(row, return_counts=True)
        m = 24
        for c in cnt:
            m //= factorial(c)
        out[k] = m
    return out


def main():
    en, ed, K = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3])
    min_m = float(sys.argv[4]) if len(sys.argv) > 4 else 0.0
    assert K % 4 == 0
    eta = mp.mpf(en) / ed
    ch = thin(mp.cosh(eta)); sh = thin(mp.sinh(eta))
    t0 = time.time()
    J = np.array([j for j in itertools.combinations_with_replacement(range(K), 4)], dtype=np.int64)
    W = mult_of(J).astype(float)          # weight in units of (box volume at level 0) = (2pi/K)^4
    level = np.zeros(len(J), dtype=np.int64)
    tabs = {}
    rows = []
    nref = 0
    lev = 0
    Kc = K
    while len(J):
        if Kc not in tabs:
            tabs[Kc] = cs_level(Kc)
        hs, m_lo, i_lo, r2lo = eval_boxes(J, Kc, tabs, ch, sh)
        bad = m_lo <= min_m
        good = ~bad
        rows.append(np.stack([W[good] / 16.0 ** lev, hs[good], m_lo[good], i_lo[good], r2lo[good],
                              np.full(good.sum(), float(lev))], 1))
        if bad.any():
            if lev >= 4:
                raise RuntimeError("refinement depth exceeded; boxes with Re rho^2 <= %g remain" % min_m)
            Jb = J[bad]; Wb = W[bad]
            ch_ = np.array(list(itertools.product((0, 1), repeat=4)))
            J = (2 * Jb[:, None, :] + ch_[None, :, :]).reshape(-1, 4)
            W = np.repeat(Wb, 16)
            nref += bad.sum(); lev += 1; Kc = 2 * Kc
        else:
            J = np.zeros((0, 4), dtype=np.int64)
    T = np.concatenate(rows)
    wsum = T[:, 0].sum()
    assert abs(wsum - K ** 4) < 1e-6 * K ** 4, wsum
    out = {"eta": [en, ed], "K": K, "boxes": int(len(T)), "refined": int(nref), "max_level": lev,
           "min_Re_rho2_lo": float(T[:, 2].min()), "min_absrho2_lo": float(T[:, 4].min()),
           "max_hs": float(T[:, 1].max()), "weight_check": float(wsum / K ** 4), "time_s": time.time() - t0}
    np.save(os.path.join(HERE, f"strip_{en}_{ed}_K{K}.npy"), T)
    # analyticity on the diagonal tube {x + i tau (1,1,1,1): 0 <= tau <= eta} (needed for the contour shift):
    # Re rho^2 > 0 there, with cosh tau in [1, cosh eta], sinh tau in [0, sinh eta] as independent intervals.
    cht = IA(1.0, ch.hi); sht = IA(0.0, sh.hi)
    Jt = np.array([j for j in itertools.combinations_with_replacement(range(K), 4)], dtype=np.int64)
    Kt = K; levt = 0; tube_min = np.inf
    ch_ = np.array(list(itertools.product((0, 1), repeat=4)))
    while len(Jt):
        if Kt not in tabs:
            tabs[Kt] = cs_level(Kt)
        _, mt, _, _ = eval_boxes(Jt, Kt, tabs, cht, sht)
        bad = mt <= 0
        if (~bad).any():
            tube_min = min(tube_min, float(mt[~bad].min()))
        if bad.any():
            if levt >= 3:
                raise RuntimeError("tube check: Re rho^2 lower bound <= 0 after 3 refinements")
            Jt = (2 * Jt[bad][:, None, :] + ch_[None, :, :]).reshape(-1, 4); Kt *= 2; levt += 1
        else:
            Jt = np.zeros((0, 4), dtype=np.int64)
    out["tube_min_Re_rho2_lo"] = tube_min
    out["tube_refinement_levels"] = levt
    # averages (normalized measure: weight/K^4, exact); terms rounded upward per op; float sum of n terms: (1 + gamma_n)
    w = T[:, 0] / K ** 4
    terms = up(up(w * T[:, 1]) / dn(np.sqrt(T[:, 4])))
    out["avg_s_upper"] = fup(F(np.sum(terms)) * (1 + gam(len(terms))))
    out["sup_s_upper"] = float(up(T[:, 1] / dn(np.sqrt(T[:, 4]))).max())
    print(json.dumps(out, indent=1))
    dump(out, f"strip_{en}_{ed}_K{K}.json")


if __name__ == "__main__":
    main()
