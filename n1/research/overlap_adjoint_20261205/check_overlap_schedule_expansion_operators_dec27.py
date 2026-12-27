#!/usr/bin/env python3
"""Finite exact checks for overlap_schedule_expansion_operators_dec27.md. Standard library only."""
from fractions import Fraction as Fr
from itertools import combinations, permutations, product
from math import factorial
import random

COUNT = {"identities": 0, "powers and positions": 0}


def power(ok, text):
    check(ok, text, "powers and positions")


def check(ok, text, kind="identities"):
    COUNT[kind] += 1
    if not ok:
        raise SystemExit("FAIL: " + text)


# --- 1. merging in stages: clusters of different scales, no exceptional entries ---------------------------------
# polynomials in nilpotent commuting variables: dict from frozenset of variables to numbers

def mul(a, b, excl):
    out = {}
    for x, u in a.items():
        for y, v in b.items():
            if x & y:
                continue
            z = x | y
            if excl(z):
                continue
            out[z] = out.get(z, 0) + u * v
    return {k: v for k, v in out.items() if v}


def nil_exp(e, excl):
    out, term, n = {frozenset(): Fr(1)}, {frozenset(): Fr(1)}, 1
    while True:
        term = {k: v / n for k, v in mul(term, e, excl).items()}
        if not term:
            return out
        for k, v in term.items():
            out[k] = out.get(k, 0) + v
        n += 1


def subsets(s):
    s = sorted(s)
    return [frozenset(c) for r in range(1, len(s) + 1) for c in combinations(s, r)]


def partitions(s):
    s = sorted(s)
    if not s:
        yield []
        return
    first, rest = s[0], s[1:]
    for r in range(len(rest) + 1):
        for c in combinations(rest, r):
            left = [x for x in rest if x not in c]
            for p in partitions(left):
                yield [frozenset((first,) + c)] + p


def labels_of(var):
    return {(var[1], i) for i in var[2]} if var[0] == "m" else {var}


def conflict(z):
    """two variables with a common label, or two merged variables of one cluster (tau^2 = 0)"""
    seen, merged = set(), set()
    for v in z:
        lab = labels_of(v)
        if lab & seen:
            return True
        seen |= lab
        if v[0] == "m":
            if v[1] in merged:
                return True
            merged.add(v[1])
    return False


def merge(e, cluster):
    """replace the terms that contain labels of one cluster only by the merged variables ('m', cluster, set)"""
    inner = {k: v for k, v in e.items() if all(x[0] == cluster for x in k)}
    out = {k: v for k, v in e.items() if k not in inner}
    labs = sorted({x for k in inner for x in k})
    for s in subsets(labs):
        rho = Fr(0)
        for p in partitions(s):
            t = Fr(1)
            for j in p:
                t *= inner.get(j, 0)
            rho += t
        if rho:
            out[frozenset([("m", cluster, tuple(sorted(i for _, i in s)))])] = rho
    return out


def evaluate(poly, labels):
    """coefficient of the product of all labels after tau = 1"""
    total = Fr(0)
    for k, v in poly.items():
        got = set()
        for x in k:
            got |= labels_of(x)
        if got == labels:
            total += v
    return total


def test_stages():
    rng, without_tau = random.Random(5), 0
    for trial in range(12):
        labels = [("A", 1), ("A", 2), ("B", 1), ("B", 2)] + ([("C", 1)] if trial % 2 else [])
        full = set(labels)
        e = {s: Fr(rng.randint(-4, 4), rng.randint(1, 3)) for s in subsets(labels)}
        want = evaluate(nil_exp(e, conflict), full)
        e1 = merge(e, "A")
        check(evaluate(nil_exp(e1, conflict), full) == want, "merging the first cluster")
        # between the two scales the exponent flows. Model: add to the exponent the connected part of a second source
        flow = {k: Fr(rng.randint(-2, 2)) for k in e1}
        moved = connected(e1, flow)
        value = evaluate(gauss(e1, flow), full)
        check(evaluate(nil_exp(moved, conflict), full) == value, "a step maps an exponent to an exponent")
        e2 = merge(moved, "B")
        check(evaluate(nil_exp(e2, conflict), full) == value, "merging the second cluster later")
        # control: dropping the variable tau of the merged cluster changes the value
        bad = evaluate(nil_exp(e1, conflict_without_tau), full)
        without_tau += bad != want
    check(without_tau >= 9, "control: tau is needed")


def conflict_without_tau(z):
    seen = set()
    for v in z:
        lab = labels_of(v)
        if lab & seen:
            return True
        seen |= lab
    return False


def gauss(e, f):
    """average of exp(e + x f) over x = +1, -1"""
    p = nil_exp({k: v + f.get(k, 0) for k, v in e.items()}, conflict)
    m = nil_exp({k: v - f.get(k, 0) for k, v in e.items()}, conflict)
    out = {}
    for q in (p, m):
        for k, v in q.items():
            out[k] = out.get(k, 0) + v / 2
    return {k: v for k, v in out.items() if v}


def nil_log(z):
    x = {k: v for k, v in z.items() if k}
    out, power, n = {}, {frozenset(): Fr(1)}, 1
    while True:
        power = mul(power, x, conflict)
        if not power:
            return out
        for k, v in power.items():
            out[k] = out.get(k, 0) + v * Fr((-1) ** (n + 1), n)
        n += 1


def connected(e, f):
    return {k: v for k, v in nil_log(gauss(e, f)).items() if v}


# --- 1b. the same with exceptional entries. Sets of labels, sites and flags are bit masks -------------------------
# Labels 0, 1 belong to the cluster A and 2, 3 to B. Label 4 is a smooth field. The bits 5, 6 are tau_A, tau_B.
# This part follows a program of the referee of the note.

SITES = range(6)
ROOT, OWN, TAU = (1, 3), (0b11, 0b1100), (1 << 5, 1 << 6)


def bits(items):
    return sum(1 << i for i in set(items))


def bmul(x, y):
    out = {}
    for a, u in x.items():
        for b, v in y.items():
            if not a & b:
                out[a | b] = out.get(a | b, 0) + u * v
    return {k: v for k, v in out.items() if v}


def badd(x, y):
    out = dict(x)
    for k, v in y.items():
        out[k] = out.get(k, 0) + v
    return {k: v for k, v in out.items() if v}


def bexp(x):
    out, term, n = {0: Fr(1)}, {0: Fr(1)}, 1
    while True:
        term = {k: v / n for k, v in bmul(term, x).items()}
        if not term:
            return out
        out, n = badd(out, term), n + 1


def bsubsets(m):
    s = m
    while s:
        yield s
        s = (s - 1) & m


def bpartitions(m):
    if not m:
        yield []
        return
    low = m & -m
    rest = m ^ low
    for s in list(bsubsets(rest)) + [0]:
        for p in bpartitions(rest ^ s):
            yield [low | s] + p


def bmerge(regular, packing, c, join=True):
    """Change of variables for the cluster c. regular: set of labels -> list of (sites, value). packing: list of
    (sites, flags, sites that must be free of flags, set of labels, value)."""
    own, root = OWN[c], ROOT[c]

    def inner(s):
        return s and not s & ~own

    def name(s):
        return s if s == own else s | TAU[c]

    def choices(s):
        for p in bpartitions(s):
            for terms in product(*[regular.get(j, []) for j in p]):
                sites, v = 0, Fr(1)
                for x, y in terms:
                    sites, v = sites | x, v * y
                yield sites, v

    new = {s: list(v) for s, v in regular.items() if not inner(s)}
    for s in bsubsets(own):
        new.setdefault(name(s), []).extend(choices(s))
    out = []

    def emit(chosen):
        marked = [e for e in chosen if inner(e[3])]
        members = [e for e in chosen if not inner(e[3])]
        clumps = [None]
        if marked:
            have = 0
            for e in marked:
                if have & e[3]:
                    return
                have |= e[3]
            clumps = []
            for s in list(bsubsets(own & ~have)) + [0]:
                for free, v in choices(s) if s else [(0, Fr(1))]:
                    x, j, g = 1 << root | free, 0, free
                    for e in marked:
                        x, j, g, v = x | e[0], j | e[1], g | e[2], v * e[4]
                    clumps.append((x, j, g, name(have | s), v))
        for clump in clumps:
            group = members + ([clump] if clump else [])
            seen, todo = {0}, [0]
            while todo:
                a = todo.pop()
                for b in range(len(group)):
                    if b not in seen and group[a][0] & group[b][0]:
                        seen.add(b)
                        todo.append(b)
            if len(seen) < len(group) or (not join and len(group) > 1):
                continue
            x = j = g = s = 0
            v, good = Fr(1), True
            for e in group:
                good = good and not s & e[3]
                x, j, g, s, v = x | e[0], j | e[1], g | e[2], s | e[3], v * e[4]
            if good and not j & g:
                out.append((x, j, g, s, v))

    def rec(first, chosen, used):
        if chosen:
            emit(chosen)
        for n in range(first, len(packing)):
            if not packing[n][0] & used:
                rec(n + 1, chosen + [packing[n]], used | packing[n][0])

    rec(0, [], 0)
    return new, out


def density(regular, packing, flags):
    usable = [e for e in packing if not e[1] & ~flags and not e[2] & flags]

    def rec(rest, used):
        if not rest:
            return {0: Fr(1)}
        out = {}
        for x, j, _, s, v in usable:
            if j & rest & -rest and not x & used and not j & ~rest:
                out = badd(out, bmul({s: v}, rec(rest & ~j, used | x)))
        return out

    expo = {s: sum((v for x, v in terms if not x & flags), Fr(0)) for s, terms in regular.items()}
    out = {}
    for s, v in bmul(bexp({s: v for s, v in expo.items() if v}), rec(flags, 0)).items():
        out[s & 31] = out.get(s & 31, 0) + v
    return {s: v for s, v in out.items() if v}


def flag_model(rng):
    def value():
        return Fr(rng.choice((-3, -2, -1, 1, 2, 3)), rng.choice((1, 2)))

    def sites(near, most):
        return bits(rng.sample([s for s in SITES if abs(s - near) <= 2], rng.randint(1, most)))

    def entry(near, s):
        x = sites(near, 2)
        inside = [i for i in SITES if x >> i & 1]
        return x, bits(rng.sample(inside, rng.randint(1, len(inside)))), 0, s, value()

    regular, packing = {}, [entry(rng.choice(SITES), 0) for _ in range(3)]
    for c in (0, 1):
        for s in bsubsets(OWN[c]):
            regular[s] = [(sites(ROOT[c], 3), value()), (0, value())]
            if rng.random() < 0.6:
                packing.append(entry(ROOT[c], s))
    for s in (0b101, 0b10010, 0b10011, 0b1110, 0b10000):
        regular[s] = [(sites(3, 3), value()), (0, value())]
        packing.append(entry(3, s))
    return regular, packing


def test_flags():
    rng, models, broken = random.Random(2), 0, 0
    while models < 25:
        regular, packing = flag_model(rng)
        first = bmerge(regular, packing, 0)
        if len(first[1]) > 22:
            continue
        models += 1
        both, wrong = bmerge(*first, 1), bmerge(*first, 1, join=False)
        fails = False
        for flags in range(1 << len(SITES)):
            want = density(regular, packing, flags)
            check(density(*both, flags) == want, "two changes of variables with exceptional entries")
            fails = fails or density(*wrong, flags) != want
        broken += fails
    check(broken >= 15, "control: at the second change the entries that meet have to be joined")


# --- 2. weights and powers ------------------------------------------------------------------------------------

EPS = Fr(1, 100)


def test_weights():
    rng = random.Random(7)
    for k in range(1, 5):
        for theta in (Fr(2) - EPS, Fr(7, 2) - EPS, Fr(15) - EPS):
            for _ in range(12):
                # logarithms: lam = log(1/lambda) = 10 log M_{0,l0}; rho = log(1/rho); m = log M_{l0,q}
                m0, rho, m = Fr(rng.randint(1, 40)), Fr(rng.randint(1, 30), 7), Fr(rng.randint(1, 90))
                lam = 10 * m0
                floor = -k * (lam + rho) + (theta - EPS / 2) * m
                zeta = -lam - k * rho + (theta - EPS / 2) * m
                power(zeta >= floor, "weight of zeta")
                for s in range(k):
                    eta = (k - s) * (-lam - rho + theta * (m0 + m))
                    sig = -lam - s * rho if s else Fr(0)
                    power(sig + eta >= floor, "weight of the other monomials")
                # (12): cost with M_{0,l0} <= eps^{-3}
                e = m0 / 3
                cost = k * (lam + rho) - (theta - EPS / 2) * m
                bound = k * rho + (30 * k + 3 * (theta + EPS)) * e - (theta - EPS / 2) * (m0 + m)
                power(cost <= bound, "(12)")


def test_powers():
    small = Fr(1, 1000)
    # (15) and the sums in Lemma 3: exponents of a_n
    for two_w in range(4, 40):
        varpi = Fr(two_w, 2)
        for j in range(0, 12):
            u = varpi - j
            if u <= 0:
                continue
            power(-u - 2 * small + varpi + 1 - Fr(3, 2) * EPS >= Fr(1, 2), "(15)")
        for j in range(0, 12):
            u = varpi + 1 - j
            if u <= 0:
                continue
            # sum over n >= q of r^(u) a_n^(-u + varpi + 2 - 3 eps / 2 - eps'), a_n = a_q 3^(-j), a_q close to r
            expo = -u - small + varpi + 2 - Fr(3, 2) * EPS
            power(expo > 0, "the sum over n converges")
            power(u + expo - 2 * small >= varpi + Fr(3, 2), "power of the fine levels")
        power(varpi + 2 - Fr(3, 2) * EPS >= varpi + Fr(3, 2), "power of the first sum")
    # t >= r^(1/6): eps^(-4) <= M_{0,q}
    power(Fr(4, 6) < 1 - small, "the scale of the cluster is short enough")
    # the second term in Theorem 2
    for k1 in range(1, 60):
        for two_w in range(4, 40):
            varpi = Fr(two_w, 2)
            l = 7 * k1 + 6 * (varpi + 1)
            power(-k1 + (l - k1) / 6 == varpi + 1, "choice of l")


# --- 3. the energy integral (19) ------------------------------------------------------------------------------

def test_integral():
    # exact value of int int (s s')^(l-1) e^(-s-s') min(s,s')^(-a) ds ds'
    def exact(l, a):
        top = 2 * factorial(l - 1)
        return sum(Fr(top * factorial(l - 1 - a + j), factorial(j) * 2 ** (l - a + j)) for j in range(l))
    for l in range(1, 9):
        check(exact(l, 0) == factorial(l - 1) ** 2, "normalization")
        for a in range(0, l):
            # density of the minimum: at most 2 (l-1)! u^(l-1) e^(-u) du
            check(exact(l, a) <= 2 * factorial(l - 1) * factorial(l - 1 - a), "weight of the minimum")
            # the condition l > a is needed: the bound of the wrong power 2 l - 1 would allow a up to 2 l - 1
    for l in range(1, 9):
        # Gamma representation on numbers h: int s^(l-1) e^(-s(1+h)) ds / (l-1)! = (1+h)^(-l); moments as a test
        for m in range(0, 6):
            lhs = Fr(factorial(l - 1 + m), factorial(l - 1) * factorial(m))
            rhs = Fr(1)
            for i in range(m):
                rhs *= Fr(l + i, i + 1)
            check(lhs == rhs, "Taylor coefficients of (1+h)^(-l)")


# --- 4. the column ---------------------------------------------------------------------------------------------

def test_moments():
    rng = random.Random(3)

    def mat(n):
        return [[rng.randint(-3, 3) for _ in range(n)] for _ in range(n)]

    def app(a, v):
        return [sum(x * y for x, y in zip(row, v)) for row in a]

    for _ in range(20):
        n = rng.randint(2, 4)
        y, psi = mat(n), [rng.randint(-3, 3) for _ in range(n)]
        yt = [list(c) for c in zip(*y)]
        norm = sum(x * x for x in psi)
        first = sum(x * x for x in app(y, psi))
        v = psi
        for i in range(1, 9):
            v = app(yt, app(y, v))
            if i in (1, 2, 4, 8):
                value = sum(a * b for a, b in zip(psi, v))
                check(first ** i <= norm ** (i - 1) * value, "(17)")


def test_geometry():
    half = Fr(1, 2)
    for m in range(1, 10):
        t = Fr(1, 4 * m)
        power((half / (2 * t)).denominator == 1, "one half is a multiple of 2t")
        shift_of = {}                                           # the planes depend on 4 n t modulo 1/2 only
        contents = set()
        for n in (1, 2, 4, 8, 16, 32, 64):
            end = 4 * n * t % half
            shift = shift_of.setdefault(end, (t / 5, -t / 4, t / 4, Fr(0))[len(shift_of) % 4])
            cells = {}
            for j in range(2 * n):
                x = (2 * j + 1) * t
                c = (x - t / 4 - shift) // half
                left, right = x - t / 4 - shift - c * half, (c + 1) * half - (x + t / 4 - shift)
                power(min(left, right) >= t / 2, "distance of the factors from the planes")
                cells.setdefault(c, []).append((x - shift - c * half, j % 2))
            power(len(cells) <= 8 * n * t + 2, "number of cells")
            power(max(len(v) for v in cells.values()) <= Fr(1, 4) / t + 1, "factors in one cell")
            for place in (Fr(0), 4 * n * t):                    # the cells that contain pieces of F
                contents.add(((place - shift) % half, tuple(cells.get((place - shift) // half, []))))
        power(len(contents) <= 4 * len(shift_of), "finitely many contents of the cells near F")
        # planes in the direction 4: shifts within t/4 of 2 t Z have the measure 1/8 in the period 1/2
        power((half / (2 * t)) * (t / 2) == Fr(1, 8), "measure of the shifts")


# --- 5. telescoping at a place, and two places -----------------------------------------------------------------

def test_places():
    """Model of Lemma 3. A field of the scale n with the vector V has the values P_n V, at all places. A product
    has the values A. At each place there are other maps T_n with P_{n+1} = P_n T_n + E_n and another first vector with
    A = P_0 D + e. Then the chain D_{n+1} = T_n^{-1} D_n is exact with the terms E_n D_{n+1}, and the last vectors at
    different places differ by the remainders only, although the maps and the first vectors differ much more."""
    rng = random.Random(11)
    dim, top = 3, 6

    def rnd(size):
        return [[size * Fr(rng.randint(-4, 4), 4) for _ in range(dim)] for _ in range(dim)]

    def app(a, v):
        return [sum(x * y for x, y in zip(row, v)) for row in a]

    def lin(u, v, s):
        return [x + s * y for x, y in zip(u, v)]

    def one_plus(a):
        return [[a[i][j] + (i == j) for j in range(dim)] for i in range(dim)]

    def inverse(a):
        rows = [list(r) + [Fr(i == j) for j in range(dim)] for i, r in enumerate(a)]
        for c in range(dim):
            k = next(r for r in range(c, dim) if rows[r][c])
            rows[c], rows[k] = rows[k], rows[c]
            rows[c] = [x / rows[c][c] for x in rows[c]]
            for r in range(dim):
                if r != c:
                    rows[r] = [x - rows[r][c] * y for x, y in zip(rows[r], rows[c])]
        return [r[dim:] for r in rows]

    def times(a, b):
        return [app(list(zip(*b)), row) for row in a]

    def norm(v):
        return max(abs(x) for x in v)

    def mnorm(a):
        return max(sum(abs(x) for x in row) for row in a)

    first_differ = 0
    for _ in range(12):
        p = [one_plus(rnd(Fr(1, 4 * 3 ** n))) for n in range(top + 1)]
        value = [Fr(rng.randint(-5, 5)) for _ in range(dim)]
        last, start, budget = [], [], []
        for _place in range(3):
            small = [Fr(rng.randint(-4, 4), 400) for _ in range(dim)]
            cur = app(inverse(p[0]), lin(value, small, -1))
            start.append(cur)
            total, cost = lin(app(p[0], cur), small, 1), norm(small)
            check(total == value, "the expansion at the first scale")
            for n in range(top):
                e = rnd(Fr(1, 100 * 3 ** n))
                t = times(inverse(p[n]), [lin(x, y, -1) for x, y in zip(p[n + 1], e)])
                new = app(inverse(t), cur)
                term = app(e, new)
                check(app(p[n], cur) == lin(app(p[n + 1], new), term, -1), "one step of the chain")
                small, cost, cur = lin(small, term, -1), cost + norm(term), new
            check(lin(app(p[top], cur), small, 1) == value, "the sum of the chain is exact at each place")
            last.append(cur)
            budget.append(cost)
        back = mnorm(inverse(p[top]))
        for i, j in ((0, 1), (0, 2), (1, 2)):
            gap = norm(lin(last[i], last[j], -1))
            check(gap <= back * (budget[i] + budget[j]), "the last vectors agree up to the remainders")
            first_differ += norm(lin(start[i], start[j], -1)) > 0
    check(first_differ >= 30, "the first vectors depend on the place")
    # control: if the remainders do not decay, the last vectors at two places are not close
    p = [one_plus(rnd(Fr(1, 4 * 3 ** n))) for n in range(top + 1)]
    ends = []
    for _place in range(2):
        cur = [Fr(1), Fr(2), Fr(-1)]
        for n in range(top):
            t = times(inverse(p[n]), [lin(x, y, -1) for x, y in zip(p[n + 1], rnd(Fr(1, 5)))])
            cur = app(inverse(t), cur)
        ends.append(cur)
    check(norm(lin(ends[0], ends[1], -1)) > Fr(1, 5), "control: decay of the remainders is needed")


# --- 6. the covariant choice (20) for a finite group ------------------------------------------------------------

def test_covariant():
    # signed permutations of R^3 with determinant one act on configurations of two points and on vectors
    group = []
    for perm in permutations(range(3)):
        for sg in product((1, -1), repeat=3):
            g = [[sg[i] if perm[i] == j else 0 for j in range(3)] for i in range(3)]
            det = sum((1 if (a, b, c) in ((0, 1, 2), (1, 2, 0), (2, 0, 1)) else -1) * g[0][a] * g[1][b] * g[2][c]
                      for a, b, c in permutations(range(3)))
            if det == 1:
                group.append(tuple(map(tuple, g)))
    check(len(group) == 24, "order of the group")

    def act(g, v):
        return tuple(sum(x * y for x, y in zip(row, v)) for row in g)

    def inv(g):
        return tuple(zip(*g))

    rng = random.Random(17)
    store = {}

    def raw(c, v):
        """linear in v, with arbitrary coefficients for each configuration, no covariance"""
        a = store.setdefault(c, [[rng.randint(-5, 5) for _ in range(3)] for _ in range(3)])
        return act(a, v)

    def eq(c, v, wrong=False):
        out = (Fr(0),) * 3
        for g in group:
            w = raw(tuple(act(g, x) for x in c), act(g, v))
            w = act(g if wrong else inv(g), w)
            out = tuple(x + Fr(y, 24) for x, y in zip(out, w))
        return out

    c = ((1, 2, 0), (0, 1, 3))
    failed = False
    for v in ((1, 0, 0), (0, 1, 2), (3, -1, 1)):
        for g in group:
            gc = tuple(act(g, x) for x in c)
            check(eq(gc, act(g, v)) == act(g, eq(c, v)), "(20) is covariant")
            failed = failed or eq(gc, act(g, v), True) != act(g, eq(c, v, True))
    check(failed, "control: with D(u) in the place of its inverse the average is not covariant")


def main():
    test_stages()
    test_flags()
    test_weights()
    test_powers()
    test_integral()
    test_moments()
    test_geometry()
    test_places()
    test_covariant()
    print("PASS: %d exact comparisons, and %d of powers and positions" % tuple(COUNT.values()))


if __name__ == "__main__":
    main()
