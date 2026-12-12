"""W30 (Issue #305, adjoint_overlap, C15 'coarse-level gaps', route `massive`, all block factors).  Float64, not certified.
Free kernels of the step level b -> 3b on the all-antiperiodic torus N = 3 Nc (level-b lattice), W28 w28_kernels2.py method
(5 representative row offsets, coarse FFT per (o, o'), moments, Schur norms, Pi), with the level-b symbols of w30_sym.py:
  b    : b_hat = X_K^{-1},  d = 1 - i v_l.g,  alpha = kappa conj(q_l)(1 - i v_l.g) i v_c.g,  beta = q_l (1 + i v_l.g)
  xK   : x_K = (1 + w c_b)/2 = D_b + Q^dag chi (D_c - 1) Q c_b,  d = D_l,  alpha = conj(q_l) chi (D_c - 1),  beta = q_l c_b(p_l)
  w    : eps_W(free) = chi + Q^dag (c_3b - chi) Q,  d = chi,  alpha = conj(q_l)(c_3b - chi),  beta = q_l
  s    : c_b(p_l) (diagonal in l)
  c = b^dag b, c2 = c^2, bdag, xKdag: as w28_kernels2.py.
usage: python3 -B w30_kernels.py b Nc     (b in 1,3,9,27,81,0; 0 = infinity)
"""
import os
for _v in ("OPENBLAS_NUM_THREADS", "OMP_NUM_THREADS", "VECLIB_MAXIMUM_THREADS"):
    os.environ[_v] = "1"
import sys, json, time, math
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import numpy as np
import warnings
warnings.filterwarnings('ignore', message='.*encountered in matmul')
import w30_sym as S
sys.path.insert(0, S.route_dir("along_uniform_inverse"))
import w28_kernels2 as K2                                          # noqa: E402  (zvec, weights, moments, expand, pi_part)

I4, CHIR, slash = S.I4, S.CHIR, S.slash
REPS, OFFS, ETAS, HERM, OUTER = K2.REPS, K2.OFFS, K2.ETAS, K2.HERM, K2.OUTER
dh = K2.dh


def forms(LV, name, nidx, Nc):
    A = LV.alias_from_index(nidx, Nc)
    v, vc, vv, q, qs, kap = A['v'], A['vc'], A['vv'], A['q'], A['qs'], A['kap']
    nk = v.shape[0]
    Vs = slash(v)                                                  # (nk,81,4,4)
    vcs = slash(vc)                                                # (nk,4,4)
    vl2 = np.sum(v * v, -1)
    Dl = (I4 + 1j * Vs) / (1 + vl2)[..., None, None]
    El = np.einsum('ab,klbc->klac', CHIR, 2 * Dl - I4)
    base = name.replace('dag', '')
    if base in ('b', 'c', 'c2'):
        d = I4 - 1j * Vs
        al = (kap[:, None, None, None] * qs[..., None, None]) * np.einsum('klab,kbc->klac', d, 1j * vcs)
        be = q[..., None, None] * (I4 + 1j * Vs)
        if base in ('c', 'c2'):
            G = np.einsum('klba,klbc->kac', np.conj(al), al)
            dc = np.einsum('klba,klbc->klac', np.conj(d), d)
            alc = np.concatenate([np.einsum('klba,klbc->klac', np.conj(d), al), dh(be)], axis=-1)
            bec = np.concatenate([be, np.einsum('klba,klbc->klac', np.conj(al), d) + np.einsum('kab,klbc->klac', G, be)], axis=-2)
            d, al, be = dc, alc, bec
            if base == 'c2':
                Gc = np.einsum('klab,klbc->kac', be, al)
                d2 = np.einsum('klab,klbc->klac', d, d)
                al2 = np.concatenate([np.einsum('klab,klbc->klac', d, al), al], axis=-1)
                be2 = np.concatenate([be, np.einsum('klab,klbc->klac', be, d) + np.einsum('kab,klbc->klac', Gc, be)], axis=-2)
                d, al, be = d2, al2, be2
    elif base == 'xK':
        d = Dl
        Dc1 = (1j * vcs - vv[:, None, None] * I4) / (1 + vv)[:, None, None]
        al = qs[..., None, None] * np.einsum('ab,kbc->kac', CHIR, Dc1)[:, None]
        be = q[..., None, None] * El
    elif base == 'w':
        Ip = I4 + 1j * vcs
        ec = np.einsum('ab,kbc->kac', CHIR, np.einsum('kab,kbc->kac', Ip, Ip)) / (1 + vv)[:, None, None]
        d = np.broadcast_to(CHIR, (nk, 81, 4, 4)).copy()
        al = qs[..., None, None] * (ec - CHIR)[:, None]
        be = q[..., None, None] * np.broadcast_to(I4, (nk, 81, 4, 4))
    elif base == 's':
        d = El
        al = np.zeros((nk, 81, 4, 1), complex); be = np.zeros((nk, 81, 1, 4), complex)
    else:
        raise ValueError(name)
    if name.endswith('dag'):
        d, al, be = dh(d), dh(be), dh(al)
    return A['P'], d, al, be


class Torus(K2.Torus):
    def __init__(self, Nc, LV):
        super().__init__(Nc, th=0.5)
        n = np.arange(Nc)
        self.nidx = np.stack(np.meshgrid(n, n, n, n, indexing='ij'), -1).reshape(-1, 4)
        self.LV = LV

    def rep_entries(self, name, o, chunk=1024, group=27):
        nk = self.nidx.shape[0]; Nc = self.Nc
        E = np.zeros((81, nk))
        x = np.array(o, float) + 1
        for g0 in range(0, 81, group):
            ops = OFFS[g0:g0 + group]
            Sg = np.zeros((len(ops), 16, nk), complex)
            for c0 in range(0, nk, chunk):
                P, d, al, be = forms(self.LV, name, self.nidx[c0:c0 + chunk], Nc)
                phx = np.exp(1j * (P @ x))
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


def main():
    t0 = time.time()
    b = int(sys.argv[1]); Nc = int(sys.argv[2])
    names = sys.argv[3:] or ['b', 'bdag', 'xK', 'xKdag', 'w', 's', 'c', 'c2']
    chunk = int(os.environ.get("W30_CHUNK", "1024"))
    LV = S.Level(b)
    LV.table(3 * Nc)
    print("vtable b=%d N=%d KT=%s done t=%.1f" % (b, 3 * Nc, LV.KT, time.time() - t0), flush=True)
    T = Torus(Nc, LV)
    WS = {d: T.weights(REPS[d]) for d in range(5)}
    out = {"b": b, "KT": LV.KT, "t": LV.t, "Nc": Nc, "N": T.N, "theta": T.th, "kernels": {}}
    ENT = {}; MREP = {}
    for nm in names:
        Ed = {}; mr = {}; prof = np.zeros(4 * T.N + 1)
        for d in range(5):
            E = T.rep_entries(nm, REPS[d], chunk=chunk)
            mr[d] = K2.moments(E, WS[d])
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
    out["schur"] = sch
    print("schur", json.dumps({k: round(v["schur"], 6) for k, v in sch.items()}), flush=True)
    for kn, ln in (('xK', 'b'), ('w', 's'), ('bdag', 'b'), ('c', 'c')):
        need = [kn, ln, dag(ln), dag(kn)]
        if not all(n in MREP for n in need):
            continue
        ml = K2.expand(MREP[ln]); mkd = K2.expand(MREP[dag(kn)])
        Rv = [K2.pi_part(ENT[kn][d], WS[d], ml) for d in range(5)]
        Cv = [K2.pi_part(ENT[dag(ln)][d], WS[d], mkd) for d in range(5)]
        out["Pi(%s,%s)" % (kn, ln)] = {"R": max(Rv), "C": max(Cv), "Pi": math.sqrt(max(Rv) * max(Cv)), "Rreps": Rv, "Creps": Cv}
        print("Pi(%s,%s)" % (kn, ln), round(max(Rv), 4), round(max(Cv), 4), round(math.sqrt(max(Rv) * max(Cv)), 4), flush=True)
    out["time_s"] = time.time() - t0
    tag = "b%d_Nc%d" % (b, Nc) + ("" if len(sys.argv) == 3 else "_" + "_".join(names))
    json.dump(out, open(os.path.join(HERE, "kernels_%s.json" % tag), "w"), indent=1)
    print("done %.1f" % out["time_s"])


if __name__ == "__main__":
    main()
