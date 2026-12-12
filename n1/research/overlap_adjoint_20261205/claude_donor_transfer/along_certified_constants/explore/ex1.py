import sys, time, numpy as np
sys.path.insert(0, '.')
import fsym as F
b = int(sys.argv[1]); K = int(sys.argv[2]) if len(sys.argv) > 2 else 4
rng = np.random.default_rng(1)
pts = list(rng.uniform(-np.pi, np.pi, size=(150, 4)))
pts += [np.array([0.33554, 0.33554, 0.33554, np.pi]), np.array([0, 0, 0, 2.78]), np.array([0.01, 0.0, 0.0, 0.0]), np.array([0.3, 0.3, 0.3, 0.3])]
for eta in [0.0, 0.15, 0.3, 0.45, 0.6, 0.9]:
    t0 = time.time(); mx = 0; mn = 9; arg = None
    for k in pts:
        for sg in ([1, 1, 1, 1], [1, -1, 1, -1]):
            kk = k + 1j * eta * np.array(sg)
            X, _ = F.XK_dense(kk, b, K)
            s = np.linalg.svd(X, compute_uv=False)
            if 1 / s[-1] > mx: mx = 1 / s[-1]; arg = (k, sg)
            mn = min(mn, s[-1])
    print(b, eta, 'max||b||=%.4f' % mx, 'min smin=%.4f' % mn, 'at', np.round(arg[0], 3), arg[1], '%.1fs' % (time.time() - t0), flush=True)
