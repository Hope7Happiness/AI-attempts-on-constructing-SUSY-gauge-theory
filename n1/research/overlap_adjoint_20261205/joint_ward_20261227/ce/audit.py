"""Exact SU(2) x SU(2) singlet construction, CE ranks and selected-minor replay."""

import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from collections import Counter, defaultdict
from functools import cache
from itertools import product
from fractions import Fraction as Q
import hashlib
import json
import math
import resource
import spin as S

if not __debug__:
    raise RuntimeError("assertions required")


def memory():
    # ru_maxrss is bytes on macOS and KiB on Linux. Check at sector boundaries
    # and while building the two large maps, independent of allocator behavior.
    n = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
    mib = n / (2**20 if sys.platform == "darwin" else 1024)
    if mib > 240:
        raise MemoryError("audit RSS exceeds 240 MiB")
    return round(mib, 2)


def digest(data):
    return hashlib.sha256(
        json.dumps(data, sort_keys=True, separators=(",", ":")).encode()
    ).hexdigest()


def compress(col):
    g = math.gcd(*col.values())
    if g > 1:
        return {k: v // g for k, v in col.items()}, g
    return col, 1


class Minor:
    """Exact sparse elimination. Store original row/column choices and signed determinant."""

    def __init__(self):
        self.piv = {}
        self.choices = []
        self.det = Q(1)
        self.nnz = 0

    def insert(self, label, vector):
        x = vector.copy()
        factor = Q(1)
        while x:
            k = min(x)
            if k not in self.piv:
                self.det *= x[k] / factor
                self.choices.append((label, k))
                self.piv[k] = compress(x)[0]
                self.nnz += len(self.piv[k])
                return True
            col = self.piv[k]
            g = math.gcd(col[k], x[k])
            u, v = col[k] // g, x[k] // g
            x = S.update(S.scale(x, u), col, -v)
            if x:
                x, div = compress(x)
                factor *= Q(u, div)
        return False

    def record(self):
        assert self.det.denominator == 1 and self.det
        return dict(
            n=len(self.choices),
            det=str(self.det.numerator),
            columns=[c for c, r in self.choices],
            rows=[list(r) for c, r in self.choices],
        )


def check_minor(cert, vectors, prime):
    """Use the named target rows only. Eliminate in the certified order modulo p."""
    rows = list(map(tuple, cert["rows"]))
    ids = cert["columns"]
    n = cert["n"]
    assert n == len(rows) == len(set(rows)) == len(ids) == len(set(ids))
    assert int(cert["det"]) % prime, (
        "bad determinant, or choose another verification prime"
    )
    loc = {r: i for i, r in enumerate(rows)}
    piv, det = [], 1
    for k, i in enumerate(ids):
        assert 0 <= i < len(vectors)
        v = {loc[r]: c % prime for r, c in vectors[i].items() if r in loc and c % prime}
        while v and min(v) < k:
            j = min(v)
            t = v[j]
            for a, b in piv[j].items():
                b = (v.get(a, 0) - t * b) % prime
                if b:
                    v[a] = b
                else:
                    v.pop(a, None)
        assert v.get(k), ("singular minor at pivot", k)
        det = (det * v[k]) % prime
        inv = pow(v[k], -1, prime)
        piv.append({r: c * inv % prime for r, c in v.items()})
    assert det == int(cert["det"]) % prime, ("determinant mismatch", det, cert["det"])


class Model:
    def __init__(self):
        levels, op, self.jet_report, self.flat, self.seeds = S.build(maximum=13)
        self.types = []  # (field, n, highest left, highest right, first component index)
        self.type_id, self.odd, self.weights, self.charge, self.coords = (
            [],
            [],
            [],
            [],
            [],
        )
        self.moves = [[] for _ in range(4)]
        self.raw = {}
        self.span = S.Span()
        for f, n, a, b, rows in [
            ("e", 0, 1, 0, {}),
            ("E", 0, 0, 1, {}),
            ("z", 0, 1, 1, {}),
        ] + levels:
            start = len(self.odd)
            kind = len(self.types)
            self.types.append((f, n, a, b, start))
            for i, j in product(range(a + 1), range(b + 1)):
                idx = len(self.odd)
                self.type_id.append(kind)
                self.odd.append(int(f in "JKz"))
                self.charge.append(S.CHG[f])
                self.weights.append(S.BASE[f] + 2 * n)
                self.coords.append((a - 2 * i, b - 2 * j))
                for move, (dx, coeff) in enumerate(
                    ((-b - 1, i), (b + 1, a - i), (-1, j), (1, b - j))
                ):
                    self.moves[move].append(((idx + dx, coeff),) if coeff else ())
                if rows:
                    self.raw[idx] = rows[i, j]
                    assert self.span.append(rows[i, j], idx) is None
        self.D = [[] for _ in self.odd]
        assert self.type_id[:8] == [0, 0, 1, 1, 2, 2, 2, 2]
        # t_ab=(-1)^(a+b) z^(1-a,1-b).  D t_ab = lambda_a lambda_(2+b).
        for a in S.V:
            self.D[4 + a].append((a // 2, 2 + a % 2, 1))
        den = 1
        for idx, v in self.raw.items():
            if self.weights[idx] > 11:
                continue
            for g in range(8):
                col = (
                    S.qact(op, g, v)
                    if g < 4
                    else S.scale(S.prolong(v, (7 - g,)), S.sgn(g - 4))
                )
                target = self.span.coordinates(col)
                assert S.apply(self.raw.__getitem__, target) == col
                for k, c in sorted(target.items()):
                    self.D[idx].append((g, k, c))
                    den = math.lcm(den, c.denominator)
        self.den = den
        for i, r in enumerate(self.D):
            for j, (g, k, c) in enumerate(r):
                assert self.weights[g] + self.weights[k] == self.weights[i]
                assert self.charge[g] + self.charge[k] == self.charge[i]
                assert self.odd[g] ^ self.odd[k] ^ self.odd[i] == 1
                assert (
                    tuple(a + b for a, b in zip(self.coords[g], self.coords[k]))
                    == self.coords[i]
                )
                assert g < 8 and (k < 8) == (i < 8)
                r[j] = (g, k, c.numerator * (den // c.denominator))
        print(
            "model",
            len(self.types),
            "irreps",
            len(self.odd),
            "components",
            sum(map(len, self.D)),
            "D entries, common denominator",
            den,
        )

    def order(self, word, sign=1):
        """Implement exterior multiplication by insertion, rejecting repeated odd variables."""
        odd = self.odd
        seen = []
        for i in word:
            if odd[i]:
                if i in seen:
                    return (), 0
                if seen and seen[-1] > i:
                    j = len(seen)
                    while j and seen[j - 1] > i:
                        j -= 1
                        sign = -sign
                    seen.insert(j, i)
                else:
                    seen.append(i)
        return tuple(sorted(word)), sign

    def deriv(self, v, move=None, wrong=False):
        """Move the differentiated factor all the way to the front first."""
        out = {}
        table = self.D if move is None else self.moves[move]
        for word, c in v.items():
            parity = 0
            for j, k in enumerate(word):
                if table[k]:
                    rest = word[:j] + word[j + 1 :]
                    fac = -c if self.odd[k] and parity and not wrong else c
                    for row in table[k]:
                        key, sg = self.order(row[:-1] + rest, fac)
                        if sg:
                            t = out.get(key, 0) + sg * row[-1]
                            if t:
                                out[key] = t
                            else:
                                out.pop(key, None)
                parity ^= self.odd[k]
        return out

    def check(self):
        tests = 0
        for i, w in enumerate(self.weights):
            if w > 11:
                continue
            x = {(i,): 1}
            d = self.deriv(x)
            for j in range(4):
                assert self.deriv(d, j) == self.deriv(self.deriv(x, j)), (
                    "D ladder",
                    i,
                    j,
                )
            if w <= 9:
                assert not self.deriv(d), ("D square", i)
                tests += 1
        print(
            "D^2 generators",
            tests,
            "four ladder checks",
            4 * sum(w <= 11 for w in self.weights),
            "PASS",
        )

    def singlet(self, block):
        levels = [self.types[k] for k in block]
        ls = tuple(v[2] for v in levels)
        rs = tuple(v[3] for v in levels)
        offsets = [v[4] for v in levels]
        for x, y in product(brackets(ls), brackets(rs)):
            col = {}
            for (ii, u), (jj, v) in product(x.items(), y.items()):
                word = tuple(
                    h + i * (b + 1) + j for h, i, j, b in zip(offsets, ii, jj, rs)
                )
                k, c = self.order(word, u * v)
                if c:
                    col[k] = col.get(k, 0) + c
            col = {k: c for k, c in col.items() if c}
            if col:
                yield S.primitive(col)

    def sectors(self, g, w):
        # w is twice total weight. Enumerate all irreducible multiset types,
        # retaining even a zero multiplicity in the trivial representation.
        sectors = defaultdict(list)

        def visit(block, start, remain, charge):
            if not remain:
                if charge % 4 == 0:
                    sectors[len(block) - g, charge].append(block)
                return
            for k in range(start, len(self.types)):
                f, n, a, b, s = self.types[k]
                t = self.weights[s]
                if t > remain:
                    break
                if self.odd[s] and block.count(k) == (a + 1) * (b + 1):
                    continue
                visit(block + (k,), k, remain - t, charge + self.charge[s])

        for z in range(min(g, 4) + 1):
            for e in range(g - z + 1):
                E = g - z - e
                remain = w + g + z
                if remain >= 0:
                    visit((0,) * e + (1,) * E + (2,) * z, 3, remain, E - e)
        return sectors

    def char(self, block):
        types = [self.types[k] for k in block]
        factors = [
            power_char(a, b, self.odd[s], m)
            for (_, _, a, b, s), m in Counter(types).items()
        ]
        # Reverse fold avoids expanding the full last factor.
        factors.sort(key=len)
        partial = {(0, 0): 1}
        for f in factors[:-1]:
            partial = multiply(partial, f)
        last = factors[-1]
        return tuple(
            sum(c * last.get((l - a, r - b), 0) for (a, b), c in partial.items())
            for l, r in ((0, 0), (2, 0), (0, 2), (2, 2))
        )

    def describe(self, block):
        return tuple((self.types[k][0], self.types[k][1]) for k in block)


def multiply(x, y):
    answer = Counter()
    for (a, b), u in x.items():
        for (c, d), v in y.items():
            answer[a + c, b + d] += u * v
    return answer


@cache
def power_char(a, b, odd, m):
    result = [Counter() for _ in range(m + 1)]
    result[0][0, 0] = 1
    for l, r in product(range(-a, a + 1, 2), range(-b, b + 1, 2)):
        for i in range(m, 0, -1) if odd else range(1, m + 1):
            for (x, y), c in result[i - 1].items():
                result[i][x + l, y + r] += c
    return dict(result[m])


@cache
def brackets(degrees):
    """Products of [ij]=x_i*y_j-y_i*x_j over noncrossing strand diagrams."""
    if sum(degrees) % 2 or 2 * max(degrees, default=0) > sum(degrees):
        return ()

    def go(i, stack, arcs):
        if i == len(degrees):
            if not stack:
                yield arcs
            return
        a = degrees[i]
        for close in range(min(a, len(stack)) + 1):
            new = stack[: len(stack) - close] + (i,) * (a - close)
            if len(new) <= sum(degrees[i + 1 :]):
                yield from go(
                    i + 1, new, arcs + tuple((stack[-1 - h], i) for h in range(close))
                )

    ans = []
    for diagram in go(0, (), ()):
        p = {(0,) * len(degrees): 1}
        for u, v in diagram:
            q = Counter()
            for runs, c in p.items():
                q[runs[:v] + (runs[v] + 1,) + runs[v + 1 :]] += c
                q[runs[:u] + (runs[u] + 1,) + runs[u + 1 :]] -= c
            p = dict(q)
        ans.append({k: c for k, c in p.items() if c})
    return tuple(ans)


def profile(model, g, w):
    sectors = model.sectors(g, w)
    blocks = defaultdict(list)
    chars = Counter({i: 0 for i in range(4)})
    large = Counter()
    for key, items in sorted(sectors.items()):
        for b in items:
            c = model.char(b)
            dim = c[0] - c[1] - c[2] + c[3]
            assert dim >= 0
            large[model.describe(b)] += dim
            chars.update(dict(enumerate(c)))
            if dim:
                blocks[key].append((b, dim))
    print(
        "profile",
        g,
        w,
        "m00/20/02/22",
        list(chars.values()),
        "dim",
        sum(large.values()),
        "positive blocks",
        sum(m > 0 for m in large.values()),
        "irreducible multisets",
        sum(map(len, blocks.values())),
        "of",
        sum(map(len, sectors.values())),
    )
    return blocks


def vectors_digest(vectors):
    h = hashlib.sha256()
    for x in vectors:
        h.update((repr(sorted(x.items())) + "\n").encode("ascii"))
    return h.hexdigest()


def run_sector(model, g, w, sector, parts, p):
    nr = sum(dim for _, dim in parts)
    all_images = []
    domain = []
    rank = Minor()
    for block, dim in sorted(parts):
        domain_rank = Minor()
        for col in model.singlet(block):
            if not domain_rank.insert(len(domain), col):
                continue
            for j in range(4):
                assert not model.deriv(col, j), ("not invariant", block, j)
            assert all(tuple(model.type_id[k] for k in word) == block for word in col)
            assert all(
                len(word) == g + sector[0] and sum(k < 8 for k in word) == g
                for word in col
            )
            assert all(sum(model.charge[k] for k in word) == sector[1] for word in col)
            assert all(sum(model.weights[k] for k in word) == w for word in col)
            domain.append(col)
            image = model.deriv(col)
            all_images.append(image)
            rank.insert(len(all_images) - 1, image)
            if len(domain) % 16 == 0:
                memory()
            if len(domain_rank.piv) == dim:
                break
        assert len(domain_rank.piv) == dim, (
            "deficient singlets",
            block,
            dim,
            len(domain_rank.piv),
        )
    assert len(domain) == nr
    inv = dict(
        count=nr, source=vectors_digest(domain), image=vectors_digest(all_images)
    )
    rec = rank.record()
    check_minor(rec, all_images, p)
    print(
        "sector",
        g,
        w,
        sector,
        nr,
        "rank",
        rec["n"],
        "nnz",
        sum(map(len, all_images)),
        "stored",
        rank.nnz,
    )
    # Include the input polynomials of the chosen minor. Each pair is coefficient
    # followed by the component indices of its canonical monomial.
    rec["vectors"] = [
        [[c, *word] for word, c in sorted(domain[j].items())] for j in rec["columns"]
    ]
    memory()
    return dict(**inv, minor=rec)


def check_pair(left, right):
    for sector in set(left) | set(right):
        dim = right.get(sector, {}).get("count", 0)
        incoming = left[sector]["minor"]["n"] if sector in left else 0
        outgoing = right[sector]["minor"]["n"] if sector in right else 0
        assert dim == incoming + outgoing, (
            "cohomology gap",
            sector,
            dim,
            incoming,
            outgoing,
        )
    return (
        sum(r["count"] for r in right.values()),
        sum(r["minor"]["n"] for r in left.values()),
        sum(r["minor"]["n"] for r in right.values()),
    )


def compare(results):
    records = {
        (2, -4): (0, 0, 0),
        (2, -2): (0, 0, 0),
        (2, 0): (7, 1, 6),
        (5, -4): (1, 1, 0),
        (5, -2): (40, 13, 27),
        (5, 0): (1483, 350, 1133),
    }
    assert records == results, ("rank table differs", records, results)


def audit(model, p=1000000007):
    sectors = {}
    results = {}
    data = dict(
        prime=p,
        denominator=model.den,
        jets=model.jet_report,
        spin=model.types,
        D=digest(model.D),
        pin=S.PIN,
        blob=S.BLOB,
        sectors=sectors,
    )
    for w in (-8, -4, 0):
        for n in (2, 5):
            maps = []
            for g in (n - 1, n):
                pieces = {}
                for sector, part in profile(model, g, w).items():
                    name = "/".join(map(str, (w, g, *sector)))
                    pieces[sector] = sectors[name] = run_sector(
                        model, g, w, sector, part, p
                    )
                maps.append(pieces)
            results[n, w // 2] = check_pair(*maps)
            print(
                "PASS H",
                n,
                "total weight",
                w // 2,
                "(middle, in, out)",
                results[n, w // 2],
            )
    compare(results)
    return data, results


if __name__ == "__main__":
    if sys.argv[1:] not in ([], ["--write"]):
        raise SystemExit("usage: audit.py [--write]")
    model = Model()
    model.check()
    cert, res = audit(model)
    path = HERE / "minors.json"
    if sys.argv[1:]:
        path.write_text(json.dumps(cert, sort_keys=True, separators=(",", ":")) + "\n")
    else:
        assert digest(json.loads(path.read_text())) == digest(cert)
    print("PASS cert", digest(cert), "peak MiB", memory())
