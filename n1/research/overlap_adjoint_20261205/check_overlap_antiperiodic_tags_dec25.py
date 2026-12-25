"""Finite checks for overlap_antiperiodic_tags_dec25.md.

Contact matrices of nested trees on two tori of different size, their reflected
copies with upper corners, the reflection of the overlap on every axis, and the
order reversal on contact words. All links are random. No interacting integral,
no limit and no uniform estimate is tested.
"""
import itertools
import math

import numpy as np

SIGMA = [np.array([[0, 1], [1, 0]], complex), np.array([[0, -1j], [1j, 0]]),
         np.array([[1, 0], [0, -1]], complex)]
ZERO, ONE = np.zeros((2, 2)), np.eye(2)
GAMMA = [np.block([[ZERO, 1j * s], [-1j * s, ZERO]]) for s in SIGMA]
GAMMA.append(np.block([[ZERO, ONE], [ONE, ZERO]]).astype(complex))
CHIR = np.diag([1.0, 1, -1, -1]).astype(complex)
EPS = np.array([[0.0, 1], [-1, 0]])
CHARGE = -np.block([[EPS, ZERO], [ZERO, EPS]]).astype(complex) @ CHIR
INVERSE = np.linalg.inv(CHARGE)


def adjoint(rng, size=1.0):
    """Adjoint matrix of a random element of SU(2)."""
    q = rng.normal(size=4) * np.array([1, size, size, size]) + np.array([1 / size, 0, 0, 0])
    a, v = q[0] / np.linalg.norm(q), q[1:] / np.linalg.norm(q)
    cross = np.array([[0, -v[2], v[1]], [v[2], 0, -v[0]], [-v[1], v[0], 0]])
    return np.eye(3) + 2 * a * cross + 2 * cross @ cross


class Links:
    """Adjoint links of positive direction, generated once per lift coordinate."""

    def __init__(self, seed, period=None):
        self.rng, self.table, self.period = np.random.default_rng(seed), {}, period

    def __call__(self, x, mu):
        key = (tuple(x) if self.period is None else tuple(z % self.period for z in x), mu)
        if key not in self.table:
            self.table[key] = adjoint(self.rng)
        return self.table[key]


class Reflected:
    """U^theta for x_axis -> 1 - x_axis on the lift."""

    def __init__(self, links, axis):
        self.links, self.axis = links, axis

    def __call__(self, x, mu):
        y = list(x)
        if mu == self.axis:
            y[mu] = -y[mu]
            return self.links(y, mu).T
        y[self.axis] = 1 - y[self.axis]
        return self.links(y, mu)


def step(links, x, mu, sign):
    """Transport from x to its neighbor, and the neighbor."""
    y = list(x)
    y[mu] += sign
    return (links(x, mu) if sign > 0 else links(y, mu).T), tuple(y)


def walk(links, start, digits, width, flip=None):
    """Descending ternary places, increasing axes. Axis flip runs downward."""
    out, x, place = np.eye(3), tuple(start), width // 3
    while place:
        for mu in range(len(start)):
            for _ in range(place * (digits[mu] // place % 3)):
                u, x = step(links, x, mu, -1 if mu == flip else 1)
                out = out @ u
        place //= 3
    return out, x


def tree(links, corner, width, data, flip=None):
    """Column h^-2 R^T f on the cell of a corner, as {lift site: 4 x 3 array}."""
    out = {}
    for digits in itertools.product(range(width), repeat=len(corner)):
        path, x = walk(links, corner, digits, width, flip)
        out[x] = data @ path / width**2
    return out


def fold(column, n):
    """Column on the torus of side n, antiperiodic on every axis."""
    out = {}
    for x, v in column.items():
        key = tuple(z % n for z in x)
        assert key not in out
        out[key] = (-1)**sum(z // n for z in x) * v
    return out


def pair(v, w):
    """v^T C^-1 w."""
    return sum(np.sum(a * (INVERSE @ w[x])) for x, a in v.items() if x in w)


def add(columns):
    out = {}
    for c in columns:
        for x, v in c.items():
            out[x] = out.get(x, 0) + v
    return out


def noise(p, q, top, a=0.1):
    """Birth matrix from the columns of the shared births."""
    total = 0
    for level in range(1, top + 1):
        rows = [add([v for k, v in tag.items() if k >= level]) for tag in (p, q)]
        total += a * 3**(level - 1) * pair(*rows)
    return total


def random_tags(rng, links, widths, cells, count):
    """Tags {level: column} with one cell per level, inside coarse cells taken in
    turn from the list, and their data {level: (corner, spin-color array)}."""
    tags, record, wide = [], [], widths[-1]
    for i in range(count):
        tag, data = {}, {}
        for k, h in enumerate(widths):
            corner = tuple(int(z + h * rng.integers(wide // h)) for z in cells[i % len(cells)])
            f = rng.normal(size=(4, 3)) + 1j * rng.normal(size=(4, 3))
            tag[k], data[k] = tree(links, corner, h, f), (corner, f)
        tags.append(tag)
        record.append(data)
    return tags, record


def contacts():
    """The matrices on a torus whose seams cut the box equal those on a larger one,
    and a tree entry needs only the path between the two corners."""
    count = 0
    for dim, widths, small, large in ((4, (1, 3), 6, 18), (2, (1, 3, 9), 18, 54)):
        assert small < large
        rng, links = np.random.default_rng(dim), Links(10 + dim)
        top = len(widths) - 1
        low = small // 2
        # Coarse cells on both sides of every seam of the small torus.
        cells = [tuple(low + widths[top] * z for z in c)
                 for c in itertools.product(range(2), repeat=dim)][::max(1, 2**dim // 5)]
        tags, record = random_tags(rng, links, widths, cells, 3 * len(cells))
        sheets = {tuple(z // small for z in x) for t in tags for c in t.values() for x in c}
        assert len(sheets) > 2
        nonzero = 0
        for i, j in itertools.product(range(len(tags)), repeat=2):
            values = []
            for n in (small, large):
                p, q = ({k: fold(v, n) for k, v in tags[z].items()} for z in (i, j))
                values.append((pair(add(p.values()), add(q.values())), noise(p, q, top)))
            assert np.allclose(values[0], values[1], rtol=0, atol=1e-10)
            nonzero += abs(values[0][0]) > 1e-6
            # The entry from corners alone, and the birth factor a (min(h,h') - 1)/2.
            direct = birth = 0
            for k, l in itertools.product(range(top + 1), repeat=2):
                (x, f), (y, g) = record[i][k], record[j][l]
                hs, hl = sorted((widths[k], widths[l]))
                root, inner = (x, y) if widths[k] >= widths[l] else (y, x)
                digits = [b - a for a, b in zip(root, inner)]
                if any(z < 0 or z >= hl for z in digits):
                    continue
                path, end = walk(links, root, digits, hl)
                assert end == inner
                left, right = (f @ path, g) if widths[k] >= widths[l] else (f, g @ path)
                entry = hs**dim / (hs * hl)**2 * np.sum(left * (INVERSE @ right))
                direct += entry
                birth += 0.1 * (hs - 1) / 2 * entry
            assert np.allclose((direct, birth), values[0], rtol=0, atol=1e-10)
            count += 2
        assert nonzero == 6 * len(cells)      # a tag has no entry with itself
    return count


def reflections():
    """Reflecting a whole prescription gives upper corners, the factor -conj on both
    contact matrices, and no entry between the halves."""
    count = 0
    for dim, widths, n in ((4, (1, 3), 18), (2, (1, 3, 9), 54)):
        top = len(widths) - 1
        for axis in range(dim):
            spin = (CHARGE @ GAMMA[axis] if dim == 4 else CHARGE @ GAMMA[3 - axis])
            rng, links = np.random.default_rng(100 + axis), Links(200 + axis)
            mirror = Reflected(links, axis)
            wide = widths[top]
            cells = [(wide,) * dim, (wide,) * (dim - 1) + (2 * wide,)]
            tags, record = random_tags(rng, mirror, widths, cells, 6)
            images = []
            for data in record:
                image = {}
                for k, (corner, f) in data.items():
                    upper = tuple(1 - z if mu == axis else z for mu, z in enumerate(corner))
                    image[k] = tree(links, upper, widths[k], spin @ f.conj(), flip=axis)
                images.append(image)
            for tag, image in zip(tags, images):
                for k in tag:
                    for x, v in tag[k].items():
                        y = tuple(1 - z if mu == axis else z for mu, z in enumerate(x))
                        assert np.allclose(image[k][y], spin @ v.conj(), rtol=0, atol=1e-12)
                    count += 1
            right, _ = random_tags(rng, links, widths, cells, 6)
            seen = 0
            for i, j in itertools.product(range(6), repeat=2):
                p, q = ({k: fold(v, n) for k, v in tags[z].items()} for z in (i, j))
                r, s = ({k: fold(v, n) for k, v in images[z].items()} for z in (i, j))
                m = pair(add(p.values()), add(q.values()))
                assert abs(pair(add(r.values()), add(s.values())) + m.conjugate()) < 1e-10
                assert abs(noise(r, s, top) + noise(p, q, top).conjugate()) < 1e-10
                other = {k: fold(v, n) for k, v in right[j].items()}
                assert pair(add(r.values()), add(other.values())) == 0
                assert noise(r, other, top) == 0
                seen += abs(m) > 1e-6
                count += 4
            assert seen == 12
    return count


def multiply(*factors):
    """Matrix product, compared with einsum. Some BLAS builds raise spurious flags."""
    out = factors[0]
    for f in factors[1:]:
        with np.errstate(all="ignore"):
            new = out @ f
        assert np.allclose(new, np.einsum("ij,jk->ik", out, f), rtol=0, atol=1e-9)
        out = new
    return out


def overlap(links, shape):
    """Half overlap with spin antiperiodic on every axis."""
    sites = list(itertools.product(*map(range, shape)))
    index = {x: i for i, x in enumerate(sites)}
    wilson = 3 * np.eye(12 * len(sites), dtype=complex)
    for x in sites:
        for mu in range(4):
            y = list(x)
            y[mu] = (y[mu] + 1) % shape[mu]
            sign = -1 if x[mu] + 1 == shape[mu] else 1
            hop = np.zeros((len(sites),) * 2)
            hop[index[x], index[tuple(y)]] = 1
            u = links(x, mu)
            wilson -= 0.5 * sign * (np.kron(hop, np.kron(np.eye(4) - GAMMA[mu], u))
                                    + np.kron(hop.T, np.kron(np.eye(4) + GAMMA[mu], u.T)))
    chir = np.kron(np.eye(len(sites)), np.kron(CHIR, np.eye(3)))
    value, vector = np.linalg.eigh(multiply(chir, wilson))
    assert np.min(np.abs(value)) > 1e-3
    polar = multiply(vector * np.sign(value), vector.conj().T)
    return 0.5 * (np.eye(len(polar)) + multiply(chir, polar)), sites, index


class Periodic:
    """Links on a torus with different sides, from lift coordinates."""

    def __init__(self, seed, shape):
        rng = np.random.default_rng(seed)
        self.shape = shape
        self.table = {(x, mu): adjoint(rng, 0.3)
                      for x in itertools.product(*map(range, shape)) for mu in range(4)}

    def __call__(self, x, mu):
        return self.table[tuple(z % n for z, n in zip(x, self.shape)), mu]


def operator():
    """conj(D(U^theta)) S r = S r D(U) on every axis, S = C gamma_axis."""
    for axis in range(4):
        shape = tuple(4 if mu == axis else 2 for mu in range(4))
        links = Periodic(300 + axis, shape)
        d, sites, index = overlap(links, shape)
        e, _, _ = overlap(Reflected(links, axis), shape)
        site = np.zeros((len(sites),) * 2)
        for x in sites:
            z = 1 - x[axis]
            y = tuple(z % shape[axis] if mu == axis else w for mu, w in enumerate(x))
            site[index[y], index[x]] = (-1)**(z // shape[axis])
        s = np.kron(site, np.kron(CHARGE @ GAMMA[axis], np.eye(3)))
        assert np.allclose(multiply(e.conj(), s), multiply(s, d), rtol=0, atol=1e-9)
    reference = np.zeros((4, 4))
    reference[0, 3] = reference[3, 0] = -1
    reference[1, 2] = reference[2, 1] = 1
    assert np.array_equal(CHARGE @ GAMMA[3], reference)
    assert np.array_equal(INVERSE @ CHARGE, np.eye(4))
    for g in GAMMA:
        s = CHARGE @ g
        assert np.allclose(s.T @ INVERSE @ s, -INVERSE) and np.allclose(s.conj() @ s, np.eye(4))
    return 9


def pfaffian(a):
    if len(a) == 0:
        return 1.0
    return sum((-1)**(j - 1) * a[0, j]
               * pfaffian(np.delete(np.delete(a, (0, j), 0), (0, j), 1))
               for j in range(1, len(a)))


def words():
    """Reversal and the pair sign combine to complex conjugation. A union of two
    halves with no cross entry factorizes."""
    rng, count = np.random.default_rng(5), 0
    for size in (2, 4, 6):
        for _ in range(5):
            blocks = []
            for _ in range(2):
                a = rng.normal(size=(size, size)) + 1j * rng.normal(size=(size, size))
                blocks.append(a - a.T)
            reflected = -blocks[0].conj()
            reverse = np.arange(size)[::-1]
            left = pfaffian(reflected[np.ix_(reverse, reverse)])
            assert np.isclose(left, np.conj(pfaffian(blocks[0])))
            union = np.block([[reflected[np.ix_(reverse, reverse)], np.zeros((size, size))],
                              [np.zeros((size, size)), blocks[1]]])
            assert np.isclose(pfaffian(union), left * pfaffian(blocks[1]))
            count += 2
    return count


def main():
    assert math.isclose(np.linalg.det(adjoint(np.random.default_rng(1))), 1)
    a, b, c, d = contacts(), reflections(), operator(), words()
    print(f"PASS: {a} contact entries on two tori, {b} reflected tags and entries, "
          f"{c} operator and spin identities, {d} word identities")


if __name__ == "__main__":
    main()
