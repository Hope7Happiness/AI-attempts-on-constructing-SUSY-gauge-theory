"""Numerical cross-check only. The existence proofs are in spokes.md.

Use all fine offsets, including tails, turns and the b^-4 tilt.
The O(b) reduction uses the same grouping as check_paths.py.
"""
from cmath import exp
from itertools import permutations
from math import acos, pi, prod

import numpy as np
from scipy.optimize import root

AXES = range(4)
ORDERS = tuple(permutations(AXES))
A = pi/4
checks = 0


def require(ok, detail):
    global checks
    if not ok:
        raise ArithmeticError(detail)
    checks += 1


def parameters(name, data):
    th = [0.0]*4
    alpha, beta = [0.0]*4, [0.0]*4
    if name == "A":
        c, = data
        th = [A, A, c, c]
    elif name == "B":
        alpha[0], beta[0] = data
    elif name == "C":
        x1, x2, c = data
        th = [A, c, A, c]
        for i, x in enumerate((x1, x2)):
            alpha[i] = acos(x)
            beta[i] = -alpha[i]
    else:
        raise ValueError(name)
    return th, alpha, beta


class Columns:
    def __init__(self, b):
        self.b, self.r = b, b//4096
        require(self.r > 0, "radius")
        r = self.r
        self.t = t = np.arange(-2*b+2, 2*b-1, dtype=np.int64)
        k = t % b
        self.radial = 2*(t//b) + (np.minimum(k, r)+np.maximum(0, k-b+r))/r
        self.tri1 = np.maximum(0., 1.-np.abs(k-b//3)/r)
        self.tri2 = np.maximum(0., 1.-np.abs(k-2*b//3)/r)
        m = t+2*b-2
        count = np.zeros_like(t)
        for j, scale in enumerate((1, -4, 6, -4, 1)):
            h = np.maximum(m-j*b+1, 0)
            count += scale*(h*(h+1)*(h+2)//6)
        require(np.min(count) == 1 and np.max(count) == b*(2*b*b+1)//3, "counts")
        require(5*(4*b)**3 < 2**63, "intermediate counts fit")
        self.p = count.astype(np.float64)/float(b**4)
        self.stay = (k == 0)
        require(abs(self.p.sum()-1) < 1e-12, "mass")
        require(abs(self.p[self.stay].sum()-1/b) < 1e-14, "residues")
        self.steps = []
        s = b
        while s > 1:
            s, rem = divmod(s, 3)
            require(rem == 0, "ternary")
            self.steps.extend((i, s) for i in AXES)

    def means(self, name, args):
        theta, alpha, beta = parameters(name, args)
        b = self.b
        tau = [((i == 0)-2*theta[i])/b**4 for i in AXES]
        prefixes, plain, stay, leave = [], [], [], []
        for i in AXES:
            t = self.t
            phase = (tau[i]*t + theta[i]*self.radial
                     + alpha[i]*self.tri1 + beta[i]*self.tri2)
            phasor = np.exp(1j*phase)
            prefixes.append(phasor[2*b-2:3*b-2])
            plain.append(np.dot(self.p, np.exp(1j*tau[i]*t)))
            stay.append(np.dot(self.p[self.stay], phasor[self.stay]))
            leave.append(np.dot(self.p, phasor)-stay[i])
        smooth = 0j
        for order in ORDERS:
            val = 1+0j
            suffix = 1+0j
            for i in reversed(order):
                val = stay[i]*val + leave[i]*suffix
                suffix *= plain[i]
            smooth += val/24

        # The uniform digit factors after leaving the union of lines
        # are independent of the prefix. Keep all of them.
        nonzero = [(exp(1j*s*tau[i])+exp(2j*s*tau[i]))/3 for i, s in self.steps]
        full = [z + 1/3 for z in nonzero]
        live = [0j]*4
        q = 0j
        for k, (i, s) in enumerate(self.steps):
            turns = sum(v for j, v in enumerate(live) if j != i)
            q += turns*nonzero[k]*prod(full[k+1:])
            live = [v/3 for v in live]
            live[i] = prefixes[i][s::s].sum()/3**(k+1)
        q += sum(live) + 1/b**4
        return complex(q), complex(smooth)

    def solve(self, name, guess):
        def residual(args):
            q, n = self.means(name, args)
            if name == "A":
                return [n.real]
            if name == "B":
                return [q.real, q.imag]
            return [q.real, q.imag, n.real]

        sol = root(residual, guess, tol=1e-11)
        q, n = self.means(name, sol.x)
        require(np.max(np.abs(sol.fun)) < 1e-10, (name, sol))
        require(sol.success, (name, sol))
        if name != "B":
            require(pi/2 < sol.x[-1] < pi, (name, "interior"))
            require(abs(n) < 1e-10, ("N blind", n))
        if name != "A":
            require(abs(q) < 1e-10, ("Q blind", q))
        if name == "A":
            require(q.real > 0.5, "visible Q")
        if name == "B":
            require(all(abs(v) < pi for v in sol.x), "pulse bound")
            require(abs(n) > .9, "visible N")
        if name == "C":
            require(all(abs(x) < 1 for x in sol.x[:2]), "pulse box")
        params = " ".join(f"{v:.9f}" for v in sol.x)
        print(f"{self.b:5d}  {name}  {params:<38s}  |Q|={abs(q):.10f}  |N|={abs(n):.10f}")


def main():
    for b in (3**8, 3**9, 3**10):
        c = Columns(b)
        c.solve("A", [2.3])
        c.solve("B", [-2.16, 2.16])
        c.solve("C", [-.1, -.1, 2.3])
    print(f"PASS {checks} numerical checks at three ternary widths")


if __name__ == "__main__":
    main()
