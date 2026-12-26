"""Finite checks for overlap_field_equations_dec26.md.

Run: python3 -I -B -W error check_overlap_field_equations_dec26.py

Integrals at fixed links are computed for small random matrices: letters lambda, chi with the weight
exp(lambda^T C D lambda/2 - chi^T C chi/2), and psi = lambda + chi.  The propagators are compared with the weight by
a direct Berezin integral at one site.
"""
from fractions import Fraction as Q
from itertools import product
import random

import numpy as np

COUNT = 0


def check(ok, text):
    global COUNT
    COUNT += 1
    if not ok:
        raise SystemExit("FAILED: " + text)


def close(x, y, scale=1.0, tol=1e-9):
    return abs(x - y) <= tol * (scale + abs(x) + abs(y))


# ---------------------------------------------------------------- polynomials in odd variables
def order(w):
    w = list(w)
    s = 1
    for i in range(len(w)):
        for j in range(len(w) - 1 - i):
            if w[j] > w[j + 1]:
                w[j], w[j + 1] = w[j + 1], w[j]
                s = -s
    return (0, ()) if len(set(w)) < len(w) else (s, tuple(w))


def add(*terms):
    out = {}
    for c, a in terms:
        for u, x in a.items():
            out[u] = out.get(u, 0) + c * x
    return {u: x for u, x in out.items() if x != 0}


def mul(a, b):
    out = {}
    for u, x in a.items():
        for v, y in b.items():
            s, w = order(u + v)
            if s:
                out[w] = out.get(w, 0) + s * x * y
    return out


def left(i, a):
    """Left derivative with respect to the variable i."""
    return {u[:u.index(i)] + u[u.index(i) + 1:]: (-1) ** u.index(i) * x for u, x in a.items() if i in u}


def derivation(images, a):
    """The even derivation that sends the variable i to images[i]."""
    return add(*((1, mul(images[i], left(i, a))) for i in images))


def pfaffian(m):
    n = len(m)
    if n == 0:
        return 1.0
    if n % 2:
        return 0.0
    keep = list(range(1, n))
    tot = 0.0
    for j in range(1, n):
        if m[0, j]:
            rest = [k for k in keep if k != j]
            tot = tot + (-1) ** (j - 1) * m[0, j] * pfaffian(m[np.ix_(rest, rest)])
    return tot


class Model:
    """Sites with one color and four spin components.  Variables 0..n-1 are lambda, n..2n-1 are chi."""

    def __init__(self, sites, rng):
        self.sites, self.n = sites, 4 * sites
        e = np.array([[0.0, 1.0], [-1.0, 0.0]])
        z = np.zeros((2, 2))
        self.C = np.kron(np.eye(sites), np.block([[e, z], [z, -e]]))
        self.g5 = np.kron(np.eye(sites), np.diag([1.0, 1, -1, -1]))
        self.P = {1: (np.eye(self.n) + self.g5) / 2, -1: (np.eye(self.n) - self.g5) / 2}
        self.Ci = np.linalg.inv(self.C)
        a = rng.normal(size=(self.n, self.n))
        self.D = np.einsum("ij,jk->ik", self.Ci, a - a.T)
        b = rng.normal(size=(self.n, self.n))
        self.dD = np.einsum("ij,jk->ik", self.Ci, b - b.T)

    def propagator(self, D=None):
        D = self.D if D is None else D
        g = np.zeros((2 * self.n,) * 2, dtype=np.result_type(D, float))
        g[:self.n, :self.n] = -np.einsum("ij,jk->ik", np.linalg.inv(D), self.Ci)
        g[self.n:, self.n:] = self.Ci
        return g

    def value(self, a, g):
        return sum(x * pfaffian(g[np.ix_(u, u)]) for u, x in a.items())

    def psi(self, i):
        return {(i,): 1.0, (i + self.n,): 1.0}

    def word(self, terms):
        """Polynomial in psi from {slots: coefficient}."""
        out = {}
        for u, x in terms.items():
            w = {(): x}
            for i in u:
                w = mul(w, self.psi(i))
            out = add((1, out), (1, w))
        return out

    def quadratic(self, m, shift=0):
        out = {}
        for i in range(self.n):
            for j in range(self.n):
                if m[i, j]:
                    out = add((1, out), (m[i, j], {k: s for s, k in [order((i + shift, j + shift))] if s}))
        return out

    def linear(self, m, i, shift=0):
        return {(j + shift,): m[i, j] for j in range(self.n) if m[i, j]}


def dpsi(terms, j):
    """Left derivative of a word in psi, as a word in psi."""
    return {u: x for u, x in left(j, terms).items()}


def random_word(rng, n, degree, size):
    out = {}
    if degree % 2 == 0:                     # all letters in pairs of one site and one chirality
        out[tuple(range(degree))] = 1.0
    for _ in range(size):
        out[tuple(sorted(int(x) for x in rng.choice(n, degree, replace=False)))] = float(rng.normal())
    return out


def check_weight():
    """The propagators and the operator insertion against the literal exponential, eight variables at one site."""
    m = Model(1, np.random.default_rng(5))
    n = 2 * m.n
    form = add((0.5, m.quadratic(np.einsum("ij,jk->ik", m.C, m.D))), (-0.5, m.quadratic(m.C, m.n)))
    full, term = {(): 1.0}, {(): 1.0}
    for k in range(1, m.n + 1):
        term = add((1.0 / k, mul(term, form)))
        full = add((1, full), (1, term))
    top = tuple(range(n))
    g = m.propagator()
    for u in [(i, j) for i in range(n) for j in range(i + 1, n)] + [(0, 1, 2, 3), (0, 1, 4, 5), (0, 2, 5, 7), (4, 5, 6, 7)]:
        x = mul(full, {u: 1.0}).get(top, 0.0) / full[top]
        check(close(x, m.value({u: 1.0}, g)), "propagator of the weight (1)")
    # one charge of the row beside a coinciding word misses the part of D between equal chiralities
    word = m.word({(0,): 1.0})
    plus, minus = m.P[1], m.P[-1]
    row = np.einsum("ij,jk,kl->il", plus, m.D, minus)
    rest = np.einsum("ij,jk,kl->il", plus, m.D, plus)
    for i in (0, 1):
        x = m.value(mul(m.linear(row, i), word), g)
        y = m.value(mul(m.linear(rest, i), word), g)
        cont = -np.einsum("ij,jk->ik", plus, m.Ci)[i, 0]
        check(close(x + y, cont), "full row")
        check(i == 0 or abs(y) > 1e-6, "the two charges do not separate in lambda")


def check_equations():
    rng = np.random.default_rng(1)
    for sites, degree in ((2, 2), (2, 4), (3, 4), (2, 6)):
        m = Model(sites, rng)
        n, g = m.n, m.propagator()
        # the propagator of the weight, and that of the centred letters
        want = -np.einsum("ij,jk->ik", np.linalg.inv(m.D) - np.eye(n), m.Ci)
        got = np.array([[m.value(mul(m.psi(i), m.psi(j)), g) for j in range(n)] for i in range(n)])
        check(np.abs(got - want).max() < 1e-9 * (1 + np.abs(want).max()), "centred propagator")
        # (a) gluino equation, slot by slot
        cd = np.einsum("ij,jk->ik", m.C, m.D)
        odd = random_word(rng, n, degree - 1, 3)
        e = m.word(odd)
        for i in range(n):
            x = m.value(mul(m.linear(cd, i), e), g)
            y = -m.value(m.word(dpsi(odd, i)), g)
            check(close(x, y), "gluino equation (a)")
        # (c) the count, local and chiral
        even = random_word(rng, n, degree, 3)
        e = m.word(even)
        prof = np.repeat(rng.normal(size=sites), 4)
        for sg in (1, -1):
            pg = m.P[sg] * prof[None, :]
            lam = m.quadratic(-np.einsum("ij,jk,kl->il", m.C, pg, m.D))
            chi = m.quadratic(np.einsum("ij,jk->ik", m.C, pg), n)
            y = add((1, lam), (1, chi), (2 * np.trace(pg), {(): 1.0}))
            check(close(m.value(y, g), 0), "the insertion has mean zero")
            weight = {u: x * sum(prof[i] * m.P[sg][i, i] for i in u) for u, x in even.items()}
            check(close(m.value(mul(y, e), g), m.value(m.word(weight), g)), "count of the letters (c)")
            # without the auxiliary field: deletion of pairs at one site only
            y0 = add((1, lam), (np.trace(pg), {(): 1.0}))
            dele = {}
            k = np.einsum("ij,jk->ik", pg, m.Ci)
            for i in range(n):
                for j in range(n):
                    if k[i, j]:
                        dele = add((1, dele), (-k[i, j], dpsi(dpsi(even, i), j)))
            x = m.value(mul(y0, e), g) - m.value(m.word(weight), g)
            check(bool(dele) or (degree, sg) == (2, -1), "the deletion occurs")
            check(close(x, m.value(m.word(dele), g)), "contacts without the auxiliary field")


def check_gauge():
    """(b): derivative of the integral in a link, with the weight Pf(CD)."""
    rng = np.random.default_rng(2)
    for degree in (1, 3):
        m = Model(2, rng)
        n = m.n
        w0, w1 = random_word(rng, n, degree, 3), random_word(rng, n, degree, 3)

        def integral(h):
            D = m.D + h * m.dD
            z = pfaffian(np.einsum("ij,jk->ik", m.C, D))
            e = add((1, m.word(w0)), (h, m.word(w1)))
            return z * m.value(mul(m.psi(i0), e), m.propagator(D))
        for i0 in (0, 5):
            h = 1e-20
            deriv = integral(1j * h).imag / h
            z = pfaffian(np.einsum("ij,jk->ik", m.C, m.D))
            act = m.quadratic(0.5 * np.einsum("ij,jk->ik", m.C, m.dD))
            x = z * m.value(mul(mul(m.psi(i0), act), m.word(w0)), m.propagator())
            y = z * m.value(mul(m.psi(i0), m.word(w1)), m.propagator())
            check(close(deriv, x + y, abs(z)), "gauge equation (b)")


# ---------------------------------------------------------------- the channel of the supercurrent
def rank(rows):
    m = [[Q(x) for x in r] for r in rows]
    r = 0
    for c in range(len(m[0])):
        piv = next((i for i in range(r, len(m)) if m[i][c]), None)
        if piv is None:
            continue
        m[r], m[piv] = m[piv], m[r]
        for i in range(r + 1, len(m)):
            f = m[i][c] / m[r][c]
            m[i] = [x - f * y for x, y in zip(m[i], m[r])]
        r += 1
        if r == len(m):
            break
    return r


def check_channel():
    # coordinates (v; x) with the rows of the two equations and the two identities of summation by parts
    w1, w2 = (0, 0, 1, 0, 1), (0, 0, 0, 0, 1)
    n1, n2 = (1, 0, 1, 0, 0), (0, 1, 0, 1, 0)
    check(rank([w1, w2, n1, n2]) == 4, "four independent null vectors")
    gram = np.array([w1, w2, n1, n2], dtype=float)
    check(np.linalg.eigvalsh(np.einsum("ik,jk->ij", gram, gram))[0] > 0.1, "Gram determinant")
    # the current part x - v of a vector with x_3 = 0: the identities have none, the combination has
    check(all(v[2] - v[0] == v[3] - v[1] == 0 for v in (n1, n2)), "no current in the identities")
    diff = [a - b for a, b in zip(w1, w2)]
    check(diff[4] == 0 and (diff[2] - diff[0], diff[3] - diff[1]) == (1, 0), "the combination is a divergence of S")


# ---------------------------------------------------------------- free null fields of dimension four
PRIME = 2**61 - 1
IDX = (0, 1)
VEC = [(d, e) for d in IDX for e in IDX]
PAIRS = [(a, b) for a in range(4) for b in range(a + 1, 4)]


def rank_mod(rows):
    p = PRIME
    m = [[x % p for x in r] for r in rows]
    r = 0
    for c in range(len(m[0])):
        piv = next((i for i in range(r, len(m)) if m[i][c]), None)
        if piv is None:
            continue
        m[r], m[piv] = m[piv], m[r]
        inv = pow(m[r][c], p - 2, p)
        m[r] = [x * inv % p for x in m[r]]
        for i in range(r + 1, len(m)):
            f = m[i][c]
            if f:
                m[i] = [(x - f * y) % p for x, y in zip(m[i], m[r])]
        r += 1
        if r == len(m):
            break
    return r


def check_free():
    rng = random.Random(4)
    full, deriv, stencils = [], [], []
    for h1, h2 in product((0, 2), repeat=2):
        for _ in range(40):
            la, lt, mu, mt = [[rng.randrange(1, PRIME) for _ in IDX] for _ in range(4)]
            k = [la[d] * lt[e] for d, e in VEC]
            q = [mu[d] * mt[e] for d, e in VEC]
            # letters 0,1 undotted and 2,3 dotted; particle 1 has helicity h1, particle 2 helicity h2
            one = [(la, lt)[h1 // 2][a - h1] if h1 <= a < h1 + 2 else 0 for a in range(4)]
            two = [(mu, mt)[h2 // 2][a - h2] if h2 <= a < h2 + 2 else 0 for a in range(4)]
            kk = [one[a] * two[b] * q[m] - two[a] * one[b] * k[m] for a in range(4) for b in range(4) for m in range(4)]
            dd = [(one[a] * two[b] - two[a] * one[b]) * (k[m] + q[m]) for a, b in PAIRS for m in range(4)]
            stencils.append(kk)
            deriv.append(dd)
            full.append(kk + dd)
    check(len(full[0]) == 88 and 88 - rank_mod(full) == 40, "40 null fields")
    check(24 - rank_mod(deriv) == 1, "one free null field without a stencil of dimension four: d.R")
    check(rank_mod(full) == rank_mod(stencils), "derivatives of bilinears are combinations of the stencils")


# ---------------------------------------------------------------- exponents and counts of the subtractions
HALF = Q(1, 2)
DIM = {"bilinear": Q(3), "current": Q(7, 2)}
LETTERS = {"bilinear": 2, "current": 1}
FIELDS = (Q(3), Q(7, 2), Q(4))


def parity(w):
    return int(2 * w) % 2


def check_subtractions():
    sig = {k: 4 - w for k, w in DIM.items()}
    found = []
    for b in range(0, 5):
        for c in range(0, 9):
            if b + c < 2:
                continue
            s = b * sig["bilinear"] + c * sig["current"]
            par = c % 2
            fields = [w for w in FIELDS if parity(w) == par and w <= 4 - s]
            if fields:
                found.append((b, c, fields))
                check(LETTERS["bilinear"] == b * 2 + c, "letters of the subtracted field")
    check(found == [(0, 2, [Q(3)])], "only a pair of currents has a subtracted field")
    # joined labels in Lemma 2, and their subtractions against further labels
    for x, y in (("bilinear", "bilinear"), ("bilinear", "current"), ("current", "current")):
        w = DIM[x] + DIM[y] - 3
        check(w in FIELDS and sig[x] + sig[y] == (4 - w) + 1, "joined label is one power smaller")
        for b in range(0, 4):
            for c in range(0, 7):
                if b + c == 0:
                    continue
                s = (4 - w) + b * sig["bilinear"] + c * sig["current"]
                par = (parity(w) + c) % 2
                for v in FIELDS:
                    if parity(v) == par and v <= 4 - s:
                        check(v == 4 - s, "subtractions of joined labels are marginal")


def check_contacts():
    """Theorem 3 (a): which fields can occur, and the comparison with a conserved current."""
    # the table: labels (b bilinears, c currents, f fields of dimension four) and the fields with derivatives
    table = {}
    for b, c, f in product(range(4), range(6), range(2)):
        if b + c + f == 0:
            continue
        top = 4 - b - HALF * c
        terms = [(w, k) for w in FIELDS for k in range(3) if w + k <= top and parity(w) == c % 2]
        if terms:
            table[b, c, f] = terms
    want = {(1, 0, 0): [(Q(3), 0)], (0, 1, 0): [(Q(7, 2), 0)], (0, 2, 0): [(Q(3), 0)],
            (0, 0, 1): [(Q(3), 0), (Q(3), 1), (Q(4), 0)], (1, 0, 1): [(Q(3), 0)], (0, 2, 1): [(Q(3), 0)],
            (0, 1, 1): [(Q(7, 2), 0)]}
    check(table == want, "table of the contacts")


def main():
    check_weight()
    check_equations()
    check_gauge()
    check_channel()
    check_free()
    check_subtractions()
    check_contacts()
    print("PASS", COUNT, "comparisons")


if __name__ == "__main__":
    main()
