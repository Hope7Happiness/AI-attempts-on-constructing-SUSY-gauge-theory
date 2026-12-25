"""Finite checks for overlap_supercurrent_separated_dec25.md.

The multiplicities of the spinor channel, the exact action of the overlap
operator on its ket, the leading readings of the two field equations, and the
expansion of the equations in a linear model. No estimate of the packets, no
limit and no interacting integral is tested.
"""
import importlib.util
from itertools import combinations, product
from pathlib import Path

import numpy as np

_file = Path(__file__).with_name('check_overlap_composite_step_dec25.py')
_spec = importlib.util.spec_from_file_location('composite_step', _file)
step = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(step)
AXES, PLANES, GAMMA, CHIR = step.AXES, step.PLANES, step.GAMMA, step.CHIR
EYE = np.eye(4)


# ---- multiplicities -----------------------------------------------------------------

def double_cover():
    """The spin matrices of all proper signed permutations."""
    generators = [(EYE + GAMMA[a] @ GAMMA[b]) / np.sqrt(2) for a, b in combinations(AXES, 2)]

    def key(u):
        return tuple(np.round(np.concatenate([u.real.ravel(), u.imag.ravel()]), 4) + 0.)
    found, front = {key(EYE.astype(complex)): EYE.astype(complex)}, [EYE.astype(complex)]
    while front:
        new = []
        for u in front:
            for g in generators:
                w = g @ u
                if key(w) not in found:
                    found[key(w)] = w
                    new.append(w)
        front = new
    return list(found.values())


def vector(u):
    back = u.conj().T
    return np.array([[np.trace(GAMMA[m] @ u @ GAMMA[n] @ back).real / 4 for n in AXES]
                     for m in AXES])


def check_multiplicities():
    group = double_cover()
    assert len(group) == 384
    count = {}
    for u in group:
        v, plus, minus = vector(u), np.trace(u[:2, :2]), np.trace(u[2:, 2:])
        assert np.allclose(np.abs(v).sum(0), 1) and np.isclose(np.linalg.det(v), 1)
        vec = np.trace(v)
        two = (vec**2 - np.trace(v @ v)) / 2
        bianchi = vec                                  # three-forms, for det v = 1

        def cube(m):
            t = [np.trace(np.linalg.matrix_power(m, k)) for k in (1, 2, 3)]
            return (t[0]**3 + 3 * t[0] * t[1] + 2 * t[2]) / 6

        def square(m):
            return (np.trace(m)**2 + np.trace(m @ m)) / 2
        a, b = u[:2, :2], u[2:, 2:]
        characters = {
            'current of the same chirality': two * plus,
            'current': two * minus,
            'derivative of a current': two * vec * minus,
            'F DX': two * vec * minus,
            'DF X': (two * vec - bianchi) * minus,
            'XXX': cube(a) + square(a) * minus + plus * square(b) + cube(b)}
        for name, x in characters.items():
            count[name] = count.get(name, 0) + np.conj(plus) * x / len(group)
    got = {name: int(np.rint(x.real)) for name, x in count.items()}
    assert all(np.isclose(count[name], got[name]) for name in got)
    assert list(got.values()) == [1, 0, 2, 2, 1, 0], got
    return got


# ---- the ket ------------------------------------------------------------------------------

def check_ket(rng, pairs=2):
    """D (a + J a^+) = -C^{-1} X^+ on the ket, and the derivative of the ket."""
    n = 4 * pairs                                      # plus and minus, in pairs
    small = np.array([[0., 1], [-1, 0]])
    j = np.kron(np.eye(2 * pairs), small)
    chi = np.diag(np.repeat([1., -1], 2 * pairs))
    raise_, z = np.array([[0., 0], [1, 0]]), np.diag([1., -1])
    create = []
    for k in range(n):
        m = np.eye(1)
        for i in range(n):
            m = np.kron(m, z if i < k else raise_ if i == k else np.eye(2))
        create.append(m)
    create = np.array(create)
    remove = create.transpose(0, 2, 1)
    vacuum = np.zeros(2**n)
    vacuum[0] = 1

    def quaternionic():
        h = rng.normal(size=(n, n)) + 1j * rng.normal(size=(n, n))
        h = h + h.conj().T
        return h + j @ h.conj() @ j.T

    def positive(h):
        """The projection and its wedge, in pairs (u, -J conj u)."""
        w, u = np.linalg.eigh(h)
        u, ket = u[:, w > 0], vacuum.astype(complex)
        pi, chosen = u @ u.conj().T, []
        for x in u.T:
            for y in chosen:
                x = x - y * (y.conj() @ x)
            if np.linalg.norm(x) > 1e-6:
                x = x / np.linalg.norm(x)
                chosen += [x, -j @ x.conj()]
        for x in reversed(chosen):
            ket = np.tensordot(x, create, 1) @ ket
        assert np.allclose(sum(np.outer(x, x.conj()) for x in chosen), pi)
        return pi, ket
    h, k = quaternionic(), quaternionic()
    while np.sum(np.linalg.eigvalsh(h) > 0) != n // 2:  # index zero
        h = quaternionic()
    pi, ket = positive(h)
    up, down = (np.eye(n) + chi) / 2, (np.eye(n) - chi) / 2

    def row(m, column):
        return np.tensordot(m, column, 1)
    field = remove + row(j, create)
    letters = row(up @ j, create) + row(down, remove)
    adjoints = letters.conj().transpose(0, 2, 1)
    charge = -j @ chi
    d = up @ pi + down @ (np.eye(n) - pi)
    contact = row(np.linalg.inv(charge), adjoints)
    assert np.allclose(field, letters - contact)
    left = row(d, field) @ ket
    assert np.allclose(left, -contact @ ket) and np.abs(left).max() > .1
    assert np.allclose(row(d, letters) @ ket, row(d - np.eye(n), contact) @ ket)
    _, plus = positive(chi)                            # <Omega, X^+ ...> = 0
    assert np.allclose(letters @ plus, 0)
    # the derivative of the ket is the bilinear of the derivative of D
    e = 1e-5
    (p1, k1), (p2, k2) = positive(h + e * k), positive(h - e * k)
    change = (up - down) @ (p1 - p2) / (2 * e)
    form = charge @ change
    assert np.allclose(form, -form.T, atol=1e-6)
    inserted = sum(form[a, b] * field[a] @ (field[b] @ ket) for a in range(n) for b in range(n)) / 2
    assert np.allclose((k1 - k2) / (2 * e), -inserted, atol=1e-5)      # -1 = i^2 of words (3)
    # the ordered second equation: -lambda^T M lambda / 2 beside X(o), with a letter X(w)
    # far from M, is -X(o) X^T M X / 2 plus the one-slot row (9a) for M = C D'
    m = rng.normal(size=(n, n)) + 1j * rng.normal(size=(n, n))
    m = m - m.T
    w, partner, o = 0, 1, 2 * pairs + 1                # o of minus chirality
    m[[w, partner]] = m[:, [w, partner]] = 0
    prime = np.linalg.inv(charge) @ m
    field_pair = sum(m[a, b] * field[a] @ field[b] for a in range(n) for b in range(n)) / 2
    letter_pair = sum(m[a, b] * letters[a] @ letters[b] for a in range(n) for b in range(n)) / 2
    one_slot = np.trace(prime) / 2 * letters[o] - row(prime, letters)[o]
    bra = plus.conj() @ letters[w]
    exact = bra @ letters[o] @ field_pair @ ket
    ordered = bra @ (letters[o] @ letter_pair - one_slot) @ ket
    assert np.isclose(exact, ordered) and abs(bra @ one_slot @ ket) > 1e-3
    return np.abs((k1 - k2) / (2 * e) + inserted).max()


# ---- the readings (11) ----------------------------------------------------------------------

def overlap(q):
    up, down = (EYE + CHIR) / 2, (EYE - CHIR) / 2
    return up @ step.band(q) + down @ (EYE - step.band(q))


def check_symbol():
    """2 D(p) = i gamma.p to first order, odd between opposite chiralities."""
    e, up, down = 1e-4, (EYE + CHIR) / 2, (EYE - CHIR) / 2
    for mu in AXES:
        d = e * EYE[mu]
        assert np.allclose(overlap(d) + overlap(-d), 0, atol=1e-6)
        slope = 2 * (overlap(d) - overlap(-d)) / (2 * e)
        assert np.allclose(slope, 1j * GAMMA[mu], atol=1e-6)
    q = np.array([.3, -.2, .5, .1])
    assert np.allclose(up @ (overlap(q) + overlap(-q)) @ down, 0)
    assert np.allclose(up @ (overlap(q) - overlap(-q)) @ up, 0)


def curvature_row(weight):
    """gamma(F) with weight(p) for F_p, or its matrix for each plane."""
    return sum(weight[k] * GAMMA[a] @ GAMMA[b] for k, (a, b) in enumerate(PLANES))


def field_strength(r, s):
    if r == s:
        return np.zeros(6)
    return np.eye(6)[PLANES.index((min(r, s), max(r, s)))] * (1 if r < s else -1)


def check_channel():
    """The rows O_1, O_2, O_3 and the first equation, modulo Bianchi.

    Coordinates: (F_p, D_mu X_beta) and (D_mu F_p, X_beta), for each output spin.
    """
    unit = [curvature_row(np.eye(6)[k]) for k in range(6)]
    slip = np.zeros((4, 6, 4, 4), complex)              # alpha, p, mu, beta
    curl = np.zeros((4, 6, 4, 4), complex)
    o1, o2, o3, first = ((slip.copy(), curl.copy()) for _ in range(4))
    for p, mu in product(range(6), AXES):
        m = unit[p] @ GAMMA[mu]
        o1[0][:, p, mu], o1[1][:, p, mu], first[0][:, p, mu] = m, m, m
        for nu in AXES:
            sign = field_strength(mu, nu)[p]
            o2[0][:, p, mu] += sign * GAMMA[nu]
            o2[1][:, p, mu] += sign * GAMMA[nu]
            o3[1][:, p, mu] += sign * GAMMA[nu]
    relations = []
    for beta, three in product(AXES, combinations(AXES, 3)):
        x = np.zeros((6, 4, 4), complex)
        for k in range(3):
            mu, r, s = three[k], three[(k + 1) % 3], three[(k + 2) % 3]
            x[:, mu, beta] += field_strength(r, s)
        relations.append(x)
    basis = np.array([x.ravel() for x in relations])
    assert np.linalg.matrix_rank(basis) == 16
    keep = np.eye(96) - np.linalg.pinv(basis) @ basis

    def reduced(row):                                   # one output spin of plus chirality
        return np.concatenate([row[0][0].ravel(), keep @ row[1][0].ravel()])
    rows = np.array([reduced(x) for x in (o1, o2, o3)])
    assert np.linalg.matrix_rank(rows) == 3
    x = np.linalg.lstsq(rows.T, reduced(first), rcond=None)
    assert np.allclose(rows.T @ x[0], reduced(first)) and np.allclose(x[0], [1, 0, 1])
    return x[0].real


def check_force(rng):
    """The force (2) of the current identity is D_mu F_mu,nu to first order."""
    quadratic = rng.normal(size=(4, 4, 4, 3))
    linear = rng.normal(size=(4, 4, 3))
    root, e = np.array((1, 0, 2, -1)), 1e-3

    def links(size):
        def link(z, mu):
            y = np.array(z) - root
            v = np.einsum('r,s,rsc->c', y, y, quadratic[:, :, mu]) + y @ linear[:, mu]
            return step.group(size * v)
        return link

    def plaquettes(link, edge, a, t):
        """S_W on the plaquettes that contain the edge, moved by exp(t T_a)."""
        z0, mu = edge

        def moved(z, nu):
            u = link(z, nu)
            return step.group(t * np.eye(3)[a]) @ u if (tuple(z), nu) == (tuple(z0), mu) else u
        total = 0.
        for nu in AXES:
            if nu != mu:
                for corner in (z0, step.step(z0, nu, -1)):
                    total += 2 * (2 - np.trace(step.leaf(moved, corner, (mu, 1), (nu, 1))).real)
        return total

    def force(size, nu):
        link, o, h = links(size), tuple(root), 1e-3
        back = step.step(o, nu, -1)

        def slope(edge):
            return np.array([plaquettes(link, edge, a, h) - plaquettes(link, edge, a, -h)
                             for a in range(3)]) / (2 * h)
        turn = step.adjoint(link(back, nu)).T
        return -.5 * (slope((o, nu)) + turn @ slope((back, nu)))

    def divergence(size, nu):
        link, o, total = links(size), tuple(root), np.zeros(3)
        for mu in AXES:
            if mu == nu:
                continue
            plane, sign = ((mu, nu), 1) if mu < nu else ((nu, mu), -1)
            ahead, back = step.step(o, mu), step.step(o, mu, -1)
            total += sign * (step.adjoint(link(o, mu)) @ step.clover(link, ahead, plane)
                             - step.adjoint(link(back, mu)).T @ step.clover(link, back, plane)) / 2
        return total
    worst = 0.
    for nu in AXES:
        got = (force(e, nu) - force(-e, nu)) / (2 * e)
        want = (divergence(e, nu) - divergence(-e, nu)) / (2 * e)
        assert np.abs(want).max() > .1
        worst = max(worst, np.abs(got - want).max())
    assert worst < 1e-3, worst
    return worst


# ---- the expansion of the equations -----------------------------------------------------------

def random_steps(rng, side, levels, rest, relevant=False):
    """Linear steps with readings (v, x) of size five and `rest` irrelevant coordinates.

    The bounds are those of (2) after the sum over the children. If `relevant`,
    the first irrelevant coordinate is a field of dimension 7/2.
    """
    steps = []
    for _ in range(levels):
        def noise(a, b):
            return rng.uniform(-1, 1, size=(a, b)) / np.sqrt(max(a, b))
        t = np.zeros((5 + rest,) * 2)
        t[:5, :5] = side**-.5 * (np.eye(5) + noise(5, 5) / side)
        t[5:, :5] = side**-.5 * noise(rest, 5)
        t[:5, 5:] = side**-1.5 * noise(5, rest)
        t[5:, 5:] = side**-1.5 * noise(rest, rest)
        if relevant:
            t[5, 5], t[5, :5] = side**.5, side**-1.5 * noise(1, 5)[0]
        steps.append(t)
    return steps


def expand(steps, equations, relevant):
    """(8), (13) and the choice of k. Returns the current u-hat, the array of the
    difference at level zero. With a relevant field the matrices are nearly singular,
    and the two identities are not compared."""
    rest = len(steps[0]) - 5
    column = np.vstack([np.eye(5), np.zeros((rest, 5))])
    c = equations[:5].copy()
    q = equations - column @ c
    direct, matrices, z_all = equations.copy(), [], []
    for t in steps:                                      # from fine to coarse
        moved = t @ column
        m = moved[:5]
        column = moved @ np.linalg.inv(m)
        out = t @ q
        z = out[:5]
        q, c = out - column @ z, m @ c + z
        direct = t @ direct
        matrices.append(m)
        z_all.append(z)
        assert np.allclose(q[:5], 0, atol=1e-12 * max(1., np.abs(out).max()))
    assert relevant or np.allclose(column @ c + q, direct, rtol=1e-9, atol=1e-30)
    total = np.eye(5)
    for m in matrices:
        total = m @ total
    w = np.linalg.solve(total, c)
    # the same by the sum over the steps
    again, product_ = equations[:5].copy(), np.eye(5)
    for m, z in zip(matrices, z_all):
        product_ = m @ product_
        again += np.linalg.solve(product_, z)
    assert relevant or np.allclose(w, again)
    k = np.array([w[4, 1], -w[4, 0]])
    k = k / np.linalg.norm(k)
    combined = w @ k
    assert abs(combined[4]) < 1e-9
    current = combine(combined[2:4], combined[:2])
    difference = direct @ k - column @ (total @ combined)
    return k, current, difference


def check_parts(rng, n=96):
    """(14): stencils O_i with the profile f and currents with f' are one current."""
    here = 2 * np.pi * np.arange(n) / n
    f, slope = np.cos(here + .3), -np.sin(here + .3) * 2 * np.pi / n
    s, t = rng.normal(size=(2, n)) + np.cos(2 * here)
    x, v = rng.normal(size=(2, 2))

    def difference(c):
        return (np.roll(c, -1) - np.roll(c, 1)) / 2
    whole = f @ (x[0] * difference(s) + x[1] * difference(t)) + slope @ (v[0] * s + v[1] * t)
    hat = combine(x, v)
    assert abs(whole + slope @ (hat[0] * s + hat[1] * t)) < 1e-3 * np.abs(slope).sum()


def combine(x, v):
    return x - v


def check_expansion(rng, relation, side=81.):
    rates, broken = [], []
    for levels in (2, 4, 6, 8):
        worst, worst_broken = 0., np.inf
        for _ in range(20):
            for relevant in (False, True):
                rest = 6
                equations = np.zeros((5 + rest, 2))
                equations[2:5] = np.array([relation, [0, 0, 1]]).T        # (11)
                equations[5:] = rng.uniform(-1, 1, size=(rest, 2))
                if relevant:
                    equations[5] = 0.
                k, current, difference = expand(
                    random_steps(rng, side, levels, rest, relevant), equations, relevant)
                # divided by the size of the renormalized current, as in (16)
                size = np.linalg.norm(difference) * (2 * side**.5)**levels
                if relevant:
                    worst_broken = min(worst_broken, size)
                else:
                    assert abs(k[0]) >= .5 and np.linalg.norm(current) >= .25
                    worst = max(worst, size)
        rates.append(worst**(1 / levels) * side)
        broken.append(worst_broken)
    assert max(rates) < 20 and max(rates) <= 2 * min(rates), rates          # (C/L)^N, with one C
    # a relevant field in the channel destroys the conclusion
    assert broken[-1] > 1e3 * broken[0] and broken[-1] > 1e3, broken
    return max(rates)


def main():
    rng = np.random.default_rng(20261225)
    count = check_multiplicities()
    ket = check_ket(rng)
    check_symbol()
    relation = check_channel()
    check_parts(rng)
    force = check_force(rng)
    rate = check_expansion(rng, relation)
    print(f'PASS: multiplicities {list(count.values())}, ket to {ket:.0e}, force to {force:.0e}, '
          f'error (C/L)^N with C = {rate:.1f}')


if __name__ == '__main__':
    # Accelerate sets floating flags in small complex products without cause.
    with np.errstate(divide='ignore', over='ignore', invalid='ignore'):
        main()
