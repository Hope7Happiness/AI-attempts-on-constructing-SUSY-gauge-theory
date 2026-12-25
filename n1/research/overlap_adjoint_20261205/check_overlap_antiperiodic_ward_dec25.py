"""Finite checks for overlap_antiperiodic_ward_dec25.md.

Clifford algebra behind the four constants (integer arithmetic), free readings
on finite tori with an extrapolation in the spacing, and the zeros at bare mass
zero on random links. No interacting integral, no nonvanishing at finite
coupling and no index statement is tested.
"""
import itertools
import math
from fractions import Fraction

import numpy as np

SIGMA = [np.array([[0, 1], [1, 0]], complex), np.array([[0, -1j], [1j, 0]]),
         np.array([[1, 0], [0, -1]], complex)]
ZERO, ONE = np.zeros((2, 2)), np.eye(2)
GAMMA = [np.block([[ZERO, 1j * s], [-1j * s, ZERO]]) for s in SIGMA]
GAMMA.append(np.block([[ZERO, ONE], [ONE, ZERO]]).astype(complex))
CHIR = np.diag([1.0, 1, -1, -1]).astype(complex)
EPS = np.array([[0.0, 1], [-1, 0]])
CHARGE = -np.block([[EPS, ZERO], [ZERO, EPS]]).astype(complex) @ CHIR
PLANES = list(itertools.combinations(range(4), 2))
BIV = [GAMMA[i] @ GAMMA[j] for i, j in PLANES]
TIME = 3
THERMAL, ALL = (1, 1, 1, -1), (-1, -1, -1, -1)
SPINS = (THERMAL, ALL, (-1, 1, 1, -1), (1, -1, -1, 1), (-1, -1, -1, 1))


def sink(kind, mu=None):
    """Spin matrices multiplying the six clovers of a row."""
    if kind == "chi":
        return BIV
    if kind == "S":
        return [b @ GAMMA[mu] for b in BIV]
    out = []
    for i, j in PLANES:
        out.append(GAMMA[j] if i == mu else -GAMMA[i] if j == mu
                   else np.zeros((4, 4), complex))
    return out


CONSTANTS = (-72, 144, 144, -72)        # c2, tau1, s2', tau2' of (8), over pi^4


def residues(v):
    """c2, tau1, s2', tau2', s1 at y = v, times pi^4 |y|^10, |y|^12, |y|^10,
    |y|^10, |y|^12. The leading kernels are 3 m Y nbn with nbn = (y.g) b (y.g)/|y|^2,
    Y = y.g/(pi^2|y|^4) for the vector part and 1/(pi^2|y|^2) for the scalar part.
    Each row is a homogeneous matrix polynomial N, differentiated term by term."""
    q = sum(x * x for x in v)
    unit = np.eye(4, dtype=int)

    def product(row, letters):
        """3 sum_P m_P (word) b_P (word), one letter y.g per entry of letters."""
        slash = [sum(x * g for x, g in zip(u, GAMMA)) for u in letters]
        out = 0
        for m, b in zip(row, BIV):
            term = m @ slash[0]
            if len(slash) == 3:
                term = term @ slash[1]
            out = out + 3 * term @ b @ slash[-1]
        return out

    def divergence(kind, degree, power):
        """|y|^(power+2) d_mu (N_mu |y|^(-power))."""
        out = 0
        for mu in range(4):
            row = sink(kind, mu)
            for slot in range(degree):
                letters = [v] * degree
                letters[slot] = unit[mu]
                out = out + q * product(row, letters)
            out = out - power * v[mu] * product(row, [v] * degree)
        return out

    g4 = GAMMA[TIME]
    return (np.trace(g4 @ product(BIV, [v] * 3)), np.trace(divergence("T", 3, 10)),
            np.trace(g4 @ divergence("S", 2, 8)), np.trace(g4 @ divergence("T", 2, 8)),
            np.trace(divergence("S", 3, 10)))


def constants():
    """(6), (7) and the constants of (8) at integer vectors. All entries are small
    Gaussian integers, so the floating-point arithmetic is exact."""
    count = 0
    for v in ((0, 0, 0, 1), (1, 1, 1, 1), (2, 2, 1, 0), (1, 2, 2, 4),
              (2, 4, 5, 6), (-1, 2, -2, 4)):
        q = sum(x * x for x in v)
        assert math.isqrt(q)**2 == q
        slash = sum(x * g for x, g in zip(v, GAMMA))
        refl = [[q * (a == b) - 2 * v[a] * v[b] for b in range(4)] for a in range(4)]

        def eq(x, y):
            nonlocal count
            assert np.array_equal(x, y)
            count += 1

        # The kernel contraction replaces each probe bivector by n P n.
        contracted = []
        for r, s in PLANES:
            left = sum((refl[r][a] * refl[s][b] - refl[r][b] * refl[s][a]) * BIV[k]
                       for k, (a, b) in enumerate(PLANES))
            eq(left, q * slash @ (GAMMA[r] @ GAMMA[s]) @ slash)
            contracted.append(slash @ (GAMMA[r] @ GAMMA[s]) @ slash)

        def massless(row):            # times pi^4 |y|^7 |v|^3
            return 3 * sum(m @ slash @ c for m, c in zip(row, contracted))

        def scalar(row):              # times pi^4 |y|^6 |v|^2
            return 3 * sum(m @ c for m, c in zip(row, contracted))

        eq(massless(sink("chi")), -18 * q * slash)
        eq(scalar(sink("chi")), 0 * slash)
        for mu in range(4):
            tensor = 4 * v[mu] * slash - q * GAMMA[mu]
            eq(massless(sink("T", mu)), -9 * q * GAMMA[mu] @ slash)
            eq(massless(sink("S", mu)), 0 * slash)
            eq(scalar(sink("T", mu)), 3 * tensor)
            eq(scalar(sink("S", mu)), -6 * tensor)
            for s, c, t in zip(sink("S", mu), BIV, sink("T", mu)):
                eq(s, GAMMA[mu] @ c - 2 * t)
        # The four numbers of (8), from the matrices themselves.
        got = [z / v[TIME] if k != 1 and v[TIME] else z
               for k, z in enumerate(residues(v))]
        want = [c * q**(2 if k == 1 else 1) * (1 if k == 1 or v[TIME] else 0)
                for k, c in enumerate(CONSTANTS + (0,))]
        eq(np.array(got), np.array(want))
    return count


class Free:
    """Weak-coupling kernels on an n^4 torus at the sites near a weight."""

    def __init__(self, n, char, weight):
        self.n = n
        self.site = [sorted({x[k] + d for x in weight for d in (-1, 0, 1)}) for k in range(4)]
        self.place = [{z: i for i, z in enumerate(axis)} for axis in self.site]
        k = 2 * np.pi * np.arange(n) / n
        half = np.meshgrid(k / 2, k / 2, k / 2, k / 2, indexing="ij", sparse=True)
        wave = [2 * np.sin(h) for h in half]
        cosine = [np.cos(h) for h in half]
        norm = sum(w * w for w in wave)
        norm[0, 0, 0, 0] = 1
        curl = []
        for i, j in PLANES:
            f, row = cosine[i] * cosine[j], [None] * 4
            row[j], row[i] = f * wave[i], -f * wave[j]
            curl.append(row)
        self.x = {}
        for a, b in itertools.combinations_with_replacement(range(6), 2):
            gram = sum(p * q for p, q in zip(curl[a], curl[b])
                       if p is not None and q is not None)
            field = 0 if np.isscalar(gram) else self.transform(3 * gram / norm, [k] * 4)
            self.x[a, b] = self.x[b, a] = field + np.full([len(z) for z in self.site],
                                                          (a == b) / n**4)
        mesh = [k + (0 if c > 0 else np.pi / n) for c in char]
        mom = np.meshgrid(*mesh, indexing="ij", sparse=True)
        b = sum(1 - np.cos(p) for p in mom)
        s = [np.sin(p) for p in mom]
        s2 = sum(z * z for z in s)
        den = np.sqrt((b - 1)**2 + s2) + b - 1
        self.y = [self.transform(-1j * z / den, mesh) for z in s]
        self.w = self.transform(s2 / den**2, mesh)

    def transform(self, symbol, mesh):
        """n^-4 sum of symbol(p) exp(ipx) at the integer lifts x, one axis at a time."""
        out = np.broadcast_to(symbol, (self.n,) * 4)
        for momenta, site in zip(mesh, self.site):
            wave = np.exp(1j * np.outer(momenta, site)) / self.n
            with np.errstate(all="ignore"):
                out = np.tensordot(out, wave, axes=(0, 0))
        assert np.all(np.isfinite(out))
        return out

    def matrix(self, row, x, scalar=False):
        i = tuple(where[z] for where, z in zip(self.place, x))
        middle = (self.w[i] * np.eye(4) if scalar
                  else sum(y[i] * g for y, g in zip(self.y, GAMMA)))
        return sum(self.x[a, b][i] * row[a] @ middle @ BIV[b]
                   for a in range(6) for b in range(6))

    def divergence(self, kind, x, scalar=False):
        out = 0
        for mu in range(4):
            up, down = list(x), list(x)
            up[mu] += 1
            down[mu] -= 1
            row = sink(kind, mu)
            out = out + (self.matrix(row, up, scalar) - self.matrix(row, down, scalar)) / 2
        return out

    def readings(self, weight):
        """c2, tau1, s1, s2', tau2' and the three vanishing traces."""
        total = np.zeros(5)
        for x, f in weight.items():
            c = self.matrix(BIV, x)
            t, s = self.divergence("T", x), self.divergence("S", x)
            tm, sm = self.divergence("T", x, True), self.divergence("S", x, True)
            g4 = GAMMA[TIME]
            assert max(abs(np.trace(c)), abs(np.trace(g4 @ t)), abs(np.trace(g4 @ s))) < 1e-15
            values = np.array([np.trace(g4 @ c), np.trace(t), np.trace(s),
                               np.trace(g4 @ sm), np.trace(g4 @ tm)])
            assert np.max(np.abs(values.imag)) < 1e-12
            total += f * values.real
        return total


def leading(weight):
    out = np.zeros(4)
    for x, f in weight.items():
        r2 = sum(z * z for z in x)
        out += f * np.array([c * (1 if k == 1 else x[TIME]) for k, c in enumerate(CONSTANTS)]) \
            / (math.pi**4 * r2**4)
    return out


def bump(rho):
    """Nonnegative weight on the ball of radius rho/4 about rho e_4."""
    r = rho // 4
    out = {}
    for d in itertools.product(range(-r, r + 1), repeat=4):
        q = Fraction(sum(z * z for z in d), 1) / Fraction(rho * rho, 16)
        if q < 1:
            out[d[0], d[1], d[2], rho + d[3]] = float((1 - q)**2)
    return out


def ratios(n, char, weight):
    """Readings divided by (8), s1/tau1 and the weak-coupling slope."""
    c2, t1, s1, s2p, t2p = Free(n, char, weight).readings(weight)
    lead = leading(weight)
    slope = (s2p * t1 - s1 * t2p) / (-c2 * t1)
    assert c2 < 0 < t1 and slope > 0
    return np.array([c2 / lead[0], t1 / lead[1], s2p / lead[2], t2p / lead[3],
                     s1 / t1, slope])


def tori():
    """Trend in the spacing, then a two-point extrapolation in its square. The
    side is fixed at four separations. The meshes are coarser than a <= rho/16
    except the last."""
    count, table = 0, {}
    for name, char in (("thermal", THERMAL), ("all", ALL), ("mixed", (-1, 1, 1, -1))):
        for shape in ("site", "bump"):
            weight = {r: {(0, 0, 0, r): 1.0} if shape == "site" else bump(r)
                      for r in (6, 12, 16)}
            small, mid, large = (ratios(4 * r, char, weight[r]) for r in (6, 12, 16))
            assert np.all(np.abs(mid[:4] - 1) < np.abs(small[:4] - 1))
            assert abs(mid[4]) < abs(small[4]) and abs(mid[5] - 2) < abs(small[5] - 2)
            count += 6
            if shape == "site":
                limit = (16**2 * large - 12**2 * mid) / (16**2 - 12**2)
                assert np.all(np.abs(limit[:4] - 1) < 0.12)
                assert abs(limit[4]) < 0.01 and abs(limit[5] - 2) < 0.03
                table[name] = limit
                count += 6
    return count, table


def volume():
    """At a fixed separation the readings approach a limit as the side grows."""
    weight, values = {(0, 0, 0, 8): 1.0}, {}
    for n in (24, 32, 48):
        for char in (THERMAL, ALL):
            values[n, char] = Free(n, char, weight).readings(weight)[:4]
    for k in (0, 1, 3):
        gap = [abs(values[n, THERMAL][k] / values[n, ALL][k] - 1) for n in (24, 32, 48)]
        assert gap[2] < gap[1] < gap[0]
    return 3


def multiply(*factors):
    """Matrix product. Some BLAS builds raise spurious floating flags in a large
    product, so they are masked here and the result is compared with einsum."""
    out = factors[0]
    for f in factors[1:]:
        with np.errstate(all="ignore"):
            new = out @ f
        assert np.allclose(new, np.einsum("ij,jk->ik", out, f), rtol=0, atol=1e-9)
        out = new
    return out


def adjoint(u):
    basis = [-0.5j * s for s in SIGMA]
    return np.array([[(-2 * np.trace(a @ u @ b @ u.conj().T)).real for b in basis]
                     for a in basis])


class Lattice:
    """Links, clovers and the half overlap on a small torus."""

    def __init__(self, shape, char, links):
        self.shape, self.char, self.links = shape, char, links
        self.sites = list(itertools.product(*map(range, shape)))
        self.index = {x: i for i, x in enumerate(self.sites)}

    def move(self, x, mu, s):
        y = list(x)
        y[mu] = (y[mu] + s) % self.shape[mu]
        return tuple(y)

    def path(self, x, steps):
        u = np.eye(2, dtype=complex)
        for mu, s in steps:
            if s > 0:
                u, x = u @ self.links[x, mu], self.move(x, mu, 1)
            else:
                x = self.move(x, mu, -1)
                u = u @ self.links[x, mu].conj().T
        return u

    def clover(self, x, r, s):
        loops = [((r, 1), (s, 1), (r, -1), (s, -1)), ((s, 1), (r, -1), (s, -1), (r, 1)),
                 ((r, -1), (s, -1), (r, 1), (s, 1)), ((s, -1), (r, 1), (s, 1), (r, -1))]
        f = sum(self.path(x, p) - self.path(x, p).conj().T for p in loops) / 8
        return np.array([(-2 * np.trace(f @ (-0.5j * t))).real for t in SIGMA])

    def overlap(self):
        count = len(self.sites)
        wilson = 3 * np.eye(12 * count, dtype=complex)
        for x in self.sites:
            for mu in range(4):
                sign = self.char[mu] if x[mu] + 1 == self.shape[mu] else 1
                hop = np.zeros((count, count))
                hop[self.index[x], self.index[self.move(x, mu, 1)]] = 1
                link = adjoint(self.links[x, mu])
                wilson -= 0.5 * sign * (np.kron(hop, np.kron(np.eye(4) - GAMMA[mu], link))
                                        + np.kron(hop.T, np.kron(np.eye(4) + GAMMA[mu], link.T)))
        chir = np.kron(np.eye(count), np.kron(CHIR, np.eye(3)))
        value, vector = np.linalg.eigh(multiply(chir, wilson))
        assert np.min(np.abs(value)) > 1e-3
        polar = multiply(vector * np.sign(value), vector.conj().T)
        return 0.5 * (np.eye(12 * count) + multiply(chir, polar)), chir


def definitions():
    """The matrices used below are the ones of the note: at identity links the
    overlap has the symbol of Free, and on commuting links the clover is the
    average of the four plaquettes at the site."""
    shape, count = (2, 2, 2, 4), 0
    for char in SPINS:
        lat = Lattice(shape, char, {})
        lat.links = {(x, mu): np.eye(2, dtype=complex) for x in lat.sites for mu in range(4)}
        inverse = np.linalg.inv(lat.overlap()[0])
        mesh = [2 * np.pi * np.arange(n) / n + (0 if c > 0 else np.pi / n)
                for n, c in zip(shape, char)]
        for x in lat.sites:
            want = np.eye(4) * (x == (0, 0, 0, 0))
            for p in itertools.product(*mesh):
                b, s = sum(1 - math.cos(z) for z in p), [math.sin(z) for z in p]
                den = math.sqrt((b - 1)**2 + sum(z * z for z in s)) + b - 1
                wave = np.exp(1j * sum(z * y for z, y in zip(p, x))) / len(lat.sites)
                want = want - 1j * wave / den * sum(z * g for z, g in zip(s, GAMMA))
            got = inverse[12 * lat.index[x]:12 * lat.index[x] + 12, :12]
            assert np.allclose(got, np.kron(want, np.eye(3)), rtol=0, atol=1e-10)
            count += 1
    rng = np.random.default_rng(7)
    lat = Lattice((4, 4, 2, 4), THERMAL, {})
    angle = {(x, mu): rng.normal() for x in lat.sites for mu in range(4)}
    lat.links = {k: np.diag(np.exp(np.array([-0.5j, 0.5j]) * a)) for k, a in angle.items()}
    for x in lat.sites[::5]:
        for r, s in PLANES:
            want = 0.0
            for y in (x, lat.move(x, r, -1), lat.move(x, s, -1),
                      lat.move(lat.move(x, r, -1), s, -1)):
                flux = (angle[y, r] + angle[lat.move(y, r, 1), s]
                        - angle[lat.move(y, s, 1), r] - angle[y, s])
                want += math.sin(flux / 2) / 2
            assert np.allclose(lat.clover(x, r, s), [0, 0, want], rtol=0, atol=1e-12)
            count += 1
    return count


def random_links():
    """Site-by-site zeros at bare mass zero on random links, five spin structures,
    and invariance of the readings under site rotations. The links are not in the
    support of the gauge weight. Only a gap and an inverse are used."""
    rng = np.random.default_rng(20261225)
    shape, count = (2, 2, 2, 4), 0

    def random_matrix(size):
        v = size * rng.normal(size=3)
        r = np.linalg.norm(v)
        return (math.cos(r) * np.eye(2)
                + 1j * math.sin(r) / r * sum(a * s for a, s in zip(v, SIGMA)))

    for char in SPINS:
        lat = Lattice(shape, char, {})
        lat.links = {(x, mu): random_matrix(0.35) for x in lat.sites for mu in range(4)}
        turn = {x: random_matrix(1.0) for x in lat.sites}
        turned = Lattice(shape, char, {
            (x, mu): turn[x] @ u @ turn[lat.move(x, mu, 1)].conj().T
            for (x, mu), u in lat.links.items()})

        def traces(lat):
            size = 12 * len(lat.sites)
            overlap, chir = lat.overlap()
            charge = np.kron(np.eye(len(lat.sites)), np.kron(CHARGE, np.eye(3)))
            assert np.allclose(multiply(charge, overlap).T, -multiply(charge, overlap))
            assert np.linalg.cond(overlap) < 1e6
            inverse = np.linalg.inv(overlap)
            rest = inverse - np.eye(size)
            assert np.allclose(multiply(chir, rest, chir), -rest)
            probe = [lat.clover((0, 0, 0, 0), *p) for p in PLANES]
            odd, even = [], []
            for x in lat.sites:
                if x[TIME] == 0:
                    continue
                at = 12 * lat.index[x]
                block = inverse[at:at + 12, :12].reshape(4, 3, 4, 3)
                here = [lat.clover(x, *p) for p in PLANES]

                def reading(row):
                    return sum(m @ np.einsum("a,iajb,b->ij", f, block, c) @ q
                               for m, f in zip(row, here) for c, q in zip(probe, BIV))

                g = reading(BIV)
                odd.append(np.trace(g))
                even.append(np.trace(GAMMA[TIME] @ g))
                for mu in range(4):
                    for kind in "ST":
                        g = reading(sink(kind, mu))
                        odd.append(np.trace(GAMMA[TIME] @ g))
                        even.append(np.trace(g))
            return np.array(odd), np.array(even)

        zero, value = traces(lat)
        assert np.max(np.abs(zero)) < 1e-10 and np.max(np.abs(value)) > 1e-6
        assert np.allclose(traces(turned)[1], value, rtol=0, atol=1e-10)
        count += len(zero)
    return count


def main():
    exact = constants()
    signs, table = tori()
    vol = volume()
    same = definitions()
    zeros = random_links()
    for name, z in table.items():
        print(f"{name:8s} extrapolated ratios to (8), c2 tau1 s2' tau2':",
              " ".join(f"{r:.3f}" for r in z[:4]), f"| s1/tau1 {z[4]:.4f} | slope {z[5]:.3f}")
    print(f"PASS: {exact} spin identities, {signs} free signs, trends and limits, "
          f"{vol} volume comparisons, {same} definitions, {zeros} zero readings on random links")


if __name__ == "__main__":
    main()
