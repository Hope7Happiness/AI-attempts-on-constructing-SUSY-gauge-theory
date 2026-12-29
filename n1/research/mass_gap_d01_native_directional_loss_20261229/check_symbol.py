"""Diagnostic actual Wilson polar matrix in one coarse Bloch fiber.

We reduce by charged translations, use a small common angle
parameter at width three, and check the linear coefficient and
the chiral projections. These are numerical tests only.
"""
from itertools import product

import numpy as np


def spin():
    eye = np.eye(2, dtype=complex)
    zero = np.zeros_like(eye)
    pauli = [np.array([[0, 1], [1, 0]]), np.array([[0, -1j], [1j, 0]]),
             np.diag([1, -1])]
    gamma = [np.block([[zero, -1j*s], [1j*s, zero]]) for s in pauli]
    gamma.append(np.block([[zero, eye], [eye, zero]]))
    return gamma, np.diag([1., 1., -1., -1.])


def maxerr(a):
    return float(np.max(np.abs(a)))


checks = 0


def require(ok, detail):
    global checks
    if not ok:
        raise ArithmeticError(detail)
    checks += 1


def check(eps, charge):
    # One charged eigenline of the adjoint action. The PI seam
    # rotation and the AP spin sign cancel. Restrict to k=0
    # under translations by b.
    b = 3
    theta = (0.7, 1.8, 0.7, 1.8)
    amp = (1.2, -0.8, 0., 0.)
    gamma, chir = spin()
    sites = list(product(range(b), repeat=4))
    index = {x: j for j, x in enumerate(sites)}
    n = len(sites)
    c = np.kron(np.eye(n), chir)
    eye = np.eye(4*n)
    w = -eye.astype(complex)
    for i in range(4):
        step = np.zeros((n, n), dtype=complex)
        for j, x in enumerate(sites):
            k = x[i]
            y = x[:i]+((k+1) % b,)+x[i+1:]
            angle = ((i == 0)-2*theta[i])/b**4
            if not any(x[:i]+x[i+1:]):
                angle += theta[i]*(k != 1)
                angle += amp[i]*(1, -2, 1)[k]
            step[j, index[y]] = np.exp(1j*charge*eps*angle)
        w += np.kron(np.eye(n)-(step+step.conj().T)/2, np.eye(4))
        w += np.kron((step-step.conj().T)/2, gamma[i])
    kernel = c @ w
    require(maxerr(kernel-kernel.conj().T) < 1e-13, "Hermitian kernel")
    t, basis = np.linalg.eigh(kernel)
    require(np.min(np.abs(t)) > .9, "sign gap")
    sign = (basis * np.sign(t)) @ basis.conj().T
    d = (eye+c@sign)/2
    require(maxerr(d+d.conj().T-2*d.conj().T@d) < 3e-13, "GW")
    p = np.tile(np.eye(4), (n, 1))/b**2
    coeff = 1j*charge*gamma[0]/(2*b**4)
    compressed = p.conj().T @ d @ p
    err = maxerr(compressed/eps-coeff)
    require(err < eps*.2, ("linear term", err))
    _, s, vh = np.linalg.svd(d)
    require(s[-5] > .7 and maxerr(s[-4:] * (2*b**4)/eps - 1) < .005, s[-5:])
    low = vh[-4:].conj().T
    e = low @ low.conj().T
    require(maxerr(e@c-c@e) < 1e-11, "even spectral projection")
    require(abs(np.trace(e@c)) < 1e-11, "two per chirality per charge")
    centered = np.linalg.inv(d)-eye
    require(maxerr(centered@c+c@centered)*eps < 2e-6, "opposite only")
    z = p.conj().T@e@centered@e@p
    require(maxerr(z*eps/(2*b**4)+1j*charge*gamma[0]) < .005, "inverse sign")
    return err


def main():
    for charge in (-1, 1):
        a, b = (check(eps, charge) for eps in (1/2048, 1/4096))
        require(.44*a < b < .56*a, (a, b))
        print(f"charge {charge:+d} first derivative errors {a:.4e}, {b:.4e}")
    print(f"PASS {checks} numerical checks in the zero coarse-momentum charged fibers")


if __name__ == "__main__":
    main()
