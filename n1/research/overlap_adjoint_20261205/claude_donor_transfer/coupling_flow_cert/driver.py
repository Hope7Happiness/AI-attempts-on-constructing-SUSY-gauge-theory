# Adaptive bisection driver: a box is accepted when the rigorous enclosure gives |f| <= target on it;
# otherwise it is bisected along its widest (scaled) side.  Boxes not meeting the domain are discarded
# by a rigorous test.  Returns the max upper bound over accepted boxes (the certified bound).
import numpy as np, time


def run(evalf, LO, HI, target, domainf=None, scale=None, B=20000, minw=1e-7, maxevals=5e7, log=None,
        tag=''):
    d = LO.shape[1]
    scale = np.ones(d) if scale is None else np.asarray(scale, float)
    stack = [(LO, HI)]
    best = -np.inf; bestbox = None
    nev = 0; nacc = 0; ndisc = 0; t0 = time.time(); fails = []
    maxdepth_w = np.inf
    while stack:
        lo, hi = stack.pop()
        if lo.shape[0] > B:
            stack.append((lo[B:], hi[B:]))
            lo, hi = lo[:B], hi[:B]
        if domainf is not None:
            keep = domainf(lo, hi)
            ndisc += int(np.sum(~keep))
            lo, hi = lo[keep], hi[keep]
            if lo.shape[0] == 0:
                continue
        ub = evalf(lo, hi)
        nev += lo.shape[0]
        ok = np.isfinite(ub) & (ub <= target)
        if np.any(ok):
            i = np.argmax(np.where(ok, ub, -np.inf))
            if ub[i] > best:
                best = ub[i]; bestbox = (lo[i].copy(), hi[i].copy())
            nacc += int(np.sum(ok))
            maxdepth_w = min(maxdepth_w, float(np.min(np.max((hi[ok] - lo[ok]) * scale, axis=1))))
        bad = ~ok
        if np.any(bad):
            lo, hi = lo[bad], hi[bad]
            w = (hi - lo) * scale
            j = np.argmax(w, axis=1)
            if np.any(w[np.arange(len(j)), j] < minw):
                small = w[np.arange(len(j)), j] < minw
                fails.append((lo[small][:5], hi[small][:5], ub[bad][small][:5]))
                return dict(ok=False, best=best, nev=nev, fails=fails, tag=tag)
            mid = 0.5 * (lo[np.arange(len(j)), j] + hi[np.arange(len(j)), j])
            lo2 = lo.copy(); hi1 = hi.copy()
            hi1[np.arange(len(j)), j] = mid
            lo2[np.arange(len(j)), j] = mid
            stack.append((np.concatenate([lo, lo2]), np.concatenate([hi1, hi])))
        if nev > maxevals:
            return dict(ok=False, best=best, nev=nev, fails=['maxevals'], tag=tag)
        if log is not None and nev // 200000 != (nev - lo.shape[0]) // 200000:
            log('%s nev=%d acc=%d disc=%d best=%.6f stack=%d t=%.1fs' % (
                tag, nev, nacc, ndisc, best, sum(s[0].shape[0] for s in stack), time.time() - t0))
    return dict(ok=True, best=float(best), bestbox=bestbox, nev=nev, nacc=nacc, ndisc=ndisc,
                minw=maxdepth_w, time=time.time() - t0, tag=tag)


def grid(lo, hi, n):
    """Uniform initial grid; lo, hi, n per dimension."""
    axes = [np.linspace(l, h, k + 1) for l, h, k in zip(lo, hi, n)]
    mesh_lo = np.meshgrid(*[a[:-1] for a in axes], indexing='ij')
    mesh_hi = np.meshgrid(*[a[1:] for a in axes], indexing='ij')
    LO = np.stack([m.ravel() for m in mesh_lo], axis=1)
    HI = np.stack([m.ravel() for m in mesh_hi], axis=1)
    return LO, HI
