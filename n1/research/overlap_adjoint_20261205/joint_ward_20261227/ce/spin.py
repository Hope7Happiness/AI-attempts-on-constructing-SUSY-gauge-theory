"""Independent, exact spin-adapted jet model. Standard library only. No import of Ward code."""

import ast
import hashlib
import math
from collections import Counter, defaultdict
from fractions import Fraction as Q
from functools import cache
from itertools import product, combinations_with_replacement
from pathlib import Path

if not __debug__:
    raise RuntimeError("assertions required")

HERE = Path(__file__).resolve().parent
PIN = "0d9f05203b3f9541830535dd9acb488aef6368af"
SOURCE_FILE = "check_overlap_ward_numbers_dec26.py"
BLOB = "82ae13a7e521ce9ca34fec4b87de5ffbbdc65f8a"
V = range(4)
LR = range(2)
FIELDS = "RgfTKJ"
CHG = dict(R=0, g=-2, f=2, T=0, K=1, J=-1, e=-1, E=1, z=0)
BASE = dict(R=2, g=2, f=2, T=0, K=1, J=1, e=-1, E=-1, z=-2)
MIN = dict(R=0, g=0, f=0, T=2, K=1, J=1)


def update(row, other, scale=1):
    if scale:
        for i, x in other.items():
            v = row.get(i, 0) + x * scale
            if v:
                row[i] = v
            else:
                row.pop(i, None)
    return row


def scale(row, c):
    return {k: x * c for k, x in row.items()} if c else {}


def primitive(row):
    if not row:
        return {}
    den = math.lcm(*(v.denominator for v in row.values()))
    r = {k: v.numerator * (den // v.denominator) for k, v in row.items()}
    d = math.gcd(*r.values()) * (1 if r[min(r)] > 0 else -1)
    return {k: v // d for k, v in r.items()}


class Span:
    """Small sparse, exact coordinate solve. Each retained column has a unique label."""

    def __init__(self):
        self.p = {}

    def append(self, col, label=None):
        a = dict(col)
        u = {label: 1} if label is not None else {}
        while a:
            k = max(a)
            if k not in self.p:
                c = Q(1, a[k])
                self.p[k] = (scale(a, c), scale(u, c))
                return None
            old, witness = self.p[k]
            c = -a[k]
            update(a, old, c)
            update(u, witness, c)
        return u

    def coordinates(self, col):
        a, out = dict(col), {}
        while a:
            k = max(a)
            assert k in self.p, ("not in gauge kernel", k, a[k])
            old, witness = self.p[k]
            c = a[k]
            update(a, old, -c)
            update(out, witness, c)
        return out


# A jet is (name, sorted derivative tuple, vector slot tuple, spin slot tuple).
def jet(f, d=(), v=(), s=()):
    return f, tuple(sorted(d)), tuple(sorted(v)), tuple(s)


def components(f, n=0):
    nv = 2 if f == "T" else int(f in "JKRx")
    ns = int(f in "JKeEU")
    for d, v, s in product(
        combinations_with_replacement(V, n),
        combinations_with_replacement(V, nv),
        product(LR, repeat=ns),
    ):
        yield f, d, v, s


def bits(c, side):
    f, d, v, s = c
    return tuple((a >> (1 - side)) & 1 for a in d + v) + (
        s if f in ("Je", "KEU")[side] else ()
    )


def weight(c):
    return tuple(sum(1 - 2 * b for b in bits(c, side)) for side in LR)


def eps(a, b):
    return b - a


# At most four bits of a chirality in every selected term. List the two pairings
# explicitly, and actually sum the outgoing legs against the lowering matrices.
@cache
def contractions(inp, out):
    n = len(inp) + len(out)
    assert n in (0, 2, 4)
    v = [0] * (1 + (n == 4))
    for r in product(LR, repeat=len(out)):
        x = inp + r
        c = math.prod(eps(i, j) for i, j in zip(r, out))
        if n == 4:
            v[0] += c * eps(x[0], x[1]) * eps(x[2], x[3])
            v[1] += c * eps(x[0], x[3]) * eps(x[1], x[2])
        else:
            v[0] += c if not n else c * eps(*x)
    return tuple(v)


def rule(head, coeff, include_zero=False):
    f, words = head.split("<")
    slots = [components(w[-1], len(w) - 1) for w in words.split()]
    for xs in product(*slots):
        for z in components(f):
            l, r = [
                contractions(sum((bits(x, a) for x in xs), ()), bits(z, a)) for a in LR
            ]
            t = [x * y for x, y in product(l, r)]
            value = sum(t[k] * c for k, c in coeff.items())
            if value or include_zero:
                yield xs, z, value


def read_tables():
    data = (HERE / SOURCE_FILE).read_bytes()
    assert (
        hashlib.sha256(data).hexdigest()
        == "ede50ba1c52c38d6f13bdb38b5f5747b11834b08033d4275f8460036ffc80f28"
    )
    assert hashlib.sha1(b"blob %d\0" % len(data) + data).hexdigest() == BLOB
    print("upstream", BLOB, hashlib.sha256(data).hexdigest())
    tables = {}
    for node in ast.parse(data).body:
        if isinstance(node, ast.Assign) and getattr(node.targets[0], "id", "") in (
            "SOURCE",
            "MOVE",
            "ETA",
        ):
            tables[node.targets[0].id] = ast.literal_eval(node.value)
    parsed = {}
    for name, raw in tables.items():
        parsed[name] = {}
        for line in raw.split(";"):
            head, entries = line.strip().split("|")
            assert head not in parsed[name]
            terms = [entry.split(":") for entry in entries.split()]
            parsed[name][head] = {int(k): Q(x) for k, x in terms}
            assert len(terms) == len(parsed[name][head])
    return parsed


def flat():
    ts = read_tables()
    src = ts["SOURCE"]
    selected = []
    for h in src:
        w = h.split("<")[1].split()
        assert w[0].lstrip("d") in ("e", "E")
        if len(w) == 2 and w[0] in ("e", "E"):
            selected.append(h)
    assert sorted(selected) == sorted(
        (
            "J<e R",
            "J<E g",
            "K<e f",
            "K<E R",
            "R<e dK",
            "R<E dJ",
            "f<E dK",
            "g<e dJ",
            "T<e K",
            "T<E J",
        )
    )
    assert {h for h in src if len(h.split()) == 1} == {"J<de", "K<dE"}
    for z, e in zip("JK", "eE"):
        h = z + "<d" + e
        assert list(sorted(rule(h, src[h]))) == sorted(
            ((x,), jet(z, (), x[1], x[3]), 1) for x in components(e, 1)
        )
    # Independently pin the symmetric gradient, inverse metric, mixed translation.
    for h, correct in (
        (
            "T<dx",
            {
                ((x,), jet("T", (), x[1] + x[2])): Q(1, 2) * (1 + (x[1] == x[2]))
                for x in components("x", 1)
            },
        ),
        (
            "f<x df",
            {
                ((jet("x", (), (a,)), jet("f", (3 - a,))), jet("f")): Q(sgn(a), 2)
                for a in V
            },
        ),
        (
            "x<e U",
            {
                ((jet("e", s=(a // 2,)), jet("U", s=(a % 2,))), jet("x", v=(a,))): -2
                for a in V
            },
        ),
    ):
        actual = {
            (ins, z): c
            for ins, z, c in rule(h, ts["ETA" if h == "x<e U" else "MOVE"][h])
        }
        assert actual == correct, (h, actual, correct)
    op = defaultdict(dict)
    for h in selected:
        for (t, x), z, c in rule(h, src[h]):
            q = t[3][0] + 2 * (t[0] == "E")
            update(op[q, z], {x: c})
    # The two off-diagonal outputs of h must also agree in the uncompressed table.
    for h in ("T<e K", "T<E J"):
        for (t, x), z, c in rule(h, src[h], include_zero=True):
            rev = (z[0], (), z[2][::-1], ())
            l, r = [contractions(bits(t, a) + bits(x, a), bits(rev, a)) for a in LR]
            vals = [u * v for u, v in product(l, r)]
            assert c == sum(vals[k] * coef for k, coef in src[h].items())
    print(
        "SOURCE terms",
        len(selected),
        "of",
        len(src),
        "nonzero entries",
        sum(map(len, op.values())),
    )
    return op


def sgn(a):
    return (-1) ** (a // 2 + a % 2)


def connection(factor=1):
    """Direct half partial trace of the linearized skew connection, before curling."""
    extra = defaultdict(dict)
    for side, f in enumerate("JK"):
        for x in components(f):
            a, b = x[2][0], x[3][0]
            for q, spectator in product(LR, repeat=2):
                j = 2 * b + spectator if side == 0 else 2 * spectator + b
                l = 2 * q + spectator if side == 0 else 2 * spectator + q
                k = 3 - l
                # omega[a,j,k] * G^{kl}, with G^{kl} = eps eps / 2
                dest = extra[2 * side + q, x]
                c = Q(sgn(l) * factor, 4)
                update(dest, {jet("T", (k,), (a, j)): c})
                update(dest, {jet("T", (j,), (a, k)): -c})
    return extra


def prolong(col, d):
    return {(f, tuple(sorted(p + d)), v, s): c for (f, p, v, s), c in col.items()}


def qact(op, q, col):
    ans = {}
    for (f, d, v, s), c in col.items():
        update(ans, prolong(op.get((q, (f, (), v, s)), {}), d), c)
    return ans


def tau(q, r, col):
    if q // 2 == r // 2:
        return {}
    i, j = sorted((q, r))
    a = 2 * i + j - 2
    return scale(prolong(col, (3 - a,)), -sgn(a))


def gauge(x):
    f, d, v, s = x
    if f in "JK":
        return {jet("e" if f == "J" else "E", d + v, (), s): 1}
    if f == "T":
        return dict(Counter(jet("x", d + (v[i],), (v[1 - i],)) for i in LR))
    return {}


def move(x, side, down):
    f, d, v, s = x
    mask = 2 >> side
    out = Counter()
    for i, a in enumerate(d + v):
        if bool(a & mask) != down:
            t = (d + v)[:i] + (a ^ mask,) + (d + v)[i + 1 :]
            out[jet(f, t[: len(d)], t[len(d) :], s)] += 1
    if f in ("J", "K")[side] and s[0] != down:
        out[jet(f, d, v, (int(down),))] += 1
    return dict(out)


def apply(fn, col):
    result = {}
    for x, c in col.items():
        update(result, fn(x), c)
    return result


def ladder(col, side, down):
    return apply(lambda x: move(x, side, down), col)


def jet_irreps(f, n, report):
    """HW vectors in free jets subject to gauge constraints, then full divided strings."""
    blocks = defaultdict(list)
    gspan = Span()
    for x in components(f, n):
        blocks[weight(x)].append(x)
        gspan.append(gauge(x))
    nraw = sum(map(len, blocks.values()))
    ng = len(gspan.p)
    assert nraw == len(list(components(f))) * math.comb(n + 3, 3)
    gauge_dim = (4 if f == "T" else 2 if f in "JK" else 0) * math.comb(n + 4, 3)
    assert ng == gauge_dim - (6 if f == "T" and n == 0 else 0)
    levels = []
    independent = Span()
    for (a, b), cols in sorted(blocks.items()):
        if min(a, b) < 0:
            continue
        ker = Span()
        for x in cols:
            joint = {
                (op, y): z
                for op, act in enumerate(
                    (gauge(x), move(x, 0, False), move(x, 1, False))
                )
                for y, z in act.items()
            }
            dep = ker.append(joint, x)
            if dep is None:
                continue
            basis = {(0, 0): primitive(dep)}
            for i, j in product(range(a + 1), range(b + 1)):
                if j:
                    basis[i, j] = scale(
                        ladder(basis[i, j - 1], 1, True), Q(1, b + 1 - j)
                    )
                elif i:
                    basis[i, j] = scale(
                        ladder(basis[i - 1, j], 0, True), Q(1, a + 1 - i)
                    )
                v = basis[i, j]
                assert v and all(weight(z) == (a - 2 * i, b - 2 * j) for z in v)
                assert not apply(gauge, v)
                assert independent.append(v) is None
            for (i, j), v in basis.items():
                for side, down in product(LR, (False, True)):
                    m = ((a - i, b - j) if down else (i, j))[side]
                    t = 1 if down else -1
                    dest = (i + t, j) if not side else (i, j + t)
                    assert ladder(v, side, down) == scale(basis.get(dest, {}), m)
            levels.append((a, b, basis))
    assert len(independent.p) == nraw - ng
    report.append((f, n, nraw, ng, nraw - ng, [(a, b) for a, b, _ in levels]))
    return levels


def assert_closure(op, v):
    images = [qact(op, q, v) for q in V]
    for q, r in combinations_with_replacement(V, 2):
        lhs = update(qact(op, r, images[q]), qact(op, q, images[r]))
        rhs = tau(q, r, v)
        if lhs != rhs:
            residual = update(lhs, rhs, -1)
            raise AssertionError(
                ("mixed or same chirality bracket", q, r, next(iter(residual.items())))
            )


def geometry_tests(flat_op, op, seeds):
    for f in "KJ":
        qset = (0, 1) if f == "K" else (2, 3)
        rank = Span()
        for v in seeds["T"]:
            rank.append(
                {(q, x): c for q in qset for x, c in qact(flat_op, q, v).items()}
            )
        assert len(rank.p) == 20
        print("D7", f, "stack rank", len(rank.p))
    for f in FIELDS:
        for v in seeds[f]:
            assert_closure(op, v)
    print("Q brackets on lowest jets", sum(map(len, seeds.values())), "x 10 PASS")


def combined(op, other):
    result = {k: dict(v) for k, v in op.items()}
    for k, v in other.items():
        update(result.setdefault(k, {}), v)
    return result


def build(maximum=11):
    raw = flat()
    op = combined(raw, connection())
    report, levels = [], []
    seeds = defaultdict(list)
    for w in range(maximum + 1):
        for f in FIELDS:
            if w < BASE[f] or (w - BASE[f]) % 2:
                continue
            n = (w - BASE[f]) // 2
            for a, b, rows in jet_irreps(f, n, report):
                if n == MIN[f]:
                    seeds[f].extend(rows.values())
                levels.append((f, n, a, b, rows))
    geometry_tests(raw, op, seeds)
    print("kernel dimensions", [(f, n, m) for f, n, _, _, m, _ in report])
    return levels, op, report, raw, seeds


if __name__ == "__main__":
    build()
