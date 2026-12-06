"""W28 (Issue #305, adjoint_overlap, C15 'coarse-level gaps', route Along uniformity).  Float64, not certified.
Memory-economical version of w28_kernels.py (same conventions, same outputs for the 5 representative row offsets):
  K(x, c_Y + o') = N^-4 sum_k e^{-i k.Y} S_{o,o'}(k) (up to a unimodular phase),  x = 1+o,
  S_{o,o'}(k) = sum_l e^{i p_l.(o-o')} d_l + (sum_l e^{i p_l.(1+o)} alpha_l)(sum_l' beta_l' e^{-i p_l'.(1+o')}),
  coarse FFT over the Nc^4 coarse momenta, per (o, o'); row offsets o restricted to the representatives
  (1^d,0^{4-d}), d=0..4 of the hyperoctahedral classes (moments of the other 76 offsets by symmetry: M0, Msig invariant,
  Mmu_nu = Mmu_in if o_nu != 0 else Mmu_out; checked on all 81 offsets by w28_kernels.py, deviation <= 1e-11).
Kernels (inner rank r): b, bdag, xK, xKdag, w (Hermitian), s (Hermitian), c = b^dag b (Hermitian, r=8), c2 = c^2 (r=16).
Outputs: kernels2_<tag>.json: per kernel per rep moments, Schur norms, Pi(xK,b), Pi(w,s), Pi(bdag,b), Pi(c,c), decay profile.
usage: python3 w28_kernels2.py Nc [kernels...]
"""
import os
for _v in ("OPENBLAS_NUM_THREADS", "OMP_NUM_THREADS", "VECLIB_MAXIMUM_THREADS"):
    os.environ[_v] = "1"
import sys, json, time, itertools, math
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import numpy as np
import warnings
warnings.filterwarnings('ignore', message='.*encountered in matmul')     # spurious Accelerate BLAS flags (as W27)
import w28_sym as S

REPS = [tuple([1] * d + [0] * (4 - d)) for d in range(5)]
OFFS = list(itertools.product((-1, 0, 1), repeat=4))
ETAS = (0.05, 0.1, 0.15, 0.2, 0.3)
HERM = {'w', 's', 'c', 'c2'}
OUTER = {'xK', 'bdag', 'w', 's', 'c'}                     # kernels whose rows enter Pi as the outer factor
CHUNK, GROUP = 1024, 27
I4 = S.I4


def dh(X):
    return np.conj(np.swapaxes(X, -1, -2))


def forms(name, K):
    """(P, d, alpha, beta): P (nk,81,4); d (nk,81,4,4); alpha (nk,81,4,r); beta (nk,81,r,4)."""
    A = S.alias_data(K)
    v = np.real(S.v_of(A)); vv = np.sum(v * v, -1); vs = S.slash(v)
    Ws = S.slash(A['w']); q, qs = A['q'], A['qs']; nk = K.shape[0]
    base = name.replace('dag', '')
    if base in ('b', 'c', 'c2'):
        kap = 1.0 / (1 + 2 * vv)
        d = I4 - 1j * Ws
        al = (kap[:, None, None, None] * qs[..., None, None]) * np.einsum('klab,kbc->klac', d, 1j * vs)
        be = q[..., None, None] * (I4 + 1j * Ws)
        if base in ('c', 'c2'):
            G = np.einsum('klba,klbc->kac', np.conj(al), al)                       # sum_m alpha_m^dag alpha_m
            dc = np.einsum('klba,klbc->klac', np.conj(d), d)
            alc = np.concatenate([np.einsum('klba,klbc->klac', np.conj(d), al), dh(be)], axis=-1)      # (nk,81,4,8)
            bec = np.concatenate([be, np.einsum('klba,klbc->klac', np.conj(al), d) + np.einsum('kab,klbc->klac', G, be)], axis=-2)
            d, al, be = dc, alc, bec
            if base == 'c2':
                Gc = np.einsum('klab,klbc->kac', be, al)                            # sum_m beta_m alpha_m (8x8)
                d2 = np.einsum('klab,klbc->klac', d, d)
                al2 = np.concatenate([np.einsum('klab,klbc->klac', d, al), al], axis=-1)          # (nk,81,4,16)
                be2 = np.concatenate([be, np.einsum('klab,klbc->klac', be, d) + np.einsum('kab,klbc->klac', Gc, be)], axis=-2)
                d, al, be = d2, al2, be2
    elif base == 'xK':
        rho = A['rho']; a = A['a']
        H0 = a[..., None, None] * I4 + 1j * S.slash(A['s'])
        d = (rho[..., None, None] * I4 + H0) / (2 * rho[..., None, None])
        sl = np.einsum('ab,klbc->klac', S.CHIR, H0) / rho[..., None, None]
        Dc1 = (1j * vs - vv[:, None, None] * I4) / (1 + vv)[:, None, None]
        al = qs[..., None, None] * np.einsum('ab,kbc->kac', S.CHIR, Dc1)[:, None]
        be = q[..., None, None] * sl
    elif base == 'w':
        eps3 = np.einsum('ab,kbc->kac', S.CHIR, np.einsum('kab,kbc->kac', I4 + 1j * vs, I4 + 1j * vs)) / (1 + vv)[:, None, None]
        d = np.broadcast_to(S.CHIR, (nk, 81, 4, 4)).copy()
        al = qs[..., None, None] * (eps3 - S.CHIR)[:, None]
        be = q[..., None, None] * np.broadcast_to(I4, (nk, 81, 4, 4))
    elif base == 's':
        rho = A['rho']; a = A['a']
        H0 = a[..., None, None] * I4 + 1j * S.slash(A['s'])
        d = np.einsum('ab,klbc->klac', S.CHIR, H0) / rho[..., None, None]
        al = np.zeros((nk, 81, 4, 1), complex); be = np.zeros((nk, 81, 1, 4), complex)
    else:
        raise ValueError(name)
    if name.endswith('dag'):
        d, al, be = dh(d), dh(be), dh(al)
    return A['P'], d, al, be


class Torus:
    def __init__(self, Nc, th=0.5):
        self.Nc = Nc; self.N = 3 * Nc; self.th = th
        ax = 2 * np.pi * (np.arange(Nc) + th) / Nc
        self.K = np.stack(np.meshgrid(ax, ax, ax, ax, indexing='ij'), -1).reshape(-1, 4)
        Y = np.arange(Nc); Y = np.where(Y > Nc // 2, Y - Nc, Y)
        self.Y = np.stack(np.meshgrid(Y, Y, Y, Y, indexing='ij'), -1).reshape(-1, 4)   # FFT index order

    def zvec(self, o, op):
        z = 3 * self.Y + np.array(op) - np.array(o)
        N = self.N
        z = np.mod(z, N)
        return np.where(z > N // 2, z - N, z)                      # centred lift, as w28_kernels.py

    def rep_entries(self, name, o, chunk=2048, group=27):
        """E[o'][Y] = ||K(1+o, c_Y + o')|| for all 81 o', as array (81, Nc^4)."""
        nk = self.K.shape[0]; Nc = self.Nc
        E = np.zeros((81, nk))
        x = np.array(o, float) + 1
        for g0 in range(0, 81, group):
            ops = OFFS[g0:g0 + group]
            Sg = np.zeros((len(ops), 16, nk), complex)
            for c0 in range(0, nk, chunk):
                P, d, al, be = forms(name, self.K[c0:c0 + chunk])
                phx = np.exp(1j * (P @ x))                                        # (kc,81)
                Ao = np.einsum('kl,klar->kar', phx, al)
                for j, op in enumerate(ops):
                    y0 = np.array(op, float) + 1
                    phd = np.exp(1j * (P @ (x - y0)))
                    Bo = np.einsum('klra,kl->kra', be, np.exp(-1j * (P @ y0)))
                    Sk = np.einsum('kl,klab->kab', phd, d) + np.einsum('kar,krb->kab', Ao, Bo)
                    Sg[j, :, c0:c0 + chunk] = Sk.reshape(-1, 16).T
                del P, d, al, be
            for j in range(len(ops)):
                F = np.fft.fftn(Sg[j].reshape(16, Nc, Nc, Nc, Nc), axes=(1, 2, 3, 4)).reshape(16, -1) / float(self.N) ** 4
                M = F.T.reshape(-1, 4, 4)
                ev = np.linalg.eigvalsh(np.einsum('kba,kbc->kac', np.conj(M), M))[:, -1]
                E[g0 + j] = np.sqrt(np.maximum(ev, 0.0))
            del Sg
        return E

    def weights(self, o):
        """per (o', Y): absz (81,nk,4), sig2, l1."""
        Z = np.stack([self.zvec(o, op) for op in OFFS])                          # (81,nk,4)
        a = np.abs(Z).astype(np.int16)
        s2 = sum(a[..., m].astype(np.int32) * a[..., n] for m in range(4) for n in range(m + 1, 4))
        return a, s2, a.sum(-1, dtype=np.int32)


def moments(E, W):
    a, s2, l1 = W
    m = {"M0": float(E.sum()), "Msig": float((E * s2).sum()), "Mmu": [float((E * a[..., mu]).sum()) for mu in range(4)],
         "M1": float((E * l1).sum())}
    for eta in ETAS:
        m["Mexp_%g" % eta] = float((E * np.exp(eta * l1)).sum())
    return m


def expand(mreps):
    """moments at all 81 offsets from the 5 representatives (symmetry)."""
    out = {}
    for o in OFFS:
        dd = sum(1 for t in o if t != 0)
        m = mreps[dd]
        mu_in = m["Mmu"][0] if dd > 0 else None
        mu_out = m["Mmu"][3] if dd < 4 else None
        out[o] = {"M0": m["M0"], "Msig": m["Msig"], "Mmu": [mu_in if o[n] != 0 else mu_out for n in range(4)]}
    return out


def pi_part(E, W, mom_all):
    """sum over (o',Y) of E * [ min(sig2 L0, Lsig)/2 + (1/2) sum_{mu!=nu} |z_mu| L_nu ],  L = inner moments at offset o'."""
    a, s2, l1 = W
    tot = 0.0
    for j, op in enumerate(OFFS):
        L = mom_all[op]
        t1 = 0.5 * np.minimum(s2[j] * L["M0"], L["Msig"])
        t2 = 0.5 * sum(a[j][:, mu] * L["Mmu"][nu] for mu in range(4) for nu in range(4) if nu != mu)
        tot += float((E[j] * (t1 + t2)).sum())
    return tot


def main():
    t0 = time.time()
    Nc = int(sys.argv[1])
    names = sys.argv[2:] or ['b', 'bdag', 'xK', 'xKdag', 'w', 's', 'c', 'c2']
    global CHUNK, GROUP
    CHUNK = int(os.environ.get("W28_CHUNK", "1024")); GROUP = int(os.environ.get("W28_GROUP", "27"))
    T = Torus(Nc)
    WS = {d: T.weights(REPS[d]) for d in range(5)}
    out = {"Nc": Nc, "N": T.N, "theta": T.th, "kernels": {}}
    ENT = {}; MREP = {}
    for nm in names:
        Ed = {}; mr = {}; prof = np.zeros(4 * T.N + 1)
        for d in range(5):
            E = T.rep_entries(nm, REPS[d], chunk=CHUNK, group=GROUP)
            mr[d] = moments(E, WS[d])
            if nm in OUTER:
                Ed[d] = E.astype(np.float32)
            np.maximum.at(prof, WS[d][2].ravel(), E.ravel())
        ENT[nm] = Ed; MREP[nm] = mr
        out["kernels"][nm] = {"reps": {str(REPS[d]): mr[d] for d in range(5)}, "R=max_o M0": max(mr[d]["M0"] for d in range(5)),
                              "decay_profile_max": [float(x) for x in prof[:60]]}
        print(nm, "R=%.6f" % out["kernels"][nm]["R=max_o M0"], "M0 reps", [round(mr[d]["M0"], 6) for d in range(5)],
              "Msig", [round(mr[d]["Msig"], 3) for d in range(5)], "t=%.1f" % (time.time() - t0), flush=True)
    dag = lambda nm: nm if nm in HERM else (nm[:-3] if nm.endswith('dag') else nm + 'dag')
    sch = {}
    for nm in names:
        if nm.endswith('dag') or dag(nm) not in MREP:
            continue
        R = max(MREP[nm][d]["M0"] for d in range(5)); C = max(MREP[dag(nm)][d]["M0"] for d in range(5))
        sch[nm] = {"R": R, "C": C, "schur": math.sqrt(R * C)}
        for eta in ETAS:
            Re = max(MREP[nm][d]["Mexp_%g" % eta] for d in range(5)); Ce = max(MREP[dag(nm)][d]["Mexp_%g" % eta] for d in range(5))
            sch[nm]["schur_exp_%g" % eta] = math.sqrt(Re * Ce)
    out["schur"] = sch
    print("schur", json.dumps({k: round(v["schur"], 6) for k, v in sch.items()}), flush=True)
    # Pi(k,l): R = max_o pi_part(rows of k at o, inner moments of l); C = max_o pi_part(rows of l^dag at o, inner moments of k^dag)
    for kn, ln in (('xK', 'b'), ('w', 's'), ('bdag', 'b'), ('c', 'c')):
        need = [kn, ln, dag(ln), dag(kn)]
        if not all(n in MREP for n in need):
            continue
        ml = expand(MREP[ln]); mkd = expand(MREP[dag(kn)])
        Rv = [pi_part(ENT[kn][d], WS[d], ml) for d in range(5)]
        Cv = [pi_part(ENT[dag(ln)][d], WS[d], mkd) for d in range(5)]
        out["Pi(%s,%s)" % (kn, ln)] = {"R": max(Rv), "C": max(Cv), "Pi": math.sqrt(max(Rv) * max(Cv)), "Rreps": Rv, "Creps": Cv}
        print("Pi(%s,%s)" % (kn, ln), round(max(Rv), 4), round(max(Cv), 4), round(math.sqrt(max(Rv) * max(Cv)), 4), flush=True)
    out["time_s"] = time.time() - t0
    tag = "Nc%d" % Nc + ("" if len(sys.argv) == 2 else "_" + "_".join(names))
    json.dump(out, open(os.path.join(HERE, "kernels2_%s.json" % tag), "w"), indent=1)
    print("done %.1f" % out["time_s"])


if __name__ == "__main__":
    main()
