"""W24 scratch (Issue #305, adjoint_overlap, C15 row painter). Not committed.
Free-kernel constants for the covariantization bound (float64, FFT; uncertified):
  part s : s = sgn h kernel moments  s0=sum|s|, s*=sum|s||z_1|, ssig=sum|s| sigma_2(z)
  part y : sigma_y = sum_z sum_(mu,+-) |r_y(z) h_(+-mu)| (1/2) sum_{nu!=mu}|z_nu|,  Sigma_s = (1/pi) int dy sigma_y/sqrt(1+y^2)
  part g : g=(d+p_B)^-1 column moments per cell offset; gB^dag column.
usage: w24_free.py s N | y N nodes | g Nc [all]
"""
import sys, json, time
import os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from w24_common import *

import os; OUTDIR = os.path.dirname(os.path.abspath(__file__)) + '/'


def sig2(Z):
    return sum(Z[m] * Z[n] for m in range(4) for n in range(m + 1, 4))


def part_s(N):
    t0 = time.time()
    P = grid(N); a, s, rho2 = symbol_parts(P); del P
    rho = np.sqrt(rho2)
    A = ifft_kernel(a / rho, N).ravel(); S = [ifft_kernel(x / rho, N).ravel() for x in s]
    del a, s, rho2, rho
    n = np.empty(N ** 4)
    ch = 200000
    for i in range(0, N ** 4, ch):
        M = assemble(np.zeros(min(ch, N ** 4 - i), complex), A[i:i + ch], [1j * x[i:i + ch] for x in S])
        n[i:i + ch] = opnorm4(M)
    n = n.reshape((N,) * 4)
    Z = zcoords(N); z1 = sum(Z)
    out = {"N": N, "s0": float(n.sum()), "s_star": float(np.mean([(n * Z[m]).sum() for m in range(4)])),
           "s_nu": [float((n * Z[m]).sum()) for m in range(4)],
           "ssig": float((n * sig2(Z)).sum()), "s1": float((n * z1).sum()),
           "s_at_0": float(n[0, 0, 0, 0]),
           "shell_max": {int(k): float(n[z1 == k].max()) for k in range(0, 2 * N + 1) if (z1 == k).any()},
           "time_s": time.time() - t0}
    return out


def sigma_y(N, y, P_parts, Z, w_hop, ch=200000):
    a, s, rho2 = P_parts
    den = rho2 + y * y
    F = ifft_kernel(1 / den, N).ravel(); A = ifft_kernel(a / den, N).ravel()
    S = [ifft_kernel(x / den, N).ravel() for x in s]
    tot = 0.0
    for i in range(0, N ** 4, ch):
        sl = slice(i, i + ch)
        M = assemble(1j * y * F[sl], A[sl], [1j * x[sl] for x in S])
        for (mu, sgn, hm) in HOP:
            tot += float((opnorm4(M @ hm) * w_hop[mu][sl]).sum())
    return tot


def part_y(N, nodes, Ymax=200.0):
    t0 = time.time()
    P = grid(N); parts = symbol_parts(P); del P
    Z = zcoords(N)
    w_hop = [0.5 * sum(Z[n] for n in range(4) if n != m).ravel() for m in range(4)]
    T = np.arcsinh(Ymax)
    xg, wg = np.polynomial.legendre.leggauss(nodes)
    t = 0.5 * T * (xg + 1); wt = 0.5 * T * wg
    vals = []
    for tk in t:
        vals.append(sigma_y(N, float(np.sinh(tk)), parts, Z, w_hop))
    vals = np.array(vals)
    # symmetry check y -> -y at three nodes
    sym = []
    for k in (0, nodes // 3, 2 * nodes // 3):
        yk = float(np.sinh(t[k]))
        sym.append([yk, float(vals[k]), sigma_y(N, -yk, parts, Z, w_hop)])
    integral = float((2 / np.pi) * (wt * vals).sum())
    tail = (24 / np.pi) / ((1 - 11 / Ymax) ** 2 * Ymax ** 2)
    sig0 = sigma_y(N, 0.0, parts, Z, w_hop)
    return {"N": N, "nodes": nodes, "Ymax": Ymax, "t": t.tolist(), "y": np.sinh(t).tolist(), "sigma_y": vals.tolist(),
            "sigma_0": sig0, "sym_check": sym, "Sigma_s_body": integral, "tail_bound": tail,
            "Sigma_s": integral + tail, "time_s": time.time() - t0}


def part_g(Nc, all_offsets=False):
    """memory-lean: all weights are sums of products of 1D (per-axis) weights."""
    from w24_gcol import GSolver
    t0 = time.time()
    gs = GSolver(Nc); N = gs.N
    X0 = (Nc // 2,) * 4; c0 = tuple(3 * X + 1 for X in X0)
    x1 = np.arange(N)
    def lift(d):
        d = np.mod(d, N); return np.where(d > N // 2, d - N, d)
    off1 = (np.mod(x1, 3) - 1).astype(float)          # offset coordinate o_mu(x)
    aoff1 = np.abs(off1)
    P1 = np.array([np.mean(np.abs(np.array([-1., 0., 1.]) - o)) for o in off1])   # P1(o_mu) = mean_o' |o'-o|
    def wsum(n, ws):
        return float(np.einsum('abcd,a,b,c,d->', n, ws[0], ws[1], ws[2], ws[3]))
    one = np.ones(N)
    def moments(n, x0):
        az = [np.abs(lift(x1 - x0[m])).astype(float) for m in range(4)]
        def w_(m_dict):
            return [m_dict.get(m, one) for m in range(4)]
        G0 = wsum(n, w_({}))
        Gnu = [wsum(n, w_({m: az[m]})) for m in range(4)]
        Gsig = sum(wsum(n, w_({m: az[m], k: az[k]})) for m in range(4) for k in range(m + 1, 4))
        # Pi_gp row weight: P_sig(o(x)) + (1/2) sum_{mu!=nu} |z_mu| P1(o_nu)
        Psig = 0.5 * sum(wsum(n, w_({m: P1, k: P1})) for m in range(4) for k in range(m + 1, 4))
        crossP = 0.5 * sum(wsum(n, w_({m: az[m], k: P1})) for m in range(4) for k in range(4) if k != m)
        # Pi_Bg column weight: (1/9)[ (1/2) sigma_2(o(x)) + (1/2) sum_{mu!=nu} |o_mu(x)| |z_nu| ]
        sigo = 0.5 * sum(wsum(n, w_({m: aoff1, k: aoff1})) for m in range(4) for k in range(m + 1, 4))
        crossO = 0.5 * sum(wsum(n, w_({m: aoff1, k: az[k]})) for m in range(4) for k in range(4) if k != m)
        far = 0.0
        for m in range(4):
            sl = [slice(None)] * 4; sl[m] = (az[m] >= N // 2 - 1)
            far = max(far, float(n[tuple(sl)].max()))
        return {"G0": G0, "Gnu": Gnu, "G1": float(sum(Gnu)), "Gsig": Gsig, "Pgp_R": Psig + crossP,
                "PBg_C": (sigo + crossO) / 9.0, "far": far}
    allo = [tuple(o) for o in itertools.product((-1, 0, 1), repeat=4)]
    reps = allo if all_offsets else [tuple([1] * d + [0] * (4 - d)) for d in range(5)]
    cols = {}
    for o0 in reps:
        x0 = tuple(c + o for c, o in zip(c0, o0))
        n = gs.column_norms(lambda sg: gs.source_site(x0, sg))
        rec = moments(n, x0); rec["n_at_x0"] = float(n[x0])
        cols[str(o0)] = rec
        del n
        print(o0, rec, flush=True)
    nB = gs.column_norms(lambda sg: gs.source_cell(c0, sg))
    mB = moments(nB, c0)
    byoff = nB.reshape(Nc, 3, Nc, 3, Nc, 3, Nc, 3).sum(axis=(0, 2, 4, 6))
    gB = {"C": mB["G0"], "R": float(byoff.max()), "schur": float(np.sqrt(mB["G0"] * byoff.max())),
          "PBgB": mB["PBg_C"], "far": mB["far"], "G1": mB["G1"]}
    del nB
    oL = tuple(c + o for c, o in zip(c0, reps[-1]))
    res = max(gs.residual(gs.source_site(oL, sg), sg, [(oL, 1.0)]) for sg in range(4))
    return {"Nc": Nc, "N": N, "c0": c0, "cols": cols, "gB": gB, "site_residual": res,
            "class_norm_check": gs.check_norm, "time_s": time.time() - t0}


if __name__ == "__main__":
    part = sys.argv[1]
    if part == "s":
        N = int(sys.argv[2]); out = part_s(N); fn = f"free_s_N{N}.json"
    elif part == "y":
        N = int(sys.argv[2]); nodes = int(sys.argv[3]); out = part_y(N, nodes); fn = f"free_y_N{N}_n{nodes}.json"
    elif part == "g":
        Nc = int(sys.argv[2]); allo = len(sys.argv) > 3 and sys.argv[3] == "all"
        out = part_g(Nc, allo); fn = f"free_g_Nc{Nc}{'_all' if allo else ''}.json"
    json.dump(out, open(OUTDIR + fn, "w"), indent=1)
    print(json.dumps({k: v for k, v in out.items() if k not in ("shell_max", "t", "y", "sigma_y", "cols")}, indent=1))
