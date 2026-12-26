"""Finite checks for overlap_forward_cone_dec26.md. Matrices, exact fractions, one explicit field, discrete
measures and the order of an induction. No limit and no interacting quantity is tested."""
from fractions import Fraction as Q
from itertools import permutations
import numpy as np

RNG = np.random.default_rng(305)
PAULI = [np.array(m, complex) for m in ([[0, 1], [1, 0]], [[0, -1j], [1j, 0]], [[1, 0], [0, -1]])]
GAMMA = [np.kron(PAULI[1], p) for p in PAULI] + [np.kron(PAULI[0], np.eye(2))]
ONE = np.eye(4)


def product(*mats):
    out = np.asarray(mats[0])
    for m in mats[1:]:
        out = np.einsum('ij,jk->ik', out, m)
    return out


def charge_matrix():
    """The matrix with gamma^T = -C gamma C^{-1}, unique up to a factor."""
    rows = [np.kron(g.T, ONE) + np.kron(ONE, g.T) for g in GAMMA]
    _, sing, vh = np.linalg.svd(np.concatenate(rows))
    assert sing[-1] < 1e-12 < sing[-2]
    c = vh[-1].conj().reshape(4, 4)
    return c / np.sqrt(np.sum(abs(c)**2) / 4)


C = charge_matrix()
CINV = np.linalg.inv(C)
S = product(C, GAMMA[3])
G5 = product(*GAMMA)
PLUS = np.flatnonzero(np.diag(G5).real > 0)
MINUS = np.flatnonzero(np.diag(G5).real < 0)
T = [product(g, CINV) for g in GAMMA]


def block(mat, rows, cols):
    return mat[np.ix_(rows, cols)]


SPM, SMP = block(S, PLUS, MINUS), block(S, MINUS, PLUS)
SIGMA = [1j * product(block(T[k], PLUS, MINUS), SPM.T) for k in range(3)]


# ---------------------------------------------------------------- matrices, (6), (22), (24)
def check_matrices():
    assert np.allclose(product(S, S.conj()), ONE)                      # Theta^2 = 1, used at the end of Lemma 1
    assert np.allclose(product(S, T[3]), ONE) and np.allclose(product(T[3], S.T), ONE)
    assert np.allclose(block(S, PLUS, PLUS), 0) and np.allclose(block(S, MINUS, MINUS), 0)
    assert all(np.allclose(t, t.T) for t in T)
    for j in range(3):
        assert np.allclose(SIGMA[j], SIGMA[j].conj().T) and abs(np.trace(SIGMA[j])) < 1e-12
        for k in range(3):
            anti = product(SIGMA[j], SIGMA[k]) + product(SIGMA[k], SIGMA[j])
            assert np.allclose(anti, 2 * (j == k) * np.eye(2))
    directions = []
    for _ in range(200):
        xi = RNG.normal(size=2) + 1j * RNG.normal(size=2)
        xi /= np.sqrt(np.sum(abs(xi)**2))
        n = np.array([np.einsum('a,ab,b', xi, s, xi.conj()) for s in SIGMA])
        assert np.allclose(n.imag, 0) and np.isclose(np.sum(n.real**2), 1)
        directions.append(n.real)
    # every direction occurs: the eigenvector of n.sigma
    for target in directions[:20]:
        target = -target[[2, 0, 1]]
        _, vec = np.linalg.eigh(sum(c * s for c, s in zip(target, SIGMA)))
        xi = vec[:, 1].conj()
        assert np.allclose([np.einsum('a,ab,b', xi, s, xi.conj()).real for s in SIGMA], target)


def fermions():
    lower = np.array([[0, 1], [0, 0]], complex)
    return [np.kron(lower, np.eye(2)), np.kron(PAULI[2], lower)]


def anti(x, y):
    return product(x, y) + product(y, x)


def check_representation():
    """(22) at one momentum, from the flux algebra {q, qbar} = a t^nu d_nu with d_4 = -H and d_k = -i P_k."""
    c, a = fermions(), 1.7
    for trial in range(40):
        p = RNG.normal(size=3)
        size = np.sqrt(np.sum(p * p))
        energy = size * (1 + (trial % 4) * .3)
        mass_matrix = a * (energy * np.eye(2) + sum(x * s for x, s in zip(p, SIGMA)))
        low, vec = np.linalg.eigh(mass_matrix)
        assert low[0] > -1e-12 and np.allclose(low, [a * (energy - size), a * (energy + size)])
        root = vec * np.sqrt(np.maximum(low, 0))
        charge = [sum(root[i, k] * c[k] for k in range(2)) for i in range(2)]
        dagger = [x.conj().T for x in charge]
        # Q^dagger = - S Qbar, so Qbar = - S^{-1} Q^dagger
        inverse = np.linalg.inv(SPM)
        bar = [-sum(inverse[b, i] * dagger[i] for i in range(2)) for b in range(2)]
        flux = -a * (block(T[3], PLUS, MINUS) * energy + 1j * sum(x * block(t, PLUS, MINUS) for x, t in zip(p, T)))
        for i in range(2):
            for b in range(2):
                assert np.allclose(anti(charge[i], bar[b]), flux[i, b] * ONE)
                assert np.allclose(anti(charge[i], dagger[b]), mass_matrix[i, b] * ONE)
                assert np.allclose(anti(charge[i], charge[b]), 0)
        # the second relation in (6): the adjoint of Qbar is - S Q with the block of the other chirality
        for b in range(2):
            assert np.allclose(bar[b].conj().T, -sum(SMP[b, i] * charge[i] for i in range(2)))
        outside = a * (.9 * size * np.eye(2) + sum(x * s for x, s in zip(p, SIGMA)))
        assert np.linalg.eigvalsh(outside)[0] < -.05 * size


# ---------------------------------------------------------------- the combinations of times, (14), (15), (18)
def times(count):
    """c_i of (14) as a dictionary {i: c_i}."""
    total, power = {}, {0: Q(1)}
    for _ in range(count):
        for i, v in power.items():
            total[i + 1] = total.get(i + 1, Q(0)) + v
        new = {}
        for i, v in power.items():                                     # multiply by (1 - x^2)/2
            new[i] = new.get(i, Q(0)) + v / 2
            new[i + 2] = new.get(i + 2, Q(0)) - v / 2
        power = new
    return total


def solve(rows, right):
    """Exact Gauss elimination."""
    n = len(rows)
    m = [list(map(Q, r)) + [Q(b)] for r, b in zip(rows, right)]
    for i in range(n):
        piv = next(r for r in range(i, n) if m[r][i] != 0)
        m[i], m[piv] = m[piv], m[i]
        m[i] = [v / m[i][i] for v in m[i]]
        for r in range(n):
            if r != i:
                m[r] = [v - m[r][i] * w for v, w in zip(m[r], m[i])]
    return [r[-1] for r in m]


def check_times():
    for k in range(1, 12):
        c = times(k)
        assert sorted(c) == list(range(1, 2 * k, 2))
        assert all(sum(v * i**j for i, v in c.items()) == 0 for j in range(1, k, 2))        # (15)
        after = k if k % 2 else k + 1
        assert sum(v * i**after for i, v in c.items()) != 0            # and no further odd power
        assert sum(c.values()) == 1
        for n in range(101):
            x = Q(n, 100)
            value = sum(v * x**i for i, v in c.items())
            assert x <= value <= 2 * x / (1 + x * x)
        # (18)
        powers = [0] + list(range(1, k, 2))
        b = solve([[Q(i)**j for i in range(1, len(powers) + 1)] for j in powers], [1] + [0] * (len(powers) - 1))
        assert sum(b) == 1 and all(sum(v * (i + 1)**j for i, v in enumerate(b)) == 0 for j in powers[1:])
    # positive spectral measures, and smooth odd functions
    for _ in range(50):
        energy, weight = RNG.exponential(size=30) * 10**RNG.uniform(-2, 2), RNG.exponential(size=30)
        f = lambda t: np.sum(weight * np.exp(-t * energy))
        for k in (1, 3, 7):
            assert sum(float(v) * f(i * .13) for i, v in times(k).items()) >= f(.13) * (1 - 1e-12)
    for k in (3, 5, 7):
        c = times(k)
        for odd in (lambda t: t / (1 + t * t), lambda t: t / (1 + t * t)**2, lambda t: t**3 / (2 + t**2)):
            size = [abs(sum(v * odd(i * t) for i, v in c.items())) / t**k for t in (Q(1, 2000), Q(1, 4000))]
            assert Q(9, 10) < size[0] / size[1] < Q(10, 9)
        assert abs(sum(v / (1 + (i * Q(1, 2000))**2) for i, v in c.items())) > Q(9, 10)      # an even part is not removed


# ---------------------------------------------------------------- the exponents in the proof of Theorem 1
def exponents(big, order, delta, eps=Q(1, 1000)):
    """Powers of R in A_R, B_R + B'_R and the side flux, for tau = R^(-delta)."""
    a = max(Q(-2, 5) + eps, -2 + delta * (2 + eps))
    b = max(big * delta, 3 - order * delta)
    return a, b, 2 - order * delta


def check_exponents():
    for big in range(1, 60):
        a, b, side = exponents(big, 15 * big, Q(1, 5 * big))
        assert b == Q(1, 5) and side == -1 and (a + b) / 2 <= -Q(1, 10) + Q(1, 2000)
        # some smoothness is needed: with k <= 13/2 K no choice of delta works
        order = 13 * big // 2
        assert all(sum(exponents(big, order, Q(n, 400 * big), Q(0))[:2]) >= 0 for n in range(1, 400))
    # s_1 = R^(-4/5) balances the two terms of (20) of the sign note
    assert -2 + 2 * Q(4, 5) == 2 - 3 * Q(4, 5) == Q(-2, 5)


# ---------------------------------------------------------------- the balance of Lemma 2 for an explicit field
def rule(a, b, n=40):
    x, w = np.polynomial.legendre.leggauss(n)
    return (b - a) / 2 * x + (a + b) / 2, (b - a) / 2 * w


def panels(cuts, n=40):
    parts = [rule(a, b, n) for a, b in zip(cuts, cuts[1:])]
    return np.concatenate([p[0] for p in parts]), np.concatenate([p[1] for p in parts])


def field(s, r):
    """g_mu = d_4 (delta_{mu 4} d^2 - d_mu d_4) |x|^{-4}: the components g_4 and g_r. Degree -7, odd, conserved."""
    u = s * s + r * r
    return 72 * s / u**4 - 192 * r * r * s / u**5, -24 * r / u**4 + 192 * s * s * r / u**5


def check_balance():
    step = 1e-4
    for s, r in ((.3, .7), (-.8, .2), (1.1, 1.3)):
        div = ((field(s + step, r)[0] - field(s - step, r)[0]) / (2 * step)
               + (field(s, r + step)[1] - field(s, r - step)[1]) / (2 * step) + 2 * field(s, r)[1] / r)
        assert abs(div) < 1e-4 * abs(field(s, r)[1] / r)
        assert np.allclose(field(-s, r)[0], -field(s, r)[0]) and np.allclose(field(-s, r)[1], field(s, r)[1])
    for radius in (3., 20.):
        chi = lambda r: np.exp(-r * r / (2 * radius**2))
        slope = lambda r: -r / radius**2 * chi(r)
        far_cuts = np.concatenate([[1.], np.geomspace(1.5, 14 * radius, 14)])

        def plane(t):                                                   # A_R(t)
            r, w = panels(np.concatenate([[0], t * np.geomspace(.3, 14 * radius / t, 40)]))
            return np.sum(w * 4 * np.pi * r * r * chi(r) * field(t, r)[0])

        def side(s, near):                                              # h - h_far or h_far
            r, w = panels(np.concatenate([[0], np.geomspace(.2 * abs(s), 1, 12)]) if near else far_cuts)
            return np.sum(w * 4 * np.pi * r * r * slope(r) * field(s, r)[1])

        for t in (.05, .2, .7, 1.):
            value = plane(t)
            s_far, w_far = rule(0, t)
            s_near, w_near = rule(t / 2, t)
            volume = (2 * np.sum(w_far * np.array([side(s, False) for s in s_far]))
                      + 2 * np.sum(w_near * np.array([side(s, True) for s in s_near])))
            r, w = panels(np.concatenate([[0], np.geomspace(.1 * t, 1, 12)]))
            box = 2 * np.sum(w * 4 * np.pi * r * r * chi(r) * field(t / 2, r)[0])
            s, w = rule(-t / 2, t / 2)
            box += np.sum(w * 4 * np.pi * chi(1.) * field(s, 1.)[1])
            assert abs(2 * value - volume - box) < 1e-6 * value          # the balance with the box Z_t
            assert 0 < value * radius**2 * t**2 < 3.01 * np.pi**2         # the second term of (9)
            h_t = side(t, False) + side(t, True)
            diff = (plane(t * 1.001) - plane(t * .999)) / (.002 * t)
            assert abs(diff - h_t) < 1e-4 * abs(h_t) and h_t < 0
        assert abs(plane(.05) * radius**2 * .05**2 / (3 * np.pi**2) - 1) < .02


# ---------------------------------------------------------------- the cone from (25)
def check_cone():
    for _ in range(50):
        e, p = [Q(int(v), 7) for v in RNG.integers(-50, 50, size=2)]
        assert (e + p) * (e - p)**2 + (e - p) * (e + p)**2 == 2 * e * (e * e - p * p)
    for trial in range(60):
        energy = RNG.uniform(.2, 3, size=25) * (.1, 1, 5)[trial % 3]
        energy[1:8] = energy[0] * (1 + RNG.uniform(-.004, .004, size=7))
        mom = RNG.uniform(-1, 1, size=25) * energy
        weight = RNG.exponential(size=25)
        for j in range(6):                                              # (26) for each bounded function of E
            h = RNG.normal(size=25)
            assert np.sum(weight * energy * mom**(2 * j + 2) * h**2) <= np.sum(weight * energy**3 * mom**(2 * j) * h**2)
        # one point outside, with a small weight: (26) fails for the indicator of a narrow interval and large j
        mom[0], weight[0] = 1.05 * energy[0] * (-1)**trial, 1e-6
        u, v, w = energy[:8] / energy[0], mom[:8] / energy[0], weight[:8]
        fails = [np.sum(w * u * v**(2 * j + 2)) > np.sum(w * u**3 * v**(2 * j)) for j in range(400)]
        assert not fails[0]
        assert any(fails) and all(fails[fails.index(True):])


# ---------------------------------------------------------------- the order of the variables in Theorem 2
def known(m, n, j, others_zero):
    """(ii) in the proof: may Lemma 4 be used in u_j? One side has at most m fields, or both sides are thin."""
    return min(j, n - j) <= m or others_zero


def order(m, n):
    rest = [j for j in range(1, n) if j != m + 1]
    return [m + 1] + rest if n == 2 * m + 2 else list(range(1, n))


def check_induction():
    for m in range(0, 7):
        for n in range(1, 2 * m + 3):
            variables = order(m, n)
            assert sorted(variables) == list(range(1, n))
            assert all(known(m, n, j, step == 0) for step, j in enumerate(variables))
            if n == 2 * m + 2 and n <= 8:
                for perm in permutations(range(1, n)):
                    good = all(known(m, n, j, step == 0) for step, j in enumerate(perm))
                    assert good == (perm[0] == m + 1)
        # one field more would not work
        n = 2 * m + 3
        assert n > 8 or not any(all(known(m, n, j, step == 0) for step, j in enumerate(perm))
                                for perm in permutations(range(1, n)))
        # the next stage needs products of two words with m + 1 fields each
        assert 2 * (m + 1) == 2 * m + 2


def main():
    check_matrices()
    check_representation()
    check_times()
    check_exponents()
    check_balance()
    check_cone()
    check_induction()
    print("PASS")


if __name__ == "__main__":
    main()
