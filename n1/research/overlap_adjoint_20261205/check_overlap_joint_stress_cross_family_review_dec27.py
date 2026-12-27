#!/usr/bin/env python3
"""Exact checks for the cross-family review of the joint stress packet (E14.2).

Written without the authors' checker. Rational and Gaussian rational arithmetic only.
Finite identities. No estimate of the packets is tested.
"""
from fractions import Fraction as Q
from itertools import permutations, product
from math import comb, factorial
import random

COUNT = {}


def ok(block, cond, text=""):
    if not cond:
        raise SystemExit(f"FAIL {block}: {text}")
    COUNT[block] = COUNT.get(block, 0) + 1


# ------------------------------------------------------------------ polynomials: dict exponent tuple -> coefficient
def padd(a, b, s=1):
    c = dict(a)
    for k, v in b.items():
        c[k] = c.get(k, 0) + s * v
        if not c[k]:
            del c[k]
    return c


def pmul(a, b):
    c = {}
    for k, v in a.items():
        for l, w in b.items():
            m = tuple(x + y for x, y in zip(k, l))
            c[m] = c.get(m, 0) + v * w
    return {k: v for k, v in c.items() if v}


def pscale(a, s):
    return {k: v * s for k, v in a.items()} if s else {}


def pdiff(a, i):
    c = {}
    for k, v in a.items():
        if k[i]:
            m = list(k)
            m[i] -= 1
            c[tuple(m)] = c.get(tuple(m), 0) + v * k[i]
    return c


def pvar(n, i):
    return {tuple(int(j == i) for j in range(n)): Q(1)}


def prand(n, deg, rnd, hom=False):
    out = {}
    for k in product(range(deg + 1), repeat=n):
        if (sum(k) == deg if hom else sum(k) <= deg) and rnd.random() < 0.8:
            v = Q(rnd.randint(-6, 6), rnd.randint(1, 4))
            if v:
                out[k] = v
    return out


def peval(a, xs):
    t = Q(0)
    for k, v in a.items():
        for x, e in zip(xs, k):
            v = v * x ** e
        t += v
    return t


# ------------------------------------------------------------------ Freedom (3), (4)
def test_characters():
    """dimension of the covariant maps from two-forms, by summing over all 192 group elements"""
    total = {"w": 0, "even": 0, "sym": 0, "scalar": 0}
    n = 0
    for perm in permutations(range(4)):
        inv = sum(1 for i in range(4) for j in range(i + 1, 4) if perm[i] > perm[j])
        for sg in product((1, -1), repeat=4):
            if (-1) ** inv * sg[0] * sg[1] * sg[2] * sg[3] != 1:
                continue
            n += 1
            g = [[sg[i] if perm[i] == j else 0 for j in range(4)] for i in range(4)]
            def mul(a, b):
                return [[sum(a[i][k] * b[k][j] for k in range(4)) for j in range(4)] for i in range(4)]
            g2 = mul(g, g)
            tr = lambda m: sum(m[i][i] for i in range(4))
            t, t2 = tr(g), tr(g2)
            # two-form and dual projections by direct traces
            pl = [(i, j) for i in range(4) for j in range(i + 1, 4)]
            two = [[g[a][c] * g[b][d] - g[a][d] * g[b][c] for (c, d) in pl] for (a, b) in pl]
            w = sum(two[i][i] for i in range(6))
            ok("characters", w == (t * t - t2) // 2, "two-forms")
            two2 = [[sum(two[i][k] * two[k][j] for k in range(6)) for j in range(6)] for i in range(6)]
            w2 = sum(two2[i][i] for i in range(6))
            s = (t * t + t2) // 2 - 1
            even = (w * w + w2) // 2 + 2 * s + w      # Sym^2 of the curvature, two traceless, one two-form
            total["w"] += w
            total["even"] += w * even
            total["sym"] += s * even
            total["scalar"] += even
    ok("characters", n == 192, "order of the group")
    ok("characters", total["w"] == 0, "no map to the scalars")
    ok("characters", total["even"] == 2 * 192, "two antisymmetric improvements")
    ok("characters", total["sym"] % 192 == 0 and total["scalar"] % 192 == 0, "integers")
    # antisymmetric parts of C1 and C3 on self-dual and anti-self-dual curls
    ok("characters", Q(-1, 2) * (-1) - 1 * Q(-1, 2) == 1, "determinant of the two improvements")


# ------------------------------------------------------------------ Jets (3): the product rule on a block
def test_jets():
    """normal derivatives of f(x_i) Phi on the diagonal against the substitution d -> d + (1_{j=i}-m_j/m_A) p"""
    rnd = random.Random(2)
    for size in (1, 2, 3):
        for _ in range(12):
            m = [rnd.randint(1, 3) for _ in range(size)]
            mt = sum(m)
            phi = prand(size, 4, rnd)
            f = {(k,): Q(rnd.randint(-4, 4), rnd.randint(1, 3)) for k in range(5)}
            f = {k: v for k, v in f.items() if v}
            i = rnd.randrange(size)
            fi = {tuple(k[0] * int(j == i) for j in range(size)): v for k, v in f.items()}
            beta = [rnd.randint(0, 2) for _ in range(size)]
            def normal(poly, j):
                out = pdiff(poly, j)
                for l in range(size):
                    out = padd(out, pscale(pdiff(poly, l), Q(-m[j], mt)))
                return out
            lhs = pmul(fi, phi)
            for j in range(size):
                for _ in range(beta[j]):
                    lhs = normal(lhs, j)
            y = Q(rnd.randint(-3, 3), 2)
            left = peval(lhs, [y] * size)
            right = Q(0)
            for a in product(*(range(b + 1) for b in beta)):
                c = Q(1)
                for j in range(size):
                    c *= comb(beta[j], a[j]) * (int(j == i) - Q(m[j], mt)) ** a[j]
                df = f
                for _ in range(sum(a)):
                    df = pdiff(df, 0)
                dphi = phi
                for j in range(size):
                    for _ in range(beta[j] - a[j]):
                        dphi = normal(dphi, j)
                right += c * peval(df, [y]) * peval(dphi, [y] * size)
            ok("jets", left == right, "product rule with multiplicities")
            ok("jets", sum((int(j == i) - Q(m[j], mt)) for j in range(size)) == 0, "normal directions")


# ------------------------------------------------------------------ Transport (2)-(4)
def test_transport():
    rnd = random.Random(3)
    for _ in range(60):
        n = rnd.randint(2, 5)
        m = [rnd.randint(1, 4) for _ in range(n)]
        # vectors of coefficients: index 0 is the stress, 1..n the spectators
        e = lambda i: [Q(int(i == j)) for j in range(n + 1)]
        add = lambda u, v, s=1: [a + s * b for a, b in zip(u, v)]
        sc = lambda u, s: [s * a for a in u]
        A = sorted(rnd.sample(range(1, n + 1), rnd.randint(1, n)))
        B = sorted(rnd.sample(A, rnd.randint(1, len(A))))
        mA, mB = sum(m[i - 1] for i in A), sum(m[i - 1] for i in B)
        DA = [sum(e(i)[j] for i in A) for j in range(n + 1)]
        DB = [sum(e(i)[j] for i in B) for j in range(n + 1)]
        common = add(e(0), DB)
        for i in B:
            normal = add(e(i), sc(DB, Q(m[i - 1], mB)), -1)
            ok("transport", e(i) == add(normal, sc(add(common, e(0), -1), Q(m[i - 1], mB))), "(3)")
        left = add(common, sc(add(e(0), DA), Q(mB, mA)), -1)
        right = sc(e(0), 1 - Q(mB, mA))
        for i in B:
            right = add(right, add(e(i), sc(DA, Q(m[i - 1], mA)), -1))
        ok("transport", left == right, "(4)")
        if mA != mB:
            ok("transport", left != add(right, sc(e(0), Q(mB, mA))), "control: the coefficient is 1-m_B/m_A")
        # degrees: blocks with tops, derivatives already used, one null label of top five
        tops = {i: rnd.choice([3, Q(7, 2), 4, 5]) for i in A}
        blocks, rest = [], A[:]
        while rest:
            k = rnd.randint(1, len(rest))
            blocks.append(rest[:k])
            rest = rest[k:]
        w = lambda s: 4 + sum(tops[i] - 4 for i in s)
        used = [rnd.randint(0, 2) for _ in blocks]
        ok("transport", 5 + sum(w(b) - u - 4 for b, u in zip(blocks, used)) == w(A) + 1 - sum(used), "(2)")


# ------------------------------------------------------------------ Symmetric (1), (3), (4), (5)
def test_symmetric():
    rnd = random.Random(4)
    d = 4
    P = [pvar(d, i) for i in range(d)]
    for k in (1, 2, 3, 4):
        for _ in range(3):
            C = [prand(d, k, rnd, True) for _ in range(d)]
            pc = {}
            for l in range(d):
                pc = padd(pc, pmul(P[l], C[l]))
            if k == 1:
                K = [[pscale(padd(pdiff(C[n], m), pdiff(C[m], n)), Q(1, 2)) for n in range(d)] for m in range(d)]
            else:
                K = [[padd(pscale(padd(pdiff(C[n], m), pdiff(C[m], n)), Q(1, k - 1)),
                           pscale(pdiff(pdiff(pc, m), n), Q(-1, k * (k - 1)))) for n in range(d)] for m in range(d)]
            for n in range(d):
                s = {}
                for m in range(d):
                    ok("symmetric", K[m][n] == K[n][m], "symmetry")
                    s = padd(s, pmul(P[m], K[m][n]))
                if k == 1:                       # the rest is one half of the antisymmetric first moment
                    for m in range(d):
                        anti = padd(pdiff(C[n], m), pdiff(C[m], n), -1)
                        s = padd(s, pscale(pmul(P[m], anti), Q(1, 2)))
                ok("symmetric", s == C[n], "contraction gives the coefficient")
    # kernel: build transverse symmetric tensors as double contractions, then recover them by (5)
    for l in (2, 3, 4):
        for _ in range(2):
            R = {}
            pairs = [(a, b) for a in range(d) for b in range(a + 1, d)]
            G = {}
            for i, x in enumerate(pairs):
                for y in pairs[i:]:
                    G[x, y] = G[y, x] = prand(d, l - 2, rnd, True)
            def B0(r, m, s, n):
                if r == m or s == n:
                    return {}
                sg = (1 if r < m else -1) * (1 if s < n else -1)
                return pscale(G[tuple(sorted((r, m))), tuple(sorted((s, n)))], sg)
            L = [[{} for _ in range(d)] for _ in range(d)]
            for m in range(d):
                for n in range(d):
                    for r in range(d):
                        for s in range(d):
                            L[m][n] = padd(L[m][n], pmul(pmul(P[r], P[s]), B0(r, m, s, n)))
            for n in range(d):
                t = {}
                for m in range(d):
                    ok("kernel", L[m][n] == L[n][m], "symmetric")
                    t = padd(t, pmul(P[m], L[m][n]))
                ok("kernel", not t, "transverse")
            D2 = lambda a, b, x: pdiff(pdiff(x, a), b)
            for m in range(d):
                for n in range(d):
                    t = {}
                    for r in range(d):
                        for s in range(d):
                            b = padd(D2(r, s, L[m][n]), D2(m, s, L[r][n]), -1)
                            b = padd(padd(b, D2(r, n, L[m][s]), -1), D2(m, n, L[r][s]))
                            t = padd(t, pmul(pmul(P[r], P[s]), b))
                    ok("kernel", pscale(t, Q(1, l * (l + 1))) == L[m][n], "(5)")


def test_kernel_numbers():
    """number of symmetric tensors K of degree l with p_mu K_mu nu = 0: 0, 0, 20, 60 for l = 0, 1, 2, 3"""
    d, pairs = 4, [(m, n) for m in range(4) for n in range(m, 4)]

    def monomials(l):
        return [e for e in product(range(l + 1), repeat=d) if sum(e) == l]

    for l, want in ((0, 0), (1, 0), (2, 20), (3, 60)):
        rows = []
        for (m, n) in pairs:
            for e in monomials(l):
                row = {}
                for i, j in {(m, n), (n, m)}:
                    f = tuple(e[k] + (k == i) for k in range(d))
                    row[f, j] = row.get((f, j), Q(0)) + 1
                rows.append(row)
        pivots = {}
        for row in rows:
            while row:
                lead = min(row)
                if lead not in pivots:
                    c = row[lead]
                    pivots[lead] = {k: v / c for k, v in row.items()}
                    break
                c = row[lead]
                for k, v in pivots[lead].items():
                    row[k] = row.get(k, Q(0)) - c * v
                    if not row[k]:
                        del row[k]
        ok("kernel numbers", len(rows) - len(pivots) == want, f"degree {l}")


# ------------------------------------------------------------------ Measured (3)
def test_measured():
    rnd = random.Random(5)
    integ = lambda p: sum(v / (k[0] + 1) for k, v in p.items())
    bump = {(2,): Q(1), (3,): Q(-2), (4,): Q(1)}      # vanishes to second order at 0 and 1
    for _ in range(40):
        f = {(k,): Q(rnd.randint(-5, 5)) for k in range(4)}
        f = {k: v for k, v in f.items() if v}
        psi = prand(2, 3, rnd)
        lift = lambda p, i: {tuple(k[0] * int(j == i) for j in range(2)): v for k, v in p.items()}
        psi = pmul(pmul(psi, lift(bump, 0)), lift(bump, 1))
        diag = lambda p: {k: v for k, v in _collapse(p).items() if v}
        lhs = padd(diag(pdiff(pmul(lift(f, 0), psi), 0)), diag(pdiff(pmul(lift(f, 1), psi), 1)))
        rhs = pmul(pdiff(f, 0), diag(psi))
        ok("measured", integ(lhs) == integ(rhs), "one positive compensation")
        if integ(rhs):
            ok("measured", integ(lhs) != 2 * integ(rhs), "control: not two")


def _collapse(p):
    out = {}
    for k, v in p.items():
        out[(sum(k),)] = out.get((sum(k),), 0) + v
    return out


# ------------------------------------------------------------------ Polarization (2), (4)
class G:
    """Gaussian rational"""

    def __init__(self, a, b=0):
        self.a, self.b = Q(a), Q(b)

    def __add__(s, o):
        return G(s.a + o.a, s.b + o.b)

    def __mul__(s, o):
        return G(s.a * o.a - s.b * o.b, s.a * o.b + s.b * o.a)

    def conj(s):
        return G(s.a, -s.b)

    def __eq__(s, o):
        return s.a == o.a and s.b == o.b


def test_polarization():
    rnd = random.Random(6)
    g = lambda: G(Q(rnd.randint(-4, 4), rnd.randint(1, 3)), Q(rnd.randint(-4, 4), rnd.randint(1, 3)))
    for _ in range(40):
        deg, dim = rnd.randint(1, 4), 3
        c = [[g() for _ in range(deg + 1)] for _ in range(dim)]
        ev = lambda row, z: _horner(row, z)
        # K(s,u)=sum conj(v(s-u)) v(s+u) for real u, continued: conj has conjugated coefficients
        def K(s, u):
            t = G(0)
            for row in c:
                t = t + _horner([x.conj() for x in row], s + G(-1) * u) * _horner(row, s + u)
            return t
        s, t = Q(rnd.randint(-3, 3), 2), Q(rnd.randint(-5, 5), 3)
        norm = G(0)
        for row in c:
            z = ev(row, G(s, t))
            norm = norm + z.conj() * z
        ok("polarization", K(G(s), G(0, t)) == norm, "norm on the imaginary shift")
        ok("polarization", norm.b == 0 and norm.a >= 0, "positive")
        if t:
            wrong = G(0)
            for row in c:
                wrong = wrong + ev(row, G(s, -t)).conj() * ev(row, G(s, t))
            if not wrong == norm:
                COUNT["polarization, control"] = COUNT.get("polarization, control", 0) + 1


def _horner(row, z):
    t = G(0)
    for x in reversed(row):
        t = t * z + x
    return t


# ------------------------------------------------------------------ Ends (3), (4): moments
def solve(a, b):
    n = len(a)
    m = [list(r) + [x] for r, x in zip(a, b)]
    for i in range(n):
        p = next(r for r in range(i, n) if m[r][i])
        m[i], m[p] = m[p], m[i]
        m[i] = [x / m[i][i] for x in m[i]]
        for r in range(n):
            if r != i and m[r][i]:
                m[r] = [x - m[r][i] * y for x, y in zip(m[r], m[i])]
    return [r[-1] for r in m]


def test_ends():
    """profiles on (1/4,1/2) with moments (1,0,0,0) about zero reproduce the value at the end point"""
    n = 4
    lo, hi = Q(1, 4), Q(1, 2)
    mom = lambda k: (hi ** (k + 1) - lo ** (k + 1)) / (k + 1)
    # bump (s-lo)^2 (hi-s)^2 times a polynomial of degree < n
    base = {(0,): Q(1)}
    for r in (lo, lo, hi, hi):
        base = pmul(base, {(1,): Q(1), (0,): -r})
    bm = lambda k: sum(v * mom(k + e[0]) for e, v in base.items())
    c = solve([[bm(i + j) for j in range(n)] for i in range(n)], [Q(int(i == 0)) for i in range(n)])
    pair = lambda p: sum(v * c[j] * bm(k[0] + j) for k, v in p.items() for j in range(n))
    rnd = random.Random(7)
    for _ in range(20):
        p = prand(1, n - 1, rnd)
        ok("ends", pair(p) == peval(p, [Q(0)]), "value at the end point")
    ok("ends", pair({(n,): Q(1)}) != 0, "control: the next moment is not zero")
    # powers of R: end errors 3-l-n, side terms gamma-1 with gamma in {0,1/2}
    for gam in (Q(0), Q(1, 2)):
        ends, side, tail = 3 - 0 - n, gam - 1, 3 - 1 - n
        ok("ends", max(ends, side, tail) == gam - 1, "Surface (2)")
        for l in (0, 1):
            for j in range(4):
                ok("ends", 2 * (3 - l) - 2 * j - 3 + 2 * gam - 3 == 2 * (gam - l - j), "Surface (4)")
    ok("ends", max(3 - 3, -1) > -1, "control: three moments are not enough")


# ------------------------------------------------------------------ Real (3), averages and the shift of the vacuum energy
def test_real():
    for n in range(1, 9):
        double = sum(Q(1, 8 ** abs(i - j)) for i in range(n) for j in range(n))
        ok("real", double == Q(9 * n, 7) - Q(16, 49) * (1 - Q(1, 8 ** n)), "double scale sum")
        ok("real", double <= Q(9 * n, 7), "bound")
        ok("real", sum(8 ** l for l in range(n + 1, 2 * n + 1)) == Q(8 ** (n + 1) * (8 ** n - 1), 7), "energy shift")
        ok("real", sum(Q(1, 2 ** l) for l in range(n + 1, 2 * n + 1)) == Q(1, 2 ** n) * (1 - Q(1, 2 ** n)), "Prepared (2)")
        odd = sum(Q(2) ** (-2 * abs(i - j)) * 2 ** max(n - 1 - i, 0) for i in range(n) for j in range(n))
        ok("real", n == 1 or odd > double, "control: the weight E^2 is not summable in this way")
    # translated tests: margins of Prepared (5)
    for i in range(1, 25):
        th = Q(i, 100)
        eps = (1 - 4 * th) / 5
        for e in (eps / 2, eps * Q(99, 100)):
            ok("real", th + e < (1 - e) / 4, "time support against the new radius")
        ok("real", not th + eps < (1 - eps) / 4, "control: the bound on epsilon is sharp")


# ------------------------------------------------------------------ mixed bracket and momentum signs
def test_signs():
    """Real (4)-(6), Surface (1): Theta_44 -> -H, Theta_4j -> -i P_j, T^00=-Theta_44, T^0j=i Theta_4j"""
    rnd = random.Random(8)
    for _ in range(20):
        h, p = G(rnd.randint(0, 9)), G(rnd.randint(-9, 9))
        th44, th4j = G(-1) * h, G(0, -1) * p
        ok("signs", G(-1) * th44 == h and G(0, 1) * th4j == p, "real-time densities")
        # a(t4 Theta44 + tj Theta4j) = -a(t4 H + i tj Pj)
        t4, tj = G(rnd.randint(-3, 3), 1), G(1, rnd.randint(-3, 3))
        ok("signs", t4 * th44 + tj * th4j == G(-1) * (t4 * h + G(0, 1) * tj * p), "mixed bracket")
    # E14.1 against E14.2: both rigid actions have coefficient one
    for q in range(2, 9, 2):
        v, dv = Q(rnd.randint(1, 5)), Q(rnd.randint(1, 5))        # v.grad Phi and div v Phi
        ok("signs", -v + (Q(q, 2) - 1) * dv == -(v + dv) + Q(q, 2) * dv, "old slot law")


if __name__ == "__main__":
    for t in (test_characters, test_jets, test_transport, test_symmetric, test_kernel_numbers, test_measured, test_polarization,
              test_ends, test_real, test_signs):
        t()
    for name, c in COUNT.items():
        print(f"{name:24s} {c}")
    print(f"PASS, {sum(c for b, c in COUNT.items() if ', control' not in b)} exact comparisons")
