"""Finite checks for overlap_fields_all_dimensions_dec25.md.

They test the algebra of the readings and stencils, the count of weights, and the columns in a
one-dimensional model. They do not test the conditions (S1)-(S3) or an estimate of the packets.
Claude Opus 5.6 (Anthropic) under Li Botao, 25 December 2026 UTC.
"""
import itertools
import math
from fractions import Fraction as Fr

import numpy as np

np.seterr(divide="ignore", over="ignore", invalid="ignore")     # spurious flags of matmul on macOS
COUNT = {}


def ok(name, good):
    if not bool(good):
        raise AssertionError(name)
    COUNT[name] = COUNT.get(name, 0) + 1


def reject(name, good):
    if bool(good):
        raise AssertionError("control not rejected: " + name)
    COUNT["control: " + name] = COUNT.get("control: " + name, 0) + 1


# --- the spaces V_w ---------------------------------------------------------------------------

def closed(r):
    return 4 * math.comb(r + 4, 3) - math.comb(r + 5, 3)


def dimensions(top):
    """dim V_w for 2w <= top, by the characters of SU(2)."""
    table = {(0, 0): 1}                                         # (twice the weight, spin) -> number

    def times(tab, weight, sign, copies):
        """One triplet of modes, `copies` times: symmetric (sign 1) or exterior (sign -1)."""
        for _ in range(copies):
            for spin in (-1, 0, 1):
                new = {}
                for (w, m), c in tab.items():
                    k = 0
                    while w + k * weight <= top and (sign > 0 or k < 2):
                        key = (w + k * weight, m + k * spin)
                        new[key] = new.get(key, 0) + c
                        k += 1
                tab = new
        return tab
    for r in range((top - 4) // 2 + 1):
        table = times(table, 4 + 2 * r, 1, closed(r))
    for l in range((top - 3) // 2 + 1):
        table = times(table, 3 + 2 * l, -1, 4 * math.comb(l + 3, 3))
    return {w: table.get((w, 0), 0) - table.get((w, 1), 0) for w in range(top + 1)}


def spaces(rng):
    dim = dimensions(12)
    ok("dimensions 6, 24, 85, 196, 460", [dim[w] for w in (6, 7, 8, 9, 10)] == [6, 24, 85, 196, 460])
    ok("no field between 0 and 3", all(dim[w] == 0 for w in (1, 2, 3, 4, 5)) and dim[0] == 1)
    print("      dim V_{11/2}, V_6 =", dim[11], dim[12])
    for r in range(4):
        monos = lambda n: [m for m in itertools.product(range(n + 1), repeat=4) if sum(m) == n]
        low, high = monos(r), monos(r + 1)
        # the map A -> dA on homogeneous potentials of degree r + 1, and x.A
        rows, radial = [], []
        for mu in range(4):
            for m in high:
                two = np.zeros((4, 4, len(low)))
                for nu in range(4):
                    if m[nu]:
                        k = list(m)
                        k[nu] -= 1
                        two[nu, mu, low.index(tuple(k))] += m[nu]
                        two[mu, nu, low.index(tuple(k))] -= m[nu]
                rows.append(two.ravel())
                full = monos(r + 2)
                k = list(m)
                k[mu] += 1
                vec = np.zeros(len(full))
                vec[full.index(tuple(k))] = 1
                radial.append(vec)
        rows, radial = np.array(rows), np.array(radial)
        ok("number of closed two-forms", np.linalg.matrix_rank(rows) == closed(r))
        null = np.linalg.svd(radial.T)[2][np.linalg.matrix_rank(radial):]
        ok("radial potentials are the closed forms", len(null) == closed(r)
           == np.linalg.matrix_rank(null @ rows))
        # (1): contraction with x and division by r + 2 inverts d on radial potentials
        a = rng.normal(size=len(null)) @ null
        b = (a @ rows).reshape(4, 4, len(low))
        back = np.zeros((4, len(high)))
        for rho in range(4):
            for mu in range(4):
                for i, m in enumerate(low):
                    k = list(m)
                    k[rho] += 1
                    back[mu, high.index(tuple(k))] += b[rho, mu, i] / (r + 2)
        ok("(1) inverts d", np.allclose(back.ravel(), a))


# --- Lemma 2: SU(2) matrices over the algebra with eps_i^2 = 0 ------------------------------------

GEN = [np.array(m, complex) / 2j for m in ([[0, 1], [1, 0]], [[0, -1j], [1j, 0]], [[1, 0], [0, -1]])]
NODES, WEIGHTS = np.polynomial.legendre.leggauss(6)
NODES, WEIGHTS = (NODES + 1) / 2, WEIGHTS / 2


class Nil(dict):
    """A polynomial in nilpotent eps_i: subset -> 2x2 matrix."""

    def __matmul__(self, other):
        out = Nil()
        for a, x in self.items():
            for b, y in other.items():
                if not a & b:
                    out[a | b] = out.get(a | b, 0) + x @ y
        return out

    def add(self, other, factor=1.0):
        out = Nil(self)
        for a, x in other.items():
            out[a] = out.get(a, 0) + factor * x
        return out


def exponential(log):
    out, term = Nil({frozenset(): np.eye(2, dtype=complex)}), Nil({frozenset(): np.eye(2, dtype=complex)})
    for k in range(1, 5):
        term = term @ log
        term = Nil({a: x / k for a, x in term.items()})
        out = out.add(term)
    return out


class Test:
    """Radial potentials t * eps_i A_{B_i}, and slots with polynomial tests."""

    def __init__(self, rng, degrees, slots, t):
        self.t, self.pots, self.slots = t, [], []
        for r in degrees:
            # B = d(P) for a random homogeneous one-form P of degree r + 1, then (1)
            self.pots.append((r, self.poly(rng, r + 1, (4, 3))))
        for l in slots:
            self.slots.append(self.poly(rng, l, (3,)))

    @staticmethod
    def poly(rng, n, shape):
        monos = [m for m in itertools.product(range(n + 1), repeat=4) if sum(m) == n]
        return [(np.array(m), rng.normal(size=shape)) for m in monos]

    @staticmethod
    def value(poly, x):
        return sum(np.prod(x ** m) * c for m, c in poly)

    @staticmethod
    def slope(poly, x, nu):
        out = 0
        for m, c in poly:
            if m[nu]:
                k = m.copy()
                k[nu] -= 1
                out = out + m[nu] * np.prod(x ** k) * c
        return out

    def curl(self, i, x):
        """B_{rho mu}(x), a 4 x 4 x 3 array."""
        d = np.array([self.slope(self.pots[i][1], x, nu) for nu in range(4)])
        return d - d.transpose(1, 0, 2)

    def link(self, y, mu, sign):
        log = Nil()
        for i, (r, _) in enumerate(self.pots):
            val = 0
            for u, w in zip(NODES, WEIGHTS):
                x = y.astype(float)
                x[mu] += sign * u
                val = val + w * np.einsum("r,rc->c", x, self.curl(i, x)[:, mu]) / (r + 2)
            log[frozenset([i])] = self.t * sign * sum(val[c] * GEN[c] for c in range(3))
        return exponential(log)


def shift(y, mu, sign):
    z = y.copy()
    z[mu] += sign
    return z


def clover(test, y, rho, sig):
    out = Nil()
    for e1 in (1, -1):
        for e2 in (1, -1):
            a = shift(y, rho, e1)
            b = shift(y, sig, e2)
            loop = (test.link(y, rho, e1) @ test.link(a, sig, e2)
                    @ test.link(shift(b, rho, e1), rho, -e1) @ test.link(b, sig, -e2))
            back = (test.link(y, sig, e2) @ test.link(b, rho, e1)
                    @ test.link(shift(a, sig, e2), sig, -e2) @ test.link(a, rho, -e1))
            out = out.add(loop, e1 * e2 / 8).add(back, -e1 * e2 / 8)
    return out


def nabla(test, field, axes, y, transport=True):
    """The centered covariant difference. As controls: no transport, or a detour in a fixed direction."""
    if not axes:
        return field(y)
    out, one = Nil(), Nil({frozenset(): np.eye(2)})
    for sign in (1, -1):
        z = shift(y, axes[0], sign)
        there, back = (test.link(y, axes[0], sign), test.link(z, axes[0], -sign)) if transport else (one, one)
        if transport == "detour" and axes[0]:
            there = test.link(y, 0, 1) @ test.link(shift(y, 0, 1), axes[0], sign) @ test.link(shift(z, 0, 1), 0, -1)
            back = test.link(z, 0, 1) @ test.link(shift(z, 0, 1), axes[0], -sign) @ test.link(shift(y, 0, 1), 0, -1)
        out = out.add(there @ nabla(test, field, axes[1:], z, transport) @ back, sign / 2)
    return out


def contract(parts):
    """The invariant color tensors for two or three adjoint factors."""
    if len(parts) == 2:
        prod = parts[0] @ parts[1]
        return {a: -2 * np.trace(x) for a, x in prod.items()}
    prod = (parts[0] @ parts[1]).add(parts[1] @ parts[0], -1) @ parts[2]
    return {a: -2 * np.trace(x) for a, x in prod.items()}


def reading(test, curved, slots, t):
    """The stencil (4) on the test: curved = [(axes, plane)], slots = [axes], slot j on test j."""
    zero = np.zeros(4, int)
    parts = [nabla(test, lambda y, p=plane: clover(test, y, *p), axes, zero) for axes, plane in curved]
    for j, axes in enumerate(slots):
        parts.append(nabla(test, lambda y, q=test.slots[j]: Nil({frozenset(): sum(
            Test.value(q, y.astype(float))[c] * GEN[c] for c in range(3))}), axes, zero))
    full = frozenset(range(len(test.pots)))
    return contract(parts).get(full, 0.0) / t ** len(curved)


def leading(test, curved, slots):
    """c applied to the derivatives of the curls and slots, summed over the arguments."""
    zero, total = np.zeros(4), 0.0
    vec = lambda c: Nil({frozenset(): sum(c[i] * GEN[i] for i in range(3))})

    def deriv(fun, axes, h=1.0):
        """The mixed derivative at 0 of a homogeneous polynomial of degree len(axes)."""
        out = 0
        for signs in itertools.product((1, -1), repeat=len(axes)):
            x = zero.copy()
            for s, mu in zip(signs, axes):
                x[mu] += s * h
            out = out + np.prod(signs) * fun(x) / 2 ** len(axes)
        return out
    for perm in itertools.permutations(range(len(test.pots))):
        if any(test.pots[i][0] != len(axes) for i, (axes, _) in zip(perm, curved)):
            continue
        parts = [vec(deriv(lambda x, i=i, p=plane: test.curl(i, x)[p], axes))
                 for i, (axes, plane) in zip(perm, curved)]
        parts += [vec(deriv(lambda x, q=q: Test.value(q, x), axes)) for q, axes in zip(test.slots, slots)]
        total += contract(parts)[frozenset()]
    return total


class Finite:
    """Random SU(2) links of any size and random slots, in a gauge given by a matrix at each site."""

    def __init__(self, seed, gauge):
        self.seed, self.gauge = seed, gauge

    def matrix(self, *key):
        x = np.random.default_rng([self.seed, *(int(k) + 50 for k in key)]).normal(size=4)
        x /= np.linalg.norm(x)
        return x[0] * np.eye(2) + 2 * sum(x[i + 1] * GEN[i] for i in range(3))

    def frame(self, y):
        return self.matrix(9, *y) if self.gauge else np.eye(2)

    def link(self, y, mu, sign):
        z = shift(y, mu, sign)
        u = self.matrix(mu, *y) if sign > 0 else self.matrix(mu, *z).conj().T
        return Nil({frozenset(): self.frame(y) @ u @ self.frame(z).conj().T})

    def slot(self, j):
        def value(y):
            c = np.random.default_rng([self.seed, 20 + j, *(int(k) + 50 for k in y)]).normal(size=3)
            return Nil({frozenset(): self.frame(y) @ sum(c[i] * GEN[i] for i in range(3)) @ self.frame(y).conj().T})
        return value

    def moved(self, perm, sign):
        """The image under e_mu -> sign[mu] e_perm[mu]: the links and slots are carried along."""
        new, old, back = Finite(self.seed, self.gauge), self, np.argsort(perm)
        pull = lambda y: np.array([sign[mu] * y[perm[mu]] for mu in range(4)])
        new.link = lambda y, mu, s: old.link(pull(y), back[mu], s * sign[back[mu]])
        new.slot = lambda j: lambda y: old.slot(j)(pull(y))
        return new

    def stencil(self, curved, slots, transport=True):
        zero = np.zeros(4, int)
        parts = [nabla(self, lambda y, p=plane: clover(self, y, *p), axes, zero, transport) for axes, plane in curved]
        parts += [nabla(self, self.slot(j), axes, zero, transport) for j, axes in enumerate(slots)]
        return contract(parts)[frozenset()]


def stencils(rng):
    cases = [                                                   # curved factors, slots
        ([((), (0, 1)), ((), (0, 1))], []),
        ([((0, 2), (0, 1)), ((), (2, 3))], []),
        ([((1,), (0, 1)), ((1,), (1, 3))], []),
        ([((0, 1), (0, 2))], [()]),
        ([((), (1, 2))], [(1, 2)]),
        ([], [(0,), (1, 1)]),
        ([((2,), (2, 3))], [(), (0,)]),
        ([((), (0, 3)), ((), (1, 3))], [()]),
    ]
    t = 0.1
    seen, turns = {"higher": 0, "extra": 0}, {True: 0, False: 0}
    for curved, slots in cases:
        largest = 0.0
        k, own = len(slots), sum(2 + len(a) for a, _ in curved) + sum(len(a) for a in slots)
        for n in range(len(curved) + 2):
            for degs in itertools.combinations_with_replacement(range(3), n):
                for ls in itertools.product(range(3), repeat=k):
                    weight = sum(2 + r for r in degs) + sum(ls)
                    if weight > own and (weight != own + 2 or n != len(curved)):
                        continue                                # at own + 1 all vanish by parity
                    test = Test(rng, degs, ls, t)
                    val = reading(test, curved, slots, t)
                    if weight < own:
                        ok("(5) lower readings vanish", abs(val) < 1e-9)
                    elif weight == own and n <= len(curved):
                        ok("(5) own reading is the symbol", abs(val - leading(test, curved, slots)) < 1e-9)
                        largest = max(largest, abs(val))
                    elif weight == own:
                        seen["extra"] += abs(val) > 1e-6
                        test.t = t / 2
                        ok("(5) more curvatures cost a factor t",
                           abs(reading(test, curved, slots, t / 2) - val / 2) < 1e-9)
                    else:
                        seen["higher"] += abs(val) > 1e-6
        ok("(5) the symbol is not zero", largest > 1e-3)
        for seed in range(3):
            plain, turned = Finite(seed, False), Finite(seed, True)
            ok("(4) is gauge invariant at finite links",
               abs(plain.stencil(curved, slots)) > 1e-6
               and abs(plain.stencil(curved, slots) - turned.stencil(curved, slots)) < 1e-12)
            for _ in range(3):
                perm, sign = rng.permutation(4), rng.choice((-1, 1), 4)
                image = [(tuple(perm[m] for m in axes), (perm[a], perm[b])) for axes, (a, b) in curved]
                moved = [tuple(perm[m] for m in axes) for axes in slots]
                factor = np.prod([sign[m] for axes, pl in curved for m in (*axes, *pl)]
                                 + [sign[m] for axes in slots for m in axes])
                for way in (True, "detour"):
                    new = plain.moved(perm, sign).stencil(image, moved, way)
                    same = abs(new - factor * plain.stencil(curved, slots, way)) < 1e-12
                    if way is True:
                        ok("(4) is covariant under signed permutations", same)
                    else:
                        turns[bool(same)] += 1
            box = clover(plain, np.zeros(4, int), 0, 1)[frozenset()]
            ok("the clover is in the Lie algebra", abs(np.trace(box)) < 1e-12 and np.allclose(box, -box.conj().T))
            if any(axes for axes, _ in curved) or any(slots):
                reject("(4) without transports is invariant",
                       abs(plain.stencil(curved, slots, False) - turned.stencil(curved, slots, False)) < 1e-6)
    reject("covariance with a detour in a fixed direction", turns[False] < 20)
    reject("no reading above the own weight", seen["higher"] == 0)
    reject("no reading with an additional curvature", seen["extra"] == 0)


# --- Theorem 1: the count, and the exponents -----------------------------------------------------

def count(depth, order, color=True):
    """The smallest exponent of a term with a remainder, at `order` differences: (even, odd)."""
    best = {0: Fr(10 ** 6), 1: Fr(10 ** 6)}
    star = Fr(1 + order)
    for k in range(0, 8):
        need = {0: 2, 1: 1}.get(k, 0) if color else 0
        for plain in range(0, 4):                               # curved arguments, cheapest r = 0
            for bad in range(0, 3):
                for rest in ((0, 1) if k else (0,)):
                    if not bad and not rest or plain + bad < need:
                        continue
                    cost = Fr(3, 2) * k + 2 * plain + star * bad + order * rest
                    best[k % 2] = min(best[k % 2], cost)
    return best


def theorem_one():
    for depth in range(4, 16):
        best = count(depth, depth - 2)
        ok("remainders cost at least D+1 and D+1/2", best[0] >= depth + 1 and best[1] >= depth + Fr(1, 2))
        ok("sharp in both parities", best[0] == depth + 1 and best[1] == depth + Fr(1, 2))
        less = count(depth, depth - 3)
        reject("one difference less", less[0] >= depth + 1 or less[1] >= depth + Fr(1, 2))
        free = count(depth, depth - 2, color=False)
        reject("without color invariance", free[0] >= depth + 1 or free[1] >= depth + Fr(1, 2))


def rows():
    """Lemma 3 in one dimension: the m-fold box as interpolation from the coarse to the fine lattice."""
    for m in (3, 4, 6):
        norms = {}
        for side in (9, 27, 81):
            box = np.ones(side) / side
            row = np.ones(1)
            for _ in range(m):
                row = np.convolve(row, box)
            row = row * side                                    # partition of unity over the coarse sites
            for j in range(m + 1):
                diff = np.diff(row, n=j) if j else row
                pad = np.append(diff, np.zeros(-len(diff) % side))
                norms[j, side] = np.abs(pad.reshape(-1, side)).sum(0).max() * side ** j
            # a coarse polynomial of degree l < m goes to L^-l times the fine one plus lower degrees
            size = len(row)
            for l in range(m):
                u = np.arange(size, size + side)
                img = np.zeros(side)
                for v in range(0, 2 * size // side + 2):
                    pos = u - v * side
                    good = (pos >= 0) & (pos < size)
                    img[good] += row[pos[good]] * float(v) ** l
                fit = np.polyfit(u - size, img, l)
                ok("polynomials below degree m are kept", np.allclose(np.polyval(fit, u - size), img)
                   and (l == 0 or abs(fit[0] * side ** l - 1) < 1e-6))
        for j in range(m):
            ok("(7) for j < m, uniformly in L", norms[j, 81] < 1.3 * norms[j, 9] + 1e-9)
        reject("(7) for j = m", norms[m, 81] < 3 * norms[m, 9])


def exponents():
    for top in range(4, 14):
        eps = Fr(1, 20) / (top + 2)                              # 1 - nu
        nu = 1 - eps
        for low in (Fr(3), Fr(7, 2)):
            cap = Fr(top) if low == 3 else top - Fr(1, 2)
            bar = low
            while bar <= cap:
                parts = [bar - j + 1 + nu * j for j in range(int(bar - low) + 1)]
                parts.append(low + nu * (bar - low + 1))
                ok("(12)", min(parts) >= bar + 1 - Fr(1, 20))
                for j in range(1, int(bar - low) + 1):
                    ok("lower readings in Theorem 2", nu * j + (bar - j + 1) + 1 >= bar + Fr(19, 10))
                bar += 1
    for p in range(1, 7):
        delta = Fr(1, 40 * p)
        for size in range(2, p + 1):
            for dims in itertools.combinations_with_replacement([Fr(n, 2) for n in range(6, 15)], size):
                w = 4 + sum(d - 4 for d in dims)
                top = max(5, 4 + math.ceil(p * max(max(dims) - 4, 0)))
                nu = 1 - Fr(1, 20) / (top + 2)
                kap = w - 4 + (2 * size - 1) * delta
                fits = lambda x, order: x <= order - (0 if (2 * x) % 2 == 0 else Fr(1, 2))
                ok("order of the scheme", fits(w, top) and all(fits(d, top) for d in dims))
                ok("parity of w_I", (2 * w - sum(2 * d for d in dims)) % 2 == 0)
                low = Fr(3) if (2 * w) % 2 == 0 else Fr(7, 2)
                ok("(23)", 4 - max(w + 1, low) + Fr(1, 20) + kap <= -Fr(9, 10))
                ok("lifts below kappa", kap >= w - 4 + 3 * delta)
                if low == 3:
                    gain = 4 + kap - (nu * (w + 1) if w >= 0 else 0)
                    ok("(24)", gain <= -Fr(9, 10))
                    if w >= 0:
                        reject("(24) with one Taylor order less", 4 + kap - nu * w <= -Fr(9, 10))
                for cut in range(1, size):
                    a, b = dims[:cut], dims[cut:]
                    part = lambda x: sum(d - 4 for d in x) + (2 * len(x) - 1) * delta
                    ok("(22) for a product of two", part(a) + part(b) + delta == kap)
                ok("kappa_I at most linear", kap <= size * (max(max(dims) - 4, 0) + 2 * delta))


# --- Theorem 2 in one dimension: one slot, weight of its l-th difference l --------------------------

def columns(side, depth, power, top=3, nu=0.99, extra=1.0):
    """Columns (13)-(14) for L = side. An array is c[j, y, u]: the coefficient of f^(j)(y) and of the
    slot at o + u - pad. The flat step keeps polynomials, so it needs no counterterm. We add an
    arbitrary map of size L^(-top-1), different for each child, which (8) and (9) allow."""
    box = np.ones(side) / side
    row = np.ones(1)
    for _ in range(power):
        row = np.convolve(row, box)
    row = row * side
    pad = 2 * power + 2 * top + 4
    off = (len(row) - 1) // 2 - 1                               # the support of a row about the site
    noise = np.random.default_rng(side).normal(size=(side, 2 * pad + 1, 2 * pad + 1))
    noise *= (np.abs(np.arange(-pad, pad + 1)) <= 3)[None, None, :]
    noise *= extra * float(side) ** (-top - 1) / np.abs(noise).sum(2, keepdims=True)

    def step(kids):
        """L^-1 times the sum of the images of the children, sites 0..L-1 of the block."""
        out = []
        for c, arr in enumerate(kids):
            new = np.zeros((arr.shape[0], arr.shape[1], 2 * pad + 1))
            for iu in range(2 * pad + 1):
                fine = c + iu - pad
                for iv in range(2 * pad + 1):
                    k = fine - side * (iv - pad) + off
                    if 0 <= k < len(row):
                        new[:, :, iv] += arr[:, :, iu] * row[k]
            out.append(new + arr @ noise[c])
        return np.concatenate(out, axis=1) / side
    slot = np.arange(-pad, pad + 1).astype(float)

    def read(arr, w, alpha, scale):
        """P_w on ell^[alpha]; positions y in units of the site, divided by rho_s / a_s = scale."""
        cells = arr.shape[1]
        ell = np.arange(cells) / cells / scale
        total = 0.0
        for j in range(min(alpha, arr.shape[0] - 1) + 1):
            total += (ell ** (alpha - j) / math.factorial(alpha - j)
                      @ arr[j] @ slot ** w) / math.factorial(w)
        return total
    # c[j] multiplies rho_s^j f^(j): the units change by rho_(s+1)^j = L^(-nu j) rho_s^j
    diff = np.zeros((top + 1, 2 * pad + 1))
    diff[0, pad] = 1
    for w in range(1, top + 1):
        diff[w] = (np.roll(diff[w - 1], -1) - np.roll(diff[w - 1], 1)) / 2
    # the reading of roll(-1): the slot at o - 1 ; sign so that P_w = 1
    for w in range(top + 1):
        diff[w] *= math.factorial(w) / (diff[w] @ slot ** w)
    cols = {w: np.concatenate([diff[w][None, None], np.zeros((top, 1, 2 * pad + 1))]) for w in range(top + 1)}
    hist, mats = [cols], []
    for s in range(depth - 1, -1, -1):
        scale = side ** ((1 - nu) * s)
        new, mat = {}, {}
        for w in range(top + 1):
            kid = cols[w] * (float(side) ** (-nu * np.arange(top + 1)))[:, None, None]
            b = step([kid] * side)
            pairs = sorted(((v + a, a, v) for v in range(w + 1) for a in range(w - v + 1)))
            for total, a, v in pairs:
                val = read(b, v, a, scale)
                for (v2, g), m in [(key[1:], m) for key, m in mat.items() if key[0] == w]:
                    if g <= a and v2 + g < total:
                        val -= read(new[v2], v, a - g, scale) * m
                mat[w, v, a] = val
            rest = b.copy()
            for v in range(w):
                for a in range(w - v + 1):
                    moved = np.zeros_like(b)
                    moved[a:] = new[v][: top + 1 - a]
                    ok("no derivative is lost", not np.any(new[v][top + 1 - a:]))
                    rest -= moved * mat[w, v, a]
            new[w] = rest / mat[w, w, 0]
        for w in range(top + 1):
            for v in range(w + 1):
                for a in range(w - v + 1):
                    ok("(14)", abs(read(new[w], v, a, scale) - (v == w and a == 0)) < 1e-7)
        cols = new
        hist.append(cols)
        mats.append(mat)
    return hist, mats, step, slot


def measure(arr, order):
    """The sum over the slots of the values on the monomials ell^[a], a <= order, at rho_s = a_s."""
    ell = np.arange(arr.shape[1]) / arr.shape[1]
    total = 0.0
    for a in range(order + 1):
        val = sum(ell ** (a - j) / math.factorial(a - j) @ arr[j] for j in range(min(a, len(arr) - 1) + 1))
        total += np.abs(val).sum()
    return total


def model():
    size = {}
    for side in (3, 5, 9):
        hist, mats, _, _ = columns(side, 3 if side < 9 else 2, 5)
        diag = max(abs(m[w, w, 0] * side ** w - 1) for m in mats for w in range(4))
        ok("(15) diagonal, with a constant", diag < 3.0 / side)
        low = max(abs(v) * side ** (key[0] + 0.9) for m in mats for key, v in m.items()
                  if key[1:] != (key[0], 0))
        size[side] = low
        norm = [max(measure(c[w], w + 1) for w in range(4)) for c in hist]
        ok("(15) the columns stay bounded", max(norm) < 12)
    ok("(15) counterterms, with a constant uniform in L", max(size.values()) < 4)
    reject("no counterterms", min(size.values()) < 1e-3)
    _, mats, _, _ = columns(3, 2, 5, extra=0.0)
    ok("the flat step alone needs no counterterm",
       max(abs(v) for m in mats for key, v in m.items() if key[1:] != (key[0], 0)) < 1e-9)
    # a term outside the pairs of (14) is not zero: the condition cannot be stronger
    hist, _, _, _ = columns(3, 2, 5)
    slot = np.arange(-(hist[-1][1].shape[2] // 2), hist[-1][1].shape[2] // 2 + 1).astype(float)
    reject("readings above the own weight vanish", abs(hist[-1][1][0].sum(0) @ slot ** 3) < 1e-6)


def lifts(rng):
    """(18): the bare field with the lifted coefficients flows to the normalized column at level zero."""
    side, depth, power, top = 3, 3, 5, 2
    nu = 0.99
    hist, mats, step, slot = columns(side, depth, power, top, nu)
    hist, mats = hist[::-1], mats[::-1]                         # now by level
    keys = [(w, g) for w in range(top + 1) for g in range(top - w + 1)]
    vec = {k: rng.normal() for k in keys}                       # v_0 on the components (w, gamma)

    def forward(s, v):
        """(17) with one label: the matrix of level s."""
        out = {k: 0.0 for k in keys}
        for (w, g), x in v.items():
            for (w1, w2, b), m in mats[s].items():
                if w1 == w:
                    out[w2, b + g] += side ** (-nu * g) * m * x
        return out
    mat = [np.array([[forward(s, {k: float(k == a) for k in keys})[b] for a in keys] for b in keys])
           for s in range(depth)]
    x = np.array([vec[k] for k in keys])
    want = x.copy()
    for s in range(depth):
        x = np.linalg.solve(mat[s], x)                          # 1D: L^-1 is in step(), so no factor

    def assemble(s, x):
        cols = hist[s]
        out = 0
        for (w, g), c in zip(keys, x):
            moved = np.zeros((2 * top + 1,) + cols[w].shape[1:])
            moved[g:g + top + 1] = cols[w]
            out = out + c * moved
        return out
    arr = assemble(depth, x)
    for s in range(depth - 1, -1, -1):
        kid = arr * (float(side) ** (-nu * np.arange(arr.shape[0])))[:, None, None]
        arr = step([kid] * side)
    ok("(17)-(18): the lifted bare field flows to its normalized form", np.allclose(arr, assemble(0, want)))
    wrong = assemble(depth, x * (1 + 0.1 * rng.normal(size=len(x))))
    for s in range(depth - 1, -1, -1):
        wrong = step([wrong * (float(side) ** (-nu * np.arange(arr.shape[0])))[:, None, None]] * side)
    reject("another bare field", np.allclose(wrong, assemble(0, want)))


def chain():
    """The numbers c of (17): derivatives of Phi(y, ..., y) for polynomials of several positions."""
    for labels, deg in ((2, 4), (3, 3)):
        monos = [m for m in itertools.product(range(deg + 1), repeat=labels) if sum(m) <= deg]
        for order in range(deg + 1):
            for mono in monos:                                  # Phi = prod y_i^m_i / m_i!
                n = sum(mono)
                if n < order:
                    continue
                left = Fr(math.factorial(n), math.factorial(n - order) * math.prod(map(math.factorial, mono)))
                right = sum(Fr(math.factorial(order), math.prod(map(math.factorial, eta)))
                            * Fr(1, math.prod(math.factorial(a - b) for a, b in zip(mono, eta)))
                            for eta in itertools.product(range(order + 1), repeat=labels)
                            if sum(eta) == order and all(b <= a for a, b in zip(mono, eta)))
                ok("the numbers c of (17)", left == right)
                if order > 1 and n == order and max(mono) < n:
                    reject("(17) with all c equal to one", left == 1)


class Groups:
    """Lemma 5 (a) in a random model: blocks of `side` sites, arrays with `dim` components and one constant
    reading, and a quadratic step between neighbouring blocks. Adapted from a program of the referee."""

    def __init__(self, rng, side=3, depth=3, dim=3):
        self.side, self.depth, self.dim, self.size = side, depth, dim, side ** depth
        self.lin = [rng.normal(size=(side, dim, dim)) for _ in range(depth)]
        self.quad = [rng.normal(size=(2, 2, dim, dim, dim)) for _ in range(depth)]
        self.dual = rng.normal(size=dim)
        self.cols, self.mats = [None] * (depth + 1), [None] * depth
        self.cols[depth] = np.einsum("a,oy->oay", self.dual / (self.dual @ self.dual), np.eye(self.size))
        for s in range(depth - 1, -1, -1):
            b = self.linear(s, self.cols[s + 1])
            val = np.einsum("a,oay->o", self.dual, b)
            assert np.allclose(val, val[0])
            self.mats[s], self.cols[s] = val[0], b / val[0]

    def kids(self, s, g):
        return g.reshape((self.side ** s, self.side, self.dim) + g.shape[2:])

    def linear(self, s, g):
        return np.einsum("cab,ocb...->oa...", self.lin[s], self.kids(s, g))

    def product(self, s, g1, g2):
        out = 0
        for i in range(2):
            for k in range(2):
                x, y = self.kids(s, g1)[:, i], np.roll(self.kids(s, g2), -k, axis=0)[:, 1 + i]
                one, two = "pqrs"[:x.ndim - 2], "vwxy"[:y.ndim - 2]
                out = out + np.einsum(f"abc,ob{one},oc{two}->oa{one}{two}", self.quad[s][i, k], x, y)
        return out

    def forcing(self, s, arrays, labels):
        out = 0
        for m in range(1, len(labels)):
            for one in itertools.combinations(labels, m):
                two = tuple(i for i in labels if i not in one)
                x = self.product(s, arrays[one], arrays[two])
                if x.ndim > 2:
                    x = np.transpose(x, [0, 1] + [2 + (one + two).index(i) for i in labels])
                out = out + x
        return out

    def lift(self, s, v, k):
        out = np.zeros((self.side ** s, self.dim) + (self.size,) * k)
        for y in range(self.size):
            out[(slice(None), slice(None)) + (y,) * k] = self.cols[s][:, :, y] * v[:, None]
        return out

    def group(self, labels, consts):
        """(21) for all sets of one group, as functions of all positions."""
        arr, birth, n = [{} for _ in range(self.depth + 1)], {}, self.depth
        for k in range(1, len(labels) + 1):
            for I in itertools.combinations(labels, k):
                q, z = [0.0] * (n + 1), [0.0] * n
                if k > 1:
                    q[n] = np.zeros((self.size, self.dim) + (self.size,) * k)
                    for s in range(n - 1, -1, -1):
                        a = self.linear(s, q[s + 1]) + self.forcing(s, arr[s + 1], I)
                        z[s] = np.einsum("a,oa->o", self.dual, a.reshape(a.shape[:2] + (-1,)).sum(2))
                        q[s] = a - self.lift(s, z[s], k)
                v = np.full(1, consts[I[0]] if k == 1 else 0.0)
                for s in range(n + 1):
                    arr[s][I] = q[s] + self.lift(s, v, k)
                    if s < n:
                        v = np.repeat((v - z[s]) / self.mats[s], self.side)
                birth[I] = v
        return arr, birth

    @staticmethod
    def value(g, I, f):
        for i in reversed(I):
            g = g @ f[i]
        return g

    def word(self, groups, consts, f):
        """The evaluated arrays of a grouped word, with (25) for the sets that meet two groups."""
        out, every = [{} for _ in range(self.depth + 1)], tuple(sorted(sum(groups, ())))
        for labels in groups:
            arr, _ = self.group(labels, consts)
            for s, level in enumerate(arr):
                out[s].update({I: self.value(g, I, f) for I, g in level.items()})
        for k in range(2, len(every) + 1):
            for I in itertools.combinations(every, k):
                if I not in out[0]:
                    out[self.depth][I] = np.zeros((self.size, self.dim))
                    for s in range(self.depth - 1, -1, -1):
                        out[s][I] = self.linear(s, out[s + 1][I]) + self.forcing(s, out[s + 1], I)
        return out

    def recursion(self, top):
        """The exact marked recursion from the arrays at the last level."""
        out = [{} for _ in range(self.depth)] + [top]
        for I in sorted(top, key=len):
            for s in range(self.depth - 1, -1, -1):
                out[s][I] = self.linear(s, out[s + 1][I]) + self.forcing(s, out[s + 1], I)
        return out


def grouped(rng):
    model, consts = Groups(rng), [1.0, -0.7, 0.4, 1.3]
    f = []
    for a, b in ((1, 5), (3, 7), (12, 15), (20, 24)):           # the first two overlap
        f.append(np.zeros(model.size))
        f[-1][a:b] = rng.normal(size=b - a)
    def far(x, y):
        """The largest difference, relative to the largest array of the same number of labels."""
        size = {k: max(abs(x[s][I]).max() for s in range(model.depth + 1) for I in x[s] if len(I) == k)
                for k in range(1, 5)}
        return max(abs(x[s][I] - y[s][I]).max() / size[len(I)] for s in range(model.depth + 1) for I in x[s])
    base = model.word([(0, 1), (2,), (3,)], consts, f)
    ok("Lemma 5: the exact recursion", far(base, model.recursion(base[-1])) < 1e-10)
    ok("Lemma 5: the full set is not zero", abs(base[0][0, 1, 2, 3]).max() > 1e-4)
    for groups in ([(0, 1), (2, 3)], [(0, 1, 2), (3,)]):
        ok("Lemma 5: independent of the groups", far(base, model.word(groups, consts, f)) < 1e-10)
    reject("overlapping labels in two groups", far(base, model.word([(0,), (1,), (2, 3)], consts, f)) < 1e-3)
    h = np.zeros((3, model.size))                               # supports meet in pairs, no common point
    h[0, [2, 5]], h[1, [5, 8]], h[2, [2, 8]] = (1, 0.3), (0.6, -1), (0.8, 0.5)
    arr, birth = model.group((0, 1, 2), consts)
    full = [{I: model.value(g, I, h) for I, g in level.items()} for level in arr]
    x, I = np.zeros((model.size, model.dim)), (0, 1, 2)
    scale = max(abs(g).max() for level in arr for g in level.values())
    ok("Lemma 5: no common point, zero at the last level", abs(full[-1][I]).max() < 1e-14 * scale)
    for s in range(model.depth - 1, -1, -1):
        x = model.linear(s, x) + model.forcing(s, full[s + 1], I)
        ok("Lemma 5: no common point gives (25)", abs(x - full[s][I]).max() < 1e-11 * scale)
    ok("the vectors v are not zero there", abs(birth[I]).max() > 1e-3)


def main():
    rng = np.random.default_rng(20261225)
    spaces(rng)
    stencils(rng)
    theorem_one()
    rows()
    exponents()
    model()
    lifts(rng)
    chain()
    for seed in range(3):
        grouped(np.random.default_rng(seed))
    for name in sorted(COUNT):
        print(f"{COUNT[name]:5d}  {name}")
    print("PASS")


if __name__ == "__main__":
    main()
