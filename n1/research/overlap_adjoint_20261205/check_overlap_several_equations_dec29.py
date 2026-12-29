#!/usr/bin/env python3
"""Exact finite checks for several calibrated equation rows (Issue 305).

Only finite identities are tested here. The estimates and limits are in
overlap_several_equations_dec29.md and in the notes that it cites.
"""
from collections import Counter
from fractions import Fraction as F
from functools import lru_cache
from hashlib import sha1
from itertools import combinations, product
from pathlib import Path
import re

COUNT = Counter()
NOTE = "overlap_several_equations_dec29.md"


def check(name, fact, *data):
    if not fact:
        raise AssertionError((name, *data))
    COUNT[name] += 1


def inputs():
    root = Path(__file__).resolve().parent
    text = (root / NOTE).read_text()
    refs = re.findall(r"\]\(([^:()\s]+\.md)\)\s+\*\*([0-9a-f]{40})\*\*", text)
    check("reference count", len(refs) == text.count("\n* [") > 0, len(refs))
    for file, pin in refs:
        data = (root / file).read_bytes()
        check("input blobs", sha1(b"blob %d\0" % len(data) + data).hexdigest() == pin, file)


# ---------------------------------------------------------------- slot rules
# Coordinates E1, E2, b1..b5, V, J_sharp, J_flat. The sixth part is eliminated
# by the summation by parts sum b - (E1-E2) = r J_sharp / Z.
DIM = 10


def vec(**kw):
    names = ["E1", "E2", "b1", "b2", "b3", "b4", "b5", "V", "Js", "Jf"]
    return [F(kw.get(n, 0)) for n in names]


def add(*terms):
    out = [F(0)] * DIM
    for c, v in terms:
        out = [x + c * y for x, y in zip(out, v)]
    return out


def tensor(vs):
    out = {(): F(1)}
    for v in vs:
        out = {k + (i,): c * x for k, c in out.items() for i, x in enumerate(v) if x}
    return out


def slots():
    for q, r, Z, a1, a2 in product((F(5, 6), F(11, 7)), (F(2, 3), F(9, 8)),
                                   (F(7), F(1, 3)), (F(2, 5), F(-3)), (F(4, 7), F(0))):
        beta, lam = a1 + a2 / q, a2 / (Z * q)
        if not beta:
            continue
        E1, E2, V = vec(E1=1), vec(E2=1), vec(V=1)
        Js, Jf = vec(Js=1), vec(Jf=1)
        J = add((1, Js), (1, Jf))
        e = [F(2, 5), F(-5, 7), F(1, 13), F(0), F(-1, 8)]
        e.append(q - 1 - sum(e))
        s = [F(1, 9), F(-1, 3), F(7, 8), F(0), F(2, 5)]          # P_k = s_k J_sharp - l_k J_flat
        s.append(r - 1 - sum(s))
        l = [F(3, 7), F(1, 3), F(-1, 8), F(0), F(1, 5)]
        l.append(1 - sum(l))
        b = [vec(**{f"b{k+1}": 1}) for k in range(5)]
        b.append(add((1, E1), (-1, E2), (r / Z, Js), *((-1, x) for x in b)))
        P = [add((s[k], Js), (-l[k], Jf)) for k in range(6)]
        B0 = add((a1, E1), (a2, E2), (-1, V))
        B = [add((Z, b[k]), (-1, P[k]), (-e[k] * Z, E2)) for k in range(6)]
        S = add(*((1, x) for x in B))
        R = add((q * Z, E2), (-Z, E1))
        G0, C = add((beta, E1)), [add((Z, b[k]), (-e[k] * Z, E2)) for k in range(6)]
        K0 = add((1, V), (-lam, J))
        check("gauge row", R == add((1, J), (-1, S)))
        check("calibrated row", G0 == add((1, K0), (1, B0), (lam, S)))
        check("six generators", all(C[k] == add((1, P[k]), (1, B[k])) for k in range(6)))
        w = Z / beta
        kE1 = add((w, K0))
        kE2 = add((1 / q, J), (w / q, K0))
        kb = [add((1, P[k]), (e[k], kE2)) for k in range(6)]
        check("other rows", add((Z, E2)) == add((1 / q, R), (w / q, G0)))
        check("part rows", all(add((Z, b[k])) == add((1, C[k]), (e[k] / q, R), (e[k] * w / q, G0))
                               for k in range(6)))
        check("ordered sum of the columns",
              add(*((1, x) for x in kb), (-1, kE1), (1, kE2)) == add((r, Js)))
        # The product of rows minus the product of columns: every term has a bracket.
        gens = [(G0, K0, add((1, B0), (lam, S))), (R, J, add((-1, S))), (C[1], P[1], B[1])]
        for n in (1, 2, 3):
            for word in product(range(3), repeat=n):
                total = Counter()
                for D in product((0, 1), repeat=n):
                    for k, c in tensor([gens[g][1 + x] for g, x in zip(word, D)]).items():
                        total[k] += c
                check("multilinear expansion", {k: c for k, c in total.items() if c}
                      == {k: c for k, c in tensor([gens[g][0] for g in word]).items() if c})
        # Both directions in every slot: matrix of (beta E1, R) on (Z E1, Z E2).
        m = ((beta / Z, F(0)), (F(-1), q))
        for n in (1, 2, 3):
            idx = list(product((0, 1), repeat=n))
            mat = [[prod(m[i][j] for i, j in zip(x, y)) for y in idx] for x in idx]
            check("tensor determinant", det(mat) == (beta * q / Z) ** (n * 2 ** (n - 1)))


def prod(xs):
    out = F(1)
    for x in xs:
        out *= x
    return out


def det(a):
    a, out = [list(r) for r in a], F(1)
    for i in range(len(a)):
        k = next((k for k in range(i, len(a)) if a[k][i]), None)
        if k is None:
            return F(0)
        if k != i:
            a[i], a[k], out = a[k], a[i], -out
        out *= a[i][i]
        for k in range(i + 1, len(a)):
            f = a[k][i] / a[i][i]
            a[k] = [x - f * y for x, y in zip(a[k], a[i])]
    return out


# ---------------------------------------------------------------- completion
# A finite model of the rule: slots on a cycle, one spectator, pair events with a
# close factor and a collapsed field, and a site multiplier G on final positions.
N = 4


def diff(f, i):
    out = {}
    for x in f:
        up, dn = x[:i] + ((x[i] + 1) % N,) + x[i+1:], x[:i] + ((x[i] - 1) % N,) + x[i+1:]
        out[x] = F(f[up] - f[dn], 2)
    return out


def times(g, f):
    return {x: g(x) * c for x, c in f.items()}


def fill(f, i, row):
    out = Counter()
    for x, c in f.items():
        out[x[:i] + (None,) + x[i+1:]] += row[x[i]] * c
    return out


def model(p, rows, near, G, consumed=True):
    """Completed value. rows[i] = (literal, current, lam, V) for beta E1."""
    spectator = [F(3), F(-1), F(2), F(5)]
    test = {x: F(1 + sum((k + 2) * y * y for k, y in enumerate(x)) + x[0] * x[-1], 3)
            for x in product(range(N), repeat=p + 1)}
    total = F(0)
    for labels in product("VQ", repeat=p):
        phi = test
        for i, lab in enumerate(labels):
            if lab == "Q":
                phi = diff(phi, i)
        # Slot i is consumed by the spectator, or survives with its close factor.
        for eaten in product((0, 1), repeat=p):
            if not consumed and any(e and lab == "V" for e, lab in zip(eaten, labels)):
                continue
            f = phi
            for i, e in enumerate(eaten):
                lit, cur, lam, V = rows[i]
                if e:
                    # Collapse onto the spectator, with a coefficient linear in the label.
                    # It undoes the factor removed below, as an actual splitting does.
                    vals = V if labels[i] == "V" else [-lam * c for c in cur]
                    g = Counter()
                    for x, c in f.items():
                        g[x[:i] + (None,) + x[i+1:]] += near[i][(x[i] - x[-1]) % N] * vals[x[i]] * c
                    f = g
                else:
                    f = {x: (1 - near[i][(x[i] - x[-1]) % N]) * c for x, c in f.items()}
            live = [i for i, e in enumerate(eaten) if not e]
            f = {x: prod(G[i][x[i]] for i in live) * c for x, c in f.items()}
            for i in live:
                lit, cur, lam, V = rows[i]
                if labels[i] == "V":
                    a, b = fill(f, i, lit), fill(diff(f, i), i, [lam * c for c in cur])
                    f = Counter(a)
                    f.update(b)
                else:
                    f = fill(f, i, [-lam * c for c in cur])
            total += sum(spectator[x[-1]] * c for x, c in f.items())
    return total


def direct(p, rows):
    """Columns inserted on the unsplit test."""
    spectator = [F(3), F(-1), F(2), F(5)]
    f = {x: F(1 + sum((k + 2) * y * y for k, y in enumerate(x)) + x[0] * x[-1], 3)
         for x in product(range(N), repeat=p + 1)}
    for i, (lit, cur, lam, V) in enumerate(rows):
        a, b = fill(f, i, V), fill(diff(f, i), i, [-lam * c for c in cur])
        f = Counter(a)
        f.update(b)
    return sum(spectator[x[-1]] * c for x, c in f.items())


def raw(p, rows):
    spectator = [F(3), F(-1), F(2), F(5)]
    f = {x: F(1 + sum((k + 2) * y * y for k, y in enumerate(x)) + x[0] * x[-1], 3)
         for x in product(range(N), repeat=p + 1)}
    for i, (lit, *_) in enumerate(rows):
        f = fill(f, i, lit)
    return sum(spectator[x[-1]] * c for x, c in f.items())


def completion():
    one, zero = [F(1)] * N, [F(0)] * N
    data = [([F(1), F(-2), F(3), F(1, 2)], [F(2), F(1), F(-1), F(4)], F(1, 3), [F(5), F(0), F(-2), F(1)]),
            ([F(-1), F(1, 4), F(2), F(7)], [F(0), F(3), F(1), F(-2)], F(-2, 5), [F(1), F(6), F(1), F(-3)]),
            ([F(2), F(2), F(-5), F(1)], [F(1), F(-1), F(5), F(2)], F(3, 7), [F(0), F(2), F(9), F(-1)])]
    bump = [[F(1), F(1, 2), F(0), F(1, 2)], [F(1), F(0), F(1, 5), F(0)], [F(1), F(1, 3), F(1, 7), F(2, 3)]]
    mask = [[F(1), F(0), F(1, 2), F(1)], [F(0), F(1), F(1), F(2, 3)], [F(1, 4), F(1), F(0), F(1)]]
    for p in (1, 2, 3):
        rows = data[:p]
        # No event and no incidence: exactly the literal rows.
        check("original rows without incidence", model(p, rows, [zero] * p, [one] * p) == raw(p, rows))
        # A slot touched by nothing keeps its literal row while the others are completed.
        for j in range(p):
            near = [zero if i == j else bump[i] for i in range(p)]
            G = [one if i == j else mask[i] for i in range(p)]
            for x in range(N):
                unit = [F(int(y == x)) for y in range(N)]
                changed = [(unit, zero, F(0), zero) if i == j else rows[i] for i in range(p)]
                bare = [(unit,) + rows[i][1:] if i == j else rows[i] for i in range(p)]
                check("untouched slot", model(p, changed, near, G) == model(p, bare, near, G), p, j, x)
        # Rows equal to their columns: the completed value is the product of columns.
        exact = []
        for lit, cur, lam, V in rows:
            col = []
            for y in range(N):
                unit = {(z,): F(int(z == y)) for z in range(N)}
                back = diff(unit, 0)
                col.append(V[y] - lam * sum(cur[z] * back[(z,)] for z in range(N)))
            exact.append((col, cur, lam, V))
        value = direct(p, exact)
        check("columns through the events", model(p, exact, bump[:p], [one] * p) == value, p)
        check("omitted consumed labels are seen",
              model(p, exact, bump[:p], [one] * p, consumed=False) != value, p)
        # One bracket added to a single row changes the result linearly in it.
        for j in range(p):
            vals = []
            for h in (0, 1, 2):
                ch = [((tuple(c + h * (y + 1) for y, c in enumerate(row[0]))),) + row[1:] if i == j else row
                      for i, row in enumerate(exact)]
                vals.append(model(p, ch, bump[:p], mask[:p]))
            check("linear in one bracket", vals[2] - vals[1] == vals[1] - vals[0] != 0)


# ---------------------------------------------------------------- deletion
def sign(word):
    if len(set(word)) < len(word):
        return 0
    return (-1) ** sum(i > j for k, i in enumerate(word) for j in word[k+1:])


def deletions():
    jmat = ((0, 1), (-1, 0))

    def inv(i, j):
        return (1 if i < 2 else -1) * jmat[i % 2][j % 2] if i // 2 == j // 2 else 0

    for c, s in ((1, 0), (0, 1), (F(3, 5), F(4, 5)), (F(5, 13), F(-12, 13))):
        def d(i, j):
            if i % 2 != j % 2:
                return 0
            return c * c if i // 2 == j // 2 else c * s * (1 if i < 2 else -1)

        I4 = range(4)
        dc = [[sum(d(i, h) * inv(h, j) for h in I4) for j in I4] for i in I4]
        rest = [[inv(i, j) - dc[i][j] for j in I4] for i in I4]
        mutual = [[sum(rest[i][h] * d(j, h) for h in I4) for j in I4] for i in I4]
        for i, j in product(I4, I4):
            check("mutual kernel", mutual[i][j] == sum(d(i, h) * rest[h][j] for h in I4))
            check("skew mutual kernel", mutual[i][j] == -mutual[j][i])

        def phi(word):
            if not word:
                return c * c
            if len(word) == 2 and word[0] // 2 != word[1] // 2:
                return c * s * jmat[word[0] % 2][word[1] % 2]
            return -s * s * sign(word) if len(word) == 4 else 0

        physical = ("u", "p")

        def pair(x, y):
            (a, i), (b, j) = x, y
            if a in physical and b in physical or {a, b} & set(physical) and "z" in (a, b):
                return 0
            if a in physical:
                return dc[i][j] if a == "u" else inv(i, j)
            if b in physical:
                return -pair(y, x)
            if a == b == "r":
                return inv(i, j) + 2 * (i - j)
            if a == b:
                return 0
            return inv(i, j)

        @lru_cache(None)
        def coefficient(unread, kept=()):
            if not unread:
                return phi(kept)
            x, tail = unread[0], unread[1:]
            a, i = x
            if a == "u":
                value = sum(d(i, h) * coefficient(tail, kept + (h,)) for h in I4 if d(i, h))
            elif a == "e":
                value = 0
            else:
                value = coefficient(tail, kept + (i,))
            for k, y in enumerate(tail):
                v = pair(x, y)
                if v:
                    value += (-1) ** k * v * coefficient(tail[:k] + tail[k+1:], kept)
            return value

        def kernel(i, y):
            b, j = y
            return {"r": inv(i, j), "e": dc[i][j], "z": rest[i][j],
                    "p": rest[i][j], "u": mutual[i][j]}[b]

        def delete(i, word):
            return sum((-1) ** k * kernel(i, y) * coefficient(word[:k] + word[k+1:])
                       for k, y in enumerate(word))

        rows = (("u", 1), ("r", 0), ("p", 2), ("z", 1), ("u", 3),
                ("e", 1), ("p", 0), ("r", 3), ("z", 2), ("e", 0))
        for i in I4:
            for length in range(1, 8, 2):
                for word in combinations(rows, length):
                    check("one deletion beside several equations",
                          coefficient((("u", i),) + word) == delete(i, word), c, i, word)
        # Extract two equations, in either order.
        for i, j in product(I4, I4):
            for length in (0, 2, 4, 6):
                for word in combinations(rows[1:], length):
                    full = coefficient((("u", i), ("u", j)) + word)
                    twice = mutual[i][j] * coefficient(word) - sum(
                        (-1) ** k * kernel(i, y) * delete(j, word[:k] + word[k+1:])
                        for k, y in enumerate(word))
                    check("two extracted equations", full == twice, c, i, j, word)
                    check("exchange sign", full == -coefficient((("u", j), ("u", i)) + word))
        coefficient.cache_clear()


if __name__ == "__main__":
    for test in (inputs, slots, completion, deletions):
        test()
    for key, value in sorted(COUNT.items()):
        print(f"{key}: {value}")
    print(f"PASS {sum(COUNT.values())} exact finite checks in {len(COUNT)} groups")
    print("Uniform and limiting claims require the written estimates.")
