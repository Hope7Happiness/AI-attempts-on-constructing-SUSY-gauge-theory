"""Free blocked symbol eps_b of [BAS] T2 / [BASC] T2(b), vectorized; b odd >=3 or b=None (b->infinity).
Pieces: P=b sin(p/b), Sigma=P.P, a=w0(omega0-k0), rho=(1/b) sum_{l!=0} w_l g(t_l),
Ntil=a^2+2a P.rho+Sigma rho.rho, f=Sigma+(b theta)^2 Ntil, alpha=(Sigma-(b theta)^2 Ntil)/f,
beta=2 b theta (aP+Sigma rho)/f."""
import numpy as np
TWO_PI = 2*np.pi

def alias_set(b, K=None):
    if b is None:
        r = np.arange(-K, K+1)
    else:
        h = (b-1)//2
        r = np.arange(-h, h+1) if K is None else np.arange(-min(h, K), min(h, K)+1)
    L = np.stack(np.meshgrid(r, r, r, r, indexing='ij'), -1).reshape(-1, 4)
    nz = np.any(L != 0, axis=1)
    return L[nz]

def boxf(b, z):
    # beta_b(z)=sin(bz/2)/(b sin(z/2)); z complex array
    num = np.sin(b*z/2); den = b*np.sin(z/2)
    small = np.abs(den) < 1e-300
    out = np.where(small, 1.0+0j, num/np.where(small, 1.0, den))
    return out

def gfun(t):
    u = 1-np.cos(t)
    U = u.sum(-1); e = U**2-(u**2).sum(-1)
    om = np.sqrt(1+e+0j); k = U-1
    return np.sin(t)/(om+k)[..., None]

def pieces(p, b, K=None, budget=400000):
    """p: (P,4) complex. Returns dict of P,Sigma,a,rho,f,alpha,beta. budget: max points*aliases per block."""
    p = np.asarray(p, dtype=complex)
    if len(p) > 64:
        ds = [pieces(p[i:i+64], b, K, budget) for i in range(0, len(p), 64)]
        return {k: np.concatenate([d[k] for d in ds]) for k in ds[0]}
    L = alias_set(b, K)
    chunk = max(1, budget//max(1, len(p)))
    if b is None:
        P = p.copy()
        w0 = np.prod(np.where(np.abs(p) < 1e-300, 1.0, np.sin(p/2)/np.where(np.abs(p) < 1e-300, 1.0, p/2))**2, -1)
        a = 2*w0
        bth = 2.0
    else:
        t0 = p/b
        P = b*np.sin(t0)
        w0 = np.prod(boxf(b, t0)**2, -1)
        u = 1-np.cos(t0); U = u.sum(-1); e = U**2-(u**2).sum(-1)
        a = w0*(np.sqrt(1+e+0j)-(U-1))
        bth = 2*b/(b+1)
    rho = np.zeros_like(p)
    for i in range(0, len(L), chunk):
        l = L[i:i+chunk]
        q = p[:, None, :]+TWO_PI*l[None, :, :]
        if b is None:
            sq = np.sin(p/2)[:, None, :]
            w = np.prod((2*sq/q)**2, -1)
            g = 2*q/(q*q).sum(-1)[..., None]
            rho += (w[..., None]*g).sum(1)
        else:
            t = q/b
            w = np.prod(boxf(b, t)**2, -1)
            rho += (w[..., None]*gfun(t)).sum(1)/b
    Sig = (P*P).sum(-1)
    Nt = a**2+2*a*(P*rho).sum(-1)+Sig*(rho*rho).sum(-1)
    f = Sig+bth**2*Nt
    alpha = (Sig-bth**2*Nt)/f
    beta = 2*bth*(a[:, None]*P+Sig[:, None]*rho)/f[:, None]
    return dict(P=P, Sig=Sig, a=a, rho=rho, Nt=Nt, f=f, alpha=alpha, beta=beta)

def nF(alpha, beta):
    c = np.concatenate([alpha[:, None], beta], 1)
    return np.linalg.norm(c.real, axis=1)+np.linalg.norm(c.imag, axis=1)
