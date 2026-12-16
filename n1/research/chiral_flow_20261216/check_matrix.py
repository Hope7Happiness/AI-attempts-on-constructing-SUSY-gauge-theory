"""Small thermal adjoint half-overlap matrices. No gauge-ensemble sampling."""
from itertools import product
import numpy as np


def check(seed, lengths):
    rng = np.random.default_rng(seed)
    eye = np.eye
    kron = np.kron
    pauli = np.array([[[0, 1], [1, 0]], [[0, -1j], [1j, 0]],
                      [[1, 0], [0, -1]]])
    gamma = [kron(pauli[0], x) for x in pauli]+[kron(pauli[1], eye(2))]
    chirality = kron(pauli[2], eye(2))
    sites = list(product(*(range(n) for n in lengths)))
    n = len(sites)
    index = {x: j for j, x in enumerate(sites)}
    G = kron(eye(n), kron(chirality, eye(3)))
    I = eye(12*n)
    H = -I.astype(complex)
    links = np.empty((4, n, 2, 2), complex)
    shifts = np.empty((4, n), int)
    for mu in range(4):
        T = np.zeros((3*n, 3*n))
        for j, x in enumerate(sites):
            y = list(x)
            y[mu] = (y[mu]+1) % lengths[mu]
            k = shifts[mu, j] = index[tuple(y)]
            axis = rng.normal(size=3)
            angle = rng.uniform(0, .0007)
            U = (np.cos(angle)*eye(2)+1j*np.sin(angle) *
                 np.tensordot(axis/np.linalg.norm(axis), pauli, axes=1))
            links[mu, j] = U
            adj = np.einsum('aij,bji->ab', pauli, U@pauli@U.conj().T).real/2
            sign = -1 if mu == 3 and y[mu] == 0 else 1
            T[3*j:3*j+3, 3*k:3*k+3] = sign*adj
        T = np.einsum('iajb,st->isajtb', T.reshape(n,3,n,3),
                      eye(4)).reshape(12*n, 12*n)
        gam = kron(eye(n), kron(gamma[mu], eye(3)))
        H += I-(T+T.T)/2+gam@(T-T.T)/2
    cap = max(np.linalg.norm(links[m,j]@links[l,shifts[m,j]] -
                             links[l,j]@links[m,shifts[l,j]], ord=2)
              for m in range(4) for l in range(m) for j in range(n))
    assert 0 < cap < 1/240
    H = G@H
    err = lambda x: np.linalg.norm(x, ord='fro')/np.sqrt(len(x))
    assert err(H-H.conj().T) < 1e-12
    ev, V = np.linalg.eigh(H)
    assert min(ev**2) >= .5
    D = (I+G@((V*np.sign(ev))@V.conj().T))/2
    assert err(D+D.conj().T-2*D.conj().T@D) < 1e-12
    A = G@D
    lam, V = np.linalg.eigh(A)
    v = np.sort(lam**2).reshape(-1,4)
    assert np.max(np.ptp(v, axis=1)) < 1e-11
    v = v.mean(axis=1)
    assert min(v) > 0
    K = np.linalg.inv(D)-I
    assert err(G@K+K@G) < 1e-11
    d = 1/max(lengths)
    B = np.linalg.inv(d*I+(1-d)*D)
    B = (B-B.conj().T)/(2*(1-d))
    w = 1-v
    for z in (.5, .2, .04):
        q = z*z*d**4*w*w/(v*(v+d*d*w))
        actual = (z*d)**2*abs(np.linalg.norm(K-B, 'fro'))**2/4
        target = sum(q*d*d*w/(v+d*d*w))
        np.testing.assert_allclose(actual, target, rtol=2e-11, atol=1e-18)
        def logp(m):
            return np.linalg.slogdet(m*I+(1-m)*D)[1]/2
        a = (1+np.sqrt(1-4*z*z))/2
        val = logp(d*np.sqrt(a))+logp(d*np.sqrt(1-a))-logp(d)-logp(0)
        np.testing.assert_allclose(val, np.log1p(q).sum(), atol=2e-11, rtol=0)
    for R, endpoint in ((2, .5), (3, .75), (4, 1.)):
        T = R/endpoint
        heat = np.exp(-T*lam**2)
        def calculus(f):
            return (V*f)@V.conj().T
        g = calculus((1-heat)/lam)
        assert err((I-calculus(heat))@K - (g@G-I+calculus(heat))) < 1e-11
        tail = calculus(heat*(abs(lam)>endpoint))@K
        assert np.linalg.norm(tail,2) <= np.exp(-T*endpoint**2)/endpoint+1e-12
        L = calculus(heat*(abs(lam)<=endpoint))@K
        assert err(G@L+L@G) < 1e-11
    print("PASS", lengths, "plaquette cap", cap, "min v", min(v))


if __name__ == "__main__":
    check(311, (2,2,2,2))
    check(319, (2,2,2,4))
    check(373, (2,3,2,4))
