#!/usr/bin/env python3
"""Finite exact checks for README.md in this directory. Integers and Fractions only.

    python3 -I -B n1/research/mass_gap_20261227/check_mass_gap_hypotheses.py
"""
import itertools
import random
from fractions import Fraction

COUNT = {}


def ok(group, condition):
    assert condition, group
    COUNT[group] = COUNT.get(group, 0) + 1


# --- polynomials in the spinors of two free modes: (u, b) and (w, c), index 0 is '+', 1 is '-'
NAMES = ['u0', 'u1', 'b0', 'b1', 'w0', 'w1', 'c0', 'c1']


def var(name):
    e = [0] * 8
    e[NAMES.index(name)] = 1
    return {tuple(e): 1}


def add(p, r, s=1):
    out = dict(p)
    for k, v in r.items():
        out[k] = out.get(k, 0) + s * v
        if out[k] == 0:
            del out[k]
    return out


def mul(p, r):
    out = {}
    for k, v in p.items():
        for l, w in r.items():
            m = tuple(a + b for a, b in zip(k, l))
            out[m] = out.get(m, 0) + v * w
            if out[m] == 0:
                del out[m]
    return out


def prod(items):
    out = {(0,) * 8: 1}
    for p in items:
        out = mul(out, p)
    return out


def swap(p):
    return {k[4:] + k[:4]: v for k, v in p.items()}


def at_plus(p):
    """Value at vanishing minus components of both dotted spinors."""
    return {k: v for k, v in p.items() if k[3] == 0 and k[7] == 0}


def rank(polys):
    rows = [dict(p) for p in polys if p]
    r = 0
    while rows:
        p = rows.pop()
        if not p:
            continue
        r += 1
        k = next(iter(p))
        new = []
        for x in rows:
            if k in x:
                f = Fraction(x[k]) / p[k]
                y = {}
                for m in set(x) | set(p):
                    v = Fraction(x.get(m, 0)) - f * p.get(m, 0)
                    if v:
                        y[m] = v
                x = y
            if x:
                new.append(x)
        rows = new
    return r


U = [var('u0'), var('u1')]
B = [var('b0'), var('b1')]
Wv = [var('w0'), var('w1')]
Cv = [var('c0'), var('c1')]


def free_multiplet():
    # C = lambda^a d_{a+} Fbar_{++} on the pair (lambda, Fbar)
    contraction = add(mul(U[0], Wv[1]), mul(U[1], Wv[0]), -1)
    c_field = prod([contraction, Cv[0], Cv[0], Cv[0]])
    ok('curl field survives', at_plus(c_field) == c_field and c_field)
    # q on (lambda, lambdabar): lambdabar -> c_- Fbar;  q on (F, Fbar): F -> b_- lambda
    exact = []
    for n1, n2 in itertools.product(range(3), repeat=2):
        d1 = list(itertools.combinations_with_replacement(range(4), n1))
        d2 = list(itertools.combinations_with_replacement(range(4), n2))
        for x, y in itertools.product(d1, d2):
            der = prod([mul(U[i // 2], B[i % 2]) for i in x] + [mul(Wv[i // 2], Cv[i % 2]) for i in y])
            for a, ad in itertools.product(range(2), repeat=2):
                exact.append(prod([der, U[a], Cv[ad], Cv[1]]))
            for a, e, ad, ed in itertools.product(range(2), repeat=4):
                exact.append(prod([der, U[a], U[e], B[1], Cv[ad], Cv[ed]]))
    for p in exact:
        ok('exact bilinears vanish', not at_plus(p))
    # the part of the exact span with the degrees of C has a rank that C raises by one
    deg = lambda p: {(k[0] + k[1], k[2] + k[3], k[4] + k[5], k[6] + k[7]) for k in p}
    same = [p for p in exact if deg(p) == deg(c_field)]
    ok('curl field is not exact', rank(same + [c_field]) == rank(same) + 1 and len(same) > 10)
    control = prod([contraction, Cv[0], Cv[0], Cv[1]])
    ok('control with one minus index is exact', rank(same + [control]) == rank(same))


def spin_three_halves():
    # chi = sym(lambdabar Fbar Fbar index); contraction with one charge gives an (Fbar, Fbar) pair
    eps = [(0, 1, 1), (1, 0, -1)]
    for s, t in [(0, 0), (0, 1), (1, 1)]:
        total = {}
        for i, j, sg in eps:   # eps^{ij} Q_i chi_{j s t}
            for pos in itertools.permutations((j, s, t)):
                total = add(total, prod([B[i], B[pos[0]], Cv[pos[1]], Cv[pos[2]]]), sg)
        ok('unsymmetrized contraction', bool(total))
        ok('free contraction vanishes', not add(total, swap(total)))
    # fields of dimension four, left spin zero, dotted spin one
    for s, t in [(0, 0), (0, 1), (1, 1)]:
        f = {}
        for i, j, sg in eps:
            f = add(f, prod([B[i], B[s], Cv[j], Cv[t]]), sg)
            f = add(f, prod([B[i], B[t], Cv[j], Cv[s]]), sg)
        ok('no such field in Fbar Fbar', not add(f, swap(f)))
        g1, g2 = {}, {}
        for i, j, sg in eps:   # lambda^a d_{a s} lambdabar_t and (d_{a s} lambda^a) lambdabar_t
            for x, y in [(s, t), (t, s)]:
                g1 = add(g1, prod([U[i], Wv[j], Cv[x], Cv[y]]), sg)
                g2 = add(g2, prod([U[i], U[j], B[x], Cv[y]]), sg)
        ok('one field in lambda lambdabar', bool(g1) and not g2)


# --- Pfaffians
def pf(a):
    n = len(a)
    if n == 0:
        return 1
    total = 0
    for j in range(1, n):
        if a[0][j]:
            keep = [i for i in range(1, n) if i != j]
            total += (-1) ** (j - 1) * a[0][j] * pf([[a[x][y] for y in keep] for x in keep])
    return total


def chiral_mass(rng):
    for plus, minus in [(4, 0), (5, 1), (6, 2), (3, 3), (2, 4), (1, 3)]:
        size = plus + minus
        for _ in range(4):
            m0 = [[0] * size for _ in range(size)]
            for i in range(plus):
                for j in range(i + 1, plus):
                    v = rng.randint(-4, 4)
                    m0[i][j], m0[j][i] = v, -v
            m1 = [[0] * size for _ in range(size)]
            for i in range(plus):
                for j in range(plus, size):
                    v = rng.randint(-4, 4)
                    m1[i][j], m1[j][i] = v, -v
            value = lambda m: pf([[m * x + y for x, y in zip(r, t)] for r, t in zip(m0, m1)])
            k = (plus - minus) // 2
            one = value(1)
            for m in (0, 2, -3):
                expected = 0 if k < 0 else m ** k * one
                ok('power of the mass', value(m) == expected)
            if k < 0:
                ok('wrong sign', one == 0)


class Z:
    """Gaussian integers."""

    def __init__(self, r, i=0):
        self.r, self.i = r, i

    def __add__(self, o):
        o = o if isinstance(o, Z) else Z(o)
        return Z(self.r + o.r, self.i + o.i)

    __radd__ = __add__

    def __mul__(self, o):
        o = o if isinstance(o, Z) else Z(o)
        return Z(self.r * o.r - self.i * o.i, self.r * o.i + self.i * o.r)

    __rmul__ = __mul__

    def __bool__(self):
        return bool(self.r or self.i)


def positive_kernel(rng):
    """Four zero modes in two quaternionic pairs: the source matrix has a nonnegative Pfaffian."""
    for _ in range(40):
        sites = 3
        # rows (site, spin), columns (pair, member); a quaternion is [[p, -r*], [r, p*]]
        e = [[Z(0)] * 4 for _ in range(2 * sites)]
        for s in range(sites):
            for pair in range(2):
                p = Z(rng.randint(-3, 3), rng.randint(-3, 3))
                r = Z(rng.randint(-3, 3), rng.randint(-3, 3))
                e[2 * s][2 * pair], e[2 * s + 1][2 * pair] = p, r
                e[2 * s][2 * pair + 1], e[2 * s + 1][2 * pair + 1] = Z(-r.r, r.i), Z(p.r, -p.i)

        def source(f):
            a = [[Z(0)] * 4 for _ in range(4)]
            for i in range(4):
                for j in range(4):
                    for s in range(sites):
                        a[i][j] = a[i][j] + f[s] * (e[2 * s][i] * e[2 * s + 1][j] + (-1) * (e[2 * s + 1][i] * e[2 * s][j]))
            return a

        f = [rng.randint(0, 3) for _ in range(sites)]
        g = [rng.randint(0, 3) for _ in range(sites)]
        pfz = lambda a: a[0][1] * a[2][3] + (-1) * (a[0][2] * a[1][3]) + a[0][3] * a[1][2]
        pf_f, pf_g = pfz(source(f)), pfz(source(g))
        both = pfz(source([x + y for x, y in zip(f, g)]))
        mixed = both + (-1) * pf_f + (-1) * pf_g
        ok('one source nonnegative', pf_f.i == 0 and pf_f.r >= 0)
        ok('two sources nonnegative', mixed.i == 0 and mixed.r >= 0)


def iteration():
    """The recursion of MassGapBootstrap.lean with equality in every hypothesis."""
    for c, t in [(0, 0), (3, 7), (10, 40)]:
        k, a, l = 3 * c + 52, 8 * c + 130, 15 * c + 260 + t
        ok('exponents', a + c + 26 <= 3 * k and 2 * k + 2 * c + 26 <= a and a + 2 * k + t + c + 26 <= 24 * l)
        b = Fraction(1, 2 ** (a + 12 * l))
        for n in range(6):
            g = 2 ** (c + 4 * l + 8 * n) * b * b + Fraction(2 ** t, 2 ** (44 * l + 40 * n))
            m = 8 * n + k + 4 * l
            b = 2 ** c * (Fraction(1, 2 ** (3 * m)) + 2 ** (2 * m) * g)
            ok('geometric decay', b <= Fraction(1, 2 ** (a + 12 * l + 24 * (n + 1))))


def main():
    rng = random.Random(20261227)
    free_multiplet()
    spin_three_halves()
    chiral_mass(rng)
    positive_kernel(rng)
    iteration()
    for name, n in COUNT.items():
        print(f'{n:6d}  {name}')
    print('PASS', sum(COUNT.values()), 'exact comparisons')


if __name__ == '__main__':
    main()
