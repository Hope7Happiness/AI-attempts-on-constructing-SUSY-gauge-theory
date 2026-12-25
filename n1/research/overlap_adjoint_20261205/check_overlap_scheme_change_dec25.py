"""Finite checks for overlap_scheme_change_dec25.md.

They test the bookkeeping of the flows, two tori for a solvable block step, and linear algebra.
They do not test an estimate of the packets.
Claude Opus 5.6 (Anthropic) under Li Botao, 25 December 2026 UTC.
"""
import math

import numpy as np

np.seterr(divide="ignore", over="ignore", invalid="ignore")
COUNT = {}


def ok(name, good):
    if not bool(good):
        raise AssertionError(name)
    COUNT[name] = COUNT.get(name, 0) + 1


def reject(name, good):
    if bool(good):
        raise AssertionError("control not rejected: " + name)
    COUNT["control: " + name] = COUNT.get("control: " + name, 0) + 1


def block_symbol(sym, n, block, stiff):
    """One Gaussian block step in one dimension: exp(-phi sym phi/2) and a block average with
    a Gaussian law of the given stiffness. Returns the coarse symbol and log Z per coarse site."""
    m = n // block
    p = 2 * np.pi * (np.arange(n) + 0.5) / n                    # antiperiodic mesh
    q = p.reshape(block, m)                                     # aliases of one coarse momentum
    avg = np.exp(1j * q[:, :, None] * np.arange(block)).mean(-1)
    inv = 1 / sym(q)
    cov = (np.abs(avg) ** 2 * inv).sum(0) / block + 1 / stiff
    coarse = p[: m] * block                                     # the coarse momenta
    logz = 0.5 * np.log(inv).sum() + 0.5 * np.log(1 / cov).sum()
    return coarse, 1 / cov, logz / m


def tori():
    """(3) on a solvable step: fitted symbol values and the scalar per site on two tori."""
    def sym(p):
        return 0.6 + 2 - 2 * np.cos(p)
    for block in (3, 9):
        last = None
        for m in (3, 9, 27):
            c1, s1, u1 = block_symbol(sym, m * block, block, 5.0)
            c2, s2, u2 = block_symbol(sym, 3 * m * block, block, 5.0)
            # a momentum of the small mesh that is also on the large one
            i = 0
            j = int(np.argmin(np.abs(np.exp(1j * c2) - np.exp(1j * c1[i]))))
            ok("common test momentum", abs(np.exp(1j * c2[j]) - np.exp(1j * c1[i])) < 1e-12)
            ok("(3) equal readings at a common momentum", abs(s1[i] - s2[j]) < 1e-12)
            diff = abs(u1 - u2)
            ok("the two tori are different", len(c2) == 3 * len(c1) and (m > 3 or diff > 1e-9))
            if last is not None:
                ok("(3) scalar per site converges exponentially", diff < 1e-2 * last + 1e-13)
            last = diff
        reject("scalar per site equal on a torus of three blocks",
               abs(block_symbol(sym, 3 * block, block, 5.0)[2]
                   - block_symbol(sym, 9 * block, block, 5.0)[2]) < 1e-6)


def direct():
    """The formula of block_symbol against position space: a Schur complement and determinants."""
    stiff = 5.0
    for n, block in ((9, 3), (27, 3), (27, 9), (81, 9)):
        m = n // block
        hop = np.eye(n, k=1) + np.eye(n, k=-1)
        hop[0, -1] = hop[-1, 0] = -1                            # antiperiodic
        form = 2.6 * np.eye(n) - hop
        avg = np.kron(np.eye(m), np.ones((1, block)) / block)
        full = form + stiff * avg.T @ avg
        coarse = stiff * np.eye(m) - stiff ** 2 * avg @ np.linalg.solve(full, avg.T)
        logz = (m * math.log(stiff) - np.linalg.slogdet(full)[1]) / 2 / m
        _, val, u = block_symbol(lambda p: 2.6 - 2 * np.cos(p), n, block, stiff)
        ok("block step equals the Schur complement", np.allclose(
            np.sort(val), np.linalg.eigvalsh(coarse), atol=1e-11))
        ok("scalar of the block step equals the determinants", abs(u - logz) < 1e-11)


def thresholds():
    """(16) in the variable v = log log x, and (14) without its constants, for very large x."""
    lr = lambda v: -30 * math.log1p(math.exp(v))                 # log(r/x)
    for v in (90.0, 100.0, 140.0):
        for power in (10, 11):
            le = power * v - v * v / 2                          # log(E/x)
            ok("(16) error below r/100", le < lr(v) - math.log(1000))
            ok("(12) error below x S^(-1/4)", le < -v * v / 4)
    reject("(16) with x too small", 11 * 20.0 - 200.0 < lr(20.0) - math.log(100))
    # (14): thresholds with slope 11/(3 pi^2), reference with slope 3/pi^2
    z = lambda x: x / (1 + math.log(x)) ** 30
    for x1 in (1e40, 1e60):
        for lam in (0.0, 1e39, 1e41, 1e62):
            for more in (0.0, 1e40, 1e63):
                a = 11 / (3 * math.pi ** 2)
                s1 = x1 + a * (lam + more)
                s2 = x1 + 3 / math.pi ** 2 * lam + a * more
                ok("(14) thresholds", s2 <= s1 * (1 + 1e-12) and s1 <= 11 / 9 * s2 * (1 + 1e-12))
                ok("(14) radii", z(s1) <= 1.25 * z(s2))
    ok("(14) limit of the radii for large x", 11 / 9 <= 5 / 4)
    reject("(14) limit with 1.2 for 5/4", 11 / 9 <= 1.2)
    ok("terminal bound", 1.25 / 100 + 1 / 100 <= 1 / 40 <= 1 / 8)
    ok("interior bound", 1.25 / 4 + 1 / 100 <= 1 / 3)
    ok("one more step", 1.1 / 3 + 0.1 / 4 <= 1 / 2)


def follow(rng):
    """The stopping argument in a model: errors d_j of arbitrary sign, and readings (7).

    The second flow starts from the same bare coupling. Without readings its error is the sum of
    all d_j. With a reading at each scale the errors since the last reading only are allowed."""
    b0, depth = 1.0, 200000
    x = 1e4 + b0 * np.arange(depth + 1)
    d = 40 / np.exp(np.log(np.log(x)) ** 2)
    free = np.cumsum(d[::-1])[::-1]                             # all errors of one sign
    back = 300
    held = np.array([d[j:min(depth, j + back)].sum() for j in range(0, depth, 500)])
    width = 0.02 * x[::500][: len(held)]
    ok("errors since the last reading stay small", np.all(held <= width))
    reject("errors from the bare end stay small", np.all(free[::500][: len(held)] <= width))
    # the tail sum grows with the depth, as x/S
    parts = [d[:k].sum() for k in (2000, 20000, 200000)]
    size = [x[k] / math.exp(math.log(math.log(x[k])) ** 2) for k in (2000, 20000, 200000)]
    ok("sum of d_j grows like x/S", parts[2] > 5 * parts[1] > 20 * parts[0] / 4
       and parts[2] < 45 * size[2] * 1.5)
    # (7) determines the coupling
    for _ in range(50):
        bare, beta = 1e4 * rng.uniform(1, 2), 1e3 * rng.uniform(1, 2)
        e1, e2 = rng.uniform(-1e-3, 1e-3, 2)
        r = (bare / beta) ** 2
        other = bare / math.sqrt(r * (1 + e1) / (1 + e2))
        ok("(15) from equal readings", abs(other - beta) <= 1.1e-3 * beta)


def classes():
    """The length (11) of the second scheme: a_0^2 / a_0^1 = 3^(k2 N2 - k1 N)."""
    for k1, k2, s1 in ((4, 5, 3), (4, 6, 3), (5, 4, 0), (4, 8, 2), (6, 3, 1)):
        seen = {}
        for depth in range(s1 + 2 * k2, s1 + 14 * k2):
            top = k1 * (depth - s1)                             # log_3 of a_{s1}^1 / a_N
            n2 = top // k2
            fine = -k1 * depth                                  # log_3 of a_N / a_0^1
            ratio = (fine + k2 * n2) - (-k1 * s1)               # log_3 of a_0^2 / a_{s1}^1
            ok("a_0^2 / a_{s1}^1 in (1/L_2, 1]", -k2 < ratio <= 0)
            seen.setdefault(depth % k2, set()).add(k2 * n2 - k1 * depth)
        ok("one value on a residue class", all(len(v) == 1 for v in seen.values()))
        ok("k_2 / gcd values", len(set.union(*seen.values())) == k2 // math.gcd(k1, k2))
        if k1 % k2:
            reject("one value for all depths", len(set.union(*seen.values())) == 1)


def grids(rng):
    """Neutral fields: raw field of mean zero plus a number from the grid of each scheme."""
    for _ in range(20):
        raw = rng.normal(size=(4, 4000))
        raw -= raw.mean(1, keepdims=True)
        c1, c2 = rng.normal(size=(2, 4, 4))
        o1 = c1.T @ raw + rng.normal(size=(4, 1))
        o2 = c2.T @ raw + rng.normal(size=(4, 1))
        change = np.linalg.solve(c1, c2)
        ok("Proposition 1 for centered fields", np.allclose(
            o2 - o2.mean(1, keepdims=True), change.T @ (o1 - o1.mean(1, keepdims=True))))
        reject("Proposition 1 without the means", np.allclose(o2, change.T @ o1, atol=1e-3))


def matrices(rng):
    """Proposition 1: a bounded change of basis from bounded and nondegenerate two-point functions."""
    fails = 0
    for size in (6, 24):
        for _ in range(5):
            a = rng.normal(size=(size, 2 * size)) + 1j * rng.normal(size=(size, 2 * size))
            a = a * 0.1
            g1 = a @ a.conj().T
            r = rng.normal(size=(size, size)) * 10 ** rng.uniform(-3, 3)
            g2 = r.conj() @ g1 @ r.T
            low = np.linalg.eigvalsh(g1)[0]
            ok("bound of R", np.linalg.norm(r, 2) ** 2
               <= np.linalg.norm(g2, 2) / low * (1 + 1e-9))
            fails += np.linalg.norm(r, 2) ** 2 > np.linalg.norm(g2, 2)
        a[1] = a[0]
        ok("a dependent family gives no bound", np.linalg.eigvalsh(a @ a.conj().T)[0] < 1e-10)
    reject("bound of R without the smallest eigenvalue", fails == 0)


def independent(rng):
    """The Wick monomials X.X and F.X are linearly independent: two-particle amplitudes."""
    pauli = [np.array([[0, 1], [1, 0]], complex), np.array([[0, -1j], [1j, 0]]),
             np.array([[1, 0], [0, -1]], complex)]

    def modes():
        k = rng.normal(size=3)
        w = np.linalg.norm(k)
        val, vec = np.linalg.eigh(sum(k[i] * pauli[i] for i in range(3)))
        left, right = vec[:, 0], vec[:, 1]                      # helicity spinors of the chiralities
        e = np.cross(k, rng.normal(size=3))
        e = e / np.linalg.norm(e) + 1j * np.cross(k, e) / np.linalg.norm(np.cross(k, e))
        pair = np.outer(np.append(k, 1j * w), np.append(e, 0))
        pair = pair - pair.T
        spin = [np.concatenate([left, [0, 0]]), np.concatenate([[0, 0], right])]
        forms = [pair, np.outer(np.append(k, 1j * w), np.append(e.conj(), 0))]
        forms[1] = forms[1] - forms[1].T
        return spin, forms
    up = np.triu_indices(4, 1)
    two, mixed = [], []
    for _ in range(60):
        (s1, f1), (s2, _) = modes(), modes()
        for a in s1:
            for b in s2:
                two.append((np.outer(a, b) - np.outer(b, a))[up])
        for f in f1:
            for b in s2:
                mixed.append(np.outer(f[up], b).ravel())
    ok("six bilinears are independent", np.linalg.matrix_rank(np.array(two), tol=1e-8) == 6)
    ok("24 currents are independent", np.linalg.matrix_rank(np.array(mixed), tol=1e-8) == 24)
    reject("independence from one chirality", np.linalg.matrix_rank(
        np.array([m.reshape(6, 4)[:, :2].ravel() for m in mixed]), tol=1e-8) == 24)


def main():
    rng = np.random.default_rng(20261225)
    tori()
    direct()
    thresholds()
    follow(rng)
    classes()
    grids(rng)
    matrices(rng)
    independent(rng)
    for name in sorted(COUNT):
        print(f"{COUNT[name]:5d}  {name}")
    print("PASS")


if __name__ == "__main__":
    main()
