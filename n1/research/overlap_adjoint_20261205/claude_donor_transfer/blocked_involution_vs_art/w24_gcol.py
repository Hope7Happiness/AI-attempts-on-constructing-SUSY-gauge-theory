"""W24 scratch. g = (d + p_B)^{-1} on the all-antiperiodic fine torus N=3Nc (infinite-volume approximation).
d = (1 + chir sgn h)/2 (free massless overlap), p_B = B^dag B (cell average; cells 3X+{0,1,2}^4, centre 3X+1).
Woodbury per coarse-momentum class: g = d^-1 - d^-1 V (1 + V^dag d^-1 V)^-1 V^dag d^-1, V = v (x) 1_4,
v(p) = b(p) e^{-ip.1}/81, b(p) = prod(1 + 2cos p_mu); d^-1(p) = 1 - i gamma.w, w = s/(rho + a).
Residual (d + p_B) psi = source is checked in position space."""
import sys
import os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from w24_common import *


def outer4(f1d, N):
    """prod_mu f1d[mu] (1D arrays) as an N^4 array."""
    return (f1d[0][:, None, None, None] * f1d[1][None, :, None, None]
            * f1d[2][None, None, :, None] * f1d[3][None, None, None, :])


class GSolver:
    def __init__(self, Nc):
        self.Nc = Nc; N = 3 * Nc; self.N = N
        self.p1 = 2 * np.pi * (np.arange(N) + 0.5) / N
        P = np.meshgrid(self.p1, self.p1, self.p1, self.p1, indexing="ij")
        a = 3.0 - sum(np.cos(p) for p in P)
        s = [np.sin(p) for p in P]
        del P
        rho = np.sqrt(a * a + sum(x * x for x in s))
        self.w = [x / (rho + a) for x in s]
        self.dA = 0.5 * (1 + a / rho)              # for residual: d = dA + (i/2) gamma.(s/rho)
        self.dS = [0.5 * x / rho for x in s]
        del a, s, rho
        b1 = 1 + 2 * np.cos(self.p1)
        self.b = outer4([b1] * 4, N)
        self.v = self.b * outer4([np.exp(-1j * self.p1)] * 4, N) / 81.0
        v2 = np.abs(self.v) ** 2
        self.u = [self.csum(v2 * x) for x in self.w]
        self.inner_den = 4.0 + sum(x * x for x in self.u)
        self.check_norm = float(np.abs(self.csum(v2) - 1).max())
        x1 = np.arange(N)
        self.tw = outer4([np.exp(1j * np.pi * x1 / N)] * 4, N)

    def csum(self, f):
        Nc = self.Nc
        return f.reshape(3, Nc, 3, Nc, 3, Nc, 3, Nc).sum(axis=(0, 2, 4, 6))

    def cbroad(self, F):
        return np.broadcast_to(F[None, :, None, :, None, :, None, :], (3, self.Nc) * 4).reshape((self.N,) * 4)

    def gam_apply(self, coef, f, out, scale):
        # out += scale * sum_mu coef[mu] * gamma_mu f   (in place, one temporary)
        tmp = np.empty(f[0].shape, complex)
        for mu in range(4):
            G = GAMMA[mu]
            for al in range(4):
                for be in range(4):
                    if G[al, be] != 0:
                        np.multiply(coef[mu], f[be], out=tmp)
                        tmp *= scale * G[al, be]
                        out[al] += tmp
        del tmp
        return out

    def apply_dinv(self, f):
        return self.gam_apply(self.w, f, [x.copy() for x in f], -1j)

    def apply_g_mom(self, f):
        u = self.apply_dinv(f)
        del f
        vc = np.conj(self.v)
        t = [self.csum(vc * u[al]) for al in range(4)]
        del vc
        tau = self.gam_apply(self.u, t, [2 * x for x in t], 1j)
        tau = [x / self.inner_den for x in tau]
        vt = [self.v * self.cbroad(tau[al]) for al in range(4)]
        corr = self.apply_dinv(vt)
        del vt
        for al in range(4):
            u[al] -= corr[al]
        del corr
        return u

    def to_pos(self, fp):
        return self.tw * np.fft.ifftn(fp)

    def to_mom(self, f):
        return np.fft.fftn(np.conj(self.tw) * f)

    def phase(self, x0):
        return outer4([np.exp(-1j * self.p1 * xx) for xx in x0], self.N)

    def source_site(self, x0, sigma):
        ph = self.phase(x0)
        return [ph if al == sigma else np.zeros_like(ph) for al in range(4)]

    def source_cell(self, c0, sigma):
        ph = self.phase(c0) * self.b / 9.0
        return [ph if al == sigma else np.zeros_like(ph) for al in range(4)]

    def column_norms(self, srcfun, chunk=50000):
        """n(x) = || (g src)(x) ||_{4x4}, block [alpha, sigma]."""
        N = self.N
        blk = np.empty((N ** 4, 4, 4), np.complex64)
        for sg in range(4):
            psi = self.apply_g_mom(srcfun(sg))
            for al in range(4):
                blk[:, al, sg] = self.to_pos(psi[al]).ravel()
                psi[al] = None
            del psi
        n = np.empty(N ** 4)
        for i in range(0, N ** 4, chunk):
            n[i:i + chunk] = opnorm4(blk[i:i + chunk].astype(np.complex128))
        del blk
        return n.reshape((N,) * 4)

    def apply_m_pos(self, psi_pos):
        N, Nc = self.N, self.Nc
        fp = [self.to_mom(psi_pos[..., al]) for al in range(4)]
        dp = [self.dA * fp[al] for al in range(4)]
        dp = self.gam_apply(self.dS, fp, dp, 1j)
        out = np.stack([self.to_pos(dp[al]) for al in range(4)], axis=-1)
        cm = psi_pos.reshape(Nc, 3, Nc, 3, Nc, 3, Nc, 3, 4).mean(axis=(1, 3, 5, 7))
        out = out + np.broadcast_to(cm[:, None, :, None, :, None, :, None, :], (Nc, 3) * 4 + (4,)).reshape((N,) * 4 + (4,))
        return out

    def residual(self, src, sigma, target):
        psi = self.apply_g_mom(src)
        pos = np.stack([self.to_pos(psi[al]) for al in range(4)], axis=-1)
        r = self.apply_m_pos(pos)
        for site, val in target:
            r[tuple(site) + (sigma,)] -= val
        return float(np.abs(r).max())


if __name__ == "__main__":
    Nc = int(sys.argv[1])
    gs = GSolver(Nc)
    print("class norm check", gs.check_norm)
    x0 = (4, 3, 5, 3)
    print("site residual", max(gs.residual(gs.source_site(x0, sg), sg, [(x0, 1.0)]) for sg in range(4)))
    c0 = (4, 1, 4, 4)
    tgt = [(tuple(c + o for c, o in zip(c0, oo)), 1 / 9.0) for oo in itertools.product((-1, 0, 1), repeat=4)]
    print("cell residual", max(gs.residual(gs.source_cell(c0, sg), sg, tgt) for sg in range(4)))
