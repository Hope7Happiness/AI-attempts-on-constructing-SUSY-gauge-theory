#!/usr/bin/env python3
"""Finite checks for overlap_short_distance_dec25.md.

They test free fields, Gaussian algebra and the exponents. They do not test an
estimate of the packets, a limit of the interacting integral or the
replacements in Lemma 3 for the interacting step.
"""
import itertools
import math

import numpy as np

AXES = range(4)
PLANES = list(itertools.combinations(AXES, 2))


def fail_unless(condition, message):
    if not condition:
        raise AssertionError(message)


# ---------------------------------------------------------------- gamma matrices
def gammas():
    s = [np.array([[0, 1], [1, 0]], complex), np.array([[0, -1j], [1j, 0]]),
         np.array([[1, 0], [0, -1]], complex)]
    zero, one = np.zeros((2, 2)), np.eye(2)
    out = [np.block([[zero, -1j * m], [1j * m, zero]]) for m in s]
    out.append(np.block([[zero, one], [one, zero]]))
    return [np.asarray(m, complex) for m in out]


GAMMA = gammas()
CHI = GAMMA[0] @ GAMMA[1] @ GAMMA[2] @ GAMMA[3]
for a, b in itertools.product(AXES, AXES):
    fail_unless(np.allclose(GAMMA[a] @ GAMMA[b] + GAMMA[b] @ GAMMA[a],
                            2 * (a == b) * np.eye(4)), "Clifford")
fail_unless(np.allclose(CHI @ CHI, np.eye(4)), "chirality")


# ---------------------------------------------------------------- 1. label algebra
def subsets(k):
    return [frozenset(c) for r in range(k + 1)
            for c in itertools.combinations(range(k), r)]


def mul(x, y):
    """Product of matrix valued functions of commuting labels of square zero."""
    out = {}
    for i, a in x.items():
        for j, b in y.items():
            if not i & j:
                out[i | j] = out.get(i | j, 0) + a @ b
    return out


def add(x, y, c=1.0):
    out = dict(x)
    for i, b in y.items():
        out[i] = out.get(i, 0) + c * b
    return out


def flat_step(q, transport_left, transport_right, noise, k, weight):
    """log E exp of a bilinear form with nilpotent labels; weight is 1/2 per
    boson loop and -1 per loop of paired letters."""
    chain, scalar, power = dict(q), {}, dict(q)
    for order in range(1, k + 1):
        for i, m in power.items():
            scalar[i] = scalar.get(i, 0) + weight * np.trace(noise @ m) / order
        power = mul({i: m @ noise for i, m in power.items()}, q)
        chain = add(chain, power)
    out = {i: transport_left @ m @ transport_right for i, m in chain.items()}
    return out, scalar


def cumulants_by_determinant(q, c, k, bosons):
    """Joint cumulants from log det(1-CM)^(-1/2) for bosons and log det(1-CM)
    for letters. The coefficients are read off at the ninth roots of unity."""
    points, r = 9, 0.12
    roots = np.exp(2j * np.pi * np.arange(points) / points)
    grid = np.stack(np.meshgrid(*[np.arange(points)] * k, indexing="ij"), -1)
    m = np.stack([q[frozenset([i])] for i in range(k)])
    norm = max(np.linalg.norm(c @ x, 2) for x in m) * k
    r = r / norm
    x = r * roots[grid.reshape(-1, k)]
    logs = np.zeros(len(x), complex)
    for part in np.array_split(np.arange(len(x)), 12):
        a = np.eye(c.shape[0]) - np.einsum("ij,ljk,nl->nik", c, m, x[part])
        logs[part] = np.sum(np.log(np.linalg.eigvals(a)), axis=1)
    table = np.fft.fftn(logs.reshape((points,) * k)) / points ** k
    factor = -0.5 if bosons else 1.0
    return {i: factor * table[tuple(int(j in i) for j in range(k))] / r ** len(i)
            for i in subsets(k) if i}


def check_composition(rng):
    """Scalars of the steps plus the cumulant of what is left = joint cumulant."""
    k, dims = 4, [16, 9, 6, 4]
    worst = 0.0
    for bosons in (True, False):
        maps = [rng.normal(size=(dims[i], dims[i + 1])) / 3 for i in range(3)]
        right = maps if bosons else [rng.normal(size=(dims[i], dims[i + 1])) / 3
                                     for i in range(3)]

        def cov(n):
            m = rng.normal(size=(n, n)) / math.sqrt(8 * n)
            return m @ m.T if bosons else m

        noises = [cov(n) for n in dims[:3]]
        coarse = cov(dims[3])
        total = coarse
        for i in (2, 1, 0):
            total = maps[i] @ total @ right[i].T + noises[i]
        q = {}
        for label in range(k):
            m = rng.normal(size=(dims[0], dims[0]))
            q[frozenset([label])] = m + m.T if bosons else m
        weight = 0.5 if bosons else -1.0

        def contraction(c):
            return c if bosons else c.T

        full = flat_step(q, np.eye(dims[0]), np.eye(dims[0]), contraction(total),
                         k, weight)[1]
        running, collected = q, {}
        for i in range(3):
            running, scalar = flat_step(running, maps[i].T, right[i],
                                        contraction(noises[i]), k, weight)
            collected = add(collected, scalar)
        left = flat_step(running, np.eye(dims[3]), np.eye(dims[3]),
                         contraction(coarse), k, weight)[1]
        collected = add(collected, left)
        for i in full:
            worst = max(worst, abs(full[i] - collected[i]) / (1 + abs(full[i])))
        fail_unless(len(full) == 2 ** k - 1, "all label sets occur")
        direct = cumulants_by_determinant(q, contraction(total), k, bosons)
        gap = max(abs(direct[i] - full[i]) / (1 + abs(full[i])) for i in full)
        fail_unless(gap < 1e-6, f"cumulants against the determinant {gap}")
        fail_unless(max(abs(v) for v in full.values()) > 1e-3, "cumulants not zero")
    fail_unless(worst < 1e-10, f"composition {worst}")
    return worst


# ---------------------------------------------------------------- 2. the letters
def graph_vector(p, width):
    """v_M of bands (2) for the smooth column, j=4 and theta=1/M."""
    p = np.asarray(p, float)
    total = np.zeros(4)
    shifts = np.arange(width) - (width - 1) // 2
    r = np.stack(np.meshgrid(*[shifts] * 4, indexing="ij"), -1).reshape(-1, 4)
    q = (p + 2 * np.pi * r) / width
    k = -1 + np.sum(1 - np.cos(q), axis=1)
    s = np.sin(q)
    omega = np.sqrt(k * k + np.sum(s * s, axis=1))
    with np.errstate(divide="ignore", invalid="ignore"):
        h = np.where(np.abs(np.sin(q / 2)) < 1e-13, 1.0,
                     np.sin(width * q / 2) / (width * np.sin(q / 2)))
    total = np.sum((np.prod(h, axis=1) ** 8 / (omega + k))[:, None] * s, axis=0)
    return total / width


def check_letter_symbol(rng):
    """v_M - 2p/|p|^2 is bounded near zero, uniformly in M, and odd."""
    worst = {}
    for width in (1, 3, 9):
        sup = 0.0
        for radius in (0.3, 0.1, 0.03, 0.01):
            for _ in range(4):
                e = rng.normal(size=4)
                p = radius * e / np.linalg.norm(e)
                sup = max(sup, np.linalg.norm(graph_vector(p, width) - 2 * p / (p @ p)))
                fail_unless(np.allclose(graph_vector(-p, width), -graph_vector(p, width),
                                        rtol=1e-6), "odd")
        worst[width] = sup
    fail_unless(max(worst.values()) < 0.5, f"remainder {worst}")
    return worst


def letter_position(size, points):
    """Position kernel of -i v_1 on an antiperiodic lattice, by slices."""
    k1 = (2 * np.arange(size) + 1) * np.pi / size
    s, c = np.sin(k1), np.cos(k1)
    kk = [np.meshgrid(k1, k1, k1, indexing="ij")]
    out = {x: np.zeros(4) for x in points}
    s3 = np.sin(np.stack(kk[0]))
    c3 = np.sum(1 - np.cos(np.stack(kk[0])), axis=0)
    ss3 = np.sum(s3 * s3, axis=0)
    phases = {x: sum(x[i + 1] * kk[0][i] for i in range(3)) for x in points}
    for j in range(size):
        k = -1 + (1 - c[j]) + c3
        omega = np.sqrt(k * k + s[j] ** 2 + ss3)
        w = 1 / (omega + k)
        for x in points:
            sine = np.sin(x[0] * k1[j] + phases[x])
            out[x][0] += np.sum(w * sine) * s[j]
            for i in range(3):
                out[x][i + 1] += np.sum(w * s3[i] * sine)
    return {x: v / size ** 4 for x, v in out.items()}


def check_letter_position():
    """The kernel tends to x/(pi^2 |x|^4), with a relative error that falls."""
    points = [(4, 0, 0, 0), (8, 0, 0, 0), (16, 0, 0, 0), (4, 4, 0, 0), (8, 8, 0, 0)]
    kernel = letter_position(96, points)
    errors = {}
    for x, value in kernel.items():
        y = np.array(x, float)
        limit = y / (np.pi ** 2 * (y @ y) ** 2)
        errors[x] = np.linalg.norm(value - limit) / np.linalg.norm(limit)
    fail_unless(errors[(16, 0, 0, 0)] < 0.5 * errors[(8, 0, 0, 0)]
                and errors[(8, 8, 0, 0)] < 0.5 * errors[(4, 4, 0, 0)], f"rate {errors}")
    fail_unless(errors[(16, 0, 0, 0)] < 0.06 and errors[(8, 8, 0, 0)] < 0.02,
                f"limit {errors}")
    return errors


# ---------------------------------------------------------------- 3. the curvature
def curvature_symbol(k, metric):
    """Covariance of the clover curvature for precision d1^* H d1."""
    k = np.asarray(k, float)
    e = np.exp(1j * k) - 1
    d1 = np.zeros((k.shape[0], 6, 4), complex)
    clover = np.zeros((k.shape[0], 6), complex)
    for i, (r, s) in enumerate(PLANES):
        d1[:, i, s] = e[:, r]
        d1[:, i, r] = -e[:, s]
        clover[:, i] = (np.exp(-1j * k[:, r]) + 1) * (np.exp(-1j * k[:, s]) + 1) / 4
    d0 = e[:, :, None]
    h = metric(k)
    a = np.conj(np.swapaxes(d1, 1, 2)) @ h @ d1 + d0 @ np.conj(np.swapaxes(d0, 1, 2))
    g = d1 @ np.linalg.solve(a, np.conj(np.swapaxes(d1, 1, 2)))
    return clover[:, :, None] * g * np.conj(clover[:, None, :])


def maxwell_symbol(k):
    d1 = np.zeros((k.shape[0], 6, 4))
    for i, (r, s) in enumerate(PLANES):
        d1[:, i, s] = k[:, r]
        d1[:, i, r] = -k[:, s]
    return d1 @ np.swapaxes(d1, 1, 2) / np.sum(k * k, axis=1)[:, None, None]


def wilson_metric(k):
    return np.broadcast_to(np.eye(6), (k.shape[0], 6, 6))


def other_metric(k):
    """An analytic positive metric with value one at zero, as in Theorem 8.1."""
    base = 1 + 0.35 * np.sum(1 - np.cos(k), axis=1)
    h = base[:, None, None] * np.eye(6)
    phase = 0.2 * np.sin(k[:, 0]) * np.sin(k[:, 1])
    h = h + phase[:, None, None] * (np.diag([1, 0, 0, 0, 0, -1.0]))
    return h


def maxwell_position(x):
    """Second derivatives of 1/(4 pi^2 x^2)."""
    x = np.asarray(x, float)
    r2 = x @ x
    hess = -(2 * np.eye(4) / r2 ** 2 - 8 * np.outer(x, x) / r2 ** 3) / (4 * np.pi ** 2)
    hess = -hess
    out = np.zeros((6, 6))
    for i, (a, b) in enumerate(PLANES):
        for j, (c, d) in enumerate(PLANES):
            out[i, j] = (hess[a, c] * (b == d) - hess[a, d] * (b == c)
                         - hess[b, c] * (a == d) + hess[b, d] * (a == c))
    return out


def check_curvature(rng):
    worst = 0.0
    for metric in (wilson_metric, other_metric):
        for radius in (0.1, 0.03, 0.01):
            e = rng.normal(size=(6, 4))
            k = radius * e / np.linalg.norm(e, axis=1)[:, None]
            gap = curvature_symbol(k, metric) - maxwell_symbol(k)
            worst = max(worst, np.max(np.abs(gap)) / radius)
    fail_unless(worst < 3, f"symbol {worst}")
    size = 40
    k1 = (2 * np.arange(size) + 1) * np.pi / size
    grid = np.stack(np.meshgrid(k1, k1, k1, k1, indexing="ij"), -1).reshape(-1, 4)
    points = [(5, 0, 0, 0), (10, 0, 0, 0), (3, 3, 0, 0), (6, 6, 0, 0)]
    report = {}
    for name, metric in (("wilson", wilson_metric), ("other", other_metric)):
        acc = {x: np.zeros((6, 6), complex) for x in points}
        for part in np.array_split(grid, 160):
            g = curvature_symbol(part, metric)
            for x in points:
                acc[x] += np.einsum("n,nij->ij", np.exp(1j * part @ np.array(x)), g)
        for x in points:
            limit = maxwell_position(x)
            report[name, x] = (np.linalg.norm(acc[x] / size ** 4 - limit)
                               / np.linalg.norm(limit))
        ratio = max(report[name, points[1]] / report[name, points[0]],
                    report[name, points[3]] / report[name, points[2]])
        fail_unless(ratio < 0.3, f"curvature rate {report}")
        fail_unless(max(report[name, points[1]], report[name, points[3]]) < 0.12,
                    f"curvature limit {report}")
    return worst, report


# ---------------------------------------------------------------- 4. free conservation
def free_solution(rng):
    """Plane waves: F = k ^ A with k.k=0, k.A=0 and a massless spinor."""
    def null():
        v = rng.normal(size=3) + 1j * rng.normal(size=3)
        return np.append(v, 1j * np.sqrt(v @ v + 0j))

    k, l = null(), null()
    a = rng.normal(size=4) + 1j * rng.normal(size=4)
    b = rng.normal(size=4) + 1j * rng.normal(size=4)
    a = a - b * (k @ a) / (k @ b)
    f = np.outer(k, a) - np.outer(a, k)
    lslash = sum(l[m] * GAMMA[m] for m in AXES)
    spinor = lslash @ (rng.normal(size=4) + 1j * rng.normal(size=4))
    fail_unless(np.max(np.abs(k @ f)) < 1e-9 * (1 + np.max(np.abs(f)))
                and np.max(np.abs(lslash @ spinor)) < 1e-8, "free equations")
    return f, spinor, k + l


def gamma_f(f):
    return sum(f[r, s] * GAMMA[r] @ GAMMA[s] for r, s in PLANES)


def check_conservation(rng):
    """Conserved combinations of the 24 currents, and of S and T.

    The conserved space is compared with the span of S for both chiralities."""
    minus = (np.eye(4) - CHI) / 2
    rows, pair, sizes = [], [], []
    for _ in range(260):
        f, spinor, total = free_solution(rng)
        scale = np.max(np.abs(f)) * np.max(np.abs(spinor)) * np.max(np.abs(total))
        fields = np.array([f[r, s] * spinor[a] for r, s in PLANES for a in AXES])
        rows.append(np.outer(total, fields).reshape(-1) / scale)
        chi = minus @ spinor
        s_div = sum(total[m] * gamma_f(f) @ GAMMA[m] @ chi for m in AXES)
        t_div = sum(total[m] * f[m, n] * GAMMA[n] @ chi for m in AXES for n in AXES)
        size = np.max(np.abs(f)) * np.max(np.abs(chi)) * np.max(np.abs(total))
        pair.append(np.stack([s_div, t_div], -1) / size)
        sizes.append(np.max(np.abs(t_div)) / size)
    left, sv, right = np.linalg.svd(np.array(rows))
    kernel = int(np.sum(sv < 1e-9 * sv[0])) + max(0, 96 - len(sv))
    span = np.zeros((4, 4, 24), complex)
    for i, (r, s) in enumerate(PLANES):
        for m in AXES:
            span[:, m, 4 * i:4 * i + 4] = GAMMA[r] @ GAMMA[s] @ GAMMA[m]
    span = span.reshape(4, 96)
    fail_unless(np.linalg.matrix_rank(span) == 4, "four components of S")
    fail_unless(np.max(np.abs(np.array(rows) @ span.T)) < 1e-8, "S spans the kernel")
    pair = np.concatenate(pair)
    fail_unless(np.max(np.abs(pair[:, 0])) < 1e-9, "S is conserved")
    fail_unless(np.max(sizes) > 1e-2, "T is not conserved")
    fail_unless(kernel == 4, f"dimension of the conserved space {kernel}")
    return kernel


def check_amplitude_and_contact(rng):
    """The square in (22) and the matrix of the contact in Theorem 5."""
    charge = GAMMA[3] @ GAMMA[1]
    for m in AXES:
        fail_unless(np.allclose(charge @ GAMMA[m] @ np.linalg.inv(charge),
                                -GAMMA[m].T), "charge conjugation")
    smallest = np.inf
    for _ in range(50):
        def null():
            v = rng.normal(size=3) + 1j * rng.normal(size=3)
            return np.append(v, 1j * np.sqrt(v @ v + 0j))
        k, l = null(), null()
        e, b = (rng.normal(size=4) + 1j * rng.normal(size=4) for _ in range(2))
        e = e - b * (k @ e) / (k @ b)
        amp = sum(((k @ l) * e[m] - (e @ l) * k[m]) * GAMMA[m] for m in AXES)
        square = (k @ l) ** 2 * (e @ e)
        fail_unless(np.allclose(amp @ amp, square * np.eye(4),
                                atol=1e-8 * (1 + np.max(np.abs(amp)) ** 2)), "square")
        f = rng.normal(size=(4, 4))
        g = gamma_f(f - f.T) @ np.linalg.inv(charge)
        for sign in (1, -1):
            proj = (np.eye(4) + sign * CHI) / 2
            block = proj @ g @ proj.T
            fail_unless(np.allclose(block, block.T), "symmetric block")
            fail_unless(np.allclose(proj @ g, block), "chirality of the block")
            smallest = min(smallest, np.linalg.norm(block))
    fail_unless(smallest > 1e-3, "the contact is not zero")
    return float(smallest)


# ---------------------------------------------------------------- 5. weights of Theorem 2
def check_weights(rng):
    for _ in range(300):
        cells = rng.integers(0, 5, size=8)
        parts = rng.integers(0, 3, size=8)
        sets = [np.flatnonzero(parts == j) for j in range(3)]
        m = [len(set(cells[s])) for s in sets]
        whole = len(set(cells))
        fail_unless(whole <= sum(m), "number of cells is subadditive")
    finals = {}
    labels, length, delta = 3, 3.0 ** 6, 1 / 60
    log_l = math.log(length)
    kappa, c0 = 5 * delta, 0.05
    kstar = kappa + 2 * delta
    s0 = 2
    for q in (6, 12, 24, 48):
        big = 40.0 * (1 + math.log(1 + q)) ** 2
        r = 1e-4 / big ** 2
        top = q + 14
        cross, worst = 0.0, 0.0

        def rate(s):
            return 14 / 5 * max(q - max(s, s0), 0)

        def in_cell(s):
            size = (kappa * (s - q) if s >= q else -2.9 * (q - s))
            shrink = kstar * max(s - q, 0)
            return sum(r ** k * big * math.exp(log_l * (size - k * shrink + rate(s)))
                       for k in range(1, labels + 1))

        for s in range(top - 1, -1, -1):
            power = big * math.exp(log_l * delta * max(s + 1 - q, 0))
            total = in_cell(s + 1) + cross
            fail_unless(power * total < 0.5, f"smallness {q} {s}")
            bracket = 3 * length * cross + power * total ** 2
            if s >= s0:
                best = max((2 * (m - 1) * -c0 * math.exp(log_l * 0.95 * s)
                            + log_l * m * (labels * (kstar if s >= q else 0)
                                           + rate(s) - rate(s + 1)))
                           for m in range(2, 40))
                cross = math.exp(max(best, -700)) * bracket
            else:
                cross = bracket
            worst = max(worst, cross)
        finals[q] = (in_cell(0) + cross, rate(0))
        fail_unless(finals[q][0] < 1e-3, f"level zero {finals}")
    return finals


# ---------------------------------------------------------------- 6. the choice of K
def check_budget():
    """With K=(log x)^u both errors of section 6 fall faster than every power
    of log log x, for u<1. Logarithms of the errors only."""
    for u in (0.3, 0.5, 0.8):
        previous = 0.0
        for loglog in (100.0, 200.0, 400.0):
            log_x = math.exp(loglog)
            m = log_x ** u
            poly = 5 * loglog ** 2
            first = poly - 0.05 * m
            second = 20 * m * poly - log_x / 2
            fail_unless(max(first, second) < -0.04 * m, f"budget {u} {loglog}")
            fail_unless(max(first, second) < previous, "monotone")
            previous = max(first, second)
    log_x = math.exp(60.0)
    fail_unless(20 * log_x * 5 * 60.0 ** 2 - log_x / 2 > 0, "u=1 is not allowed")


# ---------------------------------------------------------------- model forms and tree tags
def check_axial_strips(rng, reach=2):
    """(12b): a potential in the axial gauge is the sum of the curl over a strip."""
    size, points = 2 * reach + 1, list(itertools.product(range(-reach, reach + 1), repeat=4))
    u = rng.normal(size=(4,) + (size + 1,) * 4)
    at = lambda mu, y: u[(mu,) + tuple(c + reach for c in y)]
    step = lambda y, mu: tuple(c + (i == mu) for i, c in enumerate(y))
    for y in itertools.product(range(-reach, reach + 2), repeat=4):
        for mu in AXES:
            if all(y[nu] == 0 for nu in AXES if nu > mu):
                u[(mu,) + tuple(c + reach for c in y)] = 0
    worst = longest = 0
    for y in points:
        for mu in AXES:
            total, count, z = 0.0, 0, list(y)
            for nu in reversed(range(mu + 1, 4)):
                while z[nu] != 0:
                    sign = 1 if z[nu] > 0 else -1
                    low = tuple(c - (i == nu and sign > 0) for i, c in enumerate(z))
                    curl = at(nu, low) + at(mu, step(low, nu)) - at(nu, step(low, mu)) - at(mu, low)
                    total, count = total + sign * curl, count + 1
                    z[nu] -= sign
            worst = max(worst, abs(total - at(mu, y)))
            longest = max(longest, count - sum(map(abs, y)))
    fail_unless(worst < 1e-12 and longest <= 0, "axial strips")
    return worst


def check_tree_tags(rng, cells=2, stiffness=0.7):
    """The conditional law of the curl is the same in two tree slices; not so if the predictor moves."""
    dim, block = 3, 2
    side = cells * block
    sites = list(itertools.product(range(side), repeat=dim))
    index = {y: i for i, y in enumerate(sites)}
    move = lambda y, mu, n=1: tuple((c + n * (i == mu)) % side for i, c in enumerate(y))
    link = lambda y, mu: dim * index[y] + mu
    rows = []
    for y in sites:
        for mu, nu in itertools.combinations(range(dim), 2):
            row = np.zeros(dim * len(sites))
            row[link(y, mu)] += 1
            row[link(move(y, mu), nu)] += 1
            row[link(move(y, nu), mu)] -= 1
            row[link(y, nu)] -= 1
            rows.append(row)
    curl = np.array(rows)
    offsets = list(itertools.product(range(block), repeat=dim))
    roots = [tuple(block * c for c in y) for y in itertools.product(range(cells), repeat=dim)]

    def predictor(chosen):
        out = []
        for root in roots:
            for mu in range(dim):
                row = np.zeros(dim * len(sites))
                for off in chosen:
                    for order in itertools.permutations(range(dim)):
                        share = 1 / len(chosen) / math.factorial(dim)
                        for start, sign in ((root, 1), (move(root, mu, block), -1)):
                            y = start
                            for nu in order:
                                for _ in range(off[nu]):
                                    row[link(y, nu)] += sign * share
                                    y = move(y, nu)
                            if sign > 0:
                                for _ in range(block):
                                    row[link(y, mu)] += share
                                    y = move(y, mu)
                out.append(row)
        return np.array(out)

    def forest():
        tree = set()
        for root in roots:
            cell = {tuple((r + o) for r, o in zip(root, off)) for off in offsets}
            seen = {root}
            while seen != cell:
                pairs = [(y, mu, move(y, mu)) for y in cell for mu in range(dim)
                         if move(y, mu) in cell and move(y, mu) > y and (y in seen) != (move(y, mu) in seen)]
                y, mu, z = pairs[rng.integers(len(pairs))]
                tree.add(link(y, mu))
                seen |= {y, z}
        return [i for i in range(dim * len(sites)) if i not in tree]

    def law(free, q):
        hessian = curl.T @ curl + stiffness * q.T @ q
        inverse = np.linalg.inv(hessian[np.ix_(free, free)])
        part = curl[:, free]
        return part @ inverse @ part.T, stiffness * part @ inverse @ q[:, free].T

    first, second = forest(), forest()
    fail_unless(first != second, "two different forests")
    q = predictor(offsets)
    phi = rng.normal(size=len(sites))
    gradient = np.array([phi[index[move(y, mu)]] - phi[index[y]] for y in sites for mu in range(dim)])
    coarse = np.array([phi[index[move(r, mu, block)]] - phi[index[r]] for r in roots for mu in range(dim)])
    fail_unless(np.abs(q @ gradient - coarse).max() < 1e-12, "rooted covariance")
    same = max(np.abs(a - b).max() for a, b in zip(law(first, q), law(second, q)))
    moved = max(np.abs(a - b).max() for a, b in zip(law(first, q), law(first, predictor(offsets[:3]))))
    fail_unless(same < 1e-10 and moved > 1e-2, f"tree tags {same} {moved}")
    return same


def check_weighted_forms(rng, block=3, rate=0.5):
    """(13a) on a line and (14b) on a ring, both with the weight of the output."""
    def growth(kappa, reach):
        x = np.arange(-reach, reach + 1)
        lift = np.exp(-2 * rate * np.abs(x[:, None] / block - x[None, :]))
        weight, form, worst = np.exp(kappa * np.abs(x)), np.where(np.abs(x) <= 1, 1.0, 0.0), 0
        for _ in range(12):
            form = (form * (1 + np.abs(x))) @ lift
            worst = max(worst, form @ weight)
            form = form / (form @ weight)
        return worst

    kept, lost = ([growth(k * rate, reach) for reach in (40, 80)] for k in (0.5, 2.5))
    fail_unless(kept[1] < 1.001 * kept[0] and lost[1] > 100 * lost[0], "the rate is kept")
    losses, kappa = {}, rate / 2
    for cut, period in itertools.product((8, 16), (60, 120, 240)):
        d = np.abs(np.arange(period)[:, None] - np.arange(period)[None, :])
        d = np.minimum(d, period - d)
        weight = np.exp(kappa * d)
        kernel = np.exp(-2 * rate * d)
        window = np.where(d <= cut, kernel, 0)
        signs = np.diag(rng.choice([-1.0, 1.0], size=period))
        full, short = kernel, window
        for _ in range(3):                                  # chains through four forms, one root fixed
            full, short = full @ signs @ kernel, short @ signs @ window
        row = (weight * kernel).sum(1).max()
        tail = (weight * (kernel - window)).sum(1).max()
        loss = (weight * np.abs(full - short)).sum(1).max()
        fail_unless(0 < loss <= 4 * tail * row**3 + 1e-13, "cut chains")
        losses[cut, period] = loss
    fail_unless(all(losses[16, n] < 1e-2 * losses[8, n] for n in (60, 120, 240)), "decay in the cut")
    fail_unless(losses[8, 240] < 2 * losses[8, 60], "uniform in the period")
    return losses[8, 240]


def main():
    # Accelerate raises spurious flags in matmul; every result is compared below.
    np.seterr(divide="ignore", over="ignore", invalid="ignore")
    rng = np.random.default_rng(20261225)
    print("composition", f"{check_composition(rng):.1e}")
    print("letter symbol", {k: round(float(v), 3) for k, v in check_letter_symbol(rng).items()})
    print("letter kernel", {k: round(float(v), 4) for k, v in check_letter_position().items()})
    worst, report = check_curvature(rng)
    print("curvature symbol", round(float(worst), 3))
    print("curvature kernel", {k: round(float(v), 4) for k, v in report.items()})
    print("conserved currents", check_conservation(rng))
    print("contact", round(check_amplitude_and_contact(rng), 3))
    print("weights", {k: (f"{a:.1e}", round(b, 1)) for k, (a, b) in check_weights(rng).items()})
    check_budget()
    print("axial strips", f"{check_axial_strips(rng):.1e}")
    print("tree tags", f"{check_tree_tags(rng):.1e}")
    print("cut chains", f"{check_weighted_forms(rng):.1e}")
    print("PASS")


if __name__ == "__main__":
    main()
