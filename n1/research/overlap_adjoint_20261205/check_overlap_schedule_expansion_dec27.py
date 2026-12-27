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
                check(left.get((s, none), 0) == merged(a, s), "(10): moments from cumulants")
            right = exp(exponent_after_merging(a, 0, labels), k)
            check(forget_tau(left) == forget_tau(right), "merging without exceptional entries")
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
        check(forget_tau(exp(old, 2 * k)) == forget_tau(exp(new, 2 * k)), "two cells with connections")


# --- Lemma 2: densities with exceptional entries ------------------------------------------------------------------
# A site set and a flag set are frozensets.  Label algebra: monomials (labels, taus) as above.

SITES = range(6)
CELLS = ((0, frozenset((0, 1))), (5, frozenset((2, 3))))        # root o_c and labels of the cluster c
NONE = frozenset()


def random_support(rng, near, most):
    pool = [x for x in SITES if abs(x - near) <= 2]
    return frozenset(rng.sample(pool, rng.randint(1, most)))


def random_model(rng):
    """regular entries: (X, labels, value); exceptional entries: (X, J, labels, value)"""
    regular, exceptional = [], []

    def value():
        return Fr(rng.choice((-3, -2, -1, 1, 2, 3)), rng.choice((1, 2)))

    for root, labels in CELLS:
        for s in subsets(labels):
            regular.append((random_support(rng, root, 2), s, value()))
            regular.append((NONE, s, value()))                  # the number n^I
            x = random_support(rng, root, 2)
            exceptional.append((x, frozenset(rng.sample(sorted(x), rng.randint(1, len(x)))), s, value()))
    for _ in range(4):                                          # unmarked
        x = random_support(rng, rng.choice(SITES), 2)
        exceptional.append((x, frozenset(rng.sample(sorted(x), rng.randint(1, len(x)))), NONE, value()))
    for i, j in ((0, 2), (1, 3)):                               # outer sets
        s = frozenset((i, j))
        regular.append((random_support(rng, 2, 2), s, value()))
        x = random_support(rng, 3, 2)
        exceptional.append((x, frozenset(rng.sample(sorted(x), 1)), s, value()))
    return regular, exceptional


def packing_sum(entries, flags):
    """entries: (X, J, G, monomial, value), G must be free of flags.  Disjoint supports, union of the J is flags."""
    usable = [e for e in entries if e[1] <= flags and not e[2] & flags]

    def rec(rest, used):
        if not rest:
            return dict(ONE)
        first, out = min(rest), {}
        for x, j, _, mono, val in usable:
            if first in j and not x & used and j <= rest:
                tail = rec(rest - j, used | x)
                out = add(out, mul({mono: val}, tail))
        return out

    return rec(flags, NONE)


def cell_of(labels):
    for c, (_, own) in enumerate(CELLS):
        if labels and labels <= own:
            return c
    return None


def regular_choices(regular, rest):
    """all products of regular entries over partitions of a subset of rest: (labels, sites, value)"""
    out = [(NONE, NONE, Fr(1))]
    for s in subsets(rest):
        for p in partitions(sorted(s)):
            terms = [(NONE, Fr(1))]
            for block in p:
                terms = [(x | y, a * b) for x, a in terms for y, i, b in regular if i == block]
            out += [(s, x, a) for x, a in terms]
    return out


def collected(regular, exceptional, collect=True):
    """the entries of K'"""
    out = []

    def finish(chosen):
        inner = {0: [], 1: []}
        members = []
        for e in chosen:
            c = cell_of(e[2])
            if c is None:
                members.append((e[0], e[1], NONE, (e[2], NONE), e[3]))
            else:
                inner[c].append(e)
        families = [[]]
        for c, entries in inner.items():
            if not entries:
                continue
            root, own = CELLS[c]
            marked = [i for e in entries for i in e[2]]
            if len(marked) != len(set(marked)):
                return
            clumps = []
            for s, sites, a in regular_choices(regular, own - set(marked)):
                for e in entries:
                    a *= e[3]
                x = frozenset([root]) | sites | frozenset(v for e in entries for v in e[0])
                j = frozenset(v for e in entries for v in e[1])
                full = s | set(marked)
                clumps.append((x, j, sites, (full, NONE if full == own else frozenset([c])), a))
            families = [f + [k] for f in families for k in clumps]
        for f in families:
            group = members + f
            reached, todo = {0}, [0]
            while todo:
                m = todo.pop()
                for n in range(len(group)):
                    if n not in reached and group[m][0] & group[n][0]:
                        reached.add(n)
                        todo.append(n)
            if len(reached) < len(group):
                continue
            if not collect and len(group) > 1:
                continue
            total = {(NONE, NONE): Fr(1)}
            for g in group:
                total = mul(total, {g[3]: g[4]})
            x, j, good = (frozenset(v for g in group for v in g[n]) for n in range(3))
            out.extend((x, j, good, mono, a) for mono, a in total.items())

    def rec(n, chosen, used):
        if chosen:
            finish(chosen)
        for m in range(n, len(exceptional)):
            if not exceptional[m][0] & used:
                rec(m + 1, chosen + [exceptional[m]], used | exceptional[m][0])

    rec(0, [], NONE)
    return out


def test_packings():
    rng, failed = Random(5), 0
    for _ in range(6):
        regular, exceptional = random_model(rng)
        plain = [(x, j, NONE, (i, NONE), a) for x, j, i, a in exceptional]
        new, wrong = (collected(regular, exceptional, flag) for flag in (True, False))
        for n in range(len(SITES) + 1):
            for flags in map(frozenset, combinations(SITES, n)):
                left, right = {}, {}
                for x, i, a in regular:
                    if not x & flags:
                        left = add(left, {(i, NONE): a})
                        if cell_of(i) is None:
                            right = add(right, {(i, NONE): a})
                for c, (_, own) in enumerate(CELLS):
                    for s, x, a in regular_choices(regular, own):
                        if s and not x & flags:
                            right = add(right, {(s, NONE if s == own else frozenset([c])): a})
                left = forget_tau(mul(exp(left, 4), packing_sum(plain, flags)))
                factor = exp(right, 4)
                check(left == forget_tau(mul(factor, packing_sum(new, flags))), "Lemma 2")
                failed += left != forget_tau(mul(factor, packing_sum(wrong, flags)))
    check(failed > 20, "control: entries that meet a core have to be collected")


# --- odd labels ---------------------------------------------------------------------------------------------------

def gmul(x, y):
    """Grassmann algebra with even nilpotent variables: keys (frozenset of even, increasing tuple of odd)"""
    out = {}
    for (e, o), a in x.items():
        for (f, q), b in y.items():
            if e & f or set(o) & set(q):
                continue
            sign = (-1) ** sum(u > v for u in o for v in q)
            key = (e | f, tuple(sorted(o + q)))
            out[key] = out.get(key, 0) + sign * a * b
    return {k: c for k, c in out.items() if c}


def gexp(x, order):
    result = power = {(frozenset(), ()): Fr(1)}
    for n in range(1, order + 1):
        power = {k: c / n for k, c in gmul(power, x).items()}
        result = add(result, power)
    return result


def test_signs():
    rng = Random(7)
    unit = {(frozenset(), ()): Fr(1)}
    for parities in ((1, 1), (1, 0), (1, 1, 1), (1, 1, 0), (1, 1, 1, 1), (1, 0, 1, 1)):
        k = len(parities)
        # odd generators: labels 0..k-1, letters from 10 on
        eta = [{(frozenset(), (i,)): Fr(1)} if p else {(frozenset([i]), ()): Fr(1)} for i, p in enumerate(parities)]
        letters = range(10, 15)

        def eta_of(s):
            out = unit
            for i in sorted(s):
                out = gmul(out, eta[i])
            return out

        def element(parity):
            out = {}
            for n in range(parity, 4, 2):
                for o in rng.sample(list(combinations(letters, n)), 2 if n else 1):
                    out[(frozenset(), o)] = Fr(rng.choice((-2, -1, 1, 2)))
            return out

        a = {s: element(sum(parities[i] for i in s) % 2) for s in subsets(range(k))}

        def merged_element(s):
            total = {}
            for p in partitions(sorted(s)):
                # sign of the reordering eta_J1 a_J1 eta_J2 a_J2 ... -> eta_S a_J1 a_J2 ...
                word = [i for block in p for i in sorted(block) if parities[i]]
                sign = (-1) ** sum(word[u] > word[v] for u in range(len(word)) for v in range(u + 1, len(word)))
                odd = [sum(parities[i] for i in block) % 2 for block in p]
                sign *= (-1) ** sum(odd[u] * odd[v] for u in range(len(p)) for v in range(u + 1, len(p)))
                term = unit
                for block in p:
                    term = gmul(term, a[block])
                total = add(total, {key: sign * c for key, c in term.items()})
            return total

        left, exponent = {}, {}
        for s in subsets(range(k)):
            left = add(left, gmul(eta_of(s), a[s]))
            term = gmul(eta_of(s), merged_element(s))
            if len(s) < k:
                term = gmul({(frozenset(["tau"]), ()): Fr(1)}, term)
            exponent = add(exponent, term)
        left, right = gexp(left, k), {}
        for (e, o), c in gexp(exponent, k).items():
            right = add(right, {(e - {"tau"}, o): c})
        check(left == right, "merging with odd labels")
        check(any(len(o) > 1 for _, o in left), "odd labels occur")


# --- the weights (19) --------------------------------------------------------------------------------------------

def test_weights():
    """A weight is (power of rho, power of M).  Labels outside every sigma occur in outer sets, with eta_{c,i}."""
    for k in (1, 2, 3):
        for theta in (Fr(9, 2), Fr(7), Fr(23, 2)):
            gain = theta - Fr(1, 200)
            full = frozenset(range(k))

            def weight(monomial, eta_power):
                rho = power = Fr(0)
                for kind, s in monomial:
                    rho += len(s)
                    power += gain if kind == "zeta" else eta_power if kind == "eta" else 0
                return rho, power

            monomials = []
            for p in partitions(range(k)):
                for kinds in product(("eta", "sigma", "zeta"), repeat=len(p)):
                    if kinds.count("sigma") > 1 or any(
                            (kind == "zeta") != (block == full and kind != "eta") or (kind == "eta" and len(block) > 1)
                            for kind, block in zip(kinds, p)):
                        continue
                    monomials.append(tuple(zip(kinds, p)))
            check(len(set(monomials)) == 2 ** k, "number of monomials per cell")
            for m in monomials:
                rho, power = weight(m, theta)
                check(rho == k and power >= gain, "each monomial pays")
            check(min(weight(m, 0)[1] for m in monomials) < gain, "control: eta needs its weight")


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


# --- null fields and chains of maps -------------------------------------------------------------------------------

def reduce_by(rows, v):
    """rows: list of (pivot, vector) with vector[pivot] = 1, in echelon form"""
    v = list(v)
    for p, r in rows:
        if v[p]:
            c = v[p]
            v = [x - c * y for x, y in zip(v, r)]
    return v


def insert(rows, v):
    v = reduce_by(rows, v)
    for p, x in enumerate(v):
        if x:
            v = [y / x for y in v]
            rows[:] = [(q, [a - r[p] * b for a, b in zip(r, v)]) for q, r in rows] + [(p, v)]
            return True
    return False


def solve(columns, v):
    """coefficients of v in the independent columns"""
    n, m = len(v), len(columns)
    rows = [[columns[j][i] for j in range(m)] + [v[i]] for i in range(n)]
    r = 0
    for j in range(m):
        p = next(i for i in range(r, n) if rows[i][j])
        rows[r], rows[p] = rows[p], rows[r]
        rows[r] = [x / rows[r][j] for x in rows[r]]
        for i in range(n):
            if i != r and rows[i][j]:
                c = rows[i][j]
                rows[i] = [x - c * y for x, y in zip(rows[i], rows[r])]
        r += 1
    check(not any(row[m] for row in rows[r:]), "the columns span")
    return [rows[j][m] for j in range(m)]


def test_null_fields():
    rng = Random(11)
    weights = [3, 3, 4, 4, 4, 5, 5, 6, 6, 6]
    n = len(weights)
    basis = [[Fr(int(i == j)) for i in range(n)] for j in range(n)]
    for dim in range(1, 7):
        null = [[Fr(rng.randint(-2, 2)) if rng.random() < Fr(1, 2) else Fr(0) for _ in range(n)] for _ in range(dim)]
        rows, kept, free = [], [], []
        for v in null:
            if insert(rows, v):
                free.append(v)
        for j in range(n):
            if insert(rows, basis[j]):
                kept.append(j)
        check(len(kept) + len(free) == n, "direct sum")
        for j in range(n):
            c = solve([basis[i] for i in kept] + free, basis[j])
            check(all(not x or weights[i] <= weights[j] for i, x in zip(kept, c)), "the projection does not raise")


def chain_map(rng, a, weights):
    """1 + random block matrix with entries up to min(a, a^(u' - u)), the largest size in (22) without small losses"""
    n = len(weights)
    return [[Fr(int(i == j)) + a ** max(1, weights[i] - weights[j]) * Fr(rng.randint(-4, 4), 4) / n
             for j in range(n)] for i in range(n)]


def apply(m, v):
    return [sum(x * y for x, y in zip(row, v)) for row in m]


def inverse(m):
    n = len(m)
    columns = [[m[i][j] for i in range(n)] for j in range(n)]
    cols = [solve(columns, [Fr(int(i == j)) for i in range(n)]) for j in range(n)]
    return [[cols[j][i] for j in range(n)] for i in range(n)]


def test_chains():
    rng = Random(13)
    weights = [3, 4, 4, 5, 6, 7]
    n = len(weights)
    for start in (2, 3):
        r = Fr(1, 3 ** start)
        maps = [(Fr(1, 3 ** m), chain_map(rng, Fr(1, 3 ** m), weights)) for m in range(start, start + 7)]
        d = [r ** u * rng.choice((-1, 1)) for u in weights]
        for a, m in maps:
            inv = inverse(m)
            check(all(abs(inv[i][j] - (i == j)) <= 2 * a ** max(1, weights[i] - weights[j])
                      for i in range(n) for j in range(n)), "(22) for the inverse")
            d = apply(inv, d)
            check(all(abs(x) <= 4 * r ** u for x, u in zip(d, weights)), "bounds in Proposition 3 (b)")
        v = [Fr(1), Fr(-1), Fr(1), Fr(0), Fr(0), Fr(0)]
        for a, m in reversed(maps):
            v = apply(m, v)
            check(all(abs(x) <= 4 * a ** max(0, u - 4) for x, u in zip(v, weights)), "bounds in Proposition 3 (c)")


# --- powers -----------------------------------------------------------------------------------------------------

def test_powers():
    """Exponents of r (or of a_n) with r = a_q, M_{0,q} = 1/a_q and without the small losses, except epsilon"""
    eps = Fr(1, 100)
    for k, dims in ((1, (4,)), (2, (3, 3)), (2, (Fr(7, 2), 3)), (3, (3, Fr(7, 2), 4)), (4, (5, 3, 3, Fr(9, 2)))):
        dims = [Fr(x) for x in dims]
        sigma = sum(dims)
        labels = -4 * k - (sigma - 4 * k)                       # r^(-4) and M^(w - 4) for each label
        check(labels == -sigma, "coefficients of the labels")
        for n in range(4, 40):
            order = Fr(n, 2)
            if (2 * order) % 2 != (2 * sigma) % 2:
                continue
            theta = order + 1 - eps
            first = labels + theta - eps / 2
            check(first >= order + 1 - sigma - 2 * eps, "(20)")
            low = 3 if (2 * sigma) % 2 == 0 else Fr(7, 2)
            weights = [low + j for j in range(20) if low + j <= order]
            for u in weights:
                check(labels + 4 + (u - 4) == u - sigma, "weights in (20)")
                check(order + 1 - u - 2 * eps > 0, "the sum in (23) is dominated by its first term")
                check((order + 1 - u - 2 * eps) + u == order + 1 - 2 * eps, "(23)")
            check(first + 1 > order + 1 - sigma, "Theorem 1 from the next order")
            # Theorem 3: exponents of (r, 1/h); the next order, then the part of weight order + 1 is dropped
            r_power, h_power = labels + theta + 1 - eps / 2, theta + 1 - eps / 2
            check(h_power - (r_power + sigma) == 0 and h_power > order + 1, "(28) and (4)")
            for u in weights + [order + 1]:
                step = order + 2 - 2 * eps - u
                check(step > 0 and (u - sigma) + step == (order + 2 - 2 * eps) - sigma, "the sum for Theorem 3")
            half = (order + 1) / 2 - sigma
            check((order < 2 * sigma) or half >= Fr(1, 2), "(D.6) for h = sqrt(r)")
        for w in dims:
            theta1 = w + 2 + 1 - eps
            check(w - theta1 + Fr(1, 2) < -1, "(25)")
            check((w + 2) - theta1 + Fr(1, 2) < -Fr(1, 4), "convergence at fixed r")
    # two bilinears: the old condition gives order five, the product needs order six
    check(max(w for w in range(3, 12) if w + 1 <= 3 + 3) == 5, "condition (13) of Generation for two bilinears")


def main():
    test_merging()
    test_packings()
    test_signs()
    test_weights()
    test_hierarchical()
    test_null_fields()
    test_chains()
    test_powers()
    print(f"PASS: {COUNT} exact comparisons")


if __name__ == "__main__":
    main()
