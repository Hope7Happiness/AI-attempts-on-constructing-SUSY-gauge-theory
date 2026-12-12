"""W28 (Issue #305, adjoint_overlap, C15 'coarse-level gaps', route Along uniformity).  Float64, not certified.
Free 3-periodic kernels on the torus Z_{N1} x ... x Z_{N4}, N_mu = 3 Nc_mu, twist theta_mu in {0, 1/2} (antiperiodic: 1/2):
   K(x,y) = N^-4 sum_{k,l,l'} e^{i p_l.x} K_hat(k)_{l l'} e^{-i p_l'.y},  p_l = (k + 2 pi l)/3   (W27 alias conventions).
Every kernel used has the form K_hat_{l l'} = delta_{l l'} d_l + alpha_l beta_l'  (4x4 blocks, inner dimension 4):
   b   = X_K^{-1}:  d = 1 - i w.g,   alpha = kappa conj(q)(1 - i w.g) i v.g,  beta = q (1 + i w.g)
   x_K = X_K:       d = D(p),        alpha = conj(q) chir (Dc - 1),          beta = q s(p)
   w   = eps_W:     d = chir,        alpha = conj(q) (eps_3 - chir),         beta = q
   s   = eps:       d = s(p),        alpha = 0
   adjoint K^dag:   d -> d^dag, alpha -> beta^dag, beta -> alpha^dag  (real k).
Outputs per kernel and row offset o (x = 1+o, o in {-1,0,1}^4): row moments sum_z ||K_o(z)|| {1, sigma_2(z), |z_mu|, |z|_1, e^{eta|z|_1}},
  Schur norms [[K]] = sqrt(R C), product defects Pi(x_K, b), Pi(w, s) (W24 L2.4, X(z1,z2) <= factorized bounds, min taken per z1),
  decay profile max_o max_{|z|_1 = n} ||K_o(z)||.
usage: python3 w28_kernels.py Nc [Nc2 Nc3 Nc4 th1 th2 th3 th4]
"""
import os
for _v in ("OPENBLAS_NUM_THREADS", "OMP_NUM_THREADS", "VECLIB_MAXIMUM_THREADS"):
    os.environ[_v] = "1"
import sys, json, time, itertools, math
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import numpy as np
import w28_sym as S

OFFS = list(itertools.product((-1, 0, 1), repeat=4))
ETAS = (0.05, 0.1, 0.15, 0.2, 0.3)


def kgrid(Nc, th):
    axes = [2 * np.pi * (np.arange(Nc[m]) + th[m]) / Nc[m] for m in range(4)]
    K = np.stack(np.meshgrid(*axes, indexing='ij'), -1).reshape(-1, 4)
    return K


def forms(name, K):
    """(d, alpha, beta) arrays, shapes (nk,81,4,4)."""
    A = S.alias_data(K)
    v = np.real(S.v_of(A))
    vv = np.sum(v * v, -1)
    vs = S.slash(v)                                                   # (nk,4,4)
    Ws = S.slash(A['w'])                                              # (nk,81,4,4)
    q, qs = A['q'], A['qs']
    nk = K.shape[0]
    I = S.I4
    if name in ('b', 'bdag'):
        kap = 1.0 / (1 + 2 * vv)
        d = I - 1j * Ws
        al = (kap[:, None, None, None] * qs[..., None, None]) * np.einsum('klab,kbc->klac', d, 1j * vs)
        be = q[..., None, None] * (I + 1j * Ws)
    elif name in ('xK', 'xKdag'):
        rho = A['rho']; a = A['a']
        H0 = a[..., None, None] * I + 1j * S.slash(A['s'])
        d = (rho[..., None, None] * I + H0) / (2 * rho[..., None, None])
        sl = np.einsum('ab,klbc->klac', S.CHIR, H0) / rho[..., None, None]
        Dc1 = (1j * vs - vv[:, None, None] * I) / (1 + vv)[:, None, None]
        al = qs[..., None, None] * np.einsum('ab,kbc->kac', S.CHIR, Dc1)[:, None]
        be = q[..., None, None] * sl
    elif name in ('w', 'wdag'):
        eps3 = np.einsum('ab,kbc->kac', S.CHIR, np.einsum('kab,kbc->kac', I + 1j * vs, I + 1j * vs)) / (1 + vv)[:, None, None]
        d = np.broadcast_to(S.CHIR, (nk, 81, 4, 4)).copy()
        al = qs[..., None, None] * (eps3 - S.CHIR)[:, None]
        be = q[..., None, None] * np.broadcast_to(I, (nk, 81, 4, 4))
    elif name in ('s', 'sdag'):
        rho = A['rho']; a = A['a']
        H0 = a[..., None, None] * I + 1j * S.slash(A['s'])
        d = np.einsum('ab,klbc->klac', S.CHIR, H0) / rho[..., None, None]
        al = np.zeros_like(d); be = np.zeros_like(d)
    else:
        raise ValueError(name)
    if name.endswith('dag'):
        dh = lambda X: np.conj(np.swapaxes(X, -1, -2))
        d, al, be = dh(d), dh(be), dh(al)
    return {'P': A['P']}, np.ascontiguousarray(d), np.ascontiguousarray(al), np.ascontiguousarray(be)


class Torus:
    def __init__(self, Nc, th):
        self.Nc = tuple(Nc); self.th = tuple(th); self.N = tuple(3 * n for n in Nc)
        self.K = kgrid(Nc, th)
        zc = []
        for m in range(4):
            z = np.arange(self.N[m]); zc.append(np.where(z > self.N[m] // 2, z - self.N[m], z))
        Z = np.meshgrid(*zc, indexing='ij')
        self.absz = [np.abs(z) for z in Z]
        self.sig2 = sum(self.absz[m] * self.absz[n] for m in range(4) for n in range(m + 1, 4))
        self.l1 = sum(self.absz)
        self.zc = zc

    def rows(self, name, cache):
        if name not in cache:
            cache.clear()
            cache[name] = forms(name, self.K)
        A, d, al, be = cache[name]
        return A, d, al, be

    def entry_norms(self, name, o, cache):
        """E[z] = ||K(x, x+z)||, x = 1+o, z centred lift on the torus; returns array shaped N."""
        A, d, al, be = self.rows(name, cache)
        x = np.array(o) + 1
        ph = np.exp(1j * (A['P'] @ x.astype(float)))                       # (nk,81)
        Ao = np.einsum('kl,klab->kab', ph, al)
        r = ph[..., None, None] * d + np.einsum('kab,klbc->klac', Ao, be)  # (nk,81,4,4)
        Nc = self.Nc
        r = r.reshape(Nc + (3, 3, 3, 3, 4, 4))
        r = r.transpose(4, 0, 5, 1, 6, 2, 7, 3, 8, 9).reshape(self.N + (4, 4))
        F = np.fft.fftn(r, axes=(0, 1, 2, 3)) / np.prod(self.N)
        del r
        # rows: K(x, y) at y; shift so that index = z = y - x (mod N)
        F = np.roll(F, shift=tuple(-int(x[m]) for m in range(4)), axis=(0, 1, 2, 3))
        Hm = np.einsum('...ba,...bc->...ac', np.conj(F), F)
        del F
        ev = np.linalg.eigvalsh(Hm)[..., -1]
        return np.sqrt(np.maximum(ev, 0.0))

    def moments(self, E):
        m = {"M0": float(E.sum()), "Msig": float((E * self.sig2).sum()), "Mmu": [float((E * self.absz[m]).sum()) for m in range(4)],
             "M1": float((E * self.l1).sum())}
        for eta in ETAS:
            m["Mexp_%g" % eta] = float((E * np.exp(eta * self.l1)).sum())
        return m


def offset_of(o, z1):
    """o(x+z1) for x = 1+o: ((o+z1+1) mod 3) - 1, componentwise; z1 arrays."""
    return [np.mod(o[m] + z1[m] + 1, 3) - 1 for m in range(4)]


def off_index(oc):
    return (oc[0] + 1) * 27 + (oc[1] + 1) * 9 + (oc[2] + 1) * 3 + (oc[3] + 1)


def pi_row(T, Ek, o, mom_l):
    """R-part of Pi(k,l) for row offset o: sum_{z1} ||k_o(z1)|| [min(sig2(z1) L0, Lsig)/2 + (1/2) sum_{mu!=nu} |z1_mu| L_nu],
    L* = row moments of l at offset o(x+z1).  mom_l: dict arrays over 81 offsets."""
    z1 = [np.broadcast_to(T.zc[m].reshape([-1 if i == m else 1 for i in range(4)]), T.N) for m in range(4)]
    oc = offset_of(o, z1)
    idx = off_index(oc)
    L0 = mom_l['M0'][idx]; Ls = mom_l['Msig'][idx]; Lmu = mom_l['Mmu'][idx]          # (N...), (N...,4)
    t1 = np.minimum(T.sig2 * L0, Ls) * 0.5
    t2 = 0.5 * sum(T.absz[m] * Lmu[..., n] for m in range(4) for n in range(4) if n != m)
    return float((Ek * (t1 + t2)).sum())


def mom_arrays(mlist):
    return {"M0": np.array([m["M0"] for m in mlist]), "Msig": np.array([m["Msig"] for m in mlist]),
            "Mmu": np.array([m["Mmu"] for m in mlist])}


def main():
    t0 = time.time()
    a = sys.argv[1:]
    Nc = [int(a[0])] * 4 if len(a) < 4 else [int(x) for x in a[:4]]
    th = [0.5] * 4 if len(a) < 8 else [float(x) for x in a[4:8]]
    T = Torus(Nc, th)
    tag = "Nc" + "_".join(str(n) for n in Nc) + ("" if th == [0.5] * 4 else "_th" + "".join("a" if t == 0.5 else "p" for t in th))
    out = {"Nc": Nc, "N": list(T.N), "theta": th, "kernels": {}}
    names = ['b', 'bdag', 'xK', 'xKdag', 'w', 'wdag', 's', 'sdag']
    MOM = {}
    prof = {}
    cache = {}
    for nm in names:
        ms = []
        pmax = np.zeros(int(T.l1.max()) + 1)
        for o in OFFS:
            E = T.entry_norms(nm, o, cache)
            ms.append(T.moments(E))
            np.maximum.at(pmax, T.l1.ravel(), E.ravel())
        MOM[nm] = ms
        prof[nm] = [float(x) for x in pmax]
        R = max(m["M0"] for m in ms)
        out["kernels"][nm] = {"R=max_o M0": R, "min_o M0": min(m["M0"] for m in ms),
                              "max_o M1": max(m["M1"] for m in ms), "max_o Msig": max(m["Msig"] for m in ms),
                              "max_o Mmu": max(max(m["Mmu"]) for m in ms),
                              **{"max_o Mexp_%g" % eta: max(m["Mexp_%g" % eta] for m in ms) for eta in ETAS},
                              "decay_profile_max": prof[nm][:40]}
        print(nm, json.dumps({k: v for k, v in out["kernels"][nm].items() if k != "decay_profile_max"}), "t=%.1f" % (time.time() - t0), flush=True)
    cache.clear()
    # Schur norms [[K]] = sqrt(R C), C = R of K^dag
    def schur(nm, key="M0"):
        R = max(m[key] for m in MOM[nm]); C = max(m[key] for m in MOM[nm + 'dag'])
        return {"R": R, "C": C, "schur": math.sqrt(R * C)}
    out["schur"] = {nm: schur(nm) for nm in ('b', 'xK', 'w', 's')}
    out["schur_exp"] = {nm: {"%g" % eta: schur(nm, "Mexp_%g" % eta) for eta in ETAS} for nm in ('b',)}
    # product defects Pi(xK, b), Pi(w, s): R from rows of k (outer) and row moments of l; C from rows of l^dag and row moments of k^dag
    for (kn, ln) in (('xK', 'b'), ('w', 's')):
        ml = mom_arrays(MOM[ln]); mkd = mom_arrays(MOM[kn + 'dag'])
        Rv = []; Cv = []
        for o in OFFS:
            Ek = T.entry_norms(kn, o, cache)
            Rv.append(pi_row(T, Ek, o, ml))
        cache.clear()
        for o in OFFS:
            Eld = T.entry_norms(ln + 'dag', o, cache)
            Cv.append(pi_row(T, Eld, o, mkd))
        cache.clear()
        out["Pi(%s,%s)" % (kn, ln)] = {"R": max(Rv), "C": max(Cv), "Pi": math.sqrt(max(Rv) * max(Cv))}
        print("Pi(%s,%s)" % (kn, ln), out["Pi(%s,%s)" % (kn, ln)], "t=%.1f" % (time.time() - t0), flush=True)
    out["offset_moments"] = {nm: MOM[nm] for nm in names}
    out["time_s"] = time.time() - t0
    json.dump(out, open(os.path.join(HERE, "kernels_%s.json" % tag), "w"), indent=1)
    print("done", out["time_s"])


if __name__ == "__main__":
    main()
