"""Exact off-shell Ward certificate. Python 3.10+, standard library only.

Default input: the parent directory of this file. Pass --inputs DIR for a
separate packet directory, or --repo DIR to read both frozen commits by
git show. Hash raw bytes before reading any literals. No upstream imports.
"""

import argparse
import ast
import hashlib
import subprocess
from collections import Counter, defaultdict
from fractions import Fraction
from functools import cache
from itertools import product, combinations, combinations_with_replacement
from math import prod
from pathlib import Path

if not __debug__:
    raise SystemExit("Assertions must be enabled")

PINS = ("0d9f05203b3f9541830535dd9acb488aef6368af", "fd51be19139e4eccc88401304d7f292a406dc87c")
PREFIX = "n1/research/overlap_adjoint_20261205/"
INPUTS = {
    "check_overlap_composite_step_dec25.py": (
        "dbe45d0dd4689ae87671a1e8bace75bbcf35d9af",
        "f0cd02e6ee3696170d10ca3f369fdef7a1364adb0ea6d36ed19449a6dea7506f",
    ),
    "check_overlap_supercurrent_separated_dec25.py": (
        "49b5dd85ddab5db96bb39e9ac26893273e5dd09f",
        "f0af4755166efc563e48a5fecd866afe3507765b60e40dc4cd2a5006b4c5cad0",
    ),
    "check_overlap_supercharge_action_dec25.py": (
        "c90784960b6ef8f9d14e4511a67e3376ad761406",
        "27ab17c23b5942409ca77e8d41b758a3920a72b1ce2da7589766c1aeb9514187",
    ),
    "check_overlap_coinciding_ward_dec25.py": (
        "677cf2778f76c1a24f72579bbf73633a2ebf857e",
        "a8857078c4735f3f9f9f9fad300b2c3c60db586af8ac9d021b64ce2efc80c46f",
    ),
    "check_overlap_current_contacts_dec26.py": (
        "77668d2fc0d20de09f185238dfedf327be0d7ed1",
        "68ab0de3ba33e5db318eca60a6aeb27121751a0c8e64c7a7d813b1c74e1a9bf4",
    ),
    "check_overlap_ward_numbers_dec26.py": (
        "82ae13a7e521ce9ca34fec4b87de5ffbbdc65f8a",
        "ede50ba1c52c38d6f13bdb38b5f5747b11834b08033d4275f8460036ffc80f28",
    ),
    "overlap_supercharge_algebra_dec25.md": (
        "5d6e73239bb2937d3225e85794f27910c7446791",
        "6fa90384af83a1f9fee9765af7558dc8060ccc8e361189922b80311e7ab629fe",
    ),
    "overlap_current_contacts_dec26.md": (
        "45912f1080e1fef6680f00a638a5fa509117777d",
        "9ea8857754e24f721864fcac34e00793a1469d5f44e1856514b01bef5518985f",
    ),
    "overlap_coinciding_ward_dec25.md": (
        "f8ccf51ae90be2654efbbb4f0c8cd2cd20f25d74",
        "99c37a5baf2c75e5106c65c5a54cd7a496ccda314f38a042303c70636be060b3",
    ),
    "overlap_ward_numbers_dec26.md": (
        "104952de812bf6e26c15c6c6e9cc9f2222f0ff49",
        "9eaff0481187fa974b700b5c1d70008341ccbeac4b34101c7218fb9219d971eb",
    ),
    "overlap_schedule_pair_contact_dec27.md": (
        "4dbf7a9d6d18680eb6120b44600230a80212d871",
        "35b0df123894e8c1fd579fe7e00d9e97e6008998052047787c935b52bc01949c",
    ),
    "overlap_energy_bounds_dec25.md": (
        "e5ce1550d18b6510a95680b5c2920a2690c8e831",
        "c16b81d218f8bceb5724ab0c37315902b5e97669cceaf27fead585b1ae7f9da0",
    ),
    "overlap_physical_charges_dec25.md": (
        "3748d6370edb846beba2f360eb611057151418b2",
        "c84c7b13baef61fa89b9931d2a0aa938e649becf9c8c8c02ae3d04a6d863b874",
    ),
    "overlap_schedule_reflection_dec26.md": (
        "beb174559c379ad9e4ffc9b8e89671e49aeee1ba",
        "eb680e4ed941a467cfad8f04233c7b84506edbf42c1a25ab9187d7e33e2981a0",
    ),
    "overlap_dimension_four_inverse_dec27.md": (
        "61e94acd67b5cf80edba0475679ed38182c2cc8e",
        "63d87ebbb22c68f52cf413dee98f3fa277e707b3bd402b3b4e63c3a05eb04c41",
    ),
    "overlap_stress_generators_dec26.md": (
        "fab02bb6850cad013f7e8b148a10a9d72a59de5b",
        "7a6154a997764e615601948cacdfe7a815197b5d55d9482f3489d5e9ef111999",
    ),
    "overlap_schedule_older_fields_dec26.md": (
        "9619a59c52f07cfea9d24405b46bfa1a675e0575",
        "fc1802c5649aa1b08ace919ed2536a2b850863f0c404539c59e7b190e0b4be73",
    ),
    "overlap_schedule_operators_dec26.md": (
        "5fdc4007b02847b5bae766d53876d553a19fee4e",
        "55eb7857f4d2279b2552abed9d990d2140e11d3b4700a921705fa2a9c7280028",
    ),
    "overlap_dimension_four_stress_dec27.md": (
        "394760428ddbeb1081768dadd0f44ae3843ed453",
        "45c910aa98265a899574726beb6bb3869ba6001e83b6aa1f4fa386ac1dc4fb90",
    ),
    "overlap_physical_current_normalization_dec26.md": (
        "fde0603d4a872a79d59330396ea202445539385f",
        "302f694ea5754992213e833695820b81d1d7e493fe383c413ae17ea70566feba",
    ),
}


def read_inputs():
    parser = argparse.ArgumentParser(description=__doc__)
    group = parser.add_mutually_exclusive_group()
    group.add_argument("--repo", type=Path)
    group.add_argument("--inputs", type=Path, default=Path(__file__).resolve().parents[1])
    parser.add_argument(
        "--check-inputs", action="store_true", help="verify fixed files and stop before the algebra"
    )
    args = parser.parse_args()
    files = {}
    for name, (blob, sha) in INPUTS.items():
        if args.repo:
            data = [
                subprocess.check_output(
                    ["git", "-C", str(args.repo), "show", pin + ":" + PREFIX + name]
                )
                for pin in PINS
            ]
            assert data[0] == data[1], name
            raw = data[0]
        else:
            raw = (args.inputs / name).read_bytes()
        assert hashlib.sha1(b"blob %d\0" % len(raw) + raw).hexdigest() == blob, name
        assert hashlib.sha256(raw).hexdigest() == sha, name
        files[name] = raw
    print("PASS", len(files), "packet files, Git blob IDs and SHA-256")
    if args.check_inputs:
        raise SystemExit(0)
    return files


def values(files, stem):
    tree = ast.parse(files["check_overlap_" + stem + ".py"])
    return {
        node.targets[0].id: node.value
        for node in tree.body
        if isinstance(node, ast.Assign)
        and len(node.targets) == 1
        and isinstance(node.targets[0], ast.Name)
    }


def read_tables(files):
    ward = values(files, "ward_numbers_dec26")
    contact = values(files, "current_contacts_dec26")
    assert ast.literal_eval(contact["A"]) == ast.literal_eval(contact["ORIENT"]) == 1
    return {name: ast.literal_eval(ward[name]) for name in ("SOURCE", "MOVE", "ETA")}


def read_pauli(files):
    # In the pinned checker these entries are 0, +/-1 or +/-i. Whitelist
    # literal syntax and reconstruct integer components, even for 1j.
    step = values(files, "composite_step_dec25")
    assert ast.literal_eval(step["CHIR"].func.value.args[0]) == [1, 1, -1, -1]
    action = values(files, "supercharge_action_dec25")
    assert ast.unparse(action["CHARGE"]) == "GAMMA[3] @ GAMMA[1]"
    allowed = {"0": Q(0), "1": Q(1), "-1": Q(-1), "1j": IM, "-1j": -IM}
    return tuple(
        tuple(tuple(allowed[ast.unparse(v)] for v in row.elts) for row in array.args[0].elts)
        for array in step["SIGMA"].elts
    )


class Q:
    """Gaussian rational. Integers stay integers unless scaled by a fraction."""

    __slots__ = ("r", "i")

    def __init__(self, r=0, i=0):
        assert isinstance(r, (int, Fraction)) and isinstance(i, (int, Fraction))
        self.r, self.i = r, i

    def __bool__(self):
        return bool(self.r or self.i)

    def __eq__(self, z):
        if isinstance(z, Q):
            return self.r == z.r and self.i == z.i
        return self.r == z and self.i == 0

    def __repr__(self):
        return str(self.r) if not self.i else f"({self.r},{self.i}i)"

    def __add__(self, z):
        if isinstance(z, Q):
            return Q(self.r + z.r, self.i + z.i)
        return Q(self.r + z, self.i)

    __radd__ = __add__

    def __neg__(self):
        return Q(-self.r, -self.i)

    def __sub__(self, z):
        return self + (-z)

    def __rsub__(self, z):
        return z + (-self)

    def __mul__(self, z):
        if isinstance(z, Q):
            return Q(self.r * z.r - self.i * z.i, self.i * z.r + self.r * z.i)
        return Q(self.r * z, self.i * z)

    __rmul__ = __mul__

    def conjugate(self):
        return Q(self.r, -self.i)

    def __truediv__(self, n):
        assert isinstance(n, int)
        return self * Fraction(1, n)


X = range(4)
A = range(2)
ZERO = Q(0)
ONE = Q(1)
IM = Q(0, 1)
H = ONE / 2


def kr(a, b):
    return int(a == b)


@cache
def lev(*indices):
    if len(set(indices)) < len(indices):
        return 0
    return (-1) ** sum(i > j for i, j in combinations(indices, 2))


# Independent Cartesian realization.  gamma_3 has off-diagonal blocks 1.
# t^mu as listed, no imported basis or conversion.
V = (
    ((IM, ZERO), (ZERO, -IM)),
    ((ONE, ZERO), (ZERO, ONE)),
    ((ZERO, -IM), (-IM, ZERO)),
    ((ZERO, ONE), (-ONE, ZERO)),
)


@cache
def eps(s, i, j):
    return (2 * s - 1) * (j - i)


@cache
def gam(s, m, i, j):
    if m == 3:
        return ONE * kr(i, j)
    # Entries read from the pinned SIGMA arrays.
    pauli = PAULI[m][i][j]
    return (2 * s - 1) * IM * pauli


@cache
def S(s, m, n, i, j):
    return sum(
        (gam(s, m, i, k) * gam(1 - s, n, k, j) - gam(s, n, i, k) * gam(1 - s, m, k, j)) / 4 for k in A
    )


def t(s, m, i, j):
    return V[m][j][i] if s else V[m][i][j]


def inv(s, m, i, j):
    z = t(s, m, i, j)
    return z.conjugate() / 2


def basis_checks():
    for s, m, i, j in product(A, X, A, A):
        assert t(s, m, i, j) == sum(gam(s, m, i, k) * eps(1 - s, k, j) for k in A)
    # Original vector/covector conversion, including the metric pairing.
    for m, i, j in product(X, A, A):
        assert inv(0, m, i, j) == (1 - 2 * i) * (1 - 2 * j) * t(0, m, 1 - i, 1 - j) / 2
    for i, j in product(X, X):
        assert sum(inv(0, m, *divmod(i, 2)) * t(0, m, *divmod(j, 2)) for m in X) == kr(i, j)
    for s, m, n in product(A, X, X):
        assert sum(t(s, m, a, b) * inv(s, n, a, b) for a, b in product(A, A)) == ONE * kr(m, n)


# Exterior algebra. Generator order is first test, second test, J, K, ...

order = "eEuUJKRfgTvx"


def key(y):
    return (order.index(y[0]), y[1], y[2])


def plus(d, w, z):
    if z:
        z = d.get(w, ZERO) + z
        if z:
            d[w] = z
        else:
            d.pop(w, None)


def ordered(d, w, z):
    if not z:
        return
    odds = tuple(key(y) for y in w if y[0] in "eEuUJK")
    if len(set(odds)) < len(odds):
        return
    plus(d, tuple(sorted(w, key=key)), z * lev(*odds))


def put(d, z, *args):
    if not z or any(not p for p in args):
        return
    for group in product(*(p.items() for p in args)):
        w = ()
        for m, x in group:
            w += m
        val = z
        for _, x in group:
            val = val * x
        ordered(d, w, val)


def add(*args):
    d = {}
    for p in args:
        for w, z in p.items():
            plus(d, w, z)
    return d


def mul(*args):
    d = {}
    put(d, ONE, *args)
    return d


def scale(z, p):
    return {w: z * x for w, x in p.items()} if z else {}


def atom(f, *i):
    return {((f, i, ()),): ONE}


def diff(p, k):
    v = {}
    for m, z in p.items():
        for r, (f, i, d) in enumerate(m):
            ordered(v, m[:r] + ((f, i, tuple(sorted(d + (k,)))),) + m[r + 1 :], z)
    return v


def sub(p, fn):
    d = {}
    for m, z in p.items():
        put(d, z, *(fn(f, i, a) for f, i, a in m))
    return d


def count(rows):
    return sum(len(p) for p in rows.values())


def vector(name):
    return {i: atom(name, i) for i in X}


def current(name):
    return {(i, a): atom(name, i, a) for i, a in product(X, A)}


def spin(name):
    return {a: atom(name, a) for a in A}


def tensor(name):
    return {(i, j): atom(name, *sorted((i, j))) for i, j in product(X, X)}


def compare(name, u, v):
    diffset = {
        (k, w): z - v.get(k, {}).get(w, ZERO)
        for k, p in u.items()
        for w, z in p.items()
        if z != v.get(k, {}).get(w, ZERO)
    }
    diffset.update({(k, w): -z for k, p in v.items() for w, z in p.items() if w not in u.get(k, {})})
    assert u.keys() == v.keys(), name
    if diffset:
        raise AssertionError((name, len(diffset), list(diffset.items())[:3]))
    print("PASS", name, count(u), flush=True)


# A (17),(33), U (2), coinciding (18).  Letters m,n,r,l are vectors.
@cache
def trace(s, x, ell, b):
    return (t(s, ell, 0, x) * kr(b, 1) - t(s, ell, 1, x) * kr(b, 0)) / (2 * eps(s, 1, 0))


@cache
def qR(s, a, m, ell, b):
    # qR = +/- (J - 4/3 J_antisym) = +/- (J/3 + 2/3 J_swapped).
    return (1 - 2 * s) * (
        ONE * kr(ell, m) * kr(b, a) / 3 + sum(2 * inv(s, m, b, y) * t(s, ell, a, y) / 3 for y in A)
    )


@cache
def qJ(s, a, m, b, k):
    return sum(
        2 * inv(s, m, x, y) * (eps(s, b, x) * t(s, k, a, y) + eps(s, a, x) * t(s, k, b, y)) / 3
        for x, y in product(A, A)
    )


@cache
def turn(s, r, n, m, a, ell, b):
    return (
        S(s, r, n, a, b) * kr(m, ell) + ONE * kr(a, b) * (kr(r, m) * kr(n, ell) - kr(n, m) * kr(r, ell))
    ) / 2


@cache
def G(s, r, n, k, a, ell, b):
    return -(S(s, r, k, a, b) * kr(n, ell) + S(s, n, k, a, b) * kr(r, ell)) / 2


@cache
def ct(s, k, r, n, a, ell, b):
    x = turn(s, r, n, k, a, ell, b) + ONE * kr(a, b) * (kr(k, n) * kr(r, ell) - kr(r, n) * kr(k, ell))
    return (
        x
        + (
            S(s, k, r, a, b) * kr(n, ell)
            + S(s, n, r, a, b) * kr(k, ell)
            - S(s, n, k, a, b) * kr(r, ell)
        )
        / 2
    )


@cache
def edge(s, m, r, k, ell):
    return (
        ONE
        * ((2 * s - 1) * 2 * (kr(k, r) * kr(m, ell) - kr(m, r) * kr(k, ell)) + lev(m, r, k, ell))
        / 4
    )


@cache
def circ(s, a, b, m, n, ell):
    return (t(s, m, a, b) * kr(n, ell) - t(s, n, a, b) * kr(m, ell)) / 2


# C_s on the opposite current, where U (3) uses P on the entire product.
def one(s, e, K, orientation=1):
    R = {i: {} for i in X}
    T = {(m, n): {} for m, n in product(X, X)}
    for a, m, b in product(A, X, A):
        w = mul(e[a], K[m, b])
        for n in X:
            z = t(s, n, a, b)
            if not z:
                continue
            put(T[m, n], -z / 2, w)
            put(T[n, m], -z / 2, w)
            for k, ell in product(X, X):
                u = edge(s, m, n, k, ell) + (orientation - 1) * ONE * lev(m, n, k, ell) / 4
                if u:
                    put(R[ell], z * u, diff(w, k))
        for k, ell in product(X, X):
            z = circ(s, a, b, m, k, ell) * (1 - 2 * s)
            if z:
                put(R[ell], -z, diff(e[a], k), K[m, b])
    return R, T


# U (12) with divided power for the two repeated currents.
@cache
def equal2(s, a, n, b, ell, d, m, o):
    y = 1 - s
    return sum(
        t(s, r, a, d)
        * (ct(y, n, ell, r, b, m, o) + sum(edge(s, ell, r, n, k) * qR(y, b, k, m, o) for k in X))
        - t(s, r, a, b) * turn(y, n, r, ell, d, m, o)
        for r in X
    )


@cache
def mixed2(s, a, n, b, ell, d, m, o):
    out = (t(s, ell, a, d) * kr(b, o) + t(s, ell, b, d) * kr(a, o)) * kr(n, m) / 4
    out += sum((1 - 2 * s) * circ(s, b, d, ell, n, k) * qR(s, a, k, m, o) for k in X)
    return out + sum(
        t(s, r, a, d) * (ct(s, n, ell, r, b, m, o) - G(s, ell, r, n, b, m, o))
        - t(s, r, b, d)
        * (G(s, ell, r, n, a, m, o) + sum(edge(s, ell, r, n, k) * qR(s, a, k, m, o) for k in X))
        for r in X
    )


def equalC(s, e, K):
    out = {i: {} for i in K}
    for a, (n, b), (ell, d), (m, o) in product(A, K, K, K):
        v = equal2(s, a, n, b, ell, d, m, o)
        assert not (v + equal2(s, a, ell, d, n, b, m, o))
        put(out[m, o], -v / 2, e[a], K[n, b], K[ell, d])
    return out


def mixedC(s, e, J, K):
    out = {i: {} for i in J}
    for a, (n, b), (ell, d), (m, o) in product(A, J, K, J):
        put(out[m, o], -mixed2(s, a, n, b, ell, d, m, o), e[a], J[n, b], K[ell, d])
    return out


# U (13). The signs include odd fields when stripping their odd coefficients.
def RC(s, e, K, R):
    out = {i: {} for i in X}
    for a, (n, b), ell, m in product(A, K, X, X):
        z = (
            t(s, ell, a, b) * kr(n, m) / 2
            + (t(s, n, a, b) * kr(ell, m) - t(s, m, a, b) * kr(n, ell)) / 3
        )
        z += sum((2 * s - 1) * lev(n, ell, m, r) * t(s, r, a, b) / 6 for r in X)
        put(out[m], -z, e[a], K[n, b], R[ell])
    return out


def scalarC(s, e, J, f):
    out = {i: {} for i in X}
    for a, (n, b), m in product(A, J, X):
        z = ONE * 3 * kr(n, m) * eps(s, a, b) / 4 + sum(S(s, n, m, a, c) * eps(s, c, b) / 2 for c in A)
        put(out[m], (2 * s - 1) * z, e[a], J[n, b], f)
    return out


# The physical one-label, two-label and shift terms on all nonmetric matter.
def source12(orientation=1):
    out = defaultdict(dict)
    for s in A:
        e = spin("eE"[s])
        own, opp = "JK"[s], "KJ"[s]
        J, K = current(own), current(opp)
        R = vector("R")
        for a, (ell, b) in product(A, J):
            if a == b:
                put(out[own, (ell, b)], ONE, diff(e[a], ell))
            put(out[opp, (ell, b)], -trace(1 - s, a, ell, b), e[a], atom("fg"[s]))
            for m in X:
                put(out[own, (ell, b)], -qR(s, a, m, ell, b), e[a], R[m])
                put(out["gf"[s], ()], -qJ(s, a, ell, b, m), diff(mul(e[a], J[ell, b]), m))
        r, h = one(s, e, K, orientation)
        for i, j in combinations_with_replacement(X, 2):
            put(out["T", (i, j)], -ONE, h[i, j])
        for n in X:
            put(out["R", (n,)], -ONE, r[n])
        for name, contact in ((opp, equalC(s, e, K)), (own, mixedC(s, e, J, K))):
            for i, p in contact.items():
                put(out[name, i], -ONE, p)
        for d in (scalarC(s, e, J, atom("fg"[s])), RC(s, e, K, R)):
            for i, p in d.items():
                put(out["R", (i,)], -ONE, p)
    return dict(out)


# The independent comparison is in Cartesian variables, including the output.
def inverse_image(f, k):
    if f in "fg":
        yield (), ONE
    if f in "eE":
        for a in A:
            yield (a,), ONE * eps(int(f == "E"), a, k[0])
    if f in "JK":
        for m, a in product(X, A):
            yield (m, a), inv(0, m, *divmod(k[0], 2)) * eps(int(f == "K"), a, k[1])
    if f in "Rx":
        for m in X:
            yield (m,), inv(0, m, *divmod(k[0], 2))
    if f == "T":
        a, b = k
        for m, n in combinations_with_replacement(X, 2):
            z = inv(0, m, *divmod(a, 2)) * inv(0, n, *divmod(b, 2))
            if a != b:
                z += inv(0, m, *divmod(b, 2)) * inv(0, n, *divmod(a, 2))
            yield (m, n), z


def degree(p, n):
    return {k: {m: z for m, z in row.items() if len(m) == n + 1} for k, row in p.items()}


# U (8), original Cartesian derivatives. We only need the R component.
# Since h=K(v), invert d2v -> dh and use the symmetric splitting on dv.
# Substituting h=K(v) back tests all components, including skew and zeroth v.
def restrict_h(p, T):
    def substitute(f, i, d):
        if f != "v":
            return {((f, i, d),): ONE}
        (n,) = i
        if not d:
            return {}
        if len(d) == 1:
            return T[d[0], n]
        r, ell = d
        return add(diff(T[ell, n], r), diff(T[r, n], ell), scale(-ONE, diff(T[r, ell], n)))

    return sub(p, substitute)


def inject_h(p, T):
    def substitute(f, i, d):
        if f != "T":
            return {((f, i, d),): ONE}
        a = T[i]
        for k in d:
            a = diff(a, k)
        return a

    return sub(p, substitute)


def Kof(v):
    return {(r, ell): scale(H, add(diff(v[ell], r), diff(v[r], ell))) for r, ell in product(X, X)}


def move(v, B, s=None, spin_sign=1):
    # C_v from U (3) on a vector or on a vector-spinor.
    out = {i: {} for i in B}
    for k in B:
        for n in X:
            put(out[k], -ONE, diff(mul(v[n], B[k]), n))
    for p, n, k, ell in product(X, X, B, B):
        z = (
            ONE * (kr(p, k) * kr(n, ell) - kr(n, k) * kr(p, ell)) / 2
            if s is None
            else turn(s, p, n, *k, *ell)
        )
        if z:
            put(out[ell], z * spin_sign, diff(v[n], p), B[k])
    return out


def spin_v(v, e, s):
    d = {a: {} for a in A}
    for a, n in product(A, X):
        put(d[a], ONE, v[n], diff(e[a], n))
        for b, m in product(A, X):
            put(d[a], -S(s, m, n, b, a) / 2, diff(v[n], m), e[b])
    return d


@cache
def mixed_hK(s):
    v = vector("v")
    e = spin("eE"[s])
    K = current("KJ"[s])
    a = move(v, one(s, e, K)[0])
    b = one(s, e, move(v, K, 1 - s))[0]
    c = one(s, spin_v(v, e, s), K)[0]
    rhs = {k: add(b[k], scale(-ONE, a[k]), scale(-ONE, c[k])) for k in X}
    sol = {k: restrict_h(w, tensor("T")) for k, w in rhs.items()}
    compare(
        "U (8) stress and current, R output, side " + str(s),
        {k: inject_h(w, Kof(v)) for k, w in sol.items()},
        rhs,
    )
    return sol


def rename(p, s):
    m = "eE"[s]
    n = "uU"[s]
    return sub(p, lambda f, i, d: {(({m: n, n: m}.get(f, f), i, d),): ONE})


def same_eta(s, e, u, K):
    out = {a: {} for a in A}
    for a, b, (m, c) in product(A, A, K):
        z = t(s, m, a, c) / 4
        put(out[b], z, e[a], K[m, c], u[b])
        put(out[b], -z, u[a], K[m, c], e[b])
    return out


def source3():
    # U (5) for j_1 and j_2 of the same chirality and K,K opposite.
    # At K^2/2, the two singleton subsets combine, the full subset has
    # factor 1/2 included in equalC, and both eta terms combine.
    out = defaultdict(dict)
    for s in A:
        e = spin("eE"[s])
        u = spin("uU"[s])
        K = current("KJ"[s])
        rh, h = one(s, e, K)
        hK = mixed_hK(s)
        x = {k: inject_h(rename(w, s), h) for k, w in hK.items()}
        y = RC(s, u, K, rh)
        z = one(s, u, equalC(s, e, K))[0]
        eta = one(s, same_eta(s, e, u, K), K)[0]
        # Coefficient of du in U (5) with the two last terms suppressed.
        # The physical source law has the additional minus on that contact.
        order12 = {k: add(x[k], y[k], z[k]) for k in X}
        for k, w in order12.items():
            full = add(w, scale(-ONE, rename(w, s)), eta[k])

            def take(f, i, d):
                if f != "uU"[s]:
                    return {((f, i, d),): ONE}
                if not d:
                    return {}
                (axis,) = d
                return atom("JK"[s], axis, i[0])

            put(out["R", (k,)], ONE, sub(full, take))
    return dict(out)


# Contact with a metric at j=0, including derivative on the complete product.
def metric_shift(s):
    e = spin("eE"[s])
    T = tensor("T")
    U = {(m, b): {} for m, b in product(X, A)}
    M = {i: {} for i in U}
    for (m, b), k in product(U, X):
        put(M[m, b], ONE, T[k, k], diff(e[b], m))
        put(M[m, b], -ONE, T[m, k], diff(e[b], k))
        for a, r in product(A, X):
            put(M[m, b], -S(s, r, k, a, b), e[a], diff(T[r, m], k))
            for n in X:
                z = G(s, r, n, k, a, m, b)
                if z:
                    put(U[m, b], z, diff(mul(e[a], T[r, n]), k))
                z = ct(s, k, r, n, a, m, b)
                if z:
                    put(U[m, b], -z, diff(e[a], k), T[r, n])
    compare("U (3), coinciding (18) vs M3 linear h, side " + str(s), U, M)
    return U


def hessian(s, r, U):
    # Y_t differentiated along Y_s. Only the derivative of the first
    # metric contact with no matter can have a second metric derivative.
    u = spin("uU"[r])
    raw = defaultdict(dict)
    if s == r:
        for a, (m, b), k in product(A, U, X):
            z = qJ(s, a, m, b, k)
            if z:
                put(raw["gf"[r], ()], -z, diff(mul(u[a], U[m, b]), k))
    else:
        for a, (m, b), k, ell in product(A, U, X, X):
            z = sum(-t(r, n, a, b) * edge(r, m, n, k, ell) for n in X)
            if z:
                put(raw["R", (ell,)], z, diff(mul(u[a], U[m, b]), k))
    return {
        k: {m: z for m, z in p.items() if any(f == "T" and len(d) == 2 for f, _, d in m)}
        for k, p in raw.items()
    }


def swap_params(p):
    rename = dict(e="u", E="U", u="e", U="E")
    return sub(p, lambda f, i, d: {((rename.get(f, f), i, d),): ONE})


def parameters():
    out = defaultdict(dict)
    for s in A:
        e, u, K = spin("eE"[s]), spin("uU"[s]), current("KJ"[s])
        for i, v in same_eta(s, e, u, K).items():
            put(out["eE"[s], (i,)], ONE, v)
    e, u, J, K = spin("e"), spin("U"), current("J"), current("K")
    # Uc (4),(6) are printed for U,e. Negate the bracket for e,U and
    # keep the original Grassmann order inside each term. ETA.x is -c.
    for a, b, m in product(A, A, X):
        put(out["x", (m,)], -t(0, m, a, b), u[b], e[a])
        for c in A:
            put(out["e", (c,)], -t(0, m, a, b) / 2, u[b], e[a], J[m, c])
            put(out["E", (c,)], -t(0, m, a, b) / 2, u[b], e[a], K[m, c])
            put(out["e", (a,)], t(0, m, c, b) / 4, u[b], J[m, c], e[a])
            put(out["E", (b,)], -t(0, m, a, c) / 4, e[a], K[m, c], u[b])
    return dict(out)


# A separate reader of the pinned literal. Generate non-crossing matchings
# from all balanced words and sort by the partner of each successive bit.
@cache
def matches(n):
    out = []
    for opens in combinations(range(n), n // 2):
        stack = []
        perm = [None] * n
        for k in range(n):
            if k in opens:
                stack.append(k)
            elif stack:
                j = stack.pop()
                perm[j] = k
                perm[k] = j
            else:
                break
        else:
            assert not stack
            out.append(tuple(perm))
    return sorted(out)


@cache
def endfactor(data, out):
    bits = data + tuple(1 - i for i in out)
    good = {}
    for idx, perm in enumerate(matches(len(bits))):
        z = (-1) ** out.count(0)
        for a, b in enumerate(perm):
            if a < b:
                z *= bits[b] - bits[a]
        if z:
            good[idx] = z
    return good


@cache
def comps(f):
    if f in "fg":
        return [()]
    if f in "eEuU":
        return [(a,) for a in A]
    if f in "Rx":
        return [(m,) for m in X]
    if f in "JK":
        return list(product(X, A))
    if f == "T":
        return list(product(X, X))
    raise ValueError(f)


@cache
def axes(f, i, d):
    a = tuple(j // 2 for j in d)
    b = tuple(j % 2 for j in d)
    if f in "eEuU":
        if f in "eu":
            a += i
        else:
            b += i
    if f in "RxJKT":
        for m in i if f == "T" else i[:1]:
            a += (m // 2,)
            b += (m % 2,)
        if f == "J":
            a += (i[1],)
        if f == "K":
            b += (i[1],)
    return a, b


def parse(text):
    rows = defaultdict(dict)
    for block in text.split(";"):
        left, coeff = block.strip().split("|")
        name, words = left.split("<")
        vals = {}
        for entry in coeff.split():
            k, w = entry.split(":")
            num, _, den = w.partition("/")
            assert int(k) not in vals
            vals[int(k)] = Q(int(num)) / int(den or "1")
        fields = []
        for word in words.split():
            assert word[:-1] in ("", "d")
            f = word[-1]
            fields.append([(f, i, d) for i in comps(f) for d in product(X, repeat=len(word) - 1)])
        for inputs in product(*fields):
            x = y = ()
            for a in inputs:
                ell, r = axes(*a)
                x += ell
                y += r
            for output in comps(name):
                ell, r = axes(name, output, ())
                m = len(matches(len(y + r)))
                assert all(0 <= k < m * len(matches(len(x + ell))) for k in vals)
                v = endfactor(x, ell)
                w = endfactor(y, r)
                if v and w:
                    z = sum(
                        (vals.get(i * m + j, ZERO) * a * b for i, a in v.items() for j, b in w.items()),
                        ZERO,
                    )
                    ordered(rows[name, output], inputs, z)
    if "T<" in text:
        assert all(("T", (i, j)) in rows for i, j in product(X, X))
    for (f, i), p in list(rows.items()):
        if f == "T" and i[0] > i[1]:
            assert rows[f, i[::-1]] == p
            del rows[f, i]
    return dict(rows)


@cache
def transform(f, i, d):
    if d:
        out = {}
        for m in X:
            z = V[m][d[0] // 2][d[0] % 2]
            if z:
                put(out, z, diff(transform(f, i, d[1:]), m))
        return out
    if f in "fg":
        return atom(f)
    out = {}
    for h in comps(f):
        z = ONE
        if f in "RxJKT":
            for k in range(2 if f == "T" else 1):
                z *= V[h[k]][i[k] // 2][i[k] % 2]
        if f in "JKeEuU":
            z *= eps(int(f in "KEU"), h[-1], i[-1])
        put(out, z, atom(f, *(sorted(h) if f == "T" else h)))
    return out


def back_cartesian(rule):
    data = defaultdict(dict)
    for (f, i), p in rule.items():
        q = sub(p, transform)
        for j, v in inverse_image(f, i):
            put(data[f, j], v, q)
    return dict(data)


def reconstruct():
    x = source12()
    for k, p in source3().items():
        put(x[k], ONE, p)
    return x, parameters()


def complete_eta(data):
    # The reverse mixed ordering is absent from the literal.
    first = select(data, "e", "U")
    both = {k: add(p, scale(-ONE, swap_params(first[k]))) for k, p in data.items()}
    assert all(p == scale(-ONE, swap_params(p)) for p in both.values())
    return both


def physical_move():
    x = vector("x")
    out = {("T", (i, j)): p for (i, j), p in Kof(x).items() if i <= j}
    for i, p in move(x, vector("R")).items():
        out["R", (i,)] = scale(-ONE, p)
    for f in "fg":
        out[f, ()] = add(*(diff(mul(x[k], atom(f)), k) for k in X))
    return out


def differences(a, b):
    return sum(len(add(a.get(k, {}), scale(-ONE, b.get(k, {})))) for k in a.keys() | b.keys())


def pair_test():
    # Pair (14), with the marks restored to the same order as in U (3).
    for s, m, a, b, n, i in product(A, X, A, A, X, X):
        imp = -sum(t(s, r, a, b) * edge(s, m, r, n, i) for r in X)
        curl = -sum(t(s, r, a, b) * lev(m, r, n, i) for r in X) / 4
        extra = (1 - 2 * s) * circ(s, a, b, m, n, i)
        assert imp + extra == curl
        assert imp == curl + (1 - 2 * s) * (t(s, n, a, b) * kr(m, i) - t(s, m, a, b) * kr(n, i)) / 2
    print("PASS Pair (14) both differentiated positions")


def check_physics():
    basis_checks()
    pair_test()
    src, eta = reconstruct()
    spin_src, spin_eta, spin_move = (parse(tables[name]) for name in ("SOURCE", "ETA", "MOVE"))
    assert (len(spin_src), count(spin_src), count(spin_eta)) == (32, 944, 52)
    print("PASS spin table, 32 outputs, 944 SOURCE and 52 listed ETA terms")
    cart = back_cartesian(spin_src)
    assert len(src) == len(cart) == 32 and count(src) == 3360
    assert count(eta) == 104 and count(physical_move()) == 88
    for n in range(4):
        compare("SOURCE vs physical tensors, degree " + str(n), degree(src, n), degree(cart, n))
    compare("SOURCE full", src, cart)
    compare("ETA listed", eta, back_cartesian(spin_eta))
    compare("MOVE listed", physical_move(), back_cartesian(spin_move))
    eta = complete_eta(eta)
    compare("ETA completed", eta, back_cartesian(complete_eta(spin_eta)))
    assert count(eta) == 160
    for s in A:
        w = (("eE"[s], (0,), ()), ("KJ"[s], (3, 1), ()))
        assert cart["T", (3, 3)][w] == (1 - 2 * s)
    controls = {}
    controls["orientation"] = differences(degree(cart, 1), degree(source12(-1), 1))
    for f in "eE":
        changed = {
            k: {w: (-z if k[0] == "T" and w[0][0] == f else z) for w, z in p.items()}
            for k, p in cart.items()
        }
        controls["stress " + f] = differences(src, changed)
    assert all(controls.values())
    print("PASS rejected physical sign changes", controls)
    powers = set()
    for (f, i), row in {**src, **eta}.items():
        for w in row:
            powers.add(sum(g in "JKeEuU" for g, _, _ in w) - int(f in "JKeEuU"))
    assert powers == {0, 2, 4}
    print("PASS exponents of sqrt(a)", sorted(powers))
    return src, eta, spin_src, spin_eta


# Reflection on coefficients reverses the word. On each odd source a
# second, independent sign puts the parameter back to the left.
D = (1, 1, 1, -1)
mirror = dict(zip(order, "EeUuKJRgfTvx"))


def reflect_slot(y, axial=-1, scalar=1):
    f, i, d = y
    sign = prod(D[k] for k in d)
    if f in "eEuUJK":
        if f in "JK":
            sign *= D[i[0]]
        # H_s = -epsilon_s.
        sign *= eps(int(f in "EUK"), i[-1], 1 - i[-1])
        i = i[:-1] + (1 - i[-1],)
    else:
        sign *= prod(D[k] for k in i)
        if f == "R":
            sign *= axial
        if f in "fg":
            sign *= scalar
    return (mirror[f], i, d), sign


def reflected(data, reverse=True, axial=-1, scalar=1):
    out = defaultdict(dict)
    for (f, i), row in data.items():
        (g, j, _), r = reflect_slot((f, i, ()), axial, scalar)
        for w, c in row.items():
            mapped = [reflect_slot(y, axial, scalar) for y in w]
            if reverse:
                mapped.reverse()
            ordered(
                out[g, j], tuple(x for x, b in mapped), r * c.conjugate() * prod(b for x, b in mapped)
            )
    return dict(out)


def rank(rows):
    piv = {}
    for row in rows:
        x = list(map(Fraction, row))
        for j, v in enumerate(x):
            if not v:
                continue
            if j not in piv:
                piv[j] = [a / v for a in x]
                break
            x = [a - v * b for a, b in zip(x, piv[j])]
    return len(piv)


def complex_rank(rows):
    real = []
    for row in rows:
        x, y = [z.r for z in row], [z.i for z in row]
        real.extend((x + [-v for v in y], y + x))
    n = rank(real)
    assert n % 2 == 0
    return n // 2


def real_form(src, eta, shift):
    for s, a, b in product(A, A, A):
        # C = gamma_3 gamma_1, H_s = (C gamma_3)_{s,1-s}.
        assert sum(gam(s, 3, a, c) * gam(1 - s, 1, c, b) for c in A) == -eps(s, a, b)
        for m, n in product(X, X):
            assert S(s, m, n, a, 1 - b).conjugate() * eps(s, 1 - b, b) == D[m] * D[n] * eps(
                s, a, 1 - a
            ) * S(1 - s, m, n, 1 - a, b)
    for a, b, m in product(A, A, X):
        assert (
            eps(0, a, 1 - a) * t(0, m, 1 - b, 1 - a) * eps(1, b, 1 - b)
            == -D[m] * t(0, m, a, b).conjugate()
        )
    basis = []
    for i, q in product(A, (ONE, IM)):
        z = [kr(i, j) * q for j in A]
        z += [sum(z[k].conjugate() * eps(0, k, j) for k in A) for j in A]
        assert all(z[k] == z[3 - k].conjugate() * eps(1 - k // 2, 1 - k % 2, k % 2) for k in X)
        basis.append(z)
    assert (
        rank(
            [[x.r for x in z] + [x.i for x in z] for z in basis + [[IM * x for x in z] for z in basis]]
        )
        == 8
    )
    for i, j, m in product(X, X, X):
        x, y = basis[i], basis[j]
        b = sum(t(0, m, a, c) * (x[a] * y[2 + c] + y[a] * x[2 + c]) for a, c in product(A, A))
        assert D[m] * b.conjugate() == -b
        if m == 3:
            assert b == -2 * kr(i, j)

    def slots(fields):
        return [(f, i, ()) for f in fields for i in comps(f)]

    ps, bs, js = map(slots, ("eE", "Rfg", "JK"))

    def flux(p, b, j):
        return -src[j[:2]].get((p, b), ZERO)

    assert complex_rank([[flux(p, b, j) for b in bs] for p, j in product(ps, js)]) == 6
    assert complex_rank([[flux(p, b, j) for p in ps] for b, j in product(bs, js)]) == 4
    for p, b, j in product(ps, bs, js):
        (pp, ap), (bb, ab), (jj, aj) = map(reflect_slot, (p, b, j))
        assert (-aj) * flux(p, b, j).conjugate() == (-ap) * ab * flux(pp, bb, jj)
    print(
        "PASS fixed spin directions 4 real, complex ranks 6 and 4, 384 separated reflection equations"
    )
    for name, data in (
        ("SOURCE", src),
        ("ETA", eta),
        ("MOVE", physical_move()),
        ("one stress", {("JK"[s], i): p for s in A for i, p in shift[s].items()}),
    ):
        compare("reflection " + name, data, reflected(data))
    bad = [
        differences(src, reflected(src, **opts))
        for opts in (dict(reverse=False), dict(axial=1), dict(scalar=-1))
    ]
    assert all(bad)
    print("PASS rejected missing reversal, polar R and negative scalar exchange", bad)


def select(data, first, second=None):
    return {
        k: {w: z for w, z in p.items() if all(f not in "eEuU" or f in (first, second) for f, i, d in w)}
        for k, p in data.items()
    }


def var(p, dy):
    # derivative along an even direction. Input and output are already in the
    # chosen order for their respective lists, but insertion must reorder.
    result = {}
    for m, c in p.items():
        for j, key in enumerate(m):
            for n, b in dy(*key).items():
                ordered(result, m[:j] + n + m[j + 1 :], c * b)
    return result


def tr(T):
    return add(*(T[n, n] for n in X))


def matrix(Y):
    return {(m, n): Y["T", tuple(sorted((m, n)))] for m, n in product(X, X)}


def commutator(V, W):
    result = {}
    for i, j in product(X, X):
        p = {}
        for k in X:
            put(p, H, V[i, k], W[k, j])
            put(p, -H, W[i, k], V[k, j])
        result[i, j] = p
    return result


def act(M, f, i):
    result = {}
    if f in "JKR":
        for j in X:
            put(result, ONE, M[i[0], j], atom(f, j, *i[1:]))
    if f in "eEuUJK":
        side = int(f in "EUK")
        for m, n, b in product(X, X, A):
            if m < n:
                put(result, -S(side, m, n, b, i[-1]), M[m, n], atom(f, *i[:-1], b))
    return result


def linear_metric(Y, s, only_connection=False):
    # Every term with one differentiated argument in degree one has
    # a single matter factor. The outer d cancels 1/d exactly except
    # for the derivative on that division. Use only the d=1 variation.
    T = tensor("T")
    connection = {
        k: {(m, n): add(diff(T[m, k], n), scale(-ONE, diff(T[n, k], m))) for m, n in product(X, X)}
        for k in X
    }

    @cache
    def dy(f, i, d):
        if not d:
            return {}
        (k,) = d
        out = act(connection[k], f, i)
        if only_connection:
            return out
        for n in X:
            put(out, -ONE, T[k, n], diff(atom(f, *i), n))
        if f in "JK":
            put(out, -ONE, diff(tr(T), k), atom(f, *i))
        return out

    rows = {(f, i): var(p, dy) for (f, i), p in Y.items() if f in "Rfg"}
    # Check this computation against U(8), solved by U(14), not via the connection.
    if only_connection:
        return rows
    kcontact = mixed_hK(s)
    compare(
        "M3 linear h-current vs U (8) side " + str(s),
        {k: rows["R", (k,)] for k in X},
        {k: scale(-ONE, p) for k, p in kcontact.items()},
    )
    return rows


def variation(s, r, Y, second, M, shift, omega):
    # Differentiate the exact source D_j at h=0, add the variation D_h
    # computed by homogeneous degree. Keep the two stress frames separately.
    T = matrix(Y)
    W = matrix(second)
    P = tr(T)
    C = commutator(T, W)

    @cache
    def dy(f, i, d):
        if f in "eEuU":
            return {}
        if d:
            return diff(Y[f, i], d[0])
        return Y[f, i]

    out = {}
    parts = {
        k: defaultdict(dict) for k in ("frame", "left", "density", "skew", "connection", "Hessian")
    }
    for (f, i), p in second.items():
        v = var(p, dy)
        # Use d^(1-m) for densities and d^(-m) for stress. The shift
        # (m=0) is treated in full by metric_shift, including d.
        by_degree = {
            w: c * ((2 if f != "T" else 1) - len(w)) for w, c in p.items() if (len(w) > 2 or f == "T")
        }
        put(v, ONE, P, by_degree)
        if f == "T":
            a, b = i
            for k in X:
                put(parts["left"][f, i], -ONE, T[a, k], W[k, b])
                put(parts["frame"][f, i], -ONE, W[a, k], T[k, b])
            put(parts["frame"][f, i], ONE, parts["left"][f, i])
            put(v, ONE, parts["frame"][f, i])
        else:
            parts["skew"][f, i] = act(C, f, i)
            put(v, ONE, parts["skew"][f, i])
            put(parts["density"][f, i], ONE, P, p)
            if (f, i) in omega[r]:
                parts["connection"][f, i] = inject_h(swap_params(omega[r][f, i]), T)
            if f in "Rfg":
                put(v, ONE, inject_h(swap_params(M[r][f, i]), T))
            elif f == "JK"[r]:
                put(v, ONE, inject_h(swap_params(shift[r][i]), T))
        out[f, i] = v
    # Extra second metric derivatives are precisely the differentiated U (3)
    # terms at h=dh=0. The analogous connection in other arguments multiplies
    # at least one matter source and is not differentiated by this source law.
    for k, p in hessian(s, r, shift[s]).items():
        parts["Hessian"][k] = p
        put(out[k], ONE, p)
    return out, parts


def expected(src, close, mutation=None):
    xi = {k: scale(ONE if mutation == "xi" else -ONE, close["x", (k,)]) for k in X}
    a = Kof(xi)
    out = {}
    for f in "JKR":
        b = move(
            xi,
            current(f) if f != "R" else vector(f),
            int(f == "K") if f != "R" else None,
            -1 if mutation == "spin" else 1,
        )
        for i, p in b.items():
            out[f, i if f != "R" else (i,)] = scale(-ONE, p)
    for f in "fg":
        out[f, ()] = add(*(diff(mul(xi[n], atom(f)), n) for n in X))
    for (i, j), p in a.items():
        if i <= j:
            out["T", (i, j)] = p

    @cache
    def replacement(f, i, d):
        if f not in "eE":
            return {((f, i, d),): ONE}
        if mutation == "eta":
            return {}
        val = close[f, i]
        return diff(val, d[0]) if d else val

    for k, p in src.items():
        put(out[k], ONE, sub(p, replacement))
    return out


def stats(d):
    c = Counter()
    for p in d.values():
        for w in p:
            if any(f == "T" for f, i, g in w):
                c["Hessian"] += 1
            else:
                c[len(w) - 2] += 1
    return sorted(c.items(), key=str)


def check_bracket(src, close):
    Y = [select(src, "eE"[s]) for s in A]
    Z2 = [{k: swap_params(p) for k, p in y.items()} for y in Y]
    M = [linear_metric(Y[s], s) for s in A]
    shifts = [metric_shift(s) for s in A]
    real_form(src, close, shifts)
    omega = [linear_metric(Y[s], s, True) for s in A]
    for s in A:
        for i, p in shifts[s].items():
            omega[s]["JK"[s], i] = {w: z for w, z in p.items() if any(f == "T" and d for f, _, d in w)}
    results = {(s, r): variation(s, r, Y[s], Z2[r], M, shifts, omega) for s, r in product(A, A)}
    controls = Counter()
    for s, r in product(A, A):
        label = "eE"[s] + "uU"[r]
        a, p = results[s, r]
        b, q = results[r, s]
        lhs = {k: add(a[k], scale(-ONE, swap_params(b[k]))) for k in a}
        z = select(close, *label)
        rhs = expected(src, z)
        assert len(lhs) == len(rhs) == 32
        assert count(rhs) == (10612 if s == r else 22080)
        assert count(p["Hessian"]) == (36 if s == r else 336)
        compare("normal bracket " + label, lhs, rhs)
        print("first ordering", stats(a), "right side", stats(rhs))
        for name, u in p.items():
            v = {k: swap_params(row) for k, row in q[name].items()}
            if name in ("frame", "Hessian"):
                # Requiring both sides is essential. Omitting both passes
                # a test of the residual alone.
                assert count(u) > 0 and differences(u, v) == 0
                controls["one-sided " + name] += count(u)
            else:
                controls[name] += differences(u, v)
        for name in ("xi", "eta", "spin"):
            controls[name] += differences(lhs, expected(src, z, name))
    assert len(controls) == 9 and all(controls.values())
    print("PASS bracket mutation residual counts", dict(controls))
    return shifts


def ghost_signs(eta):
    # Specialize the two odd parameter lists to alpha*lambda, beta*lambda
    # with commuting lambda. Take half the alpha beta coefficient.
    def term(row, bits, matter, z):
        plus(row, (tuple(sorted(bits)), matter), z)

    got = defaultdict(dict)
    for k, p in eta.items():
        for w, z in p.items():
            (f, (a,), d), (g, (b,), e), *rest = w
            assert not d and not e and f in "eE" and g in "uU"
            term(got[k], [a + 2 * (f == "E"), b + 2 * (g == "U")], tuple(rest), z / 2)
    want = defaultdict(dict)
    for m, a, b in product(X, A, A):
        z = t(0, m, a, b)
        term(want["x", (m,)], [a, 2 + b], (), z)  # x is minus the vector in sc
        for c in A:
            for s in A:
                term(want["eE"[s], (c,)], [a, 2 + b], (("JK"[s], (m, c), ()),), z / 2)
                term(want["eE"[s], (c,)], [2 + b, c + 2 * s], (("J", (m, a), ()),), (1 - 2 * s) * z / 4)
                term(want["eE"[s], (c,)], [a, c + 2 * s], (("K", (m, b), ()),), (2 * s - 1) * z / 4)
    compare("polarized spin ghosts and minus translation", got, want)
    for s in A:
        assert any(all(q // 2 == s for q in bits) for (bits, matter) in got["eE"[s], (0,)])


def check_scalar_projection(src):
    def star(p):
        out = {}
        for w, c in p.items():
            ys = [reflect_slot(x) for x in reversed(w)]
            ordered(out, tuple(y for y, z in ys), c.conjugate() * prod(z for y, z in ys))
        return out

    def project(p):
        return scale(H, add(p, star(p)))

    def vary(p):
        return var(p, lambda f, i, d: src[f, i])

    sample = {}
    for n, (f, i) in enumerate(sorted(src)):
        other = ("KJ"[int(f == "K")], (2, 0), ()) if f in "JK" else ("g", (), ())
        ordered(sample, ((f, i, ()), other), Q(n + 1, 1 - 2 * n))
    ordered(
        sample, (("J", (1, 1), ()), ("J", (2, 1), ()), ("K", (0, 0), ()), ("K", (2, 1), ())), Q(1, 3)
    )
    assert star(star(sample)) == sample != star(sample)
    assert project(project(sample)) == project(sample)
    assert star(vary(sample)) == vary(star(sample))
    assert project(vary(sample)) == vary(project(sample))
    energy = {}
    for s, a, m, b in product(A, A, X, A):
        ordered(energy, (("eE"[s], (a,), ()), ("KJ"[s], (m, b), ())), -t(s, m, a, b))
    assert project(energy) == star(energy) == energy
    assert src["g", ()][(("e", (0,), (3,)), ("J", (1, 0), ()))] == 2 * ONE / 3
    print("PASS scalar projection sample, common energy tensor and anti-real example")


def check_shift_inverse():
    def slots(fields):
        return [(f, i, ()) for f in fields for i in comps(f)]

    currents = slots("JK")

    def shift(f, i, d):
        if f in "JK":
            return {(("uU"[int(f == "K")], i[1:], i[:1]),): ONE}
        return {}

    def unshift(f, i, d):
        if f in "uU":
            return atom("JK"[int(f == "U")], d[0], i[0])
        return {}

    tested = 0
    for words, n, N in (
        (combinations(currents, 2), 2, 16),
        (product(currents, slots("Rfg")), 1, 6),
        (combinations(currents, 3), 3, 6),
    ):
        for p, w in product(slots("eE"), words):
            m = tuple(sorted((p,) + w, key=key))
            transformed = var({m: ONE}, shift)
            assert len(transformed) == n and var(transformed, unshift) == {m: n}
            tested += N
    assert tested == 23424
    print("PASS left inverse of marked shift on", tested, "candidate coefficients")


def geometric_curls(shifts, connections, basis):
    # Compare in independent Cartesian variables. On the physical side curl
    # the one-stress shift after conversion of the two vector slots (one is
    # the derivative) and the spin slot. On the other side transform the
    # parameter multiplying each solved (D7) row and all h Hessian slots.
    direct_rows = {}
    solved_rows = {}
    assert len(connections) == 48 and all(connections.values())
    for s in A:
        f = "JK"[s]
        for i, (curl, _, _) in enumerate(basis(f, 1)[0]):
            want = {}
            got = {}
            for (_, (n, b), (k,)), sign in curl.items():
                for (m, c), p in shifts[s].items():
                    p = {w: z for w, z in p.items() if not w[0][2]}
                    for ell in X:
                        z = sign * t(0, m, *divmod(n, 2)) * eps(s, c, b) * t(0, ell, *divmod(k, 2))
                        if z:
                            put(want, z, {w: c for w, c in diff(p, ell).items() if not w[0][2]})
            for q in A:
                for slot, c in connections[2 * s + q, f, i].items():
                    put(got, c, transform("eE"[s], (q,), ()), transform(*slot))
            direct_rows[f, i] = want
            solved_rows[f, i] = got
    compare("48 nonzero (D7) rows vs geometric curl, 24 curls", direct_rows, solved_rows)


def check_ce(spin_src, spin_eta, shifts):
    """Rational curl and curvature rows and (D8) on the generator range."""
    F = Fraction
    cw = combinations_with_replacement
    V = range(4)
    B = range(2)
    U = range(4)

    W2 = dict(J=1, K=1, T=0, R=2, f=2, g=2)
    CH = dict(J=-1, K=1, T=0, R=0, f=2, g=-2)

    def add(a, k, c):
        if c:
            z = a.get(k, 0) + c
            if z:
                a[k] = z
            else:
                a.pop(k, None)

    def inc(a, b, c=1):
        for k, x in b.items():
            add(a, k, c * x)
        return a

    def fmap(fn, a):
        b = {}
        for k, x in a.items():
            inc(b, fn(k), x)
        return b

    def srt(seq):
        return tuple(sorted(seq))

    class Span:
        def __init__(self):
            self.piv = {}
            self.size = 0

        def reduce(self, a):
            a = a.copy()
            b = {}
            while a and (p := min(a)) in self.piv:
                u, v = self.piv[p]
                z = a[p]
                inc(a, u, -z)
                inc(b, v, z)
            return a, b

        def insert(self, a, label):
            u, v = self.reduce(a)
            if not u:
                return False
            p = min(u)
            z = F(1, u[p])
            w = {label: 1}
            inc(w, v, -1)
            self.piv[p] = ({k: y * z for k, y in u.items()}, {k: y * z for k, y in w.items()})
            self.size += 1
            return True

        def coeff(self, a):
            r, b = self.reduce(a)
            assert not r, ("row outside span", r, a)
            return b

    def jet(f, idx=(), d=()):
        return (f, srt(idx) if f == "T" else tuple(idx), srt(d))

    def der(a, d):
        out = {}
        for (f, i, p), x in a.items():
            add(out, (f, i, srt(p + tuple(d))), x)
        return out

    def indices(f):
        if f == "T":
            return tuple(cw(V, 2))
        if f in "JK":
            return tuple(product(V, B))
        if f == "R":
            return tuple((a,) for a in V)
        if f in "eE":
            return tuple((a,) for a in B)
        return ((),)

    def bits(f, i, d=()):
        both = tuple(d) + i[: (2 if f == "T" else 1 if f in "JKR" else 0)]
        return (
            tuple(k // 2 for k in both) + (i[-1:] if f == "J" else i if f == "e" else ()),
            tuple(k % 2 for k in both) + (i[-1:] if f == "K" else i if f == "E" else ()),
        )

    def cartan(y):
        a, b = bits(*y)
        return (len(a) - 2 * sum(a), len(b) - 2 * sum(b))

    def raw_raise(y, side):
        f, i, p = y
        v = {}
        mask = 2 - side
        for h, k in enumerate(p):
            if k & mask:
                add(v, jet(f, i, p[:h] + (k - mask,) + p[h + 1 :]), 1)
        for h, k in enumerate(i):
            if f in "JK" and h == 1:
                if side == int(f == "K") and k:
                    add(v, jet(f, (i[0], 0), p), 1)
            elif f in "eE":
                if side == int(f == "E") and k:
                    add(v, jet(f, (0,), p), 1)
            elif k & mask:
                add(v, jet(f, i[:h] + (k - mask,) + i[h + 1 :], p), 1)
        return v

    # Constant-parameter linearization of the already verified spin rows.
    FLAT = defaultdict(dict)
    for (f, i), row in spin_src.items():
        for w, c in row.items():
            if len(w) != 2 or w[0][2]:
                continue
            (e, (ell,), _), x = w
            assert e in "eE" and x[0] in "JKRfg" and len(x[2]) <= 1 and not c.i
            add(FLAT[ell + 2 * (e == "E"), jet(f, i)], x, c.r)

    def direct(q, a):
        b = {}
        for (f, i, d), c in a.items():
            inc(b, der(FLAT.get((q, jet(f, i)), {}), d), c)
        return b

    def seed(f):
        if f in "Rfg":
            for i in indices(f):
                yield {jet(f, i): 1}
        if f in "JK":
            for a, b in combinations(V, 2):
                for k in B:
                    yield {jet(f, (b, k), (a,)): 1, jet(f, (a, k), (b,)): -1}
        if f == "T":
            for (a, b), (c, d) in cw(tuple(combinations(V, 2)), 2):
                u = {}
                for i, j, k, ell, t in [
                    (a, b, c, d, 1),
                    (b, a, c, d, -1),
                    (a, b, d, c, -1),
                    (b, a, d, c, 1),
                ]:
                    add(u, jet(f, (i, k), (j, ell)), t)
                yield u

    D0 = {"T": 2, "J": 1, "K": 1, "R": 0, "f": 0, "g": 0}

    def sym_gauge(a):
        b = {}
        for (f, i, p), c in a.items():
            if f == "T":
                for u, v in (i, i[::-1]):
                    add(b, (v, srt(p + (u,))), c)
            if f in "JK":
                add(b, (i[1], srt(p + (i[0],))), c)
        return b

    @cache
    def basis(f, n):
        from math import comb

        sp = Span()
        ans = []
        if n < D0[f]:
            return ans, sp
        for p in cw(V, n - D0[f]):
            for x in seed(f):
                y = der(x, p)
                if sp.insert(y, len(ans)):
                    ans.append((y, p, x))
                    assert len(set(cartan(z) for z in y)) == 1
                    assert not sym_gauge(y)
        expected = comb(n + 3, 3) * len(indices(f))
        if f == "T":
            expected -= 4 * comb(n + 4, 3)
        if f in "JK":
            expected -= 2 * comb(n + 4, 3)
        assert expected == len(ans), (f, n, expected, len(ans))
        return ans, sp

    def tau():
        a = {jet("f"): 1}
        t = {}
        for q, r in product(U, U):
            s = inc(direct(q, direct(r, a)), direct(r, direct(q, a)))
            assert all(f == "f" and len(p) == 1 for f, i, p in s), s
            t[q, r] = {p[0]: w for (f, i, p), w in s.items()}
            assert bool(s) == (q // 2 != r // 2)
        assert len(set(next(iter(t[q, r])) for q in B for r in (2, 3))) == 4
        return t

    TAU = tau()
    for ell, r in product(B, B):
        # Vector times the derivative via (b x b)/2. ETA.x stores -xi.
        k = 2 * ell + r
        x = spin_eta["x", (k,)]
        assert x == {(("e", (ell,), ()), ("U", (r,), ())): -2}
        assert TAU[ell, 2 + r] == {3 - k: -((-1) ** (ell + r))}
    print("PASS (D6) mixed translations from f and ETA")

    def translation(q, r, a):
        t = {}
        for k, c in TAU[q, r].items():
            inc(t, der(a, (k,)), c)
        return t

    def connections():
        # On a J curl, Q_e can have a curvature term but Q_E cannot.
        # The (Q_e,Q_E) equation for both E components determines that term.
        # Companion E,T maps separate curvature coefficients, by rank below.
        out = {}
        for s, f in enumerate("JK"):
            comp = (2, 3) if s == 0 else (0, 1)
            rows = basis("T", 2)[0]
            tests = Span()

            def image(a):
                return {(r, x): c for r in comp for x, c in direct(r, a).items()}

            for k, (a, _, _) in enumerate(rows):
                assert tests.insert(image(a), k)
            assert tests.size == 20
            for q in (2 * s, 2 * s + 1):
                for i, (a, _, _) in enumerate(basis(f, 1)[0]):
                    y = {}
                    for r in comp:
                        z = translation(q, r, a)
                        inc(z, direct(r, direct(q, a)), -1)
                        inc(z, direct(q, direct(r, a)), -1)
                        for k, c in z.items():
                            y[r, k] = c
                    b = tests.coeff(y)
                    sol = {}
                    for k, c in b.items():
                        inc(sol, rows[k][0], c)
                    assert image(sol) == y
                    out[q, f, i] = sol
        return out

    CON = connections()
    print("PASS (D7) mixed curvature maps, ranks 20 and 20")
    geometric_curls(shifts, CON, basis)

    @cache
    def qrow(q, f, n, i):
        a, p, x = basis(f, n)[0][i]
        old = direct(q, a)
        if f in "JK" and q // 2 == int(f == "K"):
            k = basis(f, 1)[1].coeff(x)
            for j, t in k.items():
                inc(old, der(CON[q, f, j], p), t)
        return old

    def coords(a):
        parts = defaultdict(dict)
        for x, c in a.items():
            parts[x[0], len(x[2])][x] = c
        return {(f, n, i): z for (f, n), x in parts.items() for i, z in basis(f, n)[1].coeff(x).items()}

    def lam(q):
        return ("l", q)

    def tr(k):
        return ("z", k)

    def odd(x):
        return x[0] in "zJK"

    def charge(x):
        return CH[x[0]] if len(x) == 3 else (-1 if x[1] < 2 else 1) if x[0] == "l" else 0

    def weight(x):
        return W2[x[0]] + 2 * x[1] if len(x) == 3 else -1 if x[0] == "l" else -2

    def highest(x):
        if x[0] == "z":
            return tuple(1 if x[1] & mask else -1 for mask in (2, 1))
        if x[0] == "l":
            q = x[1]
            return tuple((1 - 2 * (q % 2)) if side == q // 2 else 0 for side in (0, 1))
        return cartan(next(iter(basis(x[0], x[1])[0][x[2]][0])))

    def step(y, side, up):
        # independently implement both ladder maps by replacing a single bit
        f, i, p = y
        out = {}
        for axis, a in enumerate((p, i)):
            for k, v in enumerate(a):
                mask = 2 - side
                if axis and f in "JK" and k == 1:
                    if int(f == "K") != side:
                        continue
                    mask = 1
                if bool(mask & v) != up:
                    continue
                data = a[:k] + (v ^ mask,) + a[k + 1 :]
                add(out, jet(f, i, data) if not axis else jet(f, data, p), 1)
        return out

    @cache
    def action(x, kind, mutation=None):
        if kind == "d":
            if x[0] == "l":
                return {}
            if x[0] == "z":
                return {
                    (lam(q), lam(r)): -t
                    for q in (0, 1)
                    for r in (2, 3)
                    for k, t in TAU[q, r].items()
                    if k == x[1] and mutation != "no_tau"
                }
            f, n, i = x
            y = basis(f, n)[0][i][0]
            u = {}
            for q in range(4):
                b = qrow(q, f, n, i)
                if mutation == "flat_only" and f in "JK":
                    b = direct(q, y)
                for a, w in coords(b).items():
                    add(u, (lam(q), a), w)
            for k in range(4):
                for a, w in coords(der(y, (k,))).items():
                    add(u, (tr(k), a), w)
            return u
        side, up = kind
        if x[0] == "l":
            q = x[1]
            return {(lam(q ^ 1),): 1} if q // 2 == side and bool(q & 1) == up else {}
        if x[0] == "z":
            mask = 2 - side
            k = x[1]
            return (
                {(tr(k ^ mask),): (-1 if mutation != "wrong_dual" else 1)}
                if bool(k & mask) != up
                else {}
            )
        f, n, i = x
        y = basis(f, n)[0][i][0]
        a = fmap(lambda t: step(t, side, up), y)
        if up:
            assert a == fmap(lambda t: raw_raise(t, side), y)
        return {(t,): w for t, w in coords(a).items()}

    def apply(p, kind, mutation=None):
        out = {}
        for m, z in p.items():
            for i, x in enumerate(m):
                for y, c in action(x, kind, mutation).items():
                    w = m[:i] + y + m[i + 1 :]
                    ods = [t for t in w if odd(t)]
                    if len(set(ods)) < len(ods):
                        continue
                    s = (-1) ** sum(k > ell for r, ell in enumerate(ods) for k in ods[:r])
                    add(out, tuple(sorted(w)), z * s * c)
                if kind == "d" and odd(x) and mutation != "even_leibniz":
                    z = -z
        return out

    def generators():
        for k in range(4):
            yield lam(k)
            yield tr(k)
        for f in "fgRJKT":
            for n in range(D0[f], (9 - W2[f]) // 2 + 1):
                for i in range(len(basis(f, n)[0])):
                    yield (f, n, i)

    def check():
        seen = tot = 0
        bad = {k: False for k in ["no_tau", "wrong_dual", "flat_only", "even_leibniz"]}
        for x in generators():
            seen += 1
            w = highest(x)
            src = {(x,): 1}
            d = apply(src, "d")
            assert not apply(d, "d")
            for m, z in d.items():
                assert isinstance(z, (F, int))
                assert sum(map(weight, m)) == weight(x)
                assert sum(map(charge, m)) == charge(x)
                assert tuple(map(sum, zip(*map(highest, m)))) == w
                assert sum(map(odd, m)) % 2 == 1 - odd(x)
                tot += 1
            for a in (0, 1):
                e = (a, True)
                f = (a, False)
                r = inc(apply(apply(src, f), e), apply(apply(src, e), f), -1)
                assert r == ({(x,): w[a]} if w[a] else {})
                for k in (e, f):
                    assert apply(d, k) == apply(apply(src, k), "d")
                    for (y,) in apply(src, k):
                        assert highest(y) == tuple(
                            z + (2 if k[1] else -2) * (i == a) for i, z in enumerate(w)
                        )
                    for up in (True, False):
                        other = (1 - a, up)
                        assert apply(apply(src, k), other) == apply(apply(src, other), k)
                if not bad["wrong_dual"]:
                    bad["wrong_dual"] = apply(d, e, "wrong_dual") != apply(
                        apply(src, e, "wrong_dual"), "d"
                    )
            for k in ("no_tau", "flat_only", "even_leibniz"):
                if not bad[k]:
                    b = apply(src, "d", k)
                    bad[k] = bool(apply(b, "d", k))
        assert all(bad.values()), bad
        assert (seen, tot) == (1044, 12794)
        print(
            "PASS exact Q",
            seen,
            "generators",
            tot,
            "terms. D^2, both ladder maps, Cartans, weights and parity.",
        )
        print("mutations rejected", bad)

    check()


if __name__ == "__main__":
    files = read_inputs()
    tables = read_tables(files)
    PAULI = read_pauli(files)
    src, eta, spin_src, spin_eta = check_physics()
    check_scalar_projection(src)
    check_shift_inverse()
    ghost_signs(eta)
    shifts = check_bracket(src, eta)
    check_ce(spin_src, spin_eta, shifts)
    print("PASS exact source identification, reflection, off-shell closure and linear jet complex")
