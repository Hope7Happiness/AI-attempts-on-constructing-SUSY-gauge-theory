"""Finite checks for overlap_composite_products_dec25.md.

A linear toy model of the two recursions, the exponents with every bound
saturated, the Taylor remainder of a product, and the reflection of the
stencils. No estimate of the packets, no limit and no interacting integral
is tested.
"""
import importlib.util
from itertools import combinations, product
from math import exp, log
from pathlib import Path

import numpy as np

_file = Path(__file__).with_name('check_overlap_composite_step_dec25.py')
_spec = importlib.util.spec_from_file_location('composite_step', _file)
step = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(step)


# ---- the recursions (5) and (6) on a toy model -----------------------------------

class Toy:
    """Arrays with DIM components and one position per label on a line.

    An array at a root of level s is a tensor (component, position, ...), with
    positions on the finest sites. Tests are functions of the positions.
    """
    CHILDREN, LEVELS, DIM, READ = 2, 3, 4, 2

    def __init__(self, rng):
        self.fine = self.CHILDREN**self.LEVELS
        self.read = rng.normal(size=(self.READ, self.DIM))
        self.stencil = rng.normal(size=(self.DIM, self.READ))
        self.stencil = self.stencil @ np.linalg.inv(self.read @ self.stencil)
        self.linear = [np.eye(self.DIM) + .3 * rng.normal(size=(self.DIM, self.DIM))
                       for _ in range(self.LEVELS)]
        self.bilinear = [rng.normal(size=(self.DIM,) * 3) for _ in range(self.LEVELS)]
        self.matrix = [None] * self.LEVELS
        for one in [self.columns(1)]:            # the matrices from a single label
            self.column = {1: one}

    def roots(self, s):
        return range(self.CHILDREN**s)

    def children(self, o):
        return [self.CHILDREN * o + j for j in range(self.CHILDREN)]

    def columns(self, k):
        """D_s^o for tests on the diagonal of k positions, and the matrices."""
        top = []
        for o in self.roots(self.LEVELS):
            d = np.zeros((self.DIM, self.READ) + (self.fine,) * k)
            d[(slice(None), slice(None)) + (o,) * k] = self.stencil
            top.append(d)
        out = {self.LEVELS: top}
        for s in reversed(range(self.LEVELS)):
            level = []
            for o in self.roots(s):
                b = sum(np.tensordot(self.linear[s], out[s + 1][u], 1)
                        for u in self.children(o)) / self.CHILDREN
                m = self.read @ b.reshape(b.shape[:2] + (-1,)).sum(-1)
                if self.matrix[s] is None:
                    self.matrix[s] = m
                assert np.allclose(m, self.matrix[s])      # the same at all roots
                level.append(np.moveaxis(np.tensordot(b, np.linalg.inv(m), (1, 0)), -1, 1))
            out[s] = level
        return out

    def lift(self, s, o, v, k):
        if k not in self.column:
            self.column[k] = self.columns(k)
        return np.tensordot(self.column[k][s][o], v, (1, 0))

    def reading(self, array):
        return self.read @ array.reshape(self.DIM, -1).sum(-1)

    def forward(self, s, arrays):
        return [sum(np.tensordot(self.linear[s], arrays[u], 1) for u in self.children(o))
                for o in self.roots(s)]

    def products(self, s, g, labels):
        """All two-factor terms on the children of a root, positions in label order."""
        out = []
        for o in self.roots(s):
            total = np.zeros((self.DIM,) + (self.fine,) * len(labels))
            for size in range(1, len(labels)):
                for first in combinations(labels, size):
                    second = tuple(x for x in labels if x not in first)
                    order = first + second
                    for u, w in product(self.children(o), repeat=2):
                        term = np.tensordot(np.tensordot(self.bilinear[s], g[first][s + 1][u],
                                                         (1, 0)), g[second][s + 1][w], (1, 0))
                        total += np.transpose(term, [0] + [1 + order.index(x) for x in labels])
            out.append(total)
        return out

    def solve(self, vectors, wrong=False):
        """Arrays of all label sets by (3), (5), (6), and the coefficients at the top."""
        g, birth = {}, {}
        names = tuple(vectors)
        for i in names:
            v = vectors[i]
            coefficient = {0: v}
            for s in range(self.LEVELS):
                coefficient[s + 1] = np.linalg.solve(self.matrix[s], coefficient[s]) / self.CHILDREN
            g[(i,)] = {s: [self.lift(s, o, coefficient[s], 1) for o in self.roots(s)]
                       for s in range(self.LEVELS + 1)}
        for k in range(2, len(names) + 1):
            for labels in combinations(names, k):
                shape = (self.DIM,) + (self.fine,) * k
                q = {self.LEVELS: [np.zeros(shape) for _ in self.roots(self.LEVELS)]}
                z = {}
                for s in reversed(range(self.LEVELS)):
                    a = [x + y for x, y in zip(self.forward(s, q[s + 1]),
                                               self.products(s, g, labels))]
                    z[s] = [self.reading(x) for x in a]
                    q[s] = [x - self.lift(s, o, z[s][o], k) for o, x in enumerate(a)]
                    assert all(np.allclose(self.reading(x), 0) for x in q[s])
                v = {0: [np.zeros(self.READ) for _ in self.roots(0)]}
                for s in range(self.LEVELS):
                    v[s + 1] = [None] * len(self.roots(s + 1))
                    for o in self.roots(s):
                        source = v[s][o] - z[s][o] * (0 if wrong else 1)
                        for u in self.children(o):
                            v[s + 1][u] = np.linalg.solve(self.matrix[s], source) / self.CHILDREN
                g[labels] = {s: [q[s][o] + self.lift(s, o, v[s][o], k) for o in self.roots(s)]
                             for s in range(self.LEVELS + 1)}
                birth[labels] = v[self.LEVELS]
        return g, birth


def check_toy(rng):
    toy = Toy(rng)
    vectors = {i: rng.normal(size=toy.READ) for i in 'abc'}
    g, birth = toy.solve(vectors)
    worst = 0.
    for labels, arrays in g.items():
        k = len(labels)
        for s in range(toy.LEVELS):
            want = toy.forward(s, arrays[s + 1])
            if k > 1:
                want = [x + y for x, y in zip(want, toy.products(s, g, labels))]
            scale = max(np.abs(x).max() for x in want)
            worst = max(worst, max(np.abs(x - y).max() for x, y in zip(want, arrays[s])) / scale)
        if k > 1:                                   # the top arrays are local stencils
            for o, x in enumerate(arrays[toy.LEVELS]):
                off = x.copy()
                off[(slice(None),) + (o,) * k] = 0
                assert not off.any() and np.abs(x).max() > 0
            assert np.allclose(toy.reading(arrays[0][0]), 0)      # v_0 = 0
        else:
            assert np.allclose(toy.reading(arrays[0][0]), vectors[labels[0]])
    assert worst < 1e-10, worst
    # leaving out a label changes nothing on the others
    smaller, birth2 = toy.solve({i: vectors[i] for i in 'ac'})
    assert np.allclose(smaller['a', 'c'][0][0], g['a', 'c'][0][0])
    assert np.allclose(birth2['a', 'c'], birth['a', 'c'])
    # the arrays do not depend on the order in which labels are listed
    swapped, _ = toy.solve({i: vectors[i] for i in 'ba'})
    assert all(np.allclose(np.swapaxes(x, 1, 2), y) for s in range(toy.LEVELS + 1)
               for x, y in zip(swapped['b', 'a'][s], g['a', 'b'][s]))
    # disjoint supports see no subtraction
    f, h = np.zeros(toy.fine), np.zeros(toy.fine)
    f[:3], h[3:] = rng.normal(size=3), rng.normal(size=toy.fine - 3)
    top = [np.einsum('cij,i,j', x, f, h) for x in g['a', 'b'][toy.LEVELS]]
    assert not np.any(top)
    # without the projected part of the forcing the recursion fails
    bad, _ = toy.solve(vectors, wrong=True)
    s = 0
    gap = toy.forward(s, bad['a', 'b'][s + 1])[0] + toy.products(s, bad, ('a', 'b'))[0]
    assert np.abs(gap - bad['a', 'b'][s][0]).max() > 1e-3
    return worst


# ---- exponents and saturated recursions ---------------------------------------------

def check_fixed_degree(degree, side=40 * log(3), levels=400, constant=log(5.)):
    """The bounds (7) for all k up to the degree, in natural logarithms."""
    add = np.logaddexp
    delta = 1 / (20 * degree)
    kappa = [None] + [(2 * k - 1) * delta for k in range(1, degree + 1)]
    assert kappa[degree] < .1 and 4 - 5 * .9 + kappa[degree] <= -.4
    for k in range(2, degree + 1):
        for m in range(2, k + 1):
            assert abs((2 * k - m) * delta + (m - 1) * delta - kappa[k]) < 1e-12
    size = {1: [side * delta / 2 * s for s in range(levels + 1)]}
    worst = -np.inf
    for k in range(2, degree + 1):
        # two factors dominate up to constants, all splits are included
        forcing = [side * delta * s + add.reduce([size[j][s + 1] + size[k - j][s + 1]
                                                  for j in range(1, k)]) for s in range(levels)]
        q, z = [-np.inf] * (levels + 1), [-np.inf] * (levels + 1)
        for s in reversed(range(levels)):
            q[s] = z[s] = add(constant - .4 * side + q[s + 1], forcing[s])
        v = [-np.inf] * (levels + 1)
        for s in range(levels):
            v[s + 1] = side * delta / 2 + add(v[s], z[s])
        size[k] = [add(a, b + log(2)) for a, b in zip(q, v)]
        ratio = [x - side * kappa[k] * s for s, x in enumerate(size[k])]
        # the largest ratio is reached early and does not grow with the depth
        assert max(ratio[levels // 2:]) <= max(ratio[:levels // 2]) + 1e-9, (k, ratio[-1])
        worst = max(worst, max(ratio))
    return worst


def check_matching(side=3.**40, levels=200):
    """(12): a change of one factor in the lifts keeps the weight omega."""
    eps, top = .01, levels
    omega = [side**(-(top - 1 - j) / 20) for j in range(top)]
    worst = 0.
    for j in range(1, top):
        total = sum(omega[i + 1] for i in range(j))
        worst = max(worst, total / omega[j])
    assert worst < 1 / (1 - side**(-1 / 20)) + 1e-9
    assert -.4 + .1 + .05 < 0 and -.4 + .05 < 0 and eps < .1
    common = sum(side**(-.4 * j) * omega[j] for j in range(top))
    assert common <= 1.5 * side**(-(top - 1) / 20)
    return worst


def check_volume(degree, side=6 * log(3), start=None, c0=.05, constant=log(5.), levels=60):
    """(15) with every bound saturated, in natural logarithms. Returns s_0 and log r."""
    add = np.logaddexp
    delta = 1 / (20 * degree)
    kappa = (2 * degree - 1) * delta + 2 * delta
    # the decay of g_s follows from the radii (14) and the exponents (7)
    spare = min(k * kappa - (2 * k - 1) * delta for k in range(1, degree + 1))
    assert spare >= 2 * delta - 1e-12

    def decay(s):                                      # c_1 L^(19 s/20) with c_1 = c_0
        return c0 * exp(.95 * side * s)

    def gain(s):                                       # the supremum over m >= 2
        slope = 2 * kappa * degree * side - 2 * decay(s)
        return slope if slope < 0 else float('inf')
    s0 = start if start is not None else next(
        s for s in range(99) if all(gain(t) + constant + side <= -log(4) - decay(t)
                                    for t in range(s, levels)))
    assert s0 < levels // 4
    log_r = -1.
    while log_r > -4000:
        q, good = -np.inf, True
        for s in reversed(range(levels)):
            g = constant + log_r - spare * side * max(s + 1 - s0, 0)
            p_s = constant + delta * side * s
            if p_s + add(g, q) > -log(2):
                good = False
                break
            q = (gain(s) if s >= s0 else 0.) + add(constant + side + q, p_s + 2 * add(g, q))
            if s >= s0 and q > constant + log_r - decay(s):
                good = False
                break
        if good:
            return s0, log_r
        log_r *= 1.1
    return s0, None


# ---- the Taylor remainder ------------------------------------------------------------

def check_taylor(rng):
    """Total order four leaves a remainder of order five, order three does not."""
    a = rng.normal(size=(3, 4))
    y = rng.normal(size=(3, 4))
    t = np.einsum('ij,ij->i', a, y)

    def remainder(scale, order):
        exact = np.exp(scale * t.sum())
        total = 0.
        for j in product(range(order + 1), repeat=3):
            if sum(j) <= order:
                total += np.prod([(scale * x)**n / np.prod(range(1, n + 1), initial=1.)
                                  for x, n in zip(t, j)])
        return abs(exact - total)
    rates = [np.log2(remainder(.02, n) / remainder(.01, n)) for n in (3, 4)]
    assert abs(rates[0] - 4) < .1 and abs(rates[1] - 5) < .1, rates
    assert 4 - 4 * .9 + 0. > 0 > 4 - 5 * .9 + .1        # order three is not enough


# ---- reflection of the stencils -------------------------------------------------------

def check_reflection(rng):
    size, axis = 4, 3
    sites = list(product(range(size), repeat=4))
    where = {z: n for n, z in enumerate(sites)}
    table = {(z, mu): step.group(rng.normal(size=3)) for z in sites for mu in range(4)}

    def wrap(z):
        return tuple(x % size for x in z)

    def turn(z):
        return tuple(-x - 1 if n == axis else x for n, x in enumerate(z))

    def link(z, mu):
        return table[wrap(z), mu]

    def image(z, mu):
        if mu != axis:
            return table[wrap(turn(z)), mu]
        return table[wrap(turn(step.step(z, mu))), mu].conj().T
    eps = [1, 1, 1, -1]
    root = (1, 2, 0, 1)
    for p, q in step.PLANES:
        old = step.clover(link, turn(root), (p, q))
        assert np.allclose(step.clover(image, root, (p, q)), eps[p] * eps[q] * old)
    # the letters: K as an antisymmetric form on (site, spin, color)
    charge = np.kron(np.array([[0, 1], [-1, 0]]), np.eye(2)) @ np.eye(4)
    gamma = step.GAMMA
    pairings = [m for m in (gamma[1] @ gamma[3], gamma[0] @ gamma[2], gamma[1] @ gamma[3] @ step.CHIR,
                            gamma[0] @ gamma[2] @ step.CHIR)]
    charge = next(m for m in pairings
                  if all(np.allclose(m @ g @ np.linalg.inv(m), -g.T) or
                         np.allclose(m @ g @ np.linalg.inv(m), g.T) for g in gamma)
                  and np.allclose(m.T, -m))
    spin = charge @ gamma[axis]
    assert np.allclose(spin.conj() @ spin, np.eye(4)) or np.allclose(spin.conj() @ spin, -np.eye(4))
    # compare on random letters evaluated as numbers with the order kept
    left = rng.normal(size=(len(sites), 4, 3)) + 1j * rng.normal(size=(len(sites), 4, 3))
    right = rng.normal(size=left.shape) + 1j * rng.normal(size=left.shape)

    def act(letters):                                   # X(z) -> i S X(reflected z)
        out = np.empty_like(letters)
        for z in sites:
            out[where[z]] = 1j * spin @ letters[where[wrap(turn(z))]]
        return out

    def value(links, o, a, b, mu, x, y):
        ahead, back = step.step(o, mu), step.step(o, mu, -1)
        diff = (step.adjoint(links(o, mu)) @ y[where[wrap(ahead)], b]
                - step.adjoint(links(back, mu).conj().T) @ y[where[wrap(back)], b]) / 2
        return x[where[wrap(o)], a] @ diff
    worst = 0.
    for a, b, mu in product(range(4), range(4), range(4)):
        got = value(image, root, a, b, mu, act(left), act(right))
        want = -eps[mu] * sum(spin[a, c] * spin[b, d]
                              * value(link, turn(root), c, d, mu, left, right)
                              for c in range(4) for d in range(4))
        worst = max(worst, abs(got - want))
    assert worst < 1e-10, worst
    return worst


def main():
    rng = np.random.default_rng(25122026)
    toy = check_toy(rng)
    ratios = [check_fixed_degree(k) for k in range(2, 9)]
    # the constants do not depend on the number of levels
    assert np.allclose(ratios, [check_fixed_degree(k, levels=150) for k in range(2, 9)])
    check_matching()
    table = [check_volume(k) for k in (2, 4)]
    assert all(r is not None for _, r in table)
    assert table == [check_volume(k, levels=30) for k in (2, 4)]
    check_taylor(rng)
    check_reflection(rng)
    print(f'PASS: toy recursion to {toy:.0e}, degrees 2..8 with largest log constant '
          f'{max(ratios):.3g}, (s_0, log r) = '
          + ', '.join(f'({s}, {r:.0f})' for s, r in table))


if __name__ == '__main__':
    # Accelerate sets floating flags in small complex products without cause.
    with np.errstate(divide='ignore', over='ignore', invalid='ignore'):
        main()
