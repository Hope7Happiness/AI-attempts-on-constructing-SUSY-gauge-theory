"""W29. Columns of g = (d + p_B)^{-1} (free, Z^4): approximate inverse g~ from the antiperiodic torus N = 3 Nc (float,
no rigor needed), certified column moments of g~ and a certified bound on the residual E = (d + p_B) g~ - (source).
g = g~ - g E (blocked_involution_certified_constants.md, Lemma G1).
usage:
  gcol29.py solve  Nc col          (col = o0,o1,o2,o3 with o in {0,1}, or B)   -> tmp_cols/
  gcol29.py norms  Nc col          -> gnorm_Nc{Nc}_{col}.json, tmp_cols/n_*.npy
  gcol29.py resid  Nc col b        -> gres_Nc{Nc}_{col}_b{b}.json
  gcol29.py clean  Nc col
"""
from common29 import *

GAM = W24C.GAMMA
TMP = os.path.join(HERE, 'tmp_cols')
os.makedirs(TMP, exist_ok=True)
SK = None


def colname(col):
    return 'B' if col == 'B' else 'o' + ''.join(str(int(x)) for x in col.split(','))


def col_offset(col):
    return (0, 0, 0, 0) if col == 'B' else tuple(int(x) for x in col.split(','))


def outer4(f, N):
    return (f[0][:, None, None, None] * f[1][None, :, None, None] * f[2][None, None, :, None] * f[3][None, None, None, :])


def fd_lower(Nc, o):
    """FD = Nc whole cells per axis, cells k in [-(Nc-1)//2 .., ] around the cell of y; rel. coords t = x - y in
    [L, L + 3Nc - 1], L = 3 k_lo - 1 - o (k_lo chosen to maximize min distance)."""
    best = None
    for kl in range(-Nc + 1, 1):
        a = 3 * kl - 1 - o; b = 3 * (kl + Nc - 1) + 1 - o
        if a <= 0 <= b:
            d = min(-a, b)
            if best is None or d > best[0]:
                best = (d, a)
    return best[1]


# ------------------------------------------------------------------ float torus solve (lean Woodbury, W24 conventions)
def solve(Nc, col):
    N = 3 * Nc
    o = col_offset(col)
    p1 = 2 * np.pi * (np.arange(N) + 0.5) / N
    c1 = np.cos(p1); s1 = np.sin(p1)
    P = [None] * 4
    a = 3.0 - outer4([c1, np.ones(N), np.ones(N), np.ones(N)], N)
    for m in (1, 2, 3):
        f = [np.ones(N)] * 4; f = list(f); f[m] = c1; a -= outer4(f, N)
    S2 = np.zeros((N,) * 4)
    for m in range(4):
        f = [np.ones(N)] * 4; f = list(f); f[m] = s1 * s1; S2 += outer4(f, N)
    rho = np.sqrt(a * a + S2)
    q = 1.0 / (rho + a)                      # w_mu = sin p_mu / (rho + a), as w24_gcol.py:26 (rho + a > 0 on the antiperiodic grid)
    del a, S2, rho
    w = []
    for m in range(4):
        f = [np.ones(N)] * 4; f = list(f); f[m] = s1; w.append(outer4(f, N) * q)
    del q
    b1 = 1 + 2 * c1
    e1 = np.exp(-1j * p1)
    def vfine():
        return outer4([b1 * e1] * 4, N) / 81.0
    def csum(f):
        return f.reshape(3, Nc, 3, Nc, 3, Nc, 3, Nc).sum(axis=(0, 2, 4, 6))
    def cbroad(Fc):
        return np.broadcast_to(Fc[None, :, None, :, None, :, None, :], (3, Nc) * 4).reshape((N,) * 4)
    v2 = outer4([b1 * b1] * 4, N) / 6561.0
    ub = [csum(v2 * x) for x in w]
    del v2
    den = 4.0 + sum(x * x for x in ub)
    X0 = (Nc // 2,) * 4
    c0 = tuple(3 * X + 1 for X in X0)
    y = tuple(c + oo for c, oo in zip(c0, o))
    if col == 'B':
        ph = outer4([np.exp(-1j * p1 * x) for x in c0], N) * outer4([b1] * 4, N) / 9.0
    else:
        ph = outer4([np.exp(-1j * p1 * x) for x in y], N)
    tw1 = np.exp(1j * np.pi * np.arange(N) / N)
    L = [fd_lower(Nc, oo) for oo in o]
    idx = [np.mod(y[m] + L[m] + np.arange(N), N) for m in range(4)]
    name = colname(col)
    for sg in range(4):
        # D^{-1} f, f = ph e_sg ; component al: ph (delta - i sum_mu w_mu gamma_mu[al, sg])
        v = vfine()
        t = []
        for al in range(4):
            dfa = ph * (1.0 if al == sg else 0.0)
            for m in range(4):
                if GAM[m][al, sg] != 0:
                    dfa = dfa - 1j * GAM[m][al, sg] * w[m] * ph
            t.append(csum(np.conj(v) * dfa))
            del dfa
        tau = [2 * t[al] for al in range(4)]
        for m in range(4):
            for al in range(4):
                for be in range(4):
                    if GAM[m][al, be] != 0:
                        tau[al] = tau[al] + 1j * GAM[m][al, be] * ub[m] * t[be]
        tau = [x / den for x in tau]
        g = []
        for be in range(4):
            gb = -(v * cbroad(tau[be]))
            if be == sg:
                gb = gb + ph
            g.append(gb)
        del v
        for al in range(4):
            psi = g[al].copy()
            for m in range(4):
                for be in range(4):
                    if GAM[m][al, be] != 0:
                        psi -= 1j * GAM[m][al, be] * w[m] * g[be]
            pos = np.fft.ifftn(psi) * outer4([tw1] * 4, N)
            del psi
            fd = pos[np.ix_(*idx)]
            np.ascontiguousarray(fd, dtype=np.complex128).tofile(os.path.join(TMP, f"g_Nc{Nc}_{name}_s{sg}_a{al}.bin"))
            del pos, fd
        del g
    json.dump({"Nc": Nc, "N": N, "col": col, "y": y, "c0": c0, "L": L}, open(os.path.join(TMP, f"meta_Nc{Nc}_{name}.json"), 'w'))


def load_meta(Nc, col):
    return json.load(open(os.path.join(TMP, f"meta_Nc{Nc}_{colname(col)}.json")))


def comp_path(Nc, col, sg, al):
    return os.path.join(TMP, f"g_Nc{Nc}_{colname(col)}_s{sg}_a{al}.bin")


def load_comp(Nc, col, sg, al, mmap=False):
    """full component (raw complex128, C order, shape (N,)*4); plain file reads (no mmap: keeps RSS = what is held)."""
    N = 3 * Nc
    return np.fromfile(comp_path(Nc, col, sg, al), dtype=np.complex128).reshape((N,) * 4)


def load_slab(Nc, col, sg, al, i0):
    N = 3 * Nc
    with open(comp_path(Nc, col, sg, al), 'rb') as f:
        f.seek(i0 * N ** 3 * 16)
        return np.fromfile(f, dtype=np.complex128, count=N ** 3).reshape((N,) * 3)


# ------------------------------------------------------------------ certified spectral norms of 4x4 blocks
def norm_upper(Xr, Xi):
    """Xr, Xi: (n,4,4) exact doubles (X[al, sg]). Returns (bound >= ||X||_2, number of fallbacks)."""
    n = Xr.shape[0]
    # H = X^dag X, H_jk = sum_al conj(X_aj) X_ak
    Hre = [[None] * 4 for _ in range(4)]; Him = [[None] * 4 for _ in range(4)]
    def prod(a, b):
        p = a * b; return IA(dn(p), up(p))
    for j in range(4):
        for k in range(j, 4):
            re = None; im = None
            for al in range(4):
                tr = prod(Xr[:, al, j], Xr[:, al, k]) + prod(Xi[:, al, j], Xi[:, al, k])
                ti = prod(Xr[:, al, j], Xi[:, al, k]) - prod(Xi[:, al, j], Xr[:, al, k])
                re = tr if re is None else re + tr
                im = ti if im is None else im + ti
            Hre[j][k] = re; Him[j][k] = im
            Hre[k][j] = re; Him[k][j] = -im
    for j in range(4):
        Him[j][j] = IA(np.zeros(n))
    Hm = np.empty((n, 4, 4), complex)
    for j in range(4):
        for k in range(4):
            Hm[:, j, k] = Hre[j][k].mid() + 1j * Him[j][k].mid()
    lam = np.linalg.eigvalsh(Hm)[:, -1]
    mu = up(up(np.maximum(lam, 0.0) * (1 + 2.0 ** -30)) + 1e-300)
    M = [[CI(-Hre[j][k], -Him[j][k]) for k in range(4)] for j in range(4)]
    for j in range(4):
        M[j][j] = CI(IA(mu) - Hre[j][j], IA(np.zeros(n)))
    ok = np.ones(n, bool)
    # interval LDL^dag: pivots must be > 0
    for k in range(4):
        d = M[k][k].re
        ok &= d.lo > 0
        if k == 3:
            break
        dsafe = IA(np.where(ok, d.lo, 1.0), np.where(ok, d.hi, 1.0))
        dinv = dsafe.inv()
        for i in range(k + 1, 4):
            for j in range(k + 1, 4):
                # M_ij -= M_ik M_kj / d
                M[i][j] = M[i][j] - (M[i][k] * M[k][j]) * dinv
        for i in range(k + 1, 4):
            M[i][i] = CI(M[i][i].re, IA(np.zeros(n)))     # Hermitian: diagonal of Schur complement is real
    tr = Hre[0][0] + Hre[1][1] + Hre[2][2] + Hre[3][3]
    bnd = np.where(ok, up(np.sqrt(mu)), up(np.sqrt(tr.hi)))
    return bnd, int((~ok).sum())


def norms(Nc, col):
    meta = load_meta(Nc, col); N = meta["N"]
    nn = np.empty((N,) * 4)
    nfb = 0
    for i0 in range(N):
        Xr = np.empty((N ** 3, 4, 4)); Xi = np.empty((N ** 3, 4, 4))
        for sg in range(4):
            for al in range(4):
                blk = load_slab(Nc, col, sg, al, i0).ravel()
                Xr[:, al, sg] = blk.real; Xi[:, al, sg] = blk.imag
        b, f = norm_upper(Xr, Xi)
        nn[i0] = b.reshape((N,) * 3); nfb += f
    np.save(os.path.join(TMP, f"n_Nc{Nc}_{colname(col)}.npy"), nn)
    mom = moments(nn, meta, col)
    mom.update({"Nc": Nc, "N": N, "col": col, "fallbacks": nfb, "L": meta["L"]})
    dump(mom, f"gnorm_Nc{Nc}_{colname(col)}.json")
    print(json.dumps(mom, indent=1, default=float)[:3000])


def axis_weights(meta, col):
    """per axis: t = rel coord, |t|, offset o(x) of x = y + t, |o|, 3 P1(o) (integers)."""
    N = meta["N"]; o = col_offset(col)
    out = []
    for m in range(4):
        t = meta["L"][m] + np.arange(N)
        ox = np.mod(1 + o[m] + t, 3) - 1
        P3 = np.where(ox == 0, 2.0, 3.0)          # 3 P1(o)
        out.append(dict(t=t.astype(float), at=np.abs(t).astype(float), ox=ox, ao=np.abs(ox).astype(float), P3=P3))
    return out


def esum(nn, ws):
    v = np.einsum('abcd,a,b,c,d->', nn, *ws)
    return Fr(fup(F(v) * (1 + gam(nn.size + 8) + 16 * Fr(U))))


def moments(nn, meta, col):
    A = axis_weights(meta, col)
    one = np.ones(meta["N"])
    G0 = esum(nn, [one] * 4)
    Gnu = []
    for m in range(4):
        ws = [one] * 4; ws = list(ws); ws[m] = A[m]["at"]; Gnu.append(esum(nn, ws))
    # Pgp_R (x9 scaled: 9 * [1/2 sum_{mu<nu} P1 P1 + 1/2 sum_{mu!=nu} |t_mu| P1(o_nu)])
    pp = Fr(0)
    for m in range(4):
        for n in range(m + 1, 4):
            ws = [one] * 4; ws = list(ws); ws[m] = A[m]["P3"]; ws[n] = A[n]["P3"]; pp += esum(nn, ws)
    cr = Fr(0)
    for m in range(4):
        for n in range(4):
            if n != m:
                ws = [one] * 4; ws = list(ws); ws[m] = A[m]["at"]; ws[n] = A[n]["P3"]; cr += esum(nn, ws)
    Pgp_R = pp / 18 + cr / 6               # (1/2)(1/9) pp + (1/2)(1/3) cr
    # PBg_C = (1/9)[1/2 sum_{mu<nu} |o_mu||o_nu| + 1/2 sum_{mu!=nu} |o_mu| |t_nu|]
    so = Fr(0)
    for m in range(4):
        for n in range(m + 1, 4):
            ws = [one] * 4; ws = list(ws); ws[m] = A[m]["ao"]; ws[n] = A[n]["ao"]; so += esum(nn, ws)
    co = Fr(0)
    for m in range(4):
        for n in range(4):
            if n != m:
                ws = [one] * 4; ws = list(ws); ws[m] = A[m]["ao"]; ws[n] = A[n]["at"]; co += esum(nn, ws)
    PBg_C = (so + co) / 18
    out = {"G0": G0, "Gnu": Gnu, "Pgp_R": Pgp_R, "PBg_C": PBg_C}
    if col == 'B':
        cls = {}
        for oc in itertools.product((-1, 0, 1), repeat=4):
            ws = [(A[m]["ox"] == oc[m]).astype(float) for m in range(4)]
            cls[str(oc)] = esum(nn, ws)
        out["class_sums"] = cls
        out["R_class_max"] = max(cls.values())
    # mass near the FD boundary (diagnostic): sites with min distance to the FD boundary <= 3
    return out


# ------------------------------------------------------------------ certified residual on the big periodic torus
def dft_mats(NB, sign):
    """stacked real matrix of the 1D DFT e^{sign 2 pi i n j/NB} (sign=-1 forward, unnormalized; +1 inverse /NB)."""
    Fr_ = np.empty((NB, NB)); Fi_ = np.empty((NB, NB))
    for n in range(NB):
        for j in range(NB):
            x = 2 * mp.pi * ((n * j) % NB) / NB
            sc = mp.mpf(1) if sign < 0 else mp.mpf(1) / NB
            Fr_[n, j] = float(mp.cos(x) * sc); Fi_[n, j] = float(sign * mp.sin(x) * sc)
    M = np.zeros((2, NB, 2, NB))
    M[0, :, 0, :] = Fr_; M[0, :, 1, :] = -Fi_; M[1, :, 0, :] = Fi_; M[1, :, 1, :] = Fr_
    return M


def stage(M, Z, ax):
    """Z: real array (2, NB,NB,NB,NB) [re, im]; contract axis ax+1 with the complex matrix M (2,NB,2,NB)."""
    Y = np.tensordot(M, Z, axes=([2, 3], [0, ax + 1]))      # -> (2, NB, other 3 axes in order)
    Y = np.moveaxis(Y, 1, ax + 1)
    return np.ascontiguousarray(Y)


def cgam(NB):
    # per output real component: |err| <= gamma_{2NB}(1+u) sum_j (|Mr||Zr| + |Mi||Zi|) + u sum |M||Z| (entry rounding);
    # cg = 2 (gamma_{2NB}(1+u) + u): covers sqrt2 (l2 over re/im) and re+im (l1 of the complex modulus)
    return 2 * gam(2 * NB) * (1 + Fr(U)) + 2 * Fr(U)


def d_symbol(NB):
    """mid arrays dA = (1 + a/rho)/2, r = 1/(2 rho) on the periodic grid p = 2 pi n/NB (full grid), sin p mids, radii."""
    c, s = trig_table(NB)
    u1 = 1.0 - c
    sh = (NB,) * 3
    U1 = IA(u1.lo[:, None, None] * np.ones(sh), u1.hi[:, None, None] * np.ones(sh))
    U2 = IA(u1.lo[None, :, None] * np.ones(sh), u1.hi[None, :, None] * np.ones(sh))
    U3 = IA(u1.lo[None, None, :] * np.ones(sh), u1.hi[None, None, :] * np.ones(sh))
    e23 = U1 * U2 + U1 * U3 + U2 * U3; s123 = U1 + U2 + U3
    dA = np.empty((NB,) * 4); rr = np.empty((NB,) * 4); radA = 0.0; radr = 0.0
    for n0 in range(NB):
        u0 = IA(u1.lo[n0], u1.hi[n0])
        rho = (1.0 + 2.0 * (u0 * s123 + e23)).sqrt()
        a = u0 + s123 - 1.0
        A = 0.5 * (1.0 + a / rho); r = 0.5 / rho
        dA[n0] = A.mid(); rr[n0] = r.mid()
        radA = max(radA, float(A.rad_up().max())); radr = max(radr, float(r.rad_up().max()))
    smid = s.mid(); rads = float(s.rad_up().max())
    return dA, rr, smid, radA, radr, rads


def resid(Nc, col, b):
    global SK
    SK = json.load(open(os.path.join(HERE, 'skernel_N128.json')))
    meta = load_meta(Nc, col); N = meta["N"]; L = meta["L"]
    NB = N + 2 * b
    o = col_offset(col)
    t0 = time.time()
    Mf = dft_mats(NB, -1); Mi = dft_mats(NB, +1)
    dA, rr, smid, radA, radr, rads = d_symbol(NB)
    cg = cgam(NB)
    sq2 = Fr(1414214, 1000000)          # >= sqrt 2
    # |dS_true - dS_mid| <= rad_r + 0.5 rads + u 0.5 (+ |s|<=1, r<=1/2) ; entry error of dhat: radA (diag), radS (offdiag)
    radS = Fr(radr) + Fr(rads) / 2 + Fr(U)
    rad_d = Fr(radA) + 4 * radS
    dmax = Fr(fup(F(np.abs(dA).max()) + 4 * (F(np.abs(rr).max()) + radS) + Fr(radA)))   # >= max |dhat entry| row-sum
    acc = np.zeros((NB,) * 4)
    errsum = Fr(0)                          # sum over (al,sg) of sum_x |Delta_{al sg}(x)|
    # big-box index of rel coord t: j = t - (L - b)
    j0 = [b - L[m] for m in range(4)]       # index of y
    for sg in range(4):
        Gh = []; efwd = []
        for be in range(4):
            fd = np.asarray(load_comp(Nc, col, sg, be, mmap=False))
            Z = np.zeros((2,) + (NB,) * 4)
            Z[(0,) + (slice(b, b + N),) * 4] = fd.real; Z[(1,) + (slice(b, b + N),) * 4] = fd.imag
            del fd
            ef = Fr(0)                       # l2 bound of the forward error (momentum space)
            for ax in range(4):
                Mk = F(np.abs(Z[0]).max() + np.abs(Z[1]).max())       # >= max |Z|_1c
                Z = stage(Mf, Z, ax)
                # real entry error <= (gam_2NB(1+u)+u) NB Mk ; ||r_k||_2 <= sqrt(2 NB^4) * that <= NB^2 cg NB Mk (cg >= sqrt2 (gam(1+u)+u));
                # exact later stages have norm sqrt(NB) each
                ef = ef + Fr(fup(mp.sqrt(mp.mpf(NB) ** (3 - ax)))) * NB ** 2 * cg * NB * Mk
            Gh.append(Z); efwd.append(ef)
        gl2 = [Fr(fup(mp.sqrt(mpf_of(Fr(float(np.sum(Z * Z))) * (1 + gam(2 * NB ** 4 + 2)))))) for Z in Gh]
        for al in range(4):
            # out = dA G_al + i sum_mu sin_mu r gamma_mu[al,be] G_be
            Out = dA * Gh[al]
            el2 = Fr(fup(dmax)) * efwd[al] + rad_d * gl2[al]
            for m in range(4):
                for be in range(4):
                    gmb = GAM[m][al, be]
                    if gmb != 0:
                        shp = [1, 1, 1, 1]; shp[m] = NB
                        coef = rr * smid.reshape(shp)
                        # i * gmb * coef * (Gr + i Gi): gmb in {+-1, +-i}
                        cr_, ci_ = (1j * gmb).real, (1j * gmb).imag
                        Re = cr_ * Gh[be][0] - ci_ * Gh[be][1]; Im = cr_ * Gh[be][1] + ci_ * Gh[be][0]
                        Out[0] += coef * Re; Out[1] += coef * Im
                        del Re, Im, coef
                        el2 = el2 + dmax * efwd[be] + rad_d * gl2[be]
            # rounding of the products/sums in Out: <= 12 u (|dA||G| + sum |coef||G|) entrywise, l2 <= 12u dmax sum gl2
            el2 = el2 + 12 * Fr(U) * dmax * sum(gl2)
            # inverse transform
            einv = Fr(0)
            for ax in range(4):
                Mk = F(np.abs(Out[0]).max() + np.abs(Out[1]).max())
                if ax < 3:
                    einv = einv + Fr(fup(mp.mpf(NB) ** (2 - mp.mpf(3 - ax) / 2))) * cg * Mk
                    Out = stage(Mi, Out, ax)
                else:
                    S3 = F(np.sum(np.abs(Out[0])) + np.sum(np.abs(Out[1]))) * (1 + gam(2 * NB ** 4))
                    Out = stage(Mi, Out, ax)
            # Out = d^(NB) * g~ (component al, source sg), big-box index coords
            # + p g~ (cell averages over FD cells) - source
            fd = np.asarray(load_comp(Nc, col, sg, al, mmap=False))
            cm = fd.reshape(Nc, 3, Nc, 3, Nc, 3, Nc, 3).mean(axis=(1, 3, 5, 7))
            pg = np.broadcast_to(cm[:, None, :, None, :, None, :, None], (Nc, 3) * 4).reshape((N,) * 4)
            sl = (slice(b, b + N),) * 4
            Out[0][sl] += pg.real; Out[1][sl] += pg.imag
            perr = gam(200) * F(np.abs(fd).max()) * N ** 4      # p g~ rounding (81-term mean, re/im), summed over sites
            del fd, cm, pg
            if al == sg:
                if col == 'B':
                    cs = tuple(slice(j0[m] - 1, j0[m] + 2) for m in range(4))
                    Out[0][cs] -= 1.0 / 9.0
                    perr += 81 * Fr(U)
                else:
                    Out[0][tuple(j0)] -= 1.0
            # position-space additions: one rounding each, |.| <= u (|Out| + |pg| + 1): summed crude
            addr = Fr(U) * (F(np.sum(np.abs(Out[0])) + np.sum(np.abs(Out[1]))) * (1 + gam(2 * NB ** 4)) + 2 * N ** 4 + 81)
            acc += Out[0] ** 2 + Out[1] ** 2
            del Out
            # sum_x |Delta(x)| <= NB^2 (||delta_mom||_2 / NB^2 + einv) + cg S3 + perr + addr
            errsum += NB ** 2 * (el2 / NB ** 2 + einv) + cg * S3 + perr + addr
        del Gh
    # underflow (R1/R3 absolute terms): <= 2NB tiny per real stage output entry; l2 over 2NB^4 entries, propagation
    # <= NB^{3/2}, Cauchy-Schwarz to l1 NB^2: <= NB^10 tiny per stage; 8 stages x 16 (al, sg)
    errsum += 128 * Fr(NB) ** 10 * Fr(TINY)
    nE = np.sqrt(acc); del acc
    tidx = [np.arange(NB) - j0[m] for m in range(4)]          # rel coords of big-box indices
    one = np.ones(NB)
    def bsum(ws):
        v = np.einsum('abcd,a,b,c,d->', nE, *ws)
        return Fr(fup(F(v) * (1 + gam(NB ** 4 + 8) + 32 * Fr(U))))
    E1 = bsum([one] * 4)
    Ew = []
    for m in range(4):
        ws = [one] * 4; ws = list(ws); ws[m] = np.abs(tidx[m]).astype(float); Ew.append(bsum(ws))
    Wmax = [int(np.abs(tidx[m]).max()) for m in range(4)]
    # beyond-big-box + alias part: 2 sum_{z in FD} n(z) D_BB(z), D_BB(z) <= sum_mu Mout_mu(z_mu)
    nn = np.load(os.path.join(TMP, f"n_Nc{Nc}_{colname(col)}.npy"))
    eta = mp.mpf(SK["eta"][0]) / SK["eta"][1]; Rs = SK["R"]
    md = [mp.mpf(x) for x in SK["d_marg"]]; mdp = [mp.mpf(x) for x in SK["d_marg_perp"]]
    avg = mp.mpf(SK["avg_s"]); F0 = expsum_all(eta, 0); F1 = expsum_all(eta, 1)
    def mfun(u, kind):
        u = abs(u)
        if u <= Rs:
            return md[u] if kind == 0 else (u * md[u] if kind == 1 else mdp[u])
        base = avg / 2 * mp.e ** (-eta * u)
        return base * F0 ** 3 if kind == 0 else (u * base * F0 ** 3 if kind == 1 else base * F1 * F0 ** 2)
    def tailsum(lo_excl, kind, sign):
        """sum_{u >= lo_excl} m(u) (sign +1) ; closed form beyond Rs."""
        s = mp.mpf(0); u = lo_excl
        while u <= Rs + 1:
            s += mfun(u, kind); u += 1
        q = mp.e ** (-eta)
        u0 = max(lo_excl, Rs + 2)
        base = avg / 2 * q ** u0 / (1 - q)
        if kind == 0:
            s += base * F0 ** 3
        elif kind == 2:
            s += base * F1 * F0 ** 2
        else:
            s += avg / 2 * F0 ** 3 * (q ** u0 * (u0 * (1 - q) + q) / (1 - q) ** 2)
        return s
    BBlo = [L[m] - b for m in range(4)]; BBhi = [L[m] + N - 1 + b for m in range(4)]
    Mout = []; Moutw = []; Moutp = []
    for m in range(4):
        tt = L[m] + np.arange(N)
        a0 = []; a1 = []; a2 = []
        for t in tt:
            # u with t + u > BBhi  or  t + u < BBlo
            hi_ex = BBhi[m] - t + 1; lo_ex = t - BBlo[m] + 1     # u >= hi_ex  or  -u >= lo_ex
            a0.append(fup(tailsum(hi_ex, 0, 1) + tailsum(lo_ex, 0, 1)))
            a1.append(fup(tailsum(hi_ex, 1, 1) + tailsum(lo_ex, 1, 1)))
            a2.append(fup(tailsum(hi_ex, 2, 1) + tailsum(lo_ex, 2, 1)))
        Mout.append(np.array(a0)); Moutw.append(np.array(a1)); Moutp.append(np.array(a2))
    onen = np.ones(N)
    A = axis_weights(meta, col)
    def nsum(ws):
        v = np.einsum('abcd,a,b,c,d->', nn, *ws)
        return Fr(fup(F(v) * (1 + gam(nn.size + 8) + 32 * Fr(U))))
    D1 = Fr(0)
    for m in range(4):
        ws = [onen] * 4; ws = list(ws); ws[m] = Mout[m]; D1 += nsum(ws)
    out_alias_beyond = 2 * D1
    Dw = []
    for nu in range(4):
        # alias part (x in BB): weight <= Wmax_nu ; beyond part: sum_mu sum_z n(z)[|t_nu| Mout_mu + Mout_mu^(nu)]
        s = Wmax[nu] * D1
        for m in range(4):
            ws = [onen] * 4; ws = list(ws); ws[m] = Mout[m]
            if m != nu:
                ws[nu] = A[nu]["at"]
            else:
                ws[m] = Mout[m] * A[m]["at"]
            s += nsum(ws)
            ws = [onen] * 4; ws = list(ws); ws[m] = Moutw[m] if m == nu else Moutp[m]; s += nsum(ws)
        Dw.append(s)
    eps = E1 + errsum + out_alias_beyond
    eps_nu = [Ew[m] + Wmax[m] * errsum + Dw[m] for m in range(4)]
    out = {"Nc": Nc, "N": N, "NB": NB, "b": b, "col": col, "eps": eps, "eps_nu": eps_nu,
           "parts": {"sum_BB_||E||_F": E1, "float_err_sum": errsum, "alias+beyond": out_alias_beyond,
                     "weighted_BB": Ew, "weighted_alias+beyond": Dw},
           "radA": radA, "radr": radr, "rads": rads, "time_s": time.time() - t0}
    dump(out, f"gres_Nc{Nc}_{colname(col)}_b{b}.json")
    print(json.dumps(out, indent=1, default=float))


def clean(Nc, col):
    name = colname(col)
    for f in os.listdir(TMP):
        if f"_Nc{Nc}_{name}" in f and (f.endswith('.npy') or f.endswith('.bin')):
            os.remove(os.path.join(TMP, f))


if __name__ == "__main__":
    cmd, Nc, col = sys.argv[1], int(sys.argv[2]), sys.argv[3]
    if cmd == 'solve':
        solve(Nc, col)
    elif cmd == 'norms':
        norms(Nc, col)
    elif cmd == 'resid':
        resid(Nc, col, int(sys.argv[4]))
    elif cmd == 'clean':
        clean(Nc, col)
