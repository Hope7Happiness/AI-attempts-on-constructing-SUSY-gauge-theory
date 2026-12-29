"""Admission of the Spokes centers, with separately coded phase means.

Numerical cross-check only. Written from spokes.md; shares no code with
check_examples.py. An argument list selects ternary exponents.
The uniform tilt changes a phase mean by at most 8b*max|tau| = O(b^-3)
(< 1e-10 at b=6561) and a plaquette angle by zero, so it is dropped.
"""
import sys
from itertools import permutations
from math import pi, sin

import numpy as np
from scipy.optimize import root

COLLAR = 1 / 120                       # fundamental operator chord


class Phases:
    def __init__(self, b):
        self.b, self.r = b, b // 4096
        self.levels = round(np.log(b) / np.log(3))
        if 3**self.levels != b or self.r < 1:
            raise ValueError(b)
        t = np.arange(0, 2 * b - 1)
        m = (2 * b - 2 - t).astype(np.longdouble)     # law is even; use its tail side
        num = (m + 1) * (m + 2) * (m + 3) / 6
        k = np.maximum(m - b, -1)
        num -= 4 * (k + 1) * (k + 2) * (k + 3) / 6
        half = (num / np.longdouble(b)**4).astype(float)
        self.t = np.arange(-2 * b + 2, 2 * b - 1)
        self.p = np.concatenate([half[:0:-1], half])
        if abs(self.p.sum() - 1) > 1e-11:
            raise ArithmeticError('mass')
        self.stay = self.t % b == 0

    def pulse(self, t, a1, a2):
        b, r = self.b, self.r
        k = t % b
        return (a1 * np.maximum(0, 1 - np.abs(k - b // 3) / r)
                + a2 * np.maximum(0, 1 - np.abs(k - 2 * b // 3) / r))

    def line(self, t, th, a1, a2):
        """Angle from the root to signed position t on an axis line."""
        b, r = self.b, self.r
        k = t % b
        return (th * (2 * (t // b) + (np.minimum(k, r) + np.maximum(0, k - b + r)) / r)
                + self.pulse(t, a1, a2))

    def q(self, par):
        """First active axis i, stopped when a second axis turns."""
        b, J, tot = self.b, self.levels, self.b**-4.0
        for i, (th, a1, a2) in enumerate(par):          # i axes precede this one
            pre = [0j]
            for l in range(1, J + 1):                   # E[1(t!=0) e^{iL(t)}], l trits
                t = np.arange(b // 3**l, b, b // 3**l)
                pre.append(np.exp(1j * self.line(t, th, a1, a2)).sum() / 3**l)
            before, after = 3.0**-i, 3.0**-(3 - i)
            for l in range(1, J + 1):
                tot += 27.0**(1 - l) * ((1 - before) * pre[l - 1]
                                        + before * (1 - after) * pre[l])
            tot += 27.0**-J * pre[J]
        return tot

    def n(self, par):
        s, l = [], []
        for th, a1, a2 in par:
            e = self.p * np.exp(1j * self.line(self.t, th, a1, a2))
            s.append(e[self.stay].sum())
            l.append(e.sum() - s[-1])
        tot = 0j
        for o in permutations(range(4)):
            live = 1
            for i in o:
                tot += live * l[i] / 24
                live = live * s[i]
            tot += live / 24
        return tot

    def chord(self, par):
        """Max fundamental plaquette chord; adjoint angle phi has chord 2 sin(phi/4)."""
        b, near, single = self.b, [], 0.
        x = np.arange(b)
        for th, a1, a2 in par:
            a = self.line(x + 1, th, a1, a2) - self.line(x, th, a1, a2)
            near.append((a[0], a[-1]))
            single = max(single, np.abs(a).max())
        # A face touching a root contains one edge from each of two lines there.
        # Edges both leaving (or both entering) the root subtract; one of each adds.
        pair = 0.
        for i in range(4):
            for j in range(i):
                (oi, ii), (oj, ij) = near[i], near[j]
                pair = max(pair, abs(oi - oj), abs(ii - ij), abs(oi + ij), abs(ii + oj))
        return 2 * sin(max(single, pair) / 4)


def params(name, v):
    a = pi / 4
    if name == 'A':
        return [(a, 0, 0), (a, 0, 0), (v[0], 0, 0), (v[0], 0, 0)]
    if name == 'B':
        return [(0, v[0], v[1])] + [(0, 0, 0)] * 3
    x, y = np.arccos(np.clip(v[:2], -1, 1))
    return [(a, x, -x), (v[2], y, -y), (a, 0, 0), (v[2], 0, 0)]


def brute_force():
    """Compare chord() with every plaquette of small tori."""
    for b, r in ((9, 1), (27, 2), (27, 3)):
        g = Phases.__new__(Phases)
        g.b, g.r = b, r
        for name, v in (('A', [2.3]), ('B', [-2.1, 2.2]),
                        ('C', [-.15, .4, 2.0]), ('C', [.9, -.7, 1.7])):
            par, x, phi = params(name, v), np.indices((b,) * 4), []
            for i, p in enumerate(par):
                on = np.all([x[j] == 0 for j in range(4) if j != i], axis=0)
                t = np.arange(b)
                phi.append(np.where(on, (g.line(t + 1, *p) - g.line(t, *p))[x[i]], 0.))
            top = max(np.abs(phi[i] + np.roll(phi[j], -1, i)
                             - np.roll(phi[i], -1, j) - phi[j]).max()
                      for i in range(4) for j in range(i))
            if abs(2 * sin(top / 4) - g.chord(par)) > 1e-12:
                raise ArithmeticError((b, r, name))
    print("PASS largest chord on 12 small fields")


def main():
    brute_force()
    admitted = set()
    for J in map(int, sys.argv[1:] or (8, 9, 10, 11, 12, 13)):
        g = Phases(3**J)
        for name, guess in (('A', [2.3]), ('B', [-2.16, 2.16]), ('C', [-.1, -.1, 2.3])):
            def f(v):
                par = params(name, v)
                q, n = (g.q(par) if name != 'A' else 0), (g.n(par) if name != 'B' else 0)
                return {'A': lambda: [n.real], 'B': lambda: [q.real, q.imag],
                        'C': lambda: [q.real, q.imag, n.real]}[name]()
            sol = root(f, guess, tol=1e-11)
            par = params(name, sol.x)
            q, n, c = g.q(par), g.n(par), g.chord(par)
            if np.abs(sol.fun).max() > 1e-10:
                raise ArithmeticError((J, name, sol))
            if c < COLLAR:
                admitted.add((J, name))
            print(f"b=3^{J}={3**J:<8d} r={g.r:<4d}{name} |Q|={abs(q):.10f} |N|={abs(n):.10f}"
                  f" chord={c:.5f} chord/collar={c / COLLAR:8.3f}"
                  f" {'admitted' if c < COLLAR else 'OUTSIDE'}  {np.round(sol.x, 9)}", flush=True)

    if not sys.argv[1:]:
        if admitted != {(12, 'B'), (13, 'A'), (13, 'B'), (13, 'C')}:
            raise ArithmeticError(admitted)
        print('PASS first admitted widths')


if __name__ == '__main__':
    main()
