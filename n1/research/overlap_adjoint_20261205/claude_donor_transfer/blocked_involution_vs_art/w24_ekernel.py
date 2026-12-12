"""W24 scratch (Issue #305, adjoint_overlap, C15 row painter). Not committed.
Coarse kernel E_3(Z) = int eps_3(P) e^{-iP.Z} d^4P/(2pi)^4 of [BAS 23-31], b=3, theta=1/2, route gammas.
eps_3 = c0 chir + sum_mu c_mu chir gamma_mu, c0 = (1-v^2)/(1+v^2), c_mu = 2i v_mu/(1+v^2).
Grid: all-antiperiodic P = 2pi(n+1/2)/N (avoids P=0, where |v| -> infinity); result = sum_k (-1)^{|k|} E(Z+Nk).
usage: w24_ekernel.py N R -> ekernel_N{N}_R{R}.npz (coefficients on |Z|_1<=R, centred lifts) + json (moments, shells, tails)
"""
import sys, json, time
import os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from w24_common import *

import os; OUTDIR = os.path.dirname(os.path.abspath(__file__)) + '/'


def v3(N):
    p1 = 2 * np.pi * (np.arange(N) + 0.5) / N
    v = [np.zeros((N,) * 4) for _ in range(4)]
    for l in itertools.product(range(3), repeat=4):
        t = [(p1 + 2 * np.pi * l[m]) / 3 for m in range(4)]
        w1 = [((1 + 2 * np.cos(tt)) / 3) ** 2 for tt in t]          # [sin(3t/2)/(3 sin(t/2))]^2
        s1 = [np.sin(tt) for tt in t]
        def b(arr, m):
            idx = [None] * 4; idx[m] = slice(None); return arr[tuple(idx)]
        w = b(w1[0], 0) * b(w1[1], 1) * b(w1[2], 2) * b(w1[3], 3)
        kin = -1.0 + sum(b(1 - np.cos(t[m]), m) for m in range(4))
        S2 = sum(b(s1[m] ** 2, m) for m in range(4))
        om = np.sqrt(kin * kin + S2)
        den = np.where(kin >= 0, om + kin, S2 / (om - kin))        # om+kin without cancellation
        fac = w / den
        del w, kin, S2, om, den
        for m in range(4):
            v[m] += fac * b(s1[m], m)
        del fac
    for m in range(4):
        v[m] *= 0.5                                                 # theta_3 = 2/(b+1)
    return v


def ekernel(N):
    v = v3(N)
    v2 = sum(x * x for x in v)
    c0 = (1 - v2) / (1 + v2)
    cm = [2j * x / (1 + v2) for x in v]
    del v, v2
    z1 = np.arange(N); zl = np.where(z1 > N // 2, z1 - N, z1)
    tw1 = np.exp(-1j * np.pi * zl / N)
    tw = tw1[:, None, None, None] * tw1[None, :, None, None] * tw1[None, None, :, None] * tw1[None, None, None, :]
    C0 = tw * np.fft.fftn(c0) / N ** 4
    CM = [tw * np.fft.fftn(x) / N ** 4 for x in cm]
    return C0, CM, zl


def norms_chunked(C0, CM, ch=200000):
    flat = C0.size; c0 = C0.ravel(); cm = [x.ravel() for x in CM]
    n = np.empty(flat)
    for i in range(0, flat, ch):
        sl = slice(i, i + ch)
        n[sl] = opnorm4(assemble(np.zeros(min(ch, flat - i), complex), c0[sl], [x[sl] for x in cm]))
    return n.reshape(C0.shape)


if __name__ == "__main__":
    t0 = time.time()
    N = int(sys.argv[1]); R = int(sys.argv[2])
    assert 2 * R <= N
    C0, CM, zl = ekernel(N)
    n = norms_chunked(C0, CM)
    A1 = np.abs(zl).astype(float)
    def wsum(ws):
        return float(np.einsum('abcd,a,b,c,d->', n, *ws))
    one = np.ones(N)
    z1 = (A1[:, None, None, None] + A1[None, :, None, None] + A1[None, None, :, None] + A1[None, None, None, :])
    out = {"N": N, "R": R, "m0": wsum([one] * 4), "m1_axis0": wsum([A1, one, one, one]),
           "M2": sum(wsum([A1 if k in (m, j) else one for k in range(4)]) for m in range(4) for j in range(m + 1, 4)),
           "E0": float(n[0, 0, 0, 0]),
           "shell_max": {int(k): float(n[z1 == k].max()) for k in range(0, 2 * N + 1) if (z1 == k).any()},
           "tail_beyond": {int(r): float(n[z1 > r].sum()) for r in (8, 12, 16, 20, 24, R) if r <= 2 * N},
           "box_face_max": float(max(n[N // 2].max(), n[:, N // 2].max(), n[:, :, N // 2].max(), n[..., N // 2].max()))}
    ball = z1 <= R
    idx = np.nonzero(ball)
    Zs = np.stack([zl[i] for i in idx], axis=1).astype(np.int64)
    np.savez(OUTDIR + f"ekernel_N{N}_R{R}.npz", Z=Zs, C0=C0[idx], CM=np.stack([x[idx] for x in CM], axis=1), nrm=n[idx])
    out["ball_points"] = int(Zs.shape[0]); out["ball_m0"] = float(n[idx].sum())
    out["time_s"] = time.time() - t0
    json.dump(out, open(OUTDIR + f"ekernel_N{N}_R{R}.json", "w"), indent=1)
    print(json.dumps({k: v for k, v in out.items() if k != "shell_max"}, indent=1))
    print({k: v for k, v in out["shell_max"].items() if k <= 48})
