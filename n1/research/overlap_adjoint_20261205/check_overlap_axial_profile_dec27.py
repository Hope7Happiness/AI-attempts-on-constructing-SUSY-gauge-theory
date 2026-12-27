"""Exact checks for the literal axial profile (review of PR 1002) and for the index density at separated points.

All numbers are Gaussian rationals. Finite identities only: no estimate and no limit is tested.
"""

from fractions import Fraction as F
from itertools import combinations, product
from random import Random

COUNT = 0


def check(condition, text):
    global COUNT
    COUNT += 1
    if not condition:
        raise AssertionError(text)


class G:
    """A Gaussian rational."""
    __slots__ = ("re", "im")

    def __init__(self, re=0, im=0):
        self.re, self.im = F(re), F(im)

    def __add__(self, o):
        return G(self.re + o.re, self.im + o.im)

    def __sub__(self, o):
        return G(self.re - o.re, self.im - o.im)

    def __neg__(self):
        return G(-self.re, -self.im)

    def __mul__(self, o):
        return G(self.re * o.re - self.im * o.im, self.re * o.im + self.im * o.re)

    def __eq__(self, o):
        return self.re == o.re and self.im == o.im

    def __bool__(self):
        return bool(self.re or self.im)

    def bar(self):
        return G(self.re, -self.im)

    def over(self, q):
        return G(self.re / q, self.im / q)


ZERO, ONE, I = G(), G(1), G(0, 1)


def zero(n, m=None):
    return [[ZERO] * (n if m is None else m) for _ in range(n)]


def unit(n):
    return [[ONE if i == j else ZERO for j in range(n)] for i in range(n)]


def mul(a, b):
    out = zero(len(a), len(b[0]))
    for i, row in enumerate(a):
        for k, x in enumerate(row):
            if x:
                for j, y in enumerate(b[k]):
                    if y:
                        out[i][j] = out[i][j] + x * y
    return out


def lin(*terms):
    out = zero(len(terms[0][1]), len(terms[0][1][0]))
    for c, m in terms:
        c = c if isinstance(c, G) else G(c)
        out = [[x + c * y for x, y in zip(r, q)] for r, q in zip(out, m)]
    return out


def tr(a):
    return sum((a[i][i] for i in range(len(a))), ZERO)


def flip(a):
    return [list(c) for c in zip(*a)]


def blocks(a, b, c, d):
    return [x + y for x, y in zip(a, b)] + [x + y for x, y in zip(c, d)]


# ------------------------------------------------ Grassmann polynomials: masks to numbers
def sign(a, b):
    s, a = 0, a >> 1
    while a:
        s += bin(a & b).count("1")
        a >>= 1
    return s & 1


def times(p, q):
    out = {}
    for a, x in p.items():
        for b, y in q.items():
            if not a & b:
                z = x * y
                out[a | b] = out.get(a | b, ZERO) + (-z if sign(a, b) else z)
    return {m: x for m, x in out.items() if x}


def gauss(a):
    """exp(psi a psi / 2) for an antisymmetric matrix."""
    out = {0: ONE}
    for i, j in combinations(range(len(a)), 2):
        if a[i][j]:
            out_new = dict(out)
            for m, x in times(out, {1 << i | 1 << j: a[i][j]}).items():
                out_new[m] = out_new.get(m, ZERO) + x
            out = {m: x for m, x in out_new.items() if x}
    return out


# --------------------------------------------------------------------- Fock space
class Fock:
    def __init__(self, n):
        self.n = n

    def create(self, column, state):
        out = {}
        for i, c in enumerate(column):
            if c:
                for s, x in state.items():
                    if not s >> i & 1:
                        z = c * x
                        z = -z if bin(s & ((1 << i) - 1)).count("1") & 1 else z
                        out[s | 1 << i] = out.get(s | 1 << i, ZERO) + z
        return {s: x for s, x in out.items() if x}

    def remove(self, column, state):
        out = {}
        for i, c in enumerate(column):
            if c:
                for s, x in state.items():
                    if s >> i & 1:
                        z = c * x
                        z = -z if bin(s & ((1 << i) - 1)).count("1") & 1 else z
                        out[s ^ 1 << i] = out.get(s ^ 1 << i, ZERO) + z
        return {s: x for s, x in out.items() if x}

    def second(self, c, state):
        """The sum of c_ij a_i^dagger a_j."""
        out = {}
        for j in range(self.n):
            column = [c[i][j] for i in range(self.n)]
            if any(column):
                lower = self.remove([ONE if k == j else ZERO for k in range(self.n)], state)
                for s, x in self.create(column, lower).items():
                    out[s] = out.get(s, ZERO) + x
        return {s: x for s, x in out.items() if x}

    @staticmethod
    def pair(bra, ket):
        return sum((x.bar() * ket[s] for s, x in bra.items() if s in ket), ZERO)


def add(p, q, c=ONE):
    out = dict(p)
    for s, x in q.items():
        out[s] = out.get(s, ZERO) + c * x
    return {s: x for s, x in out.items() if x}


class Model:
    """Doublets of definite chirality at sites. J is real and acts inside a doublet."""

    def __init__(self, doublets, profile):
        self.n = n = 2 * len(doublets)
        self.fock = Fock(n)
        self.site = [x for _, x in doublets for _ in range(2)]
        chirality = [c for c, _ in doublets for _ in range(2)]
        self.gamma = [[G(chirality[i]) if i == j else ZERO for j in range(n)] for i in range(n)]
        self.j = zero(n)
        for k in range(0, n, 2):
            self.j[k][k + 1], self.j[k + 1][k] = ONE, -ONE
        self.f = [[G(profile[self.site[i]]) if i == j else ZERO for j in range(n)] for i in range(n)]
        self.plus = lin((F(1, 2), unit(n)), (F(1, 2), self.gamma))
        self.minus = lin((F(1, 2), unit(n)), (F(-1, 2), self.gamma))
        self.c = lin((-1, mul(self.j, self.gamma)))
        self.ci = lin((-1, self.c))
        check(mul(self.c, self.ci) == unit(n), "inverse charge matrix")
        self.omega = {0: ONE}
        first = [i for i in range(n) if chirality[i] == 1]
        for k in reversed(range(0, len(first), 2)):
            u = [ONE if i == first[k] else ZERO for i in range(n)]
            self.omega = self.wedge_pair(u, self.omega)
        self.plus_j = mul(self.plus, self.j)

    def partner(self, u):
        """-J u-bar"""
        return [-sum((self.j[i][k] * u[k].bar() for k in range(self.n)), ZERO) for i in range(self.n)]

    def wedge_pair(self, u, state):
        size = sum(x.re ** 2 + x.im ** 2 for x in u)
        out = self.fock.create(u, self.fock.create(self.partner(u), state))
        return {s: x.over(size) for s, x in out.items()}

    def projection(self, rng, pairs):
        n, p, basis = self.n, zero(self.n), []
        while len(basis) < pairs:
            u = [G(rng.randint(-2, 2), rng.randint(-2, 2)) for _ in range(n)]
            image = [sum((p[i][k] * u[k] for k in range(n)), ZERO) for i in range(n)]
            u = [x - y for x, y in zip(u, image)]
            size = sum(x.re ** 2 + x.im ** 2 for x in u)
            if size:
                basis.append(u)
                for v in (u, self.partner(u)):
                    p = [[p[i][k] + (v[i] * v[k].bar()).over(size) for k in range(n)] for i in range(n)]
        state = {0: ONE}
        for u in reversed(basis):
            state = self.wedge_pair(u, state)
        return p, state

    def letter(self, i, state):
        up = self.fock.create(self.plus_j[i], state)
        return add(up, self.fock.remove(self.minus[i], state))

    def word(self, letters, state):
        for i in reversed(letters):
            state = self.letter(i, state)
        return state


def test_ward():
    """Identity (A): the doubled Berezin integral with I_F against one excitation of the filled ket."""
    rng = Random(5)
    model = Model([(1, 0), (1, 1), (-1, 0)], [F(2, 3), F(-5, 4)])
    n, one = model.n, unit(model.n)
    gamma, c, f = model.gamma, model.c, model.f
    sizes = []
    for pairs in range(4):
        p, ket = model.projection(rng, pairs)
        check(mul(p, p) == p, "projection")
        d = lin((1, mul(model.plus, p)), (1, model.minus), (-1, mul(model.minus, p)))
        check(mul(gamma, mul(p, gamma)) != p or pairs in (0, 3), "chirality is mixed")
        check(mul(flip(d), c) == mul(c, d), "charge relation")
        check(lin((1, mul(gamma, d)), (1, mul(d, gamma))) == lin((2, mul(d, mul(gamma, d)))), "Ginsparg-Wilson")
        big = blocks(mul(c, d), zero(n), zero(n), lin((-1, c)))
        ell = blocks(mul(gamma, lin((1, one), (-1, d))), gamma, mul(gamma, d), zero(n))
        wide = blocks(f, zero(n), zero(n), f)
        g = lin((F(1, 2), mul(wide, ell)), (F(1, 2), mul(ell, wide)))
        summed = [[x + y for x, y in zip(r, q)] for r, q in zip(g[:n], g[n:])]
        rotated = mul(f, gamma)
        check(summed == [r + r for r in rotated], "the centered letter rotates at its site")
        index = tr(mul(rotated, lin((1, one), (-1, d))))
        check(tr(g) == index, "trace of the generator")
        check(index == tr(mul(model.plus, f)) - tr(mul(p, f)), "the index density from the two filled ranges")
        form = lin((1, mul(flip(g), big)), (1, mul(big, g)))
        check(flip(form) == lin((-1, form)), "the current form is antisymmetric")
        inserted = {1 << i | 1 << j: form[i][j] for i, j in combinations(range(2 * n), 2) if form[i][j]}
        weight = gauss(big)
        marked = times(inserted, weight)
        full, half = (1 << 2 * n) - 1, (1 << n) - 1
        norm = gauss(lin((-1, c)))[half]
        excite = mul(lin((1, one), (-1, p)), mul(f, p))
        commutator = lin((1, mul(f, p)), (-1, mul(p, f)))
        check(excite == mul(lin((1, one), (-1, p)), mul(commutator, p)), "only the commutator enters")
        moved = model.fock.second(excite, ket)
        total = 0
        for k in (0, 2, 4):
            for letters in combinations(range(n), k):
                word = {0: ONE}
                for i in letters:
                    word = times(word, {1 << i: ONE, 1 << n + i: ONE})

                def read(poly):
                    out = ZERO
                    for m, x in word.items():
                        if full ^ m in poly:
                            z = x * poly[full ^ m]
                            out = out + (-z if sign(m, full ^ m) else z)
                    return out

                phase = ONE if k % 4 == 0 else -ONE
                plain = phase * model.fock.pair(model.omega, model.word(letters, ket))
                right = phase * model.fock.pair(model.omega, model.word(letters, moved))
                scale = norm.re
                check(read(weight) == G(scale) * plain, "Words (3)")
                check(read(marked) == G(scale) * right, "identity (A)")
                charge = sum((rotated[i][i] for i in letters), ZERO)
                check(right == (index - charge) * plain, "the Ward identity with the charges of the letters")
                total += bool(right)
        sizes.append(total)
    check(sizes[1] > 0 and sizes[2] > 0, "the insertion is not zero")


def test_order():
    """Beside letters at other sites the excitation is the two-slot row and the scalar tr(P_+ C)."""
    rng = Random(8)
    model = Model([(1, 0), (-1, 0), (1, 1), (-1, 1)], [F(1), F(0)])
    n = model.n
    near = [i for i in range(n) if model.site[i] == 0]
    away = [i for i in range(n) if model.site[i] == 1]
    rows = same = whole = 0
    for trial in range(3):
        _, ket = model.projection(rng, 2)
        c = zero(n)
        for i, j in product(near, repeat=2):
            c[i][j] = G(rng.randint(-2, 2), rng.randint(-2, 2))
        moved = model.fock.second(c, ket)
        scalar = tr(mul(model.plus, c))
        mixed = mul(model.plus, mul(c, model.minus))
        # a_+^dagger = J^T X_+, so the mixed block is X_+^T J C_{+-} X_-.
        row = mul(model.j, mixed)
        for k in (0, 2, 4):
            for letters in combinations(away, k):
                left = model.fock.pair(model.omega, model.word(letters, moved))
                right = scalar * model.fock.pair(model.omega, model.word(letters, ket))
                for i, j in product(near, repeat=2):
                    if row[i][j]:
                        z = model.fock.pair(model.omega, model.word(letters + (i, j), ket))
                        right = right + row[i][j] * z
                check(left == right, "two slots and a scalar")
                empty = model.fock.pair(model.omega, model.word(letters, ket))
                rows += left != scalar * empty
                whole += left != right + (tr(c) - scalar) * empty
        # With a letter at the same site there is one more term. The two letters have opposite chirality.
        letters = (near[0], away[2])
        left = model.fock.pair(model.omega, model.word(letters, moved))
        right = scalar * model.fock.pair(model.omega, model.word(letters, ket))
        for i, j in product(near, repeat=2):
            if row[i][j]:
                right = right + row[i][j] * model.fock.pair(model.omega, model.word(letters + (i, j), ket))
        same += left != right
    check(rows >= 4, "control: the row is needed")
    check(whole >= 4, "control: the scalar is not the full trace")
    check(same == 3, "control: a letter at the same site gives one more term")


def bracket(a, b):
    return lin((1, mul(a, b)), (-1, mul(b, a)))


def partitions(items):
    """Set partitions with increasing blocks."""
    if not items:
        yield []
        return
    first, rest = items[0], items[1:]
    for k in range(len(rest) + 1):
        for others in combinations(rest, k):
            for tail in partitions([i for i in rest if i not in others]):
                yield [(first,) + others] + tail


def test_several():
    """Several densities on one filled state: the sum over set partitions and all Ward identities."""
    rng = Random(3)
    model = Model([(1, 0), (-1, 0), (1, 1), (-1, 1), (1, 2)], [F(0)] * 3)
    n, one, fock = model.n, unit(model.n), model.fock
    for pairs, number in ((2, 2), (3, 2), (2, 3)):
        p, ket = model.projection(rng, pairs)
        values = [[F(rng.randint(-3, 3), rng.randint(1, 3)) for _ in range(3)] for _ in range(number)]
        fs = [[[G(v[model.site[i]]) if i == j else ZERO for j in range(n)] for i in range(n)] for v in values]
        filled = [tr(mul(p, f)) for f in fs]
        index = [tr(mul(model.plus, f)) - x for f, x in zip(fs, filled)]
        c = [mul(lin((1, one), (-1, p)), mul(f, p)) for f in fs]
        for i, j in product(range(number), repeat=2):
            check(mul(c[i], c[j]) == zero(n), "two excitations commute")
            diff = [[(fs[i][x][x] - fs[i][y][y]) * c[j][x][y] for y in range(n)] for x in range(n)]
            check(bracket(fs[i], c[j]) == diff, "kernel of the commutator")
        left = ket
        for f, x in reversed(list(zip(fs, filled))):
            left = add(fock.second(f, left), left, -x)
        right = {}
        for part in partitions(list(range(number))):
            state = ket
            for block in sorted(part, key=max):
                m = c[block[-1]]
                for i in reversed(block[:-1]):
                    m = bracket(fs[i], m)
                state = fock.second(m, state)
            right = add(right, state)
        check(left == right, "the sum over set partitions")
        for k in (0, 2, 4):
            for letters in combinations(range(n), k):
                if k == 4 and rng.random() < .8:
                    continue
                want = fock.pair(model.omega, model.word(letters, ket))
                for x, v in zip(index, values):
                    want = (x - sum((model.gamma[i][i] * G(v[model.site[i]]) for i in letters), ZERO)) * want
                check(fock.pair(model.omega, model.word(letters, left)) == want, "several Ward identities at once")


def test_paths():
    """Routing of F_x - F_y along averaged shortest coordinate paths on a small torus."""
    rng = Random(6)
    side = 5
    sites = list(product(range(side), repeat=2))
    f = {x: F(rng.randint(-9, 9)) for x in sites}

    def offsets(x, y):
        return tuple(min(range(-side, side + 1), key=lambda u: (abs(u), u) if (u - b + a) % side == 0 else (99, u))
                     for a, b in zip(x, y))

    def route(x, y):
        """Weights of the oriented links (tail, axis) on the path from x to y."""
        out, d = {}, offsets(x, y)
        for order in ((0, 1), (1, 0)):
            here = list(x)
            for axis in order:
                step = 1 if d[axis] > 0 else -1
                for _ in range(abs(d[axis])):
                    there = here[:]
                    there[axis] = (there[axis] + step) % side
                    link = (tuple(here if step > 0 else there), axis)
                    out[link] = out.get(link, F(0)) + F(step, 2)
                    here = there
        return out

    def turn(x, axis):
        return tuple(-u % side if i == axis else u for i, u in enumerate(x))

    for x in ((0, 0), (1, 3)):
        for y in sites:
            path, total = route(x, y), F(0)
            for (tail, axis), w in path.items():
                head = tuple((u + (i == axis)) % side for i, u in enumerate(tail))
                total += w * (f[head] - f[tail])
            check(f[x] - f[y] == -total, "the sign of the routed gradient")
            check(sum(abs(w) for w in path.values()) == sum(map(abs, offsets(x, y))), "length of the path")
            image = {}
            for (tail, axis), w in path.items():
                if axis == 0:
                    tail = ((tail[0] + 1) % side, tail[1])
                image[turn(tail, 0), axis] = -w if axis == 0 else w
            check(image == route(turn(x, 0), turn(y, 0)), "covariance under a reflection")
            image = {(tail[::-1], 1 - axis): w for (tail, axis), w in path.items()}
            check(image == route(x[::-1], y[::-1]), "covariance under the exchange of the axes")


def spin():
    def kron(a, b):
        return [[x * y for x in r for y in q] for r in a for q in b]

    one, s1 = [[ONE, ZERO], [ZERO, ONE]], [[ZERO, ONE], [ONE, ZERO]]
    s2, s3 = [[ZERO, -I], [I, ZERO]], [[ONE, ZERO], [ZERO, -ONE]]
    gamma = [kron(s1, s1), kron(s1, s2), kron(s1, s3), kron(s2, one)]
    five = mul(mul(gamma[0], gamma[1]), mul(gamma[2], gamma[3]))
    j = mul(gamma[1], gamma[3])
    check(mul(j, j) == lin((-1, unit(4))), "square of J")
    for g in gamma:
        check(mul(j, [[x.bar() for x in r] for r in g]) == mul(g, j), "J and complex conjugation")
    c = lin((-1, mul(j, five)))
    ci = [r[:] for r in lin((-1, c))]
    check(mul(c, ci) == unit(4) and flip(c) == lin((-1, c)), "charge matrix")
    return gamma, five, j, c, ci


def test_normal():
    """The value of the row at zero momentum, and its size and sign against the current R."""
    gamma, five, j, c, ci = spin()
    half = F(1, 2)
    up, down = lin((half, unit(4)), (half, five)), lin((half, unit(4)), (-half, five))
    plus = [i for i in range(4) if up[i][i]]
    minus = [i for i in range(4) if down[i][i]]
    for g in gamma:
        # H(k) = five (-1 + i k g) + O(k^2) has the square 1 + O(k^2), so this is also its sign.
        slope = mul(five, lin((I, g)))
        check(lin((1, mul(five, slope)), (1, mul(slope, five))) == zero(4), "the square has no linear term")
        change = lin((half, slope))
        check(mul(down, mul(change, down)) == zero(4) == mul(up, mul(change, up)), "the slope is mixed")
        # Multiplication by the coordinate is i d/dk.
        graph = mul(up, mul(lin((I, change)), down))
        check(graph == lin((-half, mul(up, mul(g, down)))), "value of the excitation")
        row = mul(j, graph)
        both = lin((half, row), (-half, flip(row)))
        check(both == lin((-F(1, 4), mul(c, mul(g, five)))), "minus one quarter of X C gamma five X")
    for mu, g in enumerate(gamma):
        s = mul(g, five)
        check(mul(s, five) == lin((-1, mul(five, s))), "a reflection of an axis changes the chirality")
        for nu, h in enumerate(gamma):
            check(mul(s, h) == lin((-1 if mu == nu else 1, mul(h, s))), "and keeps the Wilson kernel")
    # The current in field order is j = -(1/4) xi C gamma_mu five xi.
    current = [lin((-F(1, 4), mul(c, mul(g, five)))) for g in gamma]
    t = [mul(g, ci) for g in gamma]
    for b, bd in product(plus, minus):
        total = zero(4)
        for mu in range(4):
            total = lin((1, total), (t[mu][b][bd], current[mu]))
        want = zero(4)
        want[b][bd], want[bd][b] = G(half), G(-half)
        check(total == want, "the spinor components of j are xi_b xi_bd")
    # Charges: contraction <xi xi^T> = -(1/pi^2) x C^-1/|x|^4 and the sphere average pi^2/2.
    charge = zero(4)
    for mu in range(4):
        # flux on xi(0): -oint n_mu j_mu, two contractions, xi^T (2 current) (contraction)
        charge = lin((1, charge), (F(1, 2) * 2, mul(current[mu], mul(gamma[mu], ci))))
    check(flip(charge) == five, "the flux of j on the letters is the chirality")
    rng = Random(2)
    for _ in range(3):
        a = [[G(rng.randint(-3, 3)) for _ in range(4)] for _ in range(4)]
        field = zero(4)
        for m, n in product(range(4), repeat=2):
            if m != n:
                field = lin((1, field), (a[m][n] - a[n][m], mul(gamma[m], gamma[n])))
        flux = zero(4)
        for mu in range(4):
            flux = lin((1, flux), (half, mul(mul(field, gamma[mu]), mul(gamma[mu], ci))))
        check(flux == lin((2, mul(field, ci))), "the free charge on a letter has c_1 = 2")
        for b, bd, al in product(plus, minus, plus):
            left = [ZERO] * 4
            for mu in range(4):
                left = [x + t[mu][b][bd] * y for x, y in zip(left, mul(field, gamma[mu])[al])]
            want = [ZERO] * 4
            want[bd] = G(2) * mul(field, ci)[al][b]
            check(left == want, "the supercurrent is the charge on xi_b xi_bd")


def test_recursion():
    """The effective reading of a row whose own reading was removed, in a linear model with one reading."""
    rng = Random(4)
    last, size = None, 3
    for depth in (3, 5, 7):
        ratios = [F(3 ** (3 + k // 2)) for k in range(depth)]
        rand = lambda c: F(rng.randint(-6, 6), 6) * c
        # One step maps (reading, rest) at the level s + 1 to the level s.
        steps = []
        for ratio in ratios:
            steps.append((F(rng.randint(4, 8), 6) / ratio ** 3, [rand(1 / ratio ** 4) for _ in range(size)],
                          [rand(1 / ratio ** 3) for _ in range(size)],
                          [[rand(F(1, size) / ratio ** 4) for _ in range(size)] for _ in range(size)]))

        def step(s, v):
            m, u, w, k = steps[s]
            return (m * v[0] + sum(a * b for a, b in zip(u, v[1])),
                    [a * v[0] + sum(x * y for x, y in zip(r, v[1])) for a, r in zip(w, k)])

        # Columns with the reading one, and their matrices.
        column, matrix = {depth: (F(1), [F(0)] * size)}, {}
        for s in reversed(range(depth)):
            out = step(s, column[s + 1])
            matrix[s] = out[0]
            column[s] = (F(1), [x / out[0] for x in out[1]])
        # The row starts without a reading. z is the reading that comes back, q the rest without a reading.
        row, q, z = {depth: (F(0), [rand(1) for _ in range(size)])}, {}, {}
        q[depth] = row[depth]
        for s in reversed(range(depth)):
            row[s] = step(s, row[s + 1])
            out = step(s, q[s + 1])
            z[s] = out[0]
            q[s] = (out[0] - z[s], [x - z[s] * y for x, y in zip(out[1], column[s][1])])
            check(q[s][0] == 0, "the rest has no reading")
        total = sum(z[s] / prod(matrix[i] for i in range(s, depth)) for s in range(depth))
        for s in range(depth):
            down = prod(matrix[i] for i in range(s, depth))
            back = sum(z[i] / prod(matrix[k] for k in range(i, s)) for i in range(s))
            for c, sense in ((down * total - back, True), (down * total + back, False), (-down * total - back, False)):
                same = row[s] == (c + q[s][0], [c * x + y for x, y in zip(column[s][1], q[s][1])])
                if sense:
                    check(same, "the row is the column of the effective reading, minus the late part, plus the rest")
                elif back and total:
                    check(not same, "control: another sign fails")
        # |matrix| >= 2/3 ratio^-3 and the other blocks have rows of the size ratio^-4 at most.
        bound = sum(F(4) ** (k + 1) / prod(ratios[depth - 1 - i] for i in range(k + 1)) for k in range(depth))
        check(abs(total) <= bound, "the effective reading is small")
        check(last is None or bound < last, "its bound decreases with the cutoff")
        last = bound


def prod(values):
    out = F(1)
    for v in values:
        out *= v
    return out


if __name__ == "__main__":
    for test in (test_ward, test_order, test_several, test_paths, test_normal, test_recursion):
        before = COUNT
        test()
        print(f"{test.__name__[5:]:<10}{COUNT - before:>6}")
    print(f"{'all':<10}{COUNT:>6} exact comparisons, no failure")
