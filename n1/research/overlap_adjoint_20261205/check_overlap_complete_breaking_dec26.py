"""Finite checks for overlap_complete_breaking_dec26.md.

Run: python3 -I -B -W error check_overlap_complete_breaking_dec26.py
"""
from fractions import Fraction as Q
from itertools import combinations_with_replacement, product

import numpy as np

COUNT = 0


def check(ok, text):
    global COUNT
    COUNT += 1
    if not ok:
        raise SystemExit("FAILED: " + text)


def mm(*ms):
    out = ms[0]
    for m in ms[1:]:
        out = np.einsum("ij,jk->ik", out, m)
    return out


# ---------------------------------------------------------------- gamma matrices (chiral, Euclidean)
S0 = np.eye(2, dtype=complex)
SIG = [np.array([[0, 1], [1, 0]], complex), np.array([[0, -1j], [1j, 0]]), np.array([[1, 0], [0, -1]], complex)]
ZERO = np.zeros((2, 2), complex)
GAM = [np.block([[ZERO, -1j * s], [1j * s, ZERO]]) for s in SIG] + [np.block([[ZERO, S0], [S0, ZERO]])]
G5 = mm(*GAM)
PLANES = [(a, b) for a in range(4) for b in range(a + 1, 4)]


def comm(a, b):
    return (mm(GAM[a], GAM[b]) - mm(GAM[b], GAM[a])) / 2


# ---------------------------------------------------------------- 1. readings of the contributions
def clover(pot, x):
    """Clover of a linearized potential pot(mu, position, position + mu) in lattice units, at x."""
    def link(y, mu, sg):
        z = list(y)
        z[mu] += sg
        z = tuple(z)
        return (pot(mu, y) if sg > 0 else -pot(mu, z)), z

    out = {}
    for r, s in PLANES:
        tot = 0
        for path in (((r, 1), (s, 1), (r, -1), (s, -1)), ((s, 1), (r, -1), (s, -1), (r, 1)),
                     ((r, -1), (s, -1), (r, 1), (s, 1)), ((s, -1), (r, 1), (s, 1), (r, -1))):
            y = tuple(x)
            for mu, sg in path:
                v, y = link(y, mu, sg)
                tot += v
        out[r, s] = Q(tot) / 4
        out[s, r] = -out[r, s]
    for r in range(4):
        out[r, r] = Q(0)
    return out


def shift(x, mu, k):
    y = list(x)
    y[mu] += k
    return tuple(y)


def plaquette_force(pot, x, nu):
    """First order of the Wilson force: averaged lattice divergence of the plaquettes at the two links in nu."""
    def plaq(y, m, n):
        return pot(m, y) + pot(n, shift(y, m, 1)) - pot(m, shift(y, n, 1)) - pot(n, y)
    tot = 0
    for y in (x, shift(x, nu, -1)):
        for m in range(4):
            if m != nu:
                tot += plaq(y, m, nu) - plaq(shift(y, m, -1), m, nu)
    return Q(tot) / 2


def check_readings():
    rng = np.random.default_rng(1)
    origin = (0, 0, 0, 0)
    for degree in (1, 2):
        for _ in range(4):
            c1 = [[int(v) for v in rng.integers(-3, 4, 4)] for _ in range(4)]
            c2 = [[[int(v) for v in rng.integers(-3, 4, 4)] for _ in range(4)] for _ in range(4)]

            def pot(mu, y):
                # unit-edge integral of the potential A_mu = c1 y (degree one) or y c2 y (degree two)
                z = [Q(v) for v in y]
                if degree == 1:
                    return sum(c1[mu][i] * (z[i] + (Q(1, 2) if i == mu else 0)) for i in range(4))
                tot = Q(0)
                for i in range(4):
                    for j in range(4):
                        a, b = int(i == mu), int(j == mu)
                        tot += c2[mu][i][j] * (z[i] * z[j] + Q(a, 2) * z[j] + Q(b, 2) * z[i] + Q(a * b, 3))
                return tot
            f = clover(pot, origin)
            up = [clover(pot, shift(origin, m, 1)) for m in range(4)]
            dn = [clover(pot, shift(origin, m, -1)) for m in range(4)]
            if degree == 1:
                check(all(up[m][p] == f[p] == dn[m][p] for m in range(4) for p in PLANES), "product term, constant curvature")
                check(all(f[r, s] == c1[s][r] - c1[r][s] for r, s in PLANES), "clover of a constant curvature")
            grad = [{(r, s): (up[m][r, s] - dn[m][r, s]) / 2 for r in range(4) for s in range(4)} for m in range(4)]
            for m, r, s in ((0, 1, 2), (0, 1, 3), (0, 2, 3), (1, 2, 3)):
                check(grad[m][r, s] + grad[r][s, m] + grad[s][m, r] == 0, "Bianchi term")
            for nu in range(4):
                check(sum(grad[m][m, nu] for m in range(4)) == plaquette_force(pot, origin, nu), "Wilson force term")
            if degree == 2:
                check(any(grad[m][r, s] != 0 for m in range(4) for r, s in PLANES), "the curvature is linear")
    # kinetic term: 2D(p) - i gamma sin p has no part of order one in p, and the next part is not zero
    def twod(p):
        c, s = np.cos(p), np.sin(p)
        r = 2 * sum((1 - c[m]) * (1 - c[n]) for m, n in PLANES)
        k = sum(1j * s[m] * GAM[m] for m in range(4))
        return np.eye(4) + ((-1 + np.sum(1 - c)) * np.eye(4) + k) / np.sqrt(1 + r), k
    for _ in range(3):
        d = rng.normal(size=4)
        sizes = []
        for e in (1e-2, 1e-3):
            a, k = twod(e * d)
            sizes.append(np.abs(a - k).max())
        check(90 < sizes[0] / sizes[1] < 110, "kinetic term is of second order")
        same = twod(1e-3 * d)[0] - twod(1e-3 * d)[1]
        check(np.abs(mm(G5, same) - mm(same, G5)).max() < 1e-8, "the second order keeps the chirality")


def check_collar():
    """w is an autocorrelation: log w has a negative second derivative at the identity (kappa > 0)."""
    big = 240.0
    x, wx = np.polynomial.legendre.leggauss(200)
    rad = 2 * np.arcsin(1 / (2 * big))
    r, a = np.meshgrid((x + 1) / 2 * rad, (x + 1) / 2 * np.pi, indexing="ij")

    def bump(c):
        u = 1 - big**2 * (2 - 2 * c)
        return np.where(u > 0, np.exp(-1 / np.where(u > 0, u, 1.0)), 0.0)

    def w(t):
        c = np.cos(r) * np.cos(t) + np.sin(r) * np.cos(a) * np.sin(t)
        return float(np.einsum("i,j,ij->", wx, wx, bump(np.cos(r)) * bump(c) * np.sin(r) ** 2 * np.sin(a)))
    w0 = w(0.0)
    vals = [np.log(w(e) / w0) / (2 - 2 * np.cos(e)) for e in (1e-4, 2e-4)]
    check(vals[0] < -1e4 and abs(vals[0] / vals[1] - 1) < 0.02, "collar coefficient kappa is positive")


# ---------------------------------------------------------------- 2. the channel of charge +1
def spin_group():
    """Pairs (signed permutation of determinant one, spin lift)."""
    gens = []
    for m, n in PLANES:
        s = (np.eye(4) + mm(GAM[m], GAM[n])) / np.sqrt(2)
        inv = (np.eye(4) - mm(GAM[m], GAM[n])) / np.sqrt(2)
        rot = np.array([[np.trace(mm(GAM[i], s, GAM[j], inv)).real / 4 for j in range(4)] for i in range(4)])
        gens.append((np.round(rot), s))
    def key(g):
        return tuple(np.round(g[0]).astype(int).ravel()) + tuple(np.round(4 * g[1].ravel(), 3).real + 0.0) + tuple(
            np.round(4 * g[1].ravel(), 3).imag + 0.0)
    seen = {key((np.eye(4), np.eye(4, dtype=complex))): (np.eye(4), np.eye(4, dtype=complex))}
    todo = list(seen.values())
    while todo:
        a = todo.pop()
        for g in gens:
            b = (mm(g[0], a[0]), mm(g[1], a[1]))
            if key(b) not in seen:
                seen[key(b)] = b
                todo.append(b)
    return list(seen.values())


def check_channel():
    group = spin_group()
    check(len(group) == 384, "double cover of the proper signed permutations")
    flips = [mm(s, G5) - mm(G5, s) for _, s in group]
    check(max(np.abs(f).max() for f in flips) < 1e-9, "the lifts keep the chirality")
    minus = [s for rot, s in group if np.abs(rot + np.eye(4)).max() < 1e-9]
    check(len(minus) == 2 and min(np.abs(minus[0] - G5).max(), np.abs(minus[0] + G5).max()) < 1e-9, "lift of -1")

    def mult(char, out):
        tot = 0
        for rot, s in group:
            blocks = {1: np.trace(s[:2, :2]), -1: np.trace(s[2:, 2:])}
            tot += char(rot, s, blocks) * np.conj(blocks[out])
        tot /= len(group)
        check(abs(tot - round(tot.real)) < 1e-9, "integer multiplicity")
        return round(tot.real)
    def two(rot):
        return (np.trace(rot) ** 2 - np.trace(mm(rot, rot))) / 2
    def three(rot):
        # curl-type fields nabla F modulo Bianchi: vector x two-form minus three-form (= vector for det 1)
        return np.trace(rot) * two(rot) - np.trace(rot)
    def cube(rot, s):
        t1, t2, t3 = np.trace(s), np.trace(mm(s, s)), np.trace(mm(s, s, s))
        return (t1**3 + 3 * t1 * t2 + 2 * t3) / 6
    check(mult(lambda r, s, b: two(r) * b[1], 1) == 1, "one current of charge +1")
    check(mult(lambda r, s, b: np.trace(r) * two(r) * b[1], 1) == 0, "no first derivative of a current of charge +1")
    check(mult(lambda r, s, b: three(r) * b[1], 1) == 0, "no field (nabla F) X of charge +1")
    check(mult(lambda r, s, b: cube(r, s), 1) == 0, "no field of three letters")
    check(mult(lambda r, s, b: two(r) * b[-1], 1) == 0, "no current of charge -1")
    check(mult(lambda r, s, b: np.trace(r) * two(r) * b[-1], 1) == 2, "two derivatives of currents of charge -1")
    check(mult(lambda r, s, b: three(r) * b[-1], 1) == 1, "one field (nabla F) X of charge -1")


# ---------------------------------------------------------------- 3. the selection rule and the table
def fields(top):
    """Gauge-invariant monomials (n_+, n_-, derivatives, curvatures) with at least two adjoint factors."""
    out = []
    for np_, nm, d, f in product(range(5), range(5), range(5), range(4)):
        w = Q(3, 2) * (np_ + nm) + d + 2 * f
        if np_ + nm + f >= 2 and w <= top:
            out.append((np_, nm, d, f, w))
    return out


def check_selection():
    small, large = fields(4), fields(Q(9, 2))
    check({x[4] for x in small} == {Q(3), Q(7, 2), Q(4)}, "dimensions up to four")
    check(len(small) == 9 and sum(x[2] for x in small) == 3, "monomials of dimension at most four")
    half = Q(1, 2)
    # rows of plus output: n_- + derivatives is even, as for the letter of plus chirality
    odd = [x for x in fields(Q(13, 2)) if (x[0] + x[1]) % 2 == 1 and (x[1] + x[2]) % 2 == 0]
    for charge, dims in ((3, {Q(9, 2), Q(13, 2)}), (1, {Q(7, 2), Q(11, 2)})):
        check({x[4] for x in odd if (x[0] - x[1]) % 4 == charge} == dims, "dimensions of the rows")
    for charge, lead in ((3, Q(9, 2)), (1, Q(7, 2))):
        row = [x for x in odd if x[4] == lead and (x[0] - x[1]) % 4 == charge]
        table = {}
        for m in range(1, 4):
            rule, exact, count = True, True, 0
            for combo in combinations_with_replacement(small, m):
                labels = list(combo)
                sigma = sum(4 - x[4] for x in labels)
                key = (sum(x[4] == 3 for x in labels), sum(x[4] == Q(7, 2) for x in labels))
                for g in row:
                    tot = [g] + labels
                    q = sum(x[0] - x[1] for x in tot)
                    par = sum(x[1] + x[2] for x in tot)
                    n = sum(x[0] + x[1] for x in tot)
                    dim = sum(x[4] for x in tot)
                    for y in large:
                        for k in range(3):
                            if (y[0] - y[1] - q) % 4 or (y[1] + y[2] + k - par) % 2 or (y[0] + y[1] - n) % 2:
                                continue
                            rule &= (y[4] + k - dim) % 2 == 0
                            if y[4] + k <= Q(9, 2) - sigma:
                                exact &= y[4] + k == lead - sigma
                                table.setdefault(key, set()).add((y[4], k))
                                count += 1
            check(rule, "selection rule (6)")
            check(exact and count > 0, "dimensions of the contacts (7)")
        want = {(0, 0): {(Q(9, 2), 0), (Q(7, 2), 1)}, (1, 0): {(Q(7, 2), 0)}, (0, 1): {(Q(4), 0), (Q(3), 1)},
                (0, 2): {(Q(7, 2), 0)}, (1, 1): {(Q(3), 0)}, (0, 3): {(Q(3), 0)}}
        if charge == 1:
            want = {(0, 0): {(Q(7, 2), 0)}, (0, 1): {(Q(3), 0)}}
        check(table == want, "table of the contacts")
    # more labels leave no room for a field
    check(all(Q(9, 2) - b - half * c < 3 for b, c in product(range(4), range(6)) if b + half * c > half * 3), "all others")


# ---------------------------------------------------------------- 4. the recursions with saturated bounds
def check_recursion():
    """The recursions in the proof of Theorem 1 with all bounds saturated, as logarithms."""
    el, const = np.log(1e200), np.log(40.0)        # L is large after the constants
    for sigma, theta, below in product((0.0, 0.5, 1.0, 1.5, 2.0, 2.5), (0.0, -0.1), (0, 1)):
        # below: units between the marginal dimension and the subtracted one, 0 for charge -1 and 1 for charge +1
        first = second = third = fourth = fifth = True
        for depth in (5, 10, 20):
            level = range(depth + 1)
            force = [(0.5 - sigma + 0.02) * el * s + theta * el * (depth - s) + const for s in level]
            z = [-np.inf] * (depth + 1)
            for s in range(depth - 1, -1, -1):
                z[s] = np.logaddexp(const - 0.8 * el + z[s + 1], force[s])
            goal = [(0.5 - sigma + 0.04) * el * s + theta * el * (depth - s) + 4 * const for s in level]
            first &= all(z[s] <= force[s] + np.log(2) for s in level)
            # subtracted components, summed from below
            lift = 0.5 - sigma - below + 0.02
            v = [np.logaddexp.reduce([lift * el * (s - t) + z[t] + const for t in range(s)] or [-np.inf]) for s in level]
            second &= all(v[s] <= goal[s] for s in level)
            # the coefficient in physical units: marginal up to 1/25, and one power of 1/a for charge +1
            coeff = v[depth] - (0.5 - sigma - below) * el * depth
            fifth &= coeff <= (below + 0.04) * el * depth + 4 * const and coeff > (below - 0.3) * el * depth
            # the other components are 2 - below units above the marginal dimension, summed from above
            up = 4 - (4.5 - sigma + 2 - below) + 0.12
            v = [np.logaddexp.reduce([up * el * (t - s) + z[t] + const for t in range(s, depth + 1)]) for s in level]
            third &= all(v[s] <= goal[s] for s in level)
            scalar = np.logaddexp.reduce([-0.31 * el * s + theta * el * (depth - s) for s in level])
            fourth &= scalar <= theta * el * depth + np.log(2)
        check(first, "first recursion (11)")
        check(second, "subtracted components")
        check(third, "other components")
        check(fourth, "scalars")
        check(fifth, "size of the coefficients")


def check_breaking():
    """(13)-(17) of the supercurrent note and (5) in a linear model with random transport matrices."""
    rng = np.random.default_rng(3)
    big = 1e4
    for depth in (4, 7, 10):
        noise = 5.0 / big
        ms = [(np.eye(5) + noise * rng.uniform(-1, 1, (5, 5))) / big**0.5 for _ in range(depth)]
        zs = {i: [rng.uniform(-1, 1, 5) * (3 * big**-1.5) ** (depth - s) for s in range(depth)] for i in (1, 2)}
        bare = {1: np.array([0, 0, 1.0, 0, 1]), 2: np.array([0, 0, 0, 0, 1.0])}
        def push(v, a, b):
            for s in range(b - 1, a - 1, -1):
                v = np.einsum("ij,j->i", ms[s], v)
            return v
        def pull(v, a, b):
            for s in range(a, b):
                v = np.linalg.solve(ms[s], v)
            return v
        w = {i: bare[i] + sum(pull(zs[i][s], s, depth) for s in range(depth)) for i in (1, 2)}
        k = np.array([w[2][4], -w[1][4]])
        k = k / np.linalg.norm(k)
        q = -k[1] / k[0]
        check(abs(q - 1) < 40 / big, "relative weight of the two variations")
        total = w[1] - q * w[2]
        cur = total[2:4] - total[:2]
        check(np.abs(cur - np.array([1, 0])).max() < 60 / big, "change of the current")
        naive = w[1] - w[2] - np.array([0, 0, 1.0, 0, 0])
        check(np.abs(naive).max() < 60 / big, "bare coefficients of the breaking")
        norm = np.linalg.norm(push(total, 0, depth))
        for s in range(depth + 1):
            c = {i: push(bare[i], s, depth) + sum((push(zs[i][t], s, t) for t in range(s, depth)), np.zeros(5)) for i in (1, 2)}
            rest = c[1] - q * c[2] - push(total, s, depth)
            check(np.linalg.norm(rest) / norm <= 50 * big ** (0.51 * s) * big ** (-0.1 * (depth - s)), "type of the remainder (8)")


def main():
    check_readings()
    check_collar()
    check_channel()
    check_selection()
    check_recursion()
    check_breaking()
    print("PASS", COUNT, "comparisons")


if __name__ == "__main__":
    main()
