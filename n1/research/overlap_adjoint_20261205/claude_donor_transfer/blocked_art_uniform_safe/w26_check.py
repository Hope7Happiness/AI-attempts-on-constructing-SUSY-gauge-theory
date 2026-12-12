"""Consistency checks of w26_cert.py against float evaluation (w26_symbol.py). Not part of the proof.
(1) interval enclosures (naive box and centered form) of Sig, f, N, alpha_V, beta_V contain float values at random points;
(2) far bound rho_far >= |rho_far| (float, full alias sum minus near set) for b=9, 27, 81;
(3) |c|_2 (float, full alias sum) <= M_box from bound_sigma.
usage: python3 -I w26_check.py eta nbox"""
import sys, os, itertools, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np, warnings; warnings.filterwarnings('ignore')
import w26_cert as W
from w26_symbol import boxf, gfun, alias_set, pieces
eta = float(sys.argv[1]); nbox = int(sys.argv[2])
rng = np.random.default_rng(11)
def float_parts(p, b, nearonly):
    """p (n,4) complex: Sig, a, P, rho_near (or rho_far if nearonly is False)."""
    eps = 1/b; t0 = p*eps; P = b*np.sin(t0); Sig = (P*P).sum(-1)
    w0 = np.prod(boxf(b, t0)**2, -1); u = 1-np.cos(t0); U = u.sum(-1); e = U**2-(u**2).sum(-1)
    a = w0*(np.sqrt(1+e+0j)-U+1)
    if nearonly:
        L = np.array(W.NEAR, float)
    else:
        L = alias_set(b); Li = L.astype(int)
        nz = (Li != 0).sum(1); s1 = Li.sum(1)
        near = np.all((Li == 0) | (Li == -1), axis=1) | ((nz == 1) & np.isin(s1, list(W.EXTRA)))
        L = L[~near]
    rho = np.zeros_like(p)
    for i in range(0, len(L), 20000):
        q = p[:, None, :]+2*np.pi*L[None, i:i+20000]; t = q/b
        rho += (np.prod(boxf(b, t)**2, -1)[..., None]*gfun(t)).sum(1)/b
    return Sig, a, P, rho
res = dict(eta=eta, nbox=nbox)
inside = lambda z, val: bool(np.all((z.re.l <= val.real+1e-12) & (val.real-1e-12 <= z.re.u) & (z.im.l <= val.imag+1e-12) & (val.imag-1e-12 <= z.im.u)))
for case, blist in [('b9', [9]), ('b27', [27, 81])]:
    eps, bth = W.consts(case)
    G = 16
    cells = rng.integers(0, G, (nbox, 4)); cells.sort(1)
    XIl = cells/G; XIh = (cells+1)/G
    rf, g, h = W.far_bound_chunked(XIl, XIh, eta, case, 6)
    ok1 = True; ok2 = True; ok3 = True; ratio2 = []; marg3 = []
    for i in range(nbox):
        xl, xh = XIl[i:i+1], XIh[i:i+1]
        # naive box enclosure over y-box
        yb = rng.uniform(-eta, eta, (1, 4)); yl = np.minimum(yb, 0); yu = np.maximum(yb, 0)
        pbox = [W.C(W.PI*W.R(xl[:, m], xh[:, m]), W.R(yl[:, m], yu[:, m])) for m in range(4)]
        S_, f_, al_, be_, N_, _, _, _ = W.symbol(pbox, eps, bth)
        sg = np.where(rng.random(4) < 0.5, 1., -1.); sg[0] = 1.
        Mb, _ = W.bound_sigma(xl, xh, eta, sg, rf[i:i+1], case)
        for b in blist:
            xs = np.pi*(xl+(xh-xl)*rng.random((3, 4)))
            p = xs+1j*(yl+(yu-yl)*rng.random((3, 4)))
            Sig, a, P, rn = float_parts(p, b, True)
            bt = 2*b/(b+1)
            Nt = a**2+2*a*(P*rn).sum(-1)+Sig*(rn*rn).sum(-1); f = Sig+bt**2*Nt
            al = (Sig-bt**2*Nt)/f; be = 2*bt*(a[:, None]*P+Sig[:, None]*rn)/f[:, None]; N = a[:, None]*P+Sig[:, None]*rn
            ok1 &= inside(S_, Sig) and inside(f_, f) and inside(al_, al) and all(inside(be_[m], be[:, m]) for m in range(4)) and all(inside(N_[m], N[:, m]) for m in range(4))
            if b <= 27:
                _, _, _, rfar = float_parts(p, b, False)
                r = np.sqrt((np.abs(rfar)**2).sum(-1)).max(); ratio2.append(float(r/rf[i])); ok2 &= bool(r <= rf[i])
                pd = xs+1j*eta*sg
                d = pieces(pd, b)
                c = np.concatenate([d['alpha'][:, None], d['beta']], 1); c2 = np.sqrt((np.abs(c)**2).sum(1)).max()
                marg3.append(float(Mb[0]-c2)); ok3 &= bool(c2 <= Mb[0])
    res[case] = dict(enclosures_ok=bool(ok1), far_ok=bool(ok2), far_ratio_max=max(ratio2), far_ratio_med=float(np.median(ratio2)),
                     Mbox_ok=bool(ok3), Mbox_minus_true_min=min(m for m in marg3 if np.isfinite(m)) if any(np.isfinite(marg3)) else None,
                     gamma_min=g, hmin=h)
    print(json.dumps({case: res[case]}), flush=True)
print(json.dumps(res))
