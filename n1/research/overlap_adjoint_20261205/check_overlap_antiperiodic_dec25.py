"""Finite checks for the two overlap_antiperiodic_*_dec25.md notes.

Free kernels on small lattices, small graded Fock spaces and a small
ferromagnet. No gauge integral, uniform bound or reflection positivity of the
interacting overlap ensemble is tested.
"""
import itertools
import math
from fractions import Fraction

import numpy as np

rng = np.random.default_rng(20261225)
TOL = 1e-9

SIGMA = [np.array([[0, 1], [1, 0]], complex),
         np.array([[0, -1j], [1j, 0]]),
         np.array([[1, 0], [0, -1]], complex)]
ZERO, ONE = np.zeros((2, 2)), np.eye(2)
GAMMA = [np.block([[ZERO, 1j * s], [-1j * s, ZERO]]) for s in SIGMA]
GAMMA.append(np.block([[ZERO, ONE], [ONE, ZERO]]).astype(complex))
CHIR = np.diag([1.0, 1, -1, -1]).astype(complex)
EPS = np.array([[0.0, 1], [-1, 0]])
SPINJ = np.block([[EPS, ZERO], [ZERO, EPS]]).astype(complex)
CHARGE = -SPINJ @ CHIR


def kernel(p):
    """Free Hermitian Wilson kernel at momentum p, time axis last."""
    mass = -1 + sum(1 - math.cos(x) for x in p)
    return CHIR @ (mass * np.eye(4)
                   + 1j * sum(math.sin(x) * g for x, g in zip(p, GAMMA)))


def characters():
    """Reflected two-point matrix of the free comparison state.

    Positive semidefinite on an axis exactly when its spin is antiperiodic.
    """
    good, bad = 0, 0
    for shape in ((4, 2, 2, 4), (4, 4, 2, 2)):
        sites = list(itertools.product(*map(range, shape)))
        index = {x: i for i, x in enumerate(sites)}
        size = len(sites)
        chir, charge = np.kron(np.eye(size), CHIR), np.kron(np.eye(size), CHARGE)
        for char in itertools.product((1, -1), repeat=4):
            if all(c > 0 for c in char):
                continue
            wilson = np.kron(3 * np.eye(size), np.eye(4)).astype(complex)
            for mu in range(4):
                shift = np.zeros((size, size))
                for x in sites:
                    y = list(x)
                    y[mu] = (x[mu] + 1) % shape[mu]
                    sign = char[mu] if x[mu] + 1 == shape[mu] else 1
                    shift[index[x], index[tuple(y)]] += sign
                wilson -= 0.5 * (np.kron(shift, np.eye(4) - GAMMA[mu])
                                 + np.kron(shift.T, np.eye(4) + GAMMA[mu]))
            ham = chir @ wilson
            assert np.allclose(ham, ham.conj().T)
            val, vec = np.linalg.eigh(ham)
            for heat in (0.7, 3.0):
                sign = (vec * np.tanh(heat * val)) @ vec.conj().T
                op = 0.5 * (np.eye(4 * size) + chir @ sign)
                pair = -np.linalg.inv(charge @ op)
                for mu in range(4):
                    half = [x for x in sites if x[mu] < shape[mu] // 2]
                    spin = CHARGE @ GAMMA[mu]
                    gram = np.zeros((4 * len(half),) * 2, complex)
                    for a, x in enumerate(half):
                        r = list(x)
                        r[mu] = shape[mu] - 1 - x[mu]
                        i = 4 * index[tuple(r)]
                        for b, y in enumerate(half):
                            j = 4 * index[y]
                            gram[4 * a:4 * a + 4, 4 * b:4 * b + 4] = (
                                char[mu] * spin @ pair[i:i + 4, j:j + 4])
                    assert np.allclose(gram, gram.conj().T)
                    vals = np.linalg.eigvalsh(gram) / np.linalg.norm(gram, 2)
                    low = vals[0]
                    if char[mu] < 0:
                        assert low > -TOL
                        good += 1
                    else:
                        assert low < -0.5 and vals[-1] > 0.5
                        bad += 1
    return good, bad


def wave_reading():
    """Normalization of the diagonal wave test on the free stencil."""
    count = 0
    plus, minus = (np.eye(4) + CHIR) / 2, (np.eye(4) - CHIR) / 2
    slopes = [0.5j * plus @ g @ minus for g in GAMMA]
    for a, b in itertools.product(range(4), repeat=2):
        trace = np.trace(slopes[a].conj().T @ slopes[b])
        assert np.isclose(trace, 0.5 if a == b else 0)
        count += 1

    def stencil(p):
        val, vec = np.linalg.eigh(kernel(p))
        band = (vec * (val > 0)) @ vec.conj().T
        return -(np.eye(4) - band) @ plus @ band

    errors = []
    for side in (48, 96, 192, 384):
        q = math.pi / side
        diff = (stencil([q] * 4) - stencil([-q] * 4)) / (2 * q)
        # Two thirds times three colors.
        reading = 2 * np.trace(slopes[3].conj().T @ diff)
        assert abs(reading.imag) < 1e-10
        errors.append(abs(reading.real + 1))
        assert errors[-1] < 4 * q
        count += 1
    assert errors[-1] < errors[0]
    # A momentum is allowed when translation by n in each axis gives the sign.
    for width, m, s in itertools.product((3, 9), (1, 3, 9), range(3)):
        side = 32 * m * width**s
        phase = lambda p: np.exp(1j * p * side)
        for sign in (-1, 1):
            assert np.isclose(phase(sign * math.pi / 32), -1, atol=1e-9)
        assert not np.isclose(phase(0.0), -1)
        count += 1
    return count


def axis_exchange():
    """Proper exchange of time with a space axis and its spin lift."""
    count = 0
    for mu, nu in itertools.permutations(range(3), 2):
        lift = (GAMMA[mu] - GAMMA[3]) @ GAMMA[nu] / math.sqrt(2)
        rot = np.eye(4)
        rot[[mu, 3]] = rot[[3, mu]]
        rot[nu] *= -1
        assert np.isclose(np.linalg.det(rot), 1)
        inv = lift.conj().T
        assert np.allclose(lift @ inv, np.eye(4))
        assert np.allclose(lift @ CHIR, CHIR @ lift)
        assert np.allclose(lift @ SPINJ, SPINJ @ lift.conj())
        assert np.allclose(lift.T @ CHARGE @ lift, CHARGE)
        for _ in range(10):
            p = rng.uniform(-math.pi, math.pi, 4)
            assert np.allclose(lift @ kernel(p) @ inv, kernel(rot @ p))
            count += 1
        # Conjugating the time reflection gives spin matrix C gamma_mu.
        moved = lift.conj() @ CHARGE @ GAMMA[3] @ inv
        target = CHARGE @ GAMMA[mu]
        assert np.allclose(moved, target)
        for x, y in ((mu, mu), (mu, nu), (mu, 3)):
            sx, sy = CHARGE @ GAMMA[x], CHARGE @ GAMMA[y]
            left, right = sx.conj() @ sy, sy.conj() @ sx
            assert np.allclose(left, np.eye(4) if x == y else -right)
        # Reflection in the center of a coarse link maps the fine sites
        # to themselves: 2c is an integer in units of each finer spacing.
        for width in (3, 9, 27, 243):
            twice = 2 * Fraction(1, 2) * width
            assert twice.denominator == 1 and twice.numerator % 2 == 1
        count += 1
    return count


class Free:
    """Free comparison state with given seam signs; Pfaffian moments."""

    def __init__(self, shape, char, heat=0.8):
        self.shape, self.char = shape, char
        self.rng = np.random.default_rng(20261225)
        self.sites = list(itertools.product(*map(range, shape)))
        self.index = {x: i for i, x in enumerate(self.sites)}
        size = len(self.sites)
        wilson = np.kron(3 * np.eye(size), np.eye(4)).astype(complex)
        for mu in range(4):
            shift = np.zeros((size, size))
            for x in self.sites:
                y = list(x)
                y[mu] = (x[mu] + 1) % shape[mu]
                sign = char[mu] if x[mu] + 1 == shape[mu] else 1
                shift[self.index[x], self.index[tuple(y)]] += sign
            wilson -= 0.5 * (np.kron(shift, np.eye(4) - GAMMA[mu])
                             + np.kron(shift.T, np.eye(4) + GAMMA[mu]))
        chir = np.kron(np.eye(size), CHIR)
        val, vec = np.linalg.eigh(chir @ wilson)
        sign = (vec * np.tanh(heat * val)) @ vec.conj().T
        op = 0.5 * (np.eye(4 * size) + chir @ sign)
        self.pair = -np.linalg.inv(np.kron(np.eye(size), CHARGE) @ op)

    def row(self, inside):
        """Random row supported on the sites selected by inside."""
        out = np.zeros(4 * len(self.sites), complex)
        for x, i in self.index.items():
            if inside(x):
                out[4 * i:4 * i + 4] = (self.rng.normal(size=4)
                                        + 1j * self.rng.normal(size=4))
        return out

    def image(self, row, mu, twice):
        """Antilinear image of a row in the plane 2 x_mu = twice (odd)."""
        out = np.zeros_like(row)
        spin = CHARGE @ GAMMA[mu]
        for x, i in self.index.items():
            y = list(x)
            wrap, y[mu] = divmod(twice - x[mu], self.shape[mu])
            sign = self.char[mu] if wrap % 2 else 1
            j = 4 * self.index[tuple(y)]
            out[j:j + 4] += sign * spin @ row[4 * i:4 * i + 4].conj()
        return out

    def word_image(self, word, mu, twice):
        return [self.image(f, mu, twice) for f in word][::-1]

    def value(self, word):
        """Absolute value of the moment of an ordered word."""
        if len(word) % 2:
            return 0.0
        rows = np.array(word)
        gram = rows @ self.pair @ rows.T
        assert np.allclose(gram, -gram.T, atol=1e-8 * np.abs(gram).max())
        return math.sqrt(abs(np.linalg.det((gram - gram.T) / 2)))


def odd_form_sign():
    """The odd form is positive in one half and negative in the other."""
    state, count = Free((4, 4, 2, 2), (-1,) * 4), 0
    for mu in range(4):
        half = state.shape[mu] // 2
        for upper in (True, False):
            rows = [state.row(lambda x: (x[mu] < half) == upper)
                    for _ in range(8)]
            form = np.array([[state.image(f, mu, -1) @ state.pair @ g
                              for g in rows] for f in rows])
            assert np.allclose(form, form.conj().T)
            vals = np.linalg.eigvalsh(form)
            assert vals[0] > 0 if upper else vals[-1] < 0
            count += 1
    return count


def free_cells():
    """The cell inequality with actual reflections, both parities."""
    count = 0
    # Four axes, two cells of side one per axis: sixteen cells.
    state, top, odd_filled = Free((2, 2, 2, 2), (-1,) * 4), 0.0, 0
    cells = state.sites

    def carry(word, start, end, order=range(4), twice=1):
        for mu in order:
            if start[mu] != end[mu]:
                word = state.word_image(word, mu, twice)
        return word

    for trial in range(60):
        if trial % 2:
            sizes = [int(k) for k in rng.choice([1, 3], size=16)]
        else:
            sizes = [int(rng.integers(1, 4))] * 16
        if trial % 6 == 1:
            sizes[:3] = [0, 2, 2]
        if sum(sizes) % 2:
            sizes[0] += 1
        seed = [state.row(lambda x: x == cells[0]) for _ in range(4)]
        words, noise = [], 10.0 ** -(trial % 4)
        for c, k in zip(cells, sizes):
            scale = 10.0 ** rng.uniform(-3, 3)
            words.append([
                scale ** (1 / max(k, 1)) * (f + noise * state.row(lambda x: x == c))
                for f in carry(seed[:k], cells[0], c)])
        value = state.value([f for w in words for f in w])
        bound = 1.0
        for c, w in zip(cells, words):
            if not w:
                continue
            full = state.value([f for d in cells for f in carry(w, c, d)])
            other = state.value([f for d in cells for f in
                                 carry(w, c, d, (2, 0, 3, 1), -1)])
            assert math.isclose(full, other, rel_tol=1e-6)
            bound *= full ** (1 / 16)
            odd_filled += len(w) % 2
        top = max(top, value / bound)
        count += 1
    assert odd_filled > 100
    assert 0.99 < top <= 1 + 1e-6

    # One axis, four slabs of side two; the periodic axis violates the bound.
    worst = {}
    for sign in (-1, 1):
        state, ratios = Free((8, 2, 2, 2), (sign, -1, -1, -1)), []
        slab = lambda c: state.row(lambda x: x[0] // 2 == c)
        for trial in range(160):
            noise = (1.0, 0.1, 0.01, None)[trial % 4]
            sizes = [2, 1, 1, 2] if trial % 8 == 7 else [1] * 4
            words = [[slab(0) for _ in range(sizes[0])]]
            for c in range(1, 4):
                if noise is None:
                    words.append([slab(c) for _ in range(sizes[c])])
                else:
                    words.append(state.word_image(words[-1], 0, 4 * c - 1))
            if noise is not None:
                words = [[f + noise * slab(c) for f in w]
                         for c, w in enumerate(words)]
            value = state.value([f for w in words for f in w])
            bound = 1.0
            for c, w in enumerate(words):
                filled = {c: w}
                for d in range(c + 1, 4):
                    filled[d] = state.word_image(filled[d - 1], 0, 4 * d - 1)
                for d in range(c - 1, -1, -1):
                    filled[d] = state.word_image(filled[d + 1], 0, 4 * d + 3)
                bound *= state.value(
                    [f for d in range(4) for f in filled[d]]) ** 0.25
            ratios.append(value / bound)
            count += 1
        worst[sign] = max(ratios)
    assert 0.99 < worst[-1] <= 1 + 1e-6 and worst[1] > 1.2
    return count


def random_adjoint(size):
    q = rng.normal(size=(size, 4))
    q /= np.linalg.norm(q, axis=1)[:, None]
    u = q[:, 0, None, None] * np.eye(2) + 1j * np.einsum(
        "na,abc->nbc", q[:, 1:], np.array(SIGMA))
    out = 0.5 * np.einsum("pij,njk,qkl,nil->npq", np.array(SIGMA), u,
                          np.array(SIGMA), u.conj())
    return out.real


def link_exchange():
    """Exact exchange of time and space on random links, all signs minus."""
    side, count = 4, 0
    grid = np.array(list(itertools.product(range(side), repeat=4)))
    code = side ** np.arange(3, -1, -1)
    where = lambda x: (x % side) @ code

    def hamiltonian(links, char, field):
        out = 3 * field.astype(complex)
        for mu in range(4):
            step = np.eye(4, dtype=int)[mu]
            up, down = where(grid + step), where(grid - step)
            seam_up = np.where(grid[:, mu] == side - 1, char[mu], 1)
            seam_down = np.where(grid[:, mu] == 0, char[mu], 1)
            ahead = np.einsum("n,nab,nsb->nsa", seam_up, links[mu], field[up])
            back = np.einsum("n,nba,nsb->nsa", seam_down, links[mu][down],
                             field[down])
            out -= 0.5 * np.einsum("st,nta->nsa", np.eye(4) - GAMMA[mu], ahead)
            out -= 0.5 * np.einsum("st,nta->nsa", np.eye(4) + GAMMA[mu], back)
        return np.einsum("st,nta->nsa", CHIR, out)

    links = [random_adjoint(side**4) for _ in range(4)]
    for link in links:
        assert np.allclose(np.einsum("nab,ncb->nac", link, link), np.eye(3))
    field = rng.normal(size=(side**4, 4, 3)) + 1j * rng.normal(size=(side**4, 4, 3))
    for mu, nu in itertools.permutations(range(3), 2):
        lift = (GAMMA[mu] - GAMMA[3]) @ GAMMA[nu] / math.sqrt(2)
        image = grid.copy()
        image[:, [mu, 3]] = grid[:, [3, mu]]
        image[:, nu] = 1 - grid[:, nu]
        target = where(image)
        moved = [np.zeros_like(links[0]) for _ in range(4)]
        for a in range(4):
            if a == nu:
                step = np.eye(4, dtype=int)[a]
                moved[a][where(image - step)] = np.swapaxes(links[a], 1, 2)
            else:
                moved[{mu: 3, 3: mu}.get(a, a)][target] = links[a]
        errors = {}
        for char in ((-1,) * 4, (1, 1, 1, -1)):
            wrap = np.prod(np.where((image < 0) | (image >= side), char, 1), axis=1)

            def act(v):
                out = np.zeros_like(v)
                out[target] = wrap[:, None, None] * np.einsum(
                    "st,nta->nsa", lift, v)
                return out

            errors[char] = np.abs(act(hamiltonian(links, char, field))
                                  - hamiltonian(moved, char, act(field))).max()
        assert errors[(-1,) * 4] < 1e-10 and errors[(1, 1, 1, -1)] > 0.1
        count += 1
    return count


def exponents():
    """Rational exponents of the scalar sum and of the three degree bounds."""
    alpha, gamma, nu = Fraction(2, 5), Fraction(1, 25), Fraction(9, 10)
    assert 4 - 4 * nu - 2 * alpha - gamma == Fraction(-11, 25)
    assert 4 - Fraction(7, 2) - Fraction(1, 100) - alpha == Fraction(9, 100)
    assert 1 - 3 * alpha == Fraction(-1, 5)
    # Without the separation factor the cross-cell scalars would diverge.
    assert 4 - 2 * alpha - gamma > 0
    return 4


def modes(n):
    a = np.array([[0.0, 1.0], [0.0, 0.0]])
    z = np.diag([1.0, -1.0])
    out = []
    for k in range(n):
        m = np.eye(1)
        for j in range(n):
            m = np.kron(m, z if j < k else a if j == k else np.eye(2))
        out.append(m.astype(complex))
    grade = np.eye(1)
    for _ in range(n):
        grade = np.kron(grade, z)
    return out, grade


def cgauss(d):
    return rng.normal(size=(d, d)) + 1j * rng.normal(size=(d, d))


def local_bilinear():
    """Two local bilinears at separation D/2, free massless gluino."""
    count = 0
    for length, side, shell in ((1.0, 1.0, 5), (1.0, 1.0, 7), (1.5, 1.0, 5)):
        unit = 2 * np.pi / side
        grid = np.arange(-shell, shell + 1)
        # Symmetric cutoff: thermal component on half-integers of both signs.
        thermal = np.arange(-shell, shell) + 0.5
        q = unit * np.stack(
            np.meshgrid(thermal, grid, grid, indexing="ij"), -1).reshape(-1, 3)
        e = np.linalg.norm(q, axis=1)
        half = length / 2

        def modes_at(t, spin):
            occ = 1 / (np.exp(length * e) + 1) if spin > 0 \
                else -1 / np.expm1(length * e)
            up, down = (1 - occ) * np.exp(-t * e), occ * np.exp(t * e)
            # Reflected component and transverse vector of the propagator.
            return up + down, (up - down)[:, None] * q / e[:, None]

        def vector(t, x, spin):
            s0, sv = modes_at(t, spin)
            phase = np.exp(1j * q @ x)
            return np.concatenate([[np.sum(s0 * phase)],
                                   1j * np.sum(sv * phase[:, None], axis=0)])

        norm = lambda v: float(np.sum(np.abs(v) ** 2))
        x0 = side * np.array([0.0, 0.25, 0.0])
        origin = np.zeros(3)
        for spin in (-1, 1):
            at0, at1 = vector(half, origin, spin), vector(half, x0, spin)
            for v in (at0, at1):
                assert max(abs(v.imag)) < 1e-9 * (1 + math.sqrt(norm(v)))
            form = 2 * norm(at0) - 2 * norm(at1)
            if spin < 0:
                assert norm(at0) < 1e-20 < 1e-6 < norm(at1) and form < 0
                expect = (q / e[:, None]) / np.sinh(half * e)[:, None]
                assert np.allclose(modes_at(half, spin)[0], 0, atol=1e-12)
                assert np.allclose(modes_at(half, spin)[1], expect)
            else:
                assert norm(at0) > 0 and form > 0
            count += 1

        # Contractions of the bilinear in occupation numbers at D/2.
        for i, j in rng.integers(0, len(q), size=(40, 2)):
            c = q[i] @ q[j] / (e[i] * e[j])
            for spin in (-1, 1):
                n = lambda k: 1 / (math.exp(length * e[k]) + 1) if spin > 0 \
                    else -1 / math.expm1(length * e[k])
                a, b = n(i), n(j)
                total = (1 + c) * (
                    (1 - a) * (1 - b) * math.exp(-half * (e[i] + e[j]))
                    + a * b * math.exp(half * (e[i] + e[j])))
                total += (1 - c) * (
                    b * (1 - a) * math.exp(-half * (e[i] - e[j]))
                    + a * (1 - b) * math.exp(half * (e[i] - e[j])))
                s_i, v_i = (z[i] for z in modes_at(half, spin))
                s_j, v_j = (z[j] for z in modes_at(half, spin))
                assert math.isclose(total, s_i * s_j + v_i @ v_j,
                                    rel_tol=1e-8, abs_tol=1e-12)
                count += 1
    return count


def one_axis_cells():
    """The run-lengthening bound for random operators in a trace."""
    ops, grade = modes(3)
    n = len(grade)
    even = lambda m: (m + grade @ m @ grade) / 2
    odd = lambda m: (m - grade @ m @ grade) / 2
    count = 0
    for m in (2, 4, 6):
        for trial in range(120):
            g = even(cgauss(n))
            half = g @ g.conj().T / n
            part = [odd if (trial >> c) % 2 else even for c in range(m)]
            marks = [half @ f(cgauss(n)) @ half for f in part]
            if trial % 6 == 0:
                marks[0] = marks[0] * 0
            word = lambda ks: np.linalg.multi_dot(ks) if len(ks) > 1 else ks[0]
            # Odd cells carry the reflected (adjoint) mark.
            seq = [k if c % 2 == 0 else k.conj().T for c, k in enumerate(marks)]
            value = abs(np.trace(word(seq)))
            bound = 1.0
            for k in marks:
                full = [k if c % 2 == 0 else k.conj().T for c in range(m)]
                diag = np.trace(word(full))
                assert abs(diag.imag) < 1e-8 * (1 + abs(diag)) and diag.real > -TOL
                bound *= max(diag.real, 0.0) ** (1 / m)
            assert value <= bound * (1 + 1e-8) + TOL
            count += 1
    return count


def two_axis_cells():
    """Two successive axes on a 4 by 4 ferromagnet with one site per cell."""
    side = 4
    sites = list(itertools.product(range(side), repeat=2))
    idx = {s: i for i, s in enumerate(sites)}
    conf = ((np.arange(1 << 16)[:, None] >> np.arange(16)) & 1).astype(int)
    spin = 2 * conf - 1
    count = 0
    for beta in (0.2, 0.6):
        energy = np.zeros(1 << 16)
        for (x, y) in sites:
            i = idx[(x, y)]
            energy += spin[:, i] * spin[:, idx[((x + 1) % side, y)]]
            energy += spin[:, i] * spin[:, idx[(x, (y + 1) % side)]]
        weight = np.exp(beta * energy)
        weight /= weight.sum()
        for _ in range(12):
            tests = {s: rng.normal(size=2) for s in sites}
            value = abs(np.sum(weight * np.prod(
                [tests[s][conf[:, idx[s]]] for s in sites], axis=0)))
            bound = 1.0
            for s in sites:
                full = np.sum(weight * np.prod(
                    [tests[s][conf[:, i]] for i in range(16)], axis=0))
                assert full > -TOL
                bound *= max(full, 0.0) ** (1 / 16)
            assert value <= bound * (1 + 1e-9)
            count += 1
    return count


def periods():
    """An even number of cells of side 3**k/2 fits every period 3**i."""
    count = 0
    for i, k, q in itertools.product(range(9), range(9), range(1, 6)):
        if k <= i:
            cells = 2**q * 3 ** (i - k)
            assert cells % 2 == 0 and cells * 3**k == 2**q * 3**i
            assert 32 * 3**i % cells == 0
            count += 1
    return count


if __name__ == "__main__":
    np.seterr(all="ignore")
    good, bad = characters()
    wave, swap, exp = wave_reading(), axis_exchange(), exponents()
    sign, free, rand = odd_form_sign(), free_cells(), link_exchange()
    loc = local_bilinear()
    one, two, per = one_axis_cells(), two_axis_cells(), periods()
    print("PASS finite algebra only:",
          f"{good} positive antiperiodic axes, {bad} indefinite periodic axes,",
          f"{wave} wave, {swap} axis exchange, {rand} on random links,",
          f"{exp} exponents,",
          f"{sign} odd-form signs, {free} free cell words,",
          f"{loc} local bilinear, {one} one-axis, {two} two-axis,",
          f"{per} period divisions")
