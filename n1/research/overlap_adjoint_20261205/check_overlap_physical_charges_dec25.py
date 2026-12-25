"""Finite checks for overlap_physical_charges_dec25.md.

The free flux on single letters, its algebra and its sign, two nested surfaces
around a current, the vector of a localized charge in a model with commuting
energy and momentum, and the selection of one part of a mixture by remote
averages. No estimate of the packets, no limit and no interacting integral
is tested.
"""
import importlib.util
from itertools import product
from pathlib import Path

import numpy as np

_file = Path(__file__).with_name('check_overlap_supercharge_action_dec25.py')
_spec = importlib.util.spec_from_file_location('action', _file)
base = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(base)
np.seterr(divide='ignore', over='ignore', invalid='ignore')  # false flags of one BLAS in matmul
AXES, GAMMA, SIGMA, EYE = base.AXES, base.GAMMA, base.SIGMA, base.EYE
CHARGE, BACK, UP, DOWN = base.CHARGE, base.BACK, base.UP, base.DOWN
SPIN = CHARGE @ GAMMA[3]                                   # the reflection on a letter
TIMES = np.array([g @ BACK for g in GAMMA])                # t^nu
C0 = 16 * np.pi**4                                         # (4) for kappa = kappa' = 1


def mix(*parts, **more):
    return np.einsum(*parts, optimize=True, **more)


def spinors(x):
    """(1) with kappa = 1."""
    return -mix('...m,mij,jk->...ik', x, GAMMA, BACK) / (x * x).sum(-1)[..., None, None]**2


def curvatures(x):
    """<F_ab(x) F_cd(0)> with kappa' = 1."""
    s = (x * x).sum(-1)[..., None, None]
    h = 2 * EYE / s**2 - 8 * x[..., :, None] * x[..., None, :] / s**3
    t = mix('...ac,bd->...abcd', h, EYE)
    t = t - t.swapaxes(-4, -3)
    return t - t.swapaxes(-2, -1)


def clifford(field):
    return mix('ab,abij->ij', field, SIGMA)


def on_shell(rng):
    """Plane waves exp(ipx) that solve the free equations."""
    k = rng.normal(size=3)
    p = np.append(k, 1j * np.linalg.norm(k))
    x = mix('m,mij->ij', p, GAMMA) @ (rng.normal(size=4) + 1j * rng.normal(size=4))
    a, q = rng.normal(size=4) + 1j * rng.normal(size=4), np.append(-k, p[3])
    a = a - q * (a @ p) / (q @ p)
    assert abs(p @ p) < 1e-12 and abs(a @ p) < 1e-12
    return p, x, 1j * (np.outer(p, a) - np.outer(a, p))


# ---- one letter ---------------------------------------------------------------------

def check_positive():
    """(2), and the sign of the curvature function, by reflection positivity."""
    assert np.allclose(SPIN @ SPIN.conj(), EYE) and np.allclose(SPIN @ TIMES[3], EYE)
    for m in GAMMA:
        assert np.allclose(m.T, -CHARGE @ m @ BACK)
    for t in (.3, 1.):
        x = np.array([0, 0, 0, -2 * t])
        assert np.allclose(SPIN @ spinors(x), EYE / (2 * t)**3)
        sign = np.array([1, 1, 1, -1.])
        f = curvatures(x) * np.multiply.outer(np.outer(sign, sign), np.ones((4, 4)))
        planes = [(a, b) for a in AXES for b in AXES if a < b]
        gram = np.array([[f[a, b, c, d] for c, d in planes] for a, b in planes])
        assert np.linalg.eigvalsh(gram).min() > .1


def check_letters(rng):
    """(3): the flux of S and of its mirror through a small sphere around one letter."""
    p, x, field = on_shell(rng)
    for own, other in ((UP, DOWN), (DOWN, UP)):
        d = mix('dij,j->di', GAMMA, other @ x)
        curl = mix('c,di->cdi', p, d) - mix('d,ci->cdi', p, d)
        want = 2 * np.pi**2 * own @ clifford(field) @ BACK, -4j * np.pi**2 * mix('ij,cdj->cdi', own, curl)
        for radius in (.3, .5):
            got, wrong = [0, 0], 0
            for normal, w in base.sphere(radius, 10):
                y = radius * normal
                w = -w * np.exp(1j * p @ y)                # f decreases outwards
                slash = mix('m,mij->ij', normal, GAMMA)
                near = own @ clifford(field) @ slash @ other @ spinors(y)
                got[0] = got[0] + w * near
                got[1] = got[1] + w * mix('ij,abjk,abcd,k->cdi', own, SIGMA, curvatures(y),
                                          slash @ other @ x)
                wrong = wrong + w * near @ other
            assert np.abs(wrong).max() < 1e-12             # letters of the other chirality
            for one, two in zip(got, want):
                assert np.abs(one - two).max() < 1e-5 * np.abs(two).max()


def check_algebra(rng):
    """(4) on the three letters, from (3)."""
    c1, c2 = 2 * np.pi**2, -4 * np.pi**2
    p, x, field = on_shell(rng)

    def on_field(spinor):                                  # index of the charge last
        d = mix('dij,j->di', GAMMA, spinor)
        return 1j * c2 * (mix('c,di->cdi', p, d) - mix('d,ci->cdi', p, d))
    slope = 1j * mix('mij,m->ij', TIMES, p)
    for own, other in ((UP, DOWN), (DOWN, UP)):
        # the other charge after this one, on a letter of this chirality
        step = on_field(own @ x)
        got = c1 * mix('abij,jk,abs->iks', SIGMA, BACK, step)
        got = mix('ri,ka,sd,iks->rad', own, own, other, got)
        want = C0 * mix('rd,a->rad', own @ slope @ other, own @ x)
        assert np.allclose(got, want) and np.abs(want).max() > 1
        fierz = mix('bij,bkl,l->ijk', TIMES, GAMMA, own @ x)
        fierz = mix('gi,aj,dk,ijk->gad', other, own, other, fierz)
        assert np.allclose(fierz, -2 * mix('gd,a->gad', other @ BACK @ other, own @ x))
    # both orders on the curvature: Q Xdot = c1 gamma(F) C^-1 and Qbar X the same
    g = c1 * clifford(field) @ BACK
    total = 0
    for own, other in ((UP, DOWN), (DOWN, UP)):            # first `own`, then `other`
        d = mix('dij,kj->dik', GAMMA, other @ g @ other)
        d = 1j * c2 * (mix('c,dik->cdik', p, d) - mix('d,cik->cdik', p, d))
        d = mix('ij,cdjk,kl->cdil', own, d, other)
        total = total + (d if own is UP else d.swapaxes(-1, -2))
    want = C0 * mix('cd,ij->cdij', field, UP @ slope @ DOWN)
    assert np.allclose(total, want) and np.abs(want).max() > 1


def check_sign(rng):
    """(5): the matrices of H and P are hermitian, and the sum is positive for a > 0."""
    plus = base.PLUS
    m = [(t @ SPIN.T)[np.ix_(plus, plus)] for t in TIMES]
    pauli = [1j * k for k in m[:3]]
    assert np.allclose(m[3], np.eye(2))
    for j, k in product(range(3), repeat=2):
        assert np.allclose(pauli[j], pauli[j].conj().T)
        assert np.allclose(pauli[j] @ pauli[k] + pauli[k] @ pauli[j], 2 * np.eye(2) * (j == k))
    k = rng.normal(size=3)
    value = np.linalg.eigvalsh(np.linalg.norm(k) * m[3] + sum(a * b for a, b in zip(k, pauli)))
    assert np.allclose(value, [0, 2 * np.linalg.norm(k)])


def check_curvature(rng):
    """The contraction of gamma(F) with a curvature, in the proof of (3)."""
    x = rng.normal(size=4)
    slash, r = mix('m,mij->ij', x, GAMMA), x @ x

    def comm(a, b):
        return a @ b - b @ a
    got = mix('abij,abcd->cdij', SIGMA, curvatures(x))
    for c, d in product(AXES, repeat=2):
        want = 2 * comm(GAMMA[c], GAMMA[d]) / r**2
        want = want - 4 * (x[c] * comm(slash, GAMMA[d]) - x[d] * comm(slash, GAMMA[c])) / r**3
        assert np.allclose(got[c, d], want)


# ---- two surfaces around a current --------------------------------------------------

def points(radius, n):
    normal, weight = map(np.array, zip(*base.sphere(radius, n)))
    return radius * normal, normal, weight


def vertex(vec, normal):
    """Coefficient of F_ab X_k in vec . S at each point of a surface."""
    return mix('i,abij,nm,mjk->nabk', vec, SIGMA, normal, GAMMA)


def nested(probe, word, u, v, y, n):
    """The left side of (6) for the free fields: u.S, v.Sbar, F_ab X_i(0) and F_ab X_i(y)."""
    inner, normal, w = points(.3, n)
    s = vertex(u, normal) * w[:, None, None, None]
    pair = curvatures(-y), spinors(-y)
    s0, sy = (curvatures(inner), spinors(inner)), (curvatures(inner - y), spinors(inner - y))
    total = 0
    for radius, sign in ((.8, 1), (.1, -1)):
        outer, normal, w = points(radius, n)
        t = sign * vertex(v, normal) * w[:, None, None, None]
        t0 = curvatures(outer), spinors(outer)
        ty = curvatures(outer - y), spinors(outer - y)
        for i in range(len(inner)):
            gap = outer - inner[i]
            ts = curvatures(gap), spinors(gap)
            one = (ts[0], pair[0], s[i], probe, word), (t0[0], sy[0][i], probe, s[i], word), \
                  (ty[0], s0[0][i], word, s[i], probe)
            two = (ts[1], pair[1], 1), (t0[1], sy[1][i], -1), (ty[1], s0[1][i], 1)
            slot = 'jkl', 'kjl', 'ljk'                     # spins of s, probe, word
            for f, (near, far, first, second, third) in enumerate(one):
                half = mix('nabq,nabcd,cdr->nqr', t, near, first)
                rest = mix('abr,abcd,cdz->rz', second, far, third)
                a, b, c = slot[f]
                for x, (left, right, order) in enumerate(two):
                    d, e, g = slot[x]
                    color = 9 if f == x else 3
                    total = total + order * color * mix(f'nq{a},{b}{c},nq{d},{e}{g}->', half, rest,
                                                        left, right)
    return total


def check_nested(rng):
    """(6) and (7) in the free theory with a current as the probe."""
    y, e, worst = np.array([1.1, -.9, .8, 2.2]), 1e-4, 0

    def random(*shape):
        return rng.normal(size=shape) + 1j * rng.normal(size=shape)
    for own, other in ((UP, DOWN), (DOWN, UP)):
        probe, word = random(4, 4, 4), random(4, 4, 4)
        probe, word = probe - probe.swapaxes(0, 1), word - word.swapaxes(0, 1)
        u, v = own @ random(4), other @ random(4)

        def two(z):
            return 3 * mix('abi,abcd,cdj,ij->', probe, curvatures(-z), word, spinors(-z))
        want = C0 * sum((u @ TIMES[m] @ v) * (two(y - e * EYE[m]) - two(y + e * EYE[m])) / (2 * e)
                        for m in AXES)
        got = nested(probe, word, u, v, y, 6)
        worst = max(worst, abs(got / want - 1))
    assert worst < .02, worst
    return worst


# ---- the vector of a charge ---------------------------------------------------------

def check_charge(rng):
    """(12) and the formula in time, in a model with finitely many energies and momenta."""
    energy, momentum = rng.uniform(.2, 3, 7), rng.normal(size=7) * 2
    amplitude, eps = rng.normal(size=7) + 1j * rng.normal(size=7), .3
    node, weight = np.polynomial.legendre.leggauss(80)

    def cut(x):                                            # chi, neither even nor real
        return (1 - x * x)**4 * (1 + .5j * x)

    def bump(t):
        return 315 / 256 * (1 - t * t)**4 * (1 + .3 * t)
    assert np.isclose(weight @ bump(node), 1)
    for radius, tau in ((1.3, .4), (6., 2.)):
        x, t = radius * node, tau * node
        local = amplitude * (radius * weight * cut(node) @ np.exp(-1j * np.outer(x, momentum)))
        real = (weight * bump(node)) @ np.exp(1j * np.outer(t, energy))
        vector = np.exp(-eps * energy) * local * real
        chat = np.array([weight @ (cut(node) * np.exp(-1j * node * radius * k)) for k in momentum])
        hhat = np.array([weight @ (bump(node) * np.exp(1j * node * tau * s)) for s in energy])
        want = radius**2 * np.abs(chat)**2 @ np.abs(amplitude * hhat * np.exp(-eps * energy))**2
        assert np.isclose(np.linalg.norm(vector)**2, want) and want > 0
    # one momentum: the exceptional radii are the zeros of an entire function, none near zero
    grid = np.linspace(1e-3, 40, 40001)
    even = np.array([weight @ ((1 - node**2)**4 * np.cos(node * r)) for r in grid])
    zeros = np.sum(even[1:] * even[:-1] < 0)
    assert 5 < zeros < 15 and np.all(even[grid < 5] > 0)


# ---- the selection ------------------------------------------------------------------

def moment(mean, cov):
    """The expectation of a product of Gaussian variables."""
    if len(mean) == 0:
        return 1.
    rest = list(range(1, len(mean)))
    total = mean[0] * moment(mean[1:], cov[np.ix_(rest, rest)])
    for j in rest:
        keep = [k for k in rest if k != j]
        total += cov[0, j] * moment(mean[keep], cov[np.ix_(keep, keep)])
    return total


def check_selection():
    """(13) and (14) for a mixture of correlated Gaussian processes with different means."""
    cov = np.array([[2., .3, -.4], [.3, 1., .5], [-.4, .5, 3.]])
    m = np.array([.7, -1.1, .4])
    assert np.isclose(moment(m, cov), m.prod() + m[0] * .5 + m[1] * -.4 + m[2] * .3)
    assert np.isclose(moment(np.zeros(4), np.ones((4, 4))), 3)
    means, weights = np.array([-1., .2, .9]), np.array([.5, .2, .3])
    decay = .8

    def average(size, start):
        return np.arange(start, start + size), np.full(size, 1 / size)

    def value(coeff, size, probe):
        """omega(F (Theta Y) Y) with F = x_0 or 1, and Y a polynomial of degree two."""
        gap = 5
        boxes = [average(size, gap + i * (size + gap)) for i in range(2)]
        boxes = [(np.array([0]), np.ones(1))] + boxes + [(-a, b) for a, b in boxes]
        cov = np.array([[b @ decay**np.abs(np.subtract.outer(a, c)) @ d for c, d in boxes]
                        for a, b in boxes])
        total = 0
        for i, j in product(range(3), repeat=2):
            use = [0] * probe + list(range(1, i + 1)) + list(range(3, j + 3))
            total += coeff[i] * coeff[j] * sum(
                w * moment(np.full(len(use), m), cov[np.ix_(use, use)])
                for w, m in zip(weights, means))
        return total
    for k, target in enumerate(means):
        others = np.delete(means, k)
        coeff = np.array([others.prod(), -others.sum(), 1.])   # zero at the other means
        errors = []
        for size in (20, 200, 1000):
            limit = weights[k] * np.polyval(coeff[::-1], target)**2
            assert value(coeff, size, 0) > 0
            errors.append(abs(value(coeff, size, 1) / value(coeff, size, 0) - target)
                          + abs(value(coeff, size, 0) - limit))
        assert errors[2] < errors[1] < errors[0] and errors[2] < .08, errors
    plain = value(np.array([1., 0, 0]), 1000, 1)
    assert np.isclose(plain, weights @ means)              # without insertion the mixture stays


def main():
    rng = np.random.default_rng(20261225)
    check_positive()
    check_letters(rng)
    check_algebra(rng)
    check_sign(rng)
    worst = check_nested(rng)
    check_charge(rng)
    check_selection()
    check_curvature(rng)
    print(f'normalized charges: all finite checks passed (nested surfaces to {worst:.1e})')


if __name__ == '__main__':
    main()
