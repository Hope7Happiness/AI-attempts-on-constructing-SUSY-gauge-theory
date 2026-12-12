"""W26 rigorous tube bound (interval arithmetic) for eps_b, b=3^k>=9.
M(eta) >= sup{ ||eps_b(p)|| : Re p in [-pi,pi]^4, |Im p_nu|<=eta }, uniform over
  case 'b9'  : b=9 (eps=1/9 exactly), far aliases 2<=|n|_inf<=4 (complete, no tail);
  case 'b27' : all b=3^k>=27 (eps in [0,1/27]), far aliases 2<=|n|_inf<=Ke explicit + analytic tail |n|_inf>Ke.
Near aliases n in {-1,0,1}^4\\0 and the l=0 pieces are enclosed by complex interval arithmetic
(W11 library w26_ivl_w11.py = scratchpad/w11/ivl.py, unmodified); far aliases by Lemma B/G norm bounds.
Bound per box: ||eps|| <= n(alpha_V,beta_V) + 2 sqrt2 bth rf nu^2/(1-sqrt2 bth rf nu), nu=(|Sig|+bth n(N))/|f|.
usage: python3 -I w26_cert.py case eta G [Ke] [maxdepth] [target]"""
import sys, os, json, time, math, itertools
from fractions import Fraction
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from w26_ivl_w11 import R, C, rsin, rcos, rsinh, rcosh, csin, ccos, dn, up, normbound
INF = np.inf
PI = R(np.pi, up(np.pi))
TWOPI = R(2*np.pi, up(2*np.pi))
SQ2 = R(dn(np.sqrt(2.)), up(np.sqrt(2.)))
def rq(fr):  # enclosure of a rational
    f = float(fr); return R(dn(f), up(f))
def rmin(a, b): return R(np.minimum(a.l, b.l), np.minimum(a.u, b.u))
def rmax(a, b): return R(np.maximum(a.l, b.l), np.maximum(a.u, b.u))
def mag(a): return np.maximum(np.abs(a.l), np.abs(a.u))
def cabs_up(z): return up(np.sqrt(up(np.maximum(z.re.sqr().u + z.im.sqr().u, 0))))
def cabs_lo(z):
    v = z.abs2().l; return np.where(v > 0, dn(np.sqrt(np.maximum(v, 0))), 0.)
def nvec_up(zs):  # n(z)=|Re z|+|Im z| upper, zs list of C
    re = up(np.sqrt(up(sum(mag(z.re)**2 for z in zs)*(1+1e-15))))
    im = up(np.sqrt(up(sum(mag(z.im)**2 for z in zs)*(1+1e-15))))
    return up((re+im)*(1+1e-15))
def sum_up(a, axes):
    n = 1
    for ax in axes: n *= a.shape[ax]
    return up(a.sum(axis=axes)*(1+(n+2)*2.3e-16))
# ---------------- complex sinc, forward-mode AD ----------------
ICF = [Fraction((-1)**k, math.factorial(2*k+1)) for k in range(40)]
class CD:
    """value enclosure v (C) and holomorphic derivatives d[0..3] (C) w.r.t. p_0..p_3, enclosed over a box."""
    __slots__ = ('v', 'd')
    def __init__(s, v, d): s.v = v; s.d = d
    def __add__(a, b):
        if isinstance(b, CD): return CD(a.v+b.v, [x+y for x, y in zip(a.d, b.d)])
        return CD(a.v+b, a.d)
    __radd__ = __add__
    def __sub__(a, b):
        if isinstance(b, CD): return CD(a.v-b.v, [x-y for x, y in zip(a.d, b.d)])
        return CD(a.v-b, a.d)
    def __rsub__(a, b): return CD(b-a.v, [-x for x in a.d])
    def __neg__(a): return CD(-a.v, [-x for x in a.d])
    def __mul__(a, b):
        if isinstance(b, CD): return CD(a.v*b.v, [a.v*y+x*b.v for x, y in zip(a.d, b.d)])
        return CD(a.v*b, [x*b for x in a.d])
    __rmul__ = __mul__
    def sqr(a): return CD(a.v.sqr(), [(a.v*x)*2. for x in a.d])
    def inv(a):
        iv = a.v.inv(); m = -(iv.sqr()); return CD(iv, [x*m for x in a.d])
    def __truediv__(a, b):
        if isinstance(b, CD): return a*b.inv()
        return a*b.inv()
    def sqrt(a):
        s = a.v.sqrt(); h = (s*2.).inv(); return CD(s, [x*h for x in a.d])
def SIN(w):
    if isinstance(w, CD):
        c = ccos(w.v); return CD(csin(w.v), [x*c for x in w.d])
    return csin(w)
def disk(r): return C(R(-r, r), R(-r, r))
def csinc_ser(w, m):
    """sinc(w)=sum_{k<=m}(-1)^k w^{2k}/(2k+1)! + remainder; derivative remainder |w|^{2m+1}/(2m+2)!/(1-q')."""
    z = w.sqr()
    s = z*rq(ICF[m])+C(rq(ICF[m-1]))
    for k in range(m-2, -1, -1):
        s = s*z+C(rq(ICF[k]))
    wv = w.v if isinstance(w, CD) else w
    a2 = R(wv.abs2().u)
    q = a2*rq(Fraction(1, (2*m+4)*(2*m+5))); q2 = a2*rq(Fraction(1, (2*m+3)*(2*m+4)))
    pw = a2
    for _ in range(m): pw = pw*a2                      # |w|^{2m+2}
    r = np.where(q.u < 1, (pw*rq(Fraction(1, math.factorial(2*m+3)))/(1-q)).u, INF)
    if not isinstance(w, CD): return s+disk(r)
    a1 = R(cabs_up(wv)); pw1 = a1
    for _ in range(m): pw1 = pw1*a2                    # |w|^{2m+1}
    r1 = np.where(q2.u < 1, (pw1*rq(Fraction(1, math.factorial(2*m+2)))/(1-q2)).u, INF)
    return CD(s.v+disk(r), [x+disk(r1)*y for x, y in zip(s.d, w.d)])
def csinc_div(w): return SIN(w)/w
# ---------------- far aliases: Lemma B, Lemma G, tail ----------------
def far_bound(XIl, XIh, eta, case, Ke):
    """XIl,XIh (nc,4) cell in xi=x/pi in [0,1]. Returns rho_far upper (nc,), min gamma, min hmin."""
    eg = Fraction(1, 9) if case == 'b9' else Fraction(1, 27)
    bmin = 9 if case == 'b9' else 27
    Ke = 4 if case == 'b9' else Ke
    nc = len(XIl)
    n = np.arange(-Ke, Ke+1); na = np.abs(n); K1 = len(n)
    et = R(eta)
    ch = rcosh(et*0.5)                       # |beta_b| <= cosh(eta/2)
    shh = rsinh(et*0.5)
    xl = XIl[:, :, None]; xh = XIh[:, :, None]
    Dl = np.where(n > 0, dn(2*n+xl), np.where(n < 0, dn(2*na-xh), xl*np.ones_like(n)))
    Dh = np.where(n > 0, up(2*n+xh), np.where(n < 0, up(2*na-xl), xh*np.ones_like(n)))
    epn = np.array([float(min(eg, Fraction(1, 2*k+1))) for k in na])
    epn = up(epn)
    arg = (R(epn)*PI*R(Dh)*0.5).u
    sinc_lo = np.where(arg > 0, (rsin(R(arg))/R(np.where(arg > 0, arg, 1.))).l, 1.)
    H = ((PI*0.5)*R(Dl)*R(sinc_lo)).l
    sx = rsin(PI*R(xh)*0.5)                  # sin(x_hi/2), x_hi<=pi
    S = (sx.sqr()+shh.sqr()).sqrt().u
    SoH = np.where(H > 0, (R(S)/R(np.where(H > 0, H, 1.))).u, INF)
    B = np.minimum(ch.u, SoH)                # (nc,4,K1)
    B2 = up(B*B)
    W = B2[:, 0, :, None, None, None]*B2[:, 1, None, :, None, None]
    W = up(W)*B2[:, 2, None, None, :, None]; W = up(W)*B2[:, 3, None, None, None, :]; W = up(W)
    Dl4 = [Dl[:, i] for i in range(4)]; Dh4 = [Dh[:, i] for i in range(4)]
    sh4 = lambda f, i: f[(slice(None),)+tuple(slice(None) if j == i else None for j in range(4))]
    Llo2 = sum(sh4(dn(d*d), i) for i, d in enumerate(Dl4)); Llo = dn(np.sqrt(np.maximum(dn(Llo2*(1-1e-15)), 0.)))
    Lhi2 = sum(sh4(up(d*d), i) for i, d in enumerate(Dh4)); Lhi = up(np.sqrt(up(Lhi2*(1+1e-15))))
    Dmax = np.maximum(np.maximum(sh4(Dh4[0], 0), sh4(Dh4[1], 1)), np.maximum(sh4(Dh4[2], 2), sh4(Dh4[3], 3)))
    ninf = np.maximum(np.maximum(na[:, None, None, None], na[None, :, None, None]),
                      np.maximum(na[None, None, :, None], na[None, None, None, :]))
    epsmax = up(np.array([float(min(eg, Fraction(1, 2*k+1))) for k in range(Ke+1)]))[ninf][None]
    nearm = np.zeros((K1,)*4, bool); nearm[(Ke, Ke, Ke, Ke)] = True
    for l in NEAR:
        if max(abs(v) for v in l) <= Ke: nearm[tuple(v+Ke for v in l)] = True
    mask = (~nearm)[None]                                # far set: complement of NEAR and 0
    E = R(epsmax)
    d = E*et; chd = rcosh(d); c = chd-1.; sh = rsinh(d)
    tinf = rmin(PI, E*PI*R(Dmax))
    us = rmax(R(dn(2/np.pi**2*(1-1e-15))), 0.5-tinf.sqr()*rq(Fraction(1, 24)))
    lam = et/(PI*R(np.where(Llo > 0, Llo, 1.)))
    t2 = rmin(TWOPI, E*PI*R(Lhi))
    gam = 1.-6.*(c*chd)-6.*sh.sqr()-2.*(chd*lam.sqr())/us
    kap = 2.+4.*(lam.sqr()*chd.sqr())/us
    Crho = kap.sqrt()/(gam*us.sqrt()*PI)
    hmin = 1.-(6.*(c*chd)+6.*sh.sqr())*rmin(R(8.), t2.sqr()*0.5)
    term = (Crho*R(W)/R(np.where(Llo > 0, Llo, 1.))).u
    term = np.where(mask, term, 0.)
    rho = sum_up(term, (1, 2, 3, 4))
    gmin = np.where(mask, gam.l, INF).min(); hmn = np.where(mask, hmin.l, INF).min()
    if case == 'b27':
        # tail |n|_inf>Ke: union over nu0 with |n_nu0|>Ke, L>=D_nu0>=2Ke+1, H>=D
        epT = float(min(eg, Fraction(1, 2*Ke+3))); ET = R(dn(epT), up(epT))
        dT = ET*et; chT = rcosh(dT); cT = chT-1.; shT = rsinh(dT)
        usT = R(dn(2/np.pi**2*(1-1e-15)))
        lamT = et/(PI*R(2*Ke+1.))
        gT = 1.-6.*(cT*chT)-6.*shT.sqr()-2.*(chT*lamT.sqr())/usT
        kT = 2.+4.*(lamT.sqr()*chT.sqr())/usT
        CT = (kT.sqrt()/(gT*usT.sqrt()*PI)).u
        hT = (1.-(6.*(cT*chT)+6.*shT.sqr())*8.).l
        gmin = min(gmin, gT.l); hmn = min(hmn, hT)
        Z = sum_up(B2, (2,)) + up(S*S)[:, :, 0]/(2*Ke-1)*(1+1e-15)          # (nc,4)
        T1 = up(S*S)[:, :, 0]/(2*(2*Ke-1)**2)*(1+1e-15)
        tail = 0.
        for nu0 in range(4):
            pr = T1[:, nu0]
            for mu in range(4):
                if mu != nu0: pr = up(pr*Z[:, mu])
            tail = up(tail+pr)
        rho = up(rho+up(tail*CT))
    return rho, float(gmin), float(hmn)
def far_bound_chunked(XIl, XIh, eta, case, Ke, ch=8):
    out = np.empty(len(XIl)); g = INF; h = INF
    for i in range(0, len(XIl), ch):
        r, g1, h1 = far_bound(XIl[i:i+ch], XIh[i:i+ch], eta, case, Ke)
        out[i:i+ch] = r; g = min(g, g1); h = min(h, h1)
    return out, g, h
# ---------------- l=0 and near aliases: interval enclosure, centered form ----------------
EXTRA = (1, -2, 2)
NEAR = [l for l in itertools.product((-1, 0), repeat=4) if any(l)]+[tuple(m if k == nu else 0 for k in range(4)) for nu in range(4) for m in EXTRA]
NEARSET = set(NEAR)
SHIFTS = sorted(set(v for l in NEAR for v in l)-{0})
def symbol(p, eps, bth):
    """generic (C or CD). returns Sig, f, alpha, beta[4], N[4], ok-terms list of (C to check Re>0) and (C to check !=0)."""
    e2 = eps.sqr(); e4 = e2.sqr()
    sP = [csinc_ser(pm*eps, 12) for pm in p]
    P = [p[m]*sP[m] for m in range(4)]
    Sig = P[0].sqr()+P[1].sqr()+P[2].sqr()+P[3].sqr()
    sh0 = [csinc_ser((pm*eps)*0.5, 10) for pm in p]
    b0 = [csinc_ser(pm*0.5, 16)/sh0[m] for m, pm in enumerate(p)]
    w0 = b0[0].sqr()*b0[1].sqr()*b0[2].sqr()*b0[3].sqr()
    uh0 = [(p[m].sqr()*0.5)*sh0[m].sqr() for m in range(4)]
    u0 = [x*e2 for x in uh0]
    U0 = u0[0]+u0[1]+u0[2]+u0[3]
    e0 = None
    for i in range(4):
        for j in range(i+1, 4):
            t = u0[i]*u0[j]; e0 = t if e0 is None else e0+t
    h0 = e0*2.+1.
    repos = [h0]; nonzero = []
    a = w0*(h0.sqrt()-U0+1.)
    piece = []
    for m in range(4):
        d = {0: (b0[m], uh0[m], P[m])}
        for s in SHIFTS:
            q = p[m]+TWOPI*float(s)
            hq = q*0.5
            se2 = csinc_ser(hq*eps, 10)
            d[s] = (csinc_div(hq)/se2, (q.sqr()*0.5)*se2.sqr(), q*csinc_ser(q*eps, 12))
        piece.append(d)
    rho = [None]*4
    for l in NEAR:
        pc = [piece[m][l[m]] for m in range(4)]
        w = pc[0][0].sqr()*pc[1][0].sqr()*pc[2][0].sqr()*pc[3][0].sqr()
        Uh = pc[0][1]+pc[1][1]+pc[2][1]+pc[3][1]
        eh = None
        for i in range(4):
            for j in range(i+1, 4):
                t = pc[i][1]*pc[j][1]; eh = t if eh is None else eh+t
        eh = eh*2.
        hh = eh*e4+1.; repos.append(hh)
        den = Uh+(eh*e2)/(hh.sqrt()+1.); nonzero.append(den)
        fac = w/den
        for m in range(4):
            t = fac*pc[m][2]; rho[m] = t if rho[m] is None else rho[m]+t
    Pr = P[0]*rho[0]+P[1]*rho[1]+P[2]*rho[2]+P[3]*rho[3]
    rr = rho[0].sqr()+rho[1].sqr()+rho[2].sqr()+rho[3].sqr()
    Nt = a.sqr()+(a*Pr)*2.+Sig*rr
    N = [a*P[m]+Sig*rho[m] for m in range(4)]
    bth2 = bth.sqr()
    f = Sig+Nt*bth2; nonzero.append(f)
    fi = f.inv()
    al = (Sig-Nt*bth2)*fi
    be = [(N[m]*(bth*2.))*fi for m in range(4)]
    return Sig, f, al, be, N, repos, nonzero, Nt
def cmeet(a, b):
    return C(R(np.maximum(a.re.l, b.re.l), np.minimum(a.re.u, b.re.u)), R(np.maximum(a.im.l, b.im.l), np.minimum(a.im.u, b.im.u)))
def consts(case):
    if case == 'b9': return rq(Fraction(1, 9)), rq(Fraction(18, 10))
    return R(0., up(1/27)), R(dn(54/28), 2.)
def holo_check(XIl, XIh, eta, rf, case, Yl=None, Yu=None):
    """naive interval check on x-box x y-box (default [-eta,eta]^4): Re h>0 (all square roots), den!=0, f!=0, q=sqrt2 bth rf nu<1."""
    eps, bth = consts(case)
    nb = len(XIl)
    if Yl is None: Yl = np.full((nb, 4), -eta); Yu = np.full((nb, 4), eta)
    p = [C(PI*R(XIl[:, m], XIh[:, m]), R(Yl[:, m], Yu[:, m])) for m in range(4)]
    Sig, f, al, be, N, rp, nz, _ = symbol(p, eps, bth)
    ok = np.ones(nb, bool)
    for h in rp: ok &= h.re.l > 0
    for z in nz: ok &= z.abs2().l > 0
    fa = cabs_lo(f); ok &= fa > 0
    nu = ((R(cabs_up(Sig))+bth*R(nvec_up(N)))/R(np.where(fa > 0, fa, 1.))).u
    q = (SQ2*bth*R(rf)*R(nu)).u
    ok &= q < 1
    return ok, q
def bound_sigma(XIl, XIh, eta, sig, rf, case):
    """on x-box + i eta sig (sig in {+-1}^4): upper bound of |c_V|_2 + 2 sqrt2 bth rf nu^2/(1-q). Centered form."""
    eps, bth = consts(case)
    nb = len(XIl)
    xb = [PI*R(XIl[:, m], XIh[:, m]) for m in range(4)]
    xc = [PI*R(0.5*(XIl[:, m]+XIh[:, m])) for m in range(4)]
    yv = [R(np.full(nb, eta*sig[m])) for m in range(4)]
    one = C(R(np.ones(nb))); zero = C(R(np.zeros(nb)))
    pb = [CD(C(xb[m], yv[m]), [one if k == m else zero for k in range(4)]) for m in range(4)]
    pcen = [C(xc[m], yv[m]) for m in range(4)]
    delta = [C(xb[m]-xc[m]) for m in range(4)]
    Sb, fb, alb, beb, Nb, rp, nz, Ntb = symbol(pb, eps, bth)
    ok = np.ones(nb, bool)
    for h in rp: ok &= h.v.re.l > 0
    for z in nz: ok &= z.v.abs2().l > 0
    Sc, fc, alc, bec, Nc, _, _, Ntc = symbol(pcen, eps, bth)
    def enc(qb, qc):
        t = qc
        for k in range(4): t = t+qb.d[k]*delta[k]
        return cmeet(qb.v, t)
    Se = enc(Sb, Sc); fe = enc(fb, fc); ale = enc(alb, alc)
    bee = [enc(beb[m], bec[m]) for m in range(4)]; Ne = [enc(Nb[m], Nc[m]) for m in range(4)]
    # second form via v=bth N/Sig (no cancellation in alpha'); valid where Sig(box)!=0; met with the f-form
    sok = Sb.v.abs2().l > 0
    def vform(S, Nn):
        v = [(Nn[m]*bth)/S for m in range(4)]
        dd = (v[0].sqr()+v[1].sqr()+v[2].sqr()+v[3].sqr()+1.).inv()
        return dd*2.-1., [(v[m]*dd)*2. for m in range(4)]
    alv_b, bev_b = vform(Sb, Nb); alv_c, bev_c = vform(Sc, Nc)
    def fin(z):
        bad = ~(np.isfinite(z.re.l) & np.isfinite(z.re.u) & np.isfinite(z.im.l) & np.isfinite(z.im.u)) | ~sok
        return C(R(np.where(bad, -INF, z.re.l), np.where(bad, INF, z.re.u)), R(np.where(bad, -INF, z.im.l), np.where(bad, INF, z.im.u)))
    ale = cmeet(ale, fin(enc(alv_b, alv_c)))
    bee = [cmeet(bee[m], fin(enc(bev_b[m], bev_c[m]))) for m in range(4)]
    c2 = up(np.sqrt(up(sum(up(mag(z.re)**2+mag(z.im)**2) for z in [ale]+bee)*(1+1e-14))))
    Im = up(np.sqrt(up(sum(up(mag(z.im)**2) for z in [ale]+bee)*(1+1e-14))))     # |Im c_V|_2
    c2 = np.minimum(c2, up(np.sqrt(up((1.+up(2.*up(Im*Im)))*(1+1e-15)))))      # alpha_V^2+beta_V.beta_V=1 => |c_V|^2=1+2|Im c_V|^2
    fa = cabs_lo(fe); ok &= fa > 0
    nu = ((R(cabs_up(Se))+bth*R(nvec_up(Ne)))/R(np.where(fa > 0, fa, 1.))).u
    q = (SQ2*bth*R(rf)*R(nu)).u
    ok &= q < 1
    corr = np.where(q < 1, ((2.*SQ2*bth*R(rf)*R(nu).sqr())/(1.-R(np.where(q < 1, q, 0.)))).u, INF)
    ImF = up((Im+corr)*(1+1e-15))
    M2 = up(np.sqrt(up((1.+up(2.*up(ImF*ImF)))*(1+1e-15))))                    # alpha^2+beta.beta=1 for eps as well
    M = np.where(ok, np.minimum(up((c2+corr)*(1+1e-15)), M2), INF)
    return M, dict(c2=c2, nu=nu, q=q, Im=Im)
SIGMAS = [s for s in itertools.product((1., -1.), repeat=4) if s[0] == 1.]   # global sign removed (conjugation)
# ---------------- driver ----------------
def bisect(XIl, XIh):
    k = (XIh-XIl).argmax(1); r = np.arange(len(XIl)); mid = 0.5*(XIl[r, k]+XIh[r, k])
    a1, b1 = XIl.copy(), XIh.copy(); b1[r, k] = mid
    a2, b2 = XIl.copy(), XIh.copy(); a2[r, k] = mid
    return np.concatenate([a1, a2]), np.concatenate([b1, b2])
def run(case, eta, G, Ke, maxdepth, target, budget=2048, log_every=1):
    """holo phase on x-cells x [-eta,eta]^4 (bisect failures, far bound recomputed);
    bound phase on x-cells x {eta*sigma}: far bound inherited from the level-0 cell (children are subsets)."""
    t0 = time.time(); log = []
    cells = np.array(list(itertools.combinations_with_replacement(range(G), 4)), float)
    XIl = cells/G; XIh = (cells+1)/G
    stats = dict(gmin=INF, hmin=INF)
    def far(a, b):
        out = np.empty(len(a))
        for i in range(0, len(a), budget):
            rf, g, h = far_bound_chunked(a[i:i+budget], b[i:i+budget], eta, case, Ke)
            out[i:i+budget] = rf; stats['gmin'] = min(stats['gmin'], g); stats['hmin'] = min(stats['hmin'], h)
        return out
    RF0 = far(XIl, XIh)
    # ---- holo phase: 8-dim boxes (x-box, y-box), bisect longest edge (x edge measured as pi*dxi); far bound inherited
    a, b, rf = XIl, XIh, RF0; ya = np.full((len(a), 4), -eta); yb = np.full((len(a), 4), eta); depth = 0; qmax = 0.; nH = 0
    while True:
        ok = np.empty(len(a), bool); q = np.empty(len(a))
        for i in range(0, len(a), budget):
            sl = slice(i, i+budget)
            o, qq = holo_check(a[sl], b[sl], eta, rf[sl], case, ya[sl], yb[sl]); ok[sl] = o; q[sl] = qq
        if ok.any(): qmax = max(qmax, float(q[ok].max()))
        nH += int(ok.sum())
        log.append(dict(phase='holo', depth=depth, boxes=int(len(a)), accepted=int(ok.sum()), qmax=qmax, t=round(time.time()-t0, 1)))
        print(json.dumps(log[-1]), flush=True)
        if ok.all() or depth == maxdepth: break
        a, b, ya, yb, rf = a[~ok], b[~ok], ya[~ok], yb[~ok], rf[~ok]
        Wd = np.concatenate([(b-a)*np.pi, yb-ya], 1); k = Wd.argmax(1); r = np.arange(len(a))
        A1, B1, Y1, Z1 = a.copy(), b.copy(), ya.copy(), yb.copy(); A2, B2, Y2, Z2 = a.copy(), b.copy(), ya.copy(), yb.copy()
        sx = k < 4; rx = r[sx]; kx = k[sx]; mid = 0.5*(a[rx, kx]+b[rx, kx]); B1[rx, kx] = mid; A2[rx, kx] = mid
        sy = ~sx; ry = r[sy]; ky = k[sy]-4; mid = 0.5*(ya[ry, ky]+yb[ry, ky]); Z1[ry, ky] = mid; Y2[ry, ky] = mid
        a = np.concatenate([A1, A2]); b = np.concatenate([B1, B2]); ya = np.concatenate([Y1, Y2]); yb = np.concatenate([Z1, Z2])
        rf = np.concatenate([rf, rf]); depth += 1
    holo_ok = bool(ok.all())
    # ---- bound phase: pending sigma mask per box
    a, b, rf = XIl, XIh, RF0; pend = np.ones((len(a), len(SIGMAS)), bool); depth = 0; Mw = 0.; nB = 0
    while True:
        Mbox = np.full(pend.shape, -1.)
        for k in range(len(SIGMAS)):
            sel = np.nonzero(pend[:, k])[0]
            for i in range(0, len(sel), budget):
                s_ = sel[i:i+budget]
                M, _ = bound_sigma(a[s_], b[s_], eta, SIGMAS[k], rf[s_], case); Mbox[s_, k] = M
        accm = pend & (Mbox <= target)
        if accm.any(): Mw = max(Mw, float(Mbox[accm].max()))
        nB += int(accm.sum())
        pend = pend & ~accm
        rem = pend.any(1)
        log.append(dict(phase='bound', depth=depth, boxes=int(len(a)), items=int((Mbox >= 0).sum()), accepted=int(accm.sum()), worst=Mw,
                        left=int(pend.sum()), maxM_left=float(np.where(pend, Mbox, -1).max()), t=round(time.time()-t0, 1)))
        print(json.dumps(log[-1]), flush=True)
        if not rem.any() or depth == maxdepth: break
        a2, b2 = bisect(a[rem], b[rem]); rf = np.concatenate([rf[rem], rf[rem]]); pend = np.concatenate([pend[rem], pend[rem]])
        a, b = a2, b2; depth += 1
    bound_ok = not pend.any()
    return dict(case=case, eta=eta, G=G, Ke=(4 if case == 'b9' else Ke), target=target, maxdepth=maxdepth,
                holo_ok=holo_ok, holo_boxes=nH, qH_max=qmax, bound_ok=bound_ok, bound_items=nB, M=(Mw if bound_ok else INF),
                rf0_max=float(RF0.max()), gamma_min=stats['gmin'], hmin_min=stats['hmin'], t=round(time.time()-t0, 1), log=log)
if __name__ == '__main__':
    import warnings; warnings.filterwarnings('ignore')
    case = sys.argv[1]; eta = float(sys.argv[2]); G = int(sys.argv[3])
    Ke = int(sys.argv[4]) if len(sys.argv) > 4 else 6
    maxdepth = int(sys.argv[5]) if len(sys.argv) > 5 else 0
    target = float(sys.argv[6]) if len(sys.argv) > 6 else 1e300
    out = run(case, eta, G, Ke, maxdepth, target)
    print(json.dumps(out))
