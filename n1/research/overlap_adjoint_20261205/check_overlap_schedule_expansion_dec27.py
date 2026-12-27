"""Exact finite checks for overlap_schedule_expansion_dec27.md.  No estimate is tested."""
from fractions import Fraction as Fr
from itertools import combinations, product
from math import comb
from random import Random

COUNT = 0


def check(ok, what):
    global COUNT
    COUNT += 1
    if not ok:
        raise SystemExit("FAIL: " + what)


# --- nilpotent algebra: monomials are frozensets of labels, plus the set of cells whose tau occurs ---------------

def mul(x, y, tau_nilpotent=True):
    out = {}
    for (s, t), a in x.items():
        for (u, v), b in y.items():
            if s & u or (tau_nilpotent and t & v):
                continue
            key = (s | u, t | v)
            out[key] = out.get(key, 0) + a * b
    return {k: c for k, c in out.items() if c}


def add(x, y):
    out = dict(x)
    for k, c in y.items():
        out[k] = out.get(k, 0) + c
    return {k: c for k, c in out.items() if c}


ONE = {(frozenset(), frozenset()): Fr(1)}


def exp(x, order, tau_nilpotent=True):
    result, power = dict(ONE), dict(ONE)
    for n in range(1, order + 1):
        power = {k: c / n for k, c in mul(power, x, tau_nilpotent).items()}
        result = add(result, power)
    return result


def forget_tau(x):
    out = {}
    for (s, _), c in x.items():
        out[s] = out.get(s, 0) + c
    return {k: c for k, c in out.items() if c}


def subsets(labels):
    labels = sorted(labels)
    return [frozenset(c) for n in range(1, len(labels) + 1) for c in combinations(labels, n)]


def partitions(labels):
    labels = list(labels)
    if not labels:
        yield []
        return
    first, rest = labels[0], labels[1:]
    for n in range(len(rest) + 1):
        for c in combinations(rest, n):
            for p in partitions([x for x in rest if x not in c]):
                yield [frozenset((first,) + c)] + p


def merged(a, s):
    total = Fr(0)
    for p in partitions(sorted(s)):
        term = Fr(1)
        for j in p:
            term *= a[j]
        total += term
    return total


def exponent_after_merging(a, cell, labels):
    full, none, tau = frozenset(labels), frozenset(), frozenset([cell])
    return {(s, none if s == full else tau): merged(a, s) for s in subsets(labels) if merged(a, s)}


def test_merging():
    rng = Random(1)
    none = frozenset()
    for k in range(1, 5):
        for _ in range(3):
            labels = [(0, i) for i in range(k)]
            a = {s: Fr(rng.choice((-5, -3, -2, 1, 2, 4)), rng.randint(1, 4)) for s in subsets(labels)}
            left = exp({(s, none): c for s, c in a.items() if c}, k)
            for s in subsets(labels):
                check(left.get((s, none), 0) == merged(a, s), "(8): moments from cumulants")
            right = exp(exponent_after_merging(a, 0, labels), k)
            check(forget_tau(left) == forget_tau(right), "(10)")
            if k >= 2:
                wrong = exp(exponent_after_merging(a, 0, labels), k, tau_nilpotent=False)
                check(forget_tau(left) != forget_tau(wrong), "control: tau^2 = 0 is needed")
    # two cells with sets that connect them
    for k in (1, 2, 3):
        cells = [[(c, i) for i in range(k)] for c in (0, 1)]
        every = frozenset(cells[0] + cells[1])
        a = [{s: Fr(rng.randint(1, 5), rng.randint(1, 3)) for s in subsets(c)} for c in cells]
        cross = {(s, none): Fr(rng.randint(-3, 3), 2) for s in subsets(every)
                 if s & set(cells[0]) and s & set(cells[1])}
        cross = {s: c for s, c in cross.items() if c}
        old, new = dict(cross), dict(cross)
        for c in (0, 1):
            old = add(old, {(s, none): x for s, x in a[c].items()})
            new = add(new, exponent_after_merging(a[c], c, cells[c]))
        check(forget_tau(exp(old, 2 * k)) == forget_tau(exp(new, 2 * k)), "(10) in two cells with connections")


# --- the weights (17) -------------------------------------------------------------------------------------------

def test_weights():
    """A weight is (power of rho, power of M_{l0,q}, power of M_{0,q}); theta stands for theta - eps'/2 in zeta."""
    for k in (1, 2, 3):
        for theta in (Fr(9, 2), Fr(7), Fr(23, 2)):
            labels = list(range(k))
            full = frozenset(labels)
            monomials = [((k, theta, 0),)]
            monomials += [tuple((1, 0, theta) for _ in labels)]
            for s in subsets(labels):
                if s != full:
                    monomials.append(((len(s), 0, 0),) + tuple((1, 0, theta) for i in labels if i not in s))
            check(len(monomials) == 2 ** k, "number of monomials per cell")
            for m in monomials:
                rho, small, large = (sum(x[j] for x in m) for j in range(3))
                check(rho == k and small + large >= theta, "each monomial pays M^(-theta)")
    # the bookkeeping is needed: without the weight of eta a cell with a connection pays nothing
    check(sum(x[1] for x in ((1, 0, 0), (1, 0, 0))) < Fr(7), "control")


# --- a hierarchical Gaussian model -----------------------------------------------------------------------------

L = 3
VARIANCE = 1 - Fr(1, L * L)


def moment(n):
    if n % 2:
        return Fr(0)
    out = Fr(1)
    for j in range(1, n, 2):
        out *= j
    return out * VARIANCE ** (n // 2)


def step(p):
    """p(x) -> E p(x / L + zeta), polynomials as lists of coefficients"""
    out = [Fr(0)] * len(p)
    for n, c in enumerate(p):
        for j in range(n + 1):
            out[j] += c * comb(n, j) * Fr(1, L ** j) * moment(n - j)
    return out


def pmul(p, q):
    out = [Fr(0)] * (len(p) + len(q) - 1)
    for i, a in enumerate(p):
        for j, b in enumerate(q):
            out[i + j] += a * b
    return out


def hermite(n):
    a, b = [Fr(1)], [Fr(0), Fr(1)]
    if n == 0:
        return a
    for m in range(1, n):
        a, b = b, [x - y for x, y in zip([Fr(0)] + b, [m * c for c in a] + [Fr(0)] * 2)]
    return b


def in_hermite(p):
    p, out = list(p), [Fr(0)] * len(p)
    for n in range(len(p) - 1, -1, -1):
        out[n] = p[n]
        h = hermite(n)
        for j in range(n + 1):
            p[j] -= out[n] * h[j]
    return out


def padd(p, q, c=1):
    n = max(len(p), len(q))
    return [(p[i] if i < len(p) else 0) + c * (q[i] if i < len(q) else 0) for i in range(n)]


def test_hierarchical():
    for n in range(7):
        check(in_hermite(step(hermite(n))) == [Fr(0)] * n + [Fr(1, L ** n)], "Hermite polynomials are the columns")
    one = padd(hermite(2), hermite(4), Fr(2, 3))
    two = padd(hermite(2), hermite(3), Fr(-1, 5))
    pair = pmul(one, two)
    for order in range(0, 8):
        d = in_hermite(pair)[:order + 1]
        field = [Fr(0)]
        for n, c in enumerate(d):
            field = padd(field, hermite(n), c)
        rest = padd(pair, field, -1)
        for s in range(1, 5):
            rest = step(rest)
            h = in_hermite(rest)
            check(not any(h[:order + 1]), "the merged pair can be subtracted to every order")
            check(all(abs(c) * L ** ((order + 1) * s) <= abs(e)
                      for c, e in zip(h[order + 1:], in_hermite(pair)[order + 1:])), "decay of the remainder")
    # control: the connected part of two labels He_2.  The part along He_2 of the product of the single arrays
    # has the decay L^(-4 s).  No linear flow has it, so the remainder cannot decay faster than the power 2 n = 4.
    a = hermite(2)
    single, whole = a, pmul(a, a)
    for s in range(1, 6):
        single, whole = step(single), step(whole)
        connected = in_hermite(padd(whole, pmul(single, single), -1))
        linear = in_hermite(pmul(a, a))[2] * Fr(1, L ** (2 * s))
        check(linear - connected[2] == 4 * Fr(1, L ** (4 * s)), "control: the connected part keeps the power 2 n")


# --- powers -----------------------------------------------------------------------------------------------------

def test_powers():
    for k, dims in ((1, (4,)), (2, (3, 3)), (2, (Fr(7, 2), 3)), (3, (3, Fr(7, 2), 4)), (4, (5, 3, 3, Fr(9, 2)))):
        sigma = sum(Fr(x) for x in dims)
        for n in range(6, 40):
            order = Fr(n, 2)
            if (2 * order) % 2 != (2 * sigma) % 2:
                continue
            # powers of 1/r: labels r^(-4k) M^(sigma - 4k), error of a thin cluster M^(-(order + 1))
            check(4 * k + (sigma - 4 * k) - (order + 1) == -(order + 1 - sigma), "error in (2)")
            for w in (3, Fr(7, 2), 4, order):
                check(4 * k + (sigma - 4 * k) - 4 + (4 - w) == -(w - sigma), "components in (2)")
            half = (order + 1) / 2 - sigma
            check((order < 2 * sigma) or half >= Fr(1, 2), "(D.6) for h = sqrt(r)")
    # two bilinears: the old condition gives order five, the product needs order six
    check(max(w for w in range(3, 12) if w + 1 <= 3 + 3) == 5, "condition (13) of Generation for two bilinears")


def main():
    test_merging()
    test_weights()
    test_hierarchical()
    test_powers()
    print(f"PASS: {COUNT} exact comparisons")


if __name__ == "__main__":
    main()
