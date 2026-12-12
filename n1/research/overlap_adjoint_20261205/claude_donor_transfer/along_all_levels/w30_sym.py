"""W30 (Issue #305, adjoint_overlap, C15 'coarse-level gaps', route `massive`, all block factors).  Float64, not certified.
Free level-b symbols for the step level b -> level 3b (b = 1, 3, 9, 27, 81, inf), conventions of W28 w28_sym.py:
  v_b(p) = theta_b sum_{n in {-h..h}^4} w(t_n) g(t_n),  t_n = (p + 2 pi n)/b,  theta_b = 2/(b+1),  h = (b-1)/2,
           w(t) = prod_mu [sin(b t_mu/2)/(b sin(t_mu/2))]^2,  g(t) = sin t/(omega+k),  k = sum(1-cos t)-1,  omega = (k^2+|sin t|^2)^1/2
           ([BAS] T2, [bus] (2.1)); b = 1: v_1 = w (overlap, [biva 277]);
           b = inf: v_inf(p) = 4 sum_n prod_mu [2 sin(p_mu/2)/(p_mu+2 pi n_mu)]^2 (p+2 pi n)/|p+2 pi n|^2  ([bus] section 8);
           truncation |n|_inf <= KT (b = 81, inf: KT = 13; b <= 27 exact).
  D_b = (1 - i v_b.g)^{-1},  c_b = chir(2 D_b - 1) = chir (1 + i v_b.g)^2/(1 + v_b^2)   (free symbol of art_b, [BAS] T2).
  Step b -> 3b: aliases p_l = (k + 2 pi l)/3, l in {0,1,2}^4, q_l = e^{i p_l.1} prod (1+2cos p_l)/3 (centre block, [acb] L1.1),
           t = (b+1)/(3b+1),  v_c = t sum_l |q_l|^2 v_b(p_l)  (= v_{3b}(k), [at] (3.13)),  kappa = t/(t + v_c^2),
           b_hat = X_K^{-1} = 1 + i H_b,  b_ll' = delta (1 - i v_l.g) + kappa conj(q_l) q_l' (1 - i v_l.g) i v_c.g (1 + i v_l'.g).
"""
import os
for _v in ("OPENBLAS_NUM_THREADS", "OMP_NUM_THREADS", "VECLIB_MAXIMUM_THREADS"):
    os.environ.setdefault(_v, "1")
import sys, itertools, math
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))


def route_dir(name):
    return os.path.join(HERE, "..", name)


sys.path.insert(0, route_dir("along_uniform_inverse"))
import w28_sym as S28                                            # noqa: E402  (GAMMA, CHIR, slash, LS: W27/W28 conventions)

GAMMA, CHIR, I4, LS, slash = S28.GAMMA, S28.CHIR, S28.I4, S28.LS, S28.slash
TWO_PI = 2 * np.pi
KT_DEFAULT = {1: None, 3: None, 9: None, 27: None, 81: 13, 0: 13}     # 0 = b -> infinity


def theta_step(b):
    """t = theta_{3b}/theta_b = (b+1)/(3b+1); b = 0 (infinity): 1/3."""
    return 1.0 / 3.0 if b == 0 else (b + 1.0) / (3.0 * b + 1.0)


def alias_half(b, KT):
    h = KT if b == 0 else (b - 1) // 2
    if KT is not None:
        h = min(h, KT)
    return h


def alias_chunks(b, KT, chunk):
    """aliases n in {-h..h}^4 generated lazily in chunks (m,4) float (never the full box: 81^4 = 4.3e7 points)."""
    h = alias_half(b, KT); w = 2 * h + 1; tot = w ** 4
    for s in range(0, tot, chunk):
        idx = np.arange(s, min(tot, s + chunk), dtype=np.int64)
        out = np.empty((len(idx), 4))
        for mu in (3, 2, 1, 0):
            idx, r = np.divmod(idx, w)
            out[:, mu] = r - h
        yield out


def _g(t):
    """sin t/(omega+k), stable for k<0: s (omega-k)/|s|^2."""
    s = np.sin(t)
    U = np.sum(2 * np.sin(t / 2) ** 2, -1)
    k = U - 1
    ss = np.sum(s * s, -1)
    om = np.sqrt(k * k + ss)
    pos = k >= 0
    den = np.where(pos, om + k, 1.0)
    inv = np.where(pos, 1.0 / den, (om - k) / np.where(pos, 1.0, ss))
    return s * inv[..., None]


def v_direct(p, b, KT="default", budget=400_000):
    """v_b at real points p (n,4).  Work arrays (n_points x n_aliases x 4) limited to `budget` point-alias pairs
    (about 13 MB per float64 work array)."""
    if KT == "default":
        KT = KT_DEFAULT.get(b)
    p = np.atleast_2d(np.asarray(p, float))
    if b == 1:
        return _g(p)
    out = np.zeros_like(p)
    if len(p) > 64:
        for i in range(0, len(p), 64):
            out[i:i + 64] = v_direct(p[i:i + 64], b, KT, budget)
        return out
    ch = max(1, budget // len(p))
    for L in alias_chunks(b, KT, ch):
        q = p[:, None, :] + TWO_PI * L[None, :, :]
        if b == 0:
            sp = np.sin(p / 2)[:, None, :]
            z = q == 0
            w = np.prod(np.where(z, 1.0, 2 * sp / np.where(z, 1.0, q)) ** 2, -1)     # factor -> 1 at q_mu = 0
            out += np.einsum('nm,nmc->nc', w, q / np.sum(q * q, -1)[..., None])
        else:
            t = q / b
            den = b * np.sin(t / 2)
            z = np.abs(den) < 1e-300
            w = np.prod(np.where(z, 1.0, np.sin(q / 2) / np.where(z, 1.0, den)) ** 2, -1)   # beta_b(0) = 1
            out += np.einsum('nm,nmc->nc', w, _g(t))
        del q
    return out * (4.0 if b == 0 else 2.0 / (b + 1))


def vtable(b, N, KT="default", verbose=False):
    """v_b on the antiperiodic grid p_m = 2 pi (m + 1/2)/N, m = 0..N-1 (N even), shape (N,N,N,N,4).
    Hyperoctahedral reduction: v_mu odd in p_mu, even in p_nu (nu != mu), covariant under permutations."""
    assert N % 2 == 0
    half = N // 2
    absvals = (2 * np.arange(half) + 1) * np.pi / N                   # |p| values
    reps = np.array(list(itertools.combinations_with_replacement(range(half), 4)))
    vr = np.zeros((len(reps), 4))
    B = 32
    for i in range(0, len(reps), B):
        vr[i:i + B] = v_direct(absvals[reps[i:i + B]], b, KT)
        if verbose and i % (B * 20) == 0:
            print("vtable b=%s N=%d %d/%d" % (b, N, i, len(reps)), flush=True)
    m = np.arange(N)
    pm = TWO_PI * (m + 0.5) / N
    pm = np.where(pm > np.pi, pm - TWO_PI, pm)                        # representative in (-pi, pi)
    ia = np.rint((np.abs(pm) * N / np.pi - 1) / 2).astype(int)          # index into absvals
    sg = np.sign(pm)
    G = np.stack(np.meshgrid(m, m, m, m, indexing='ij'), -1).reshape(-1, 4)
    A = ia[G]
    order = np.argsort(A, axis=1, kind='stable')
    As = np.take_along_axis(A, order, 1)
    code = ((As[:, 0] * half + As[:, 1]) * half + As[:, 2]) * half + As[:, 3]
    codes_r = ((reps[:, 0] * half + reps[:, 1]) * half + reps[:, 2]) * half + reps[:, 3]
    pos = np.searchsorted(codes_r, code)
    inv = np.argsort(order, axis=1)
    V = np.take_along_axis(vr[pos], inv, 1) * sg[G]
    return V.reshape(N, N, N, N, 4)


class Level:
    """free symbols of the step level b -> 3b at coarse momenta given by integer indices on the N_c torus
    (k = 2 pi (n + 1/2)/N_c) or by real k (direct evaluation)."""

    def __init__(self, b, KT="default"):
        self.b = b
        self.KT = KT_DEFAULT.get(b) if KT == "default" else KT
        self.t = theta_step(b)
        self.tab = {}

    def table(self, N):
        if N not in self.tab:
            self.tab[N] = vtable(self.b, N, self.KT)
        return self.tab[N]

    def alias_from_index(self, nidx, Nc):
        """nidx: (nk,4) ints in [0,Nc).  p_l index m = n + Nc l."""
        N = 3 * Nc
        T = self.table(N)
        m = nidx[:, None, :] + Nc * LS[None, :, :]                       # (nk,81,4)
        v = T[m[..., 0], m[..., 1], m[..., 2], m[..., 3]]                # (nk,81,4)
        P = TWO_PI * (m + 0.5) / N
        return self._finish(P, v)

    def alias_from_k(self, k):
        k = np.atleast_2d(np.asarray(k, float))
        P = (k[:, None, :] + TWO_PI * LS[None]) / 3.0
        v = v_direct(P.reshape(-1, 4), self.b, self.KT).reshape(P.shape)
        return self._finish(P, v)

    def _finish(self, P, v):
        beta = (1 + 2 * np.cos(P)) / 3
        amp = np.prod(beta, -1)
        q = np.exp(1j * P.sum(-1)) * amp
        qs = np.exp(-1j * P.sum(-1)) * amp
        vc = self.t * np.sum((amp * amp)[..., None] * v, axis=-2)       # (nk,4)
        vv = np.sum(vc * vc, -1)
        return dict(P=P, v=v, q=q, qs=qs, vc=vc, vv=vv, kap=self.t / (self.t + vv))


def dense(A, i):
    """dense 324x324 objects at one coarse momentum (index i of a batch from alias_from_*)."""
    v = A['v'][i]; q = A['q'][i]; qs = A['qs'][i]; vc = A['vc'][i]; vv = A['vv'][i]
    n = 324
    Vs = slash(v)                                                       # (81,4,4)
    Dl = np.einsum('lab,l->lab', I4 + 1j * Vs, 1.0 / (1 + np.sum(v * v, -1)))
    D = np.zeros((n, n), complex); E = np.zeros((n, n), complex); Dinv = np.zeros((n, n), complex)
    for l in range(81):
        sl = slice(4 * l, 4 * l + 4)
        D[sl, sl] = Dl[l]; E[sl, sl] = CHIR @ (2 * Dl[l] - I4); Dinv[sl, sl] = I4 - 1j * Vs[l]
    Q = np.zeros((4, n), complex)
    for l in range(81):
        Q[:, 4 * l:4 * l + 4] = q[l] * I4
    vcs = slash(vc)
    Dc = (I4 + 1j * vcs) / (1 + vv)
    ec = CHIR @ (2 * Dc - I4)
    chi = np.kron(np.eye(81), CHIR)
    P = Q.conj().T @ Q
    eW = Q.conj().T @ ec @ Q + chi @ (np.eye(n) - P)
    XK = 0.5 * (np.eye(n) + eW @ E)
    Z = np.zeros((n, 4), complex)
    for l in range(81):
        Z[4 * l:4 * l + 4] = qs[l] * (I4 - 1j * Vs[l])
    H = np.zeros((n, n), complex)
    for l in range(81):
        H[4 * l:4 * l + 4, 4 * l:4 * l + 4] = -Vs[l]
    H += A['kap'][i] * Z @ vcs @ Z.conj().T
    return dict(D=D, E=E, Dinv=Dinv, Q=Q, Dc=Dc, ec=ec, chi=chi, P=P, eW=eW, XK=XK, H=H, bhat=np.eye(n) + 1j * H)


def Hb_norm(A, i):
    """||H_b(k)|| via the closed form (Hermitian 324x324)."""
    d = dense(A, i)
    return float(np.max(np.abs(np.linalg.eigvalsh(0.5 * (d['H'] + d['H'].conj().T)))))
