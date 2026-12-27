"""Exact checks for the cross-family review of the joint covariance series.

Written from the statements of the notes. No code of the authors is used.
All comparisons are in rational or Gaussian rational numbers. Nothing here
tests an estimate, a limit or the November inputs.
"""

from fractions import Fraction as F
from itertools import combinations, permutations, product
from math import comb
from random import Random

COUNT = 0


def check(condition, text):
    global COUNT
    COUNT += 1
    if not condition:
        raise AssertionError(text)


# ---------------------------------------------------------------- matrices
def zeros(n, m):
    return [[F(0)] * m for _ in range(n)]


def identity(n):
    return [[F(int(i == j)) for j in range(n)] for i in range(n)]


def mul(a, b):
    columns = list(zip(*b))
    return [[sum((x * y for x, y in zip(row, col) if x and y), F(0)) for col in columns] for row in a]


def add(a, b, s=1):
    return [[x + s * y for x, y in zip(r, q)] for r, q in zip(a, b)]


def scale(c, a):
    return [[c * x for x in row] for row in a]


def transpose(a):
    return [list(col) for col in zip(*a)]


def trace(a):
    return sum(a[i][i] for i in range(len(a)))


def det(a):
    a = [row[:] for row in a]
    n, value = len(a), F(1)
    for c in range(n):
        p = next((r for r in range(c, n) if a[r][c] != 0), None)
        if p is None:
            return F(0)
        if p != c:
            a[c], a[p] = a[p], a[c]
            value = -value
        value *= a[c][c]
        for r in range(c + 1, n):
            if a[r][c] != 0:
                q = a[r][c] / a[c][c]
                a[r] = [x - q * y for x, y in zip(a[r], a[c])]
    return value


def inverse(a):
    n = len(a)
    w = [row[:] + e for row, e in zip(a, identity(n))]
    for c in range(n):
        p = next(r for r in range(c, n) if w[r][c] != 0)
        w[c], w[p] = w[p], w[c]
        q = w[c][c]
        w[c] = [x / q for x in w[c]]
        for r in range(n):
            if r != c and w[r][c] != 0:
                q = w[r][c]
                w[r] = [x - q * y for x, y in zip(w[r], w[c])]
    return [row[n:] for row in w]


def adjugate(a):
    n = len(a)
    out = zeros(n, n)
    for i in range(n):
        for j in range(n):
            minor = [[a[r][c] for c in range(n) if c != j] for r in range(n) if r != i]
            out[j][i] = (-1) ** (i + j) * det(minor)
    return out


def random_matrix(rng, n, m, top=3):
    return [[F(rng.randint(-top, top)) for _ in range(m)] for _ in range(n)]


# -------------------------------------------------- 1. the Wick prediction
PAIRS = list(combinations(range(4), 2))


def pfaffian(a):
    n = len(a)
    if n == 0:
        return F(1)
    total = F(0)
    for j in range(1, n):
        if a[0][j] != 0:
            rest = [k for k in range(1, n) if k != j]
            total += (-1) ** (j - 1) * a[0][j] * pfaffian([[a[p][q] for q in rest] for p in rest])
    return total


def wick_matrix(species, zx, zy):
    """Connected matrix of the six mixed bilinears at two points.

    A species is (S, U, V): S is the covariance from x to y, and U, V are the
    antisymmetric covariances at coinciding points. Three colors are summed.
    Every four-slot expectation is a Pfaffian.
    """
    raw = zeros(6, 6)
    for (p, (i, j)), (q, (k, l)) in product(enumerate(PAIRS), enumerate(PAIRS)):
        value = F(0)
        for one, two in product(range(len(species)), repeat=2):
            for a, b in product(range(3), repeat=2):
                slots = [("x", one, i, a), ("x", one, j, a), ("y", two, k, b), ("y", two, l, b)]

                def pair(u, v):
                    if u[1] != v[1] or u[3] != v[3]:
                        return F(0)
                    s, cx, cy = species[u[1]]
                    if u[0] == "x" and v[0] == "y":
                        return s[u[2]][v[2]]
                    if u[0] == "y" and v[0] == "x":
                        return -s[v[2]][u[2]]
                    return (cx if u[0] == "x" else cy)[u[2]][v[2]]

                matrix = [[F(0)] * 4 for _ in range(4)]
                for u in range(4):
                    for v in range(u + 1, 4):
                        matrix[u][v] = pair(slots[u], slots[v])
                        matrix[v][u] = -matrix[u][v]
                value += pfaffian(matrix) - matrix[0][1] * matrix[2][3]
        raw[p][q] = value
    return mul(mul(zx, raw), transpose(zy))


def exterior_square(s):
    return [[s[i][k] * s[j][l] - s[i][l] * s[j][k] for k, l in PAIRS] for i, j in PAIRS]


def cycle(a, b, c, d):
    return mul(mul(a, adjugate(b)), mul(c, adjugate(d)))


def statistic(a, b, c, d):
    t = cycle(a, b, c, d)
    return det(t) ** 2 * trace(t) ** 3 - trace(adjugate(t)) ** 3


def antisymmetric(rng):
    m = random_matrix(rng, 4, 4, 2)
    return add(m, transpose(m), -1)


def test_wick():
    rng = Random(20261227)
    for _ in range(3):
        s, zx, zy = random_matrix(rng, 4, 4), random_matrix(rng, 6, 6), random_matrix(rng, 6, 6)
        found = wick_matrix([(s, antisymmetric(rng), antisymmetric(rng))], zx, zy)
        predicted = scale(F(-3), mul(mul(zx, exterior_square(s)), transpose(zy)))
        check(found == predicted, "the crossing formula (3)")

    def four(make_s, make_z, copies=1):
        z = [make_z() for _ in range(4)]
        out = []
        for x, y in ((0, 2), (1, 2), (1, 3), (0, 3)):
            total = zeros(6, 6)
            for _ in range(copies):
                total = add(total, scale(F(-3), exterior_square(make_s())))
            out.append(mul(mul(z[x], total), transpose(z[y])))
        return out

    full = lambda: random_matrix(rng, 4, 4)
    mixing = lambda: random_matrix(rng, 6, 6, 2)
    nonzero_cycles = 0
    for _ in range(6):
        data = four(full, mixing)
        nonzero_cycles += det(cycle(*data)) != 0
        check(statistic(*data) == 0, "the statistic on a regular Wick tuple")
    check(nonzero_cycles >= 3, "the regular tuples are not all singular")
    # Singular S or Z need no test: the statistic is a polynomial in their entries. A tuple that is not
    # of the Wick form is not in the zero set in general.
    check(statistic(*[random_matrix(rng, 6, 6) for _ in range(4)]) != 0, "a general tuple")
    # What the statistic does not exclude: two independent species, or a mixture of two laws.
    check(statistic(*four(full, mixing, copies=2)) != 0, "two species are not covered")


def test_value():
    def invariant(b):
        diagonal = [b, b, 1, 1, 1, 1]
        return sum(diagonal) ** 3 - b * b * sum(1 / F(x) for x in diagonal) ** 3

    check(invariant(F(1, 16)) == F(-57375, 512), "limit of the scaled cycle")
    for n in range(1, 60):
        b = F(n, 60)
        check(invariant(b) == 8 * (b - 1) ** 3 * (b + 1) / b, "factorization")
        check(invariant(b) < 0, "no zero for a ratio of logarithms below one")
    check(invariant(F(1)) == 0, "no signal without a logarithm")

    # The whole cycle from the leading matrices at two lengths, with exact logarithms' ratio t.
    beta, alpha = F(7, 3), F(5, 2)
    u = [F(1, 2)] * 4
    block = zeros(6, 6)
    block[0][1] = block[1][0] = beta
    for i in range(4):
        for j in range(4):
            block[2 + i][2 + j] = alpha * (2 * u[i] * u[j] - int(i == j))

    def leading(r, log):
        d = [1 / log, 1 / log, F(1), F(1), F(1), F(1)]
        return [[block[i][j] * d[i] * d[j] / r**6 for j in range(6)] for i in range(6)]

    for num, den in ((1, 2), (2, 3), (5, 7)):
        lr, ls = F(num), F(den)
        s, r = F(1, 100), F(1, 10)
        small, large = leading(s, ls), leading(r, lr)
        tuple4 = (small, transpose(large), transpose(small), large)
        ratio = mul(mul(tuple4[0], inverse(tuple4[1])), mul(tuple4[2], inverse(tuple4[3])))
        ratio = scale((s / r) ** 12, ratio)
        w = trace(ratio) ** 3 - det(ratio) * trace(inverse(ratio)) ** 3
        check(w == invariant((lr / ls) ** 4), "the cycle gives the fourth power of the ratio")
        check(statistic(*tuple4) != 0, "nonzero statistic")


# --------------------------------------------- 2. the measured point labels
class Gauss:
    """Gaussian rational numbers."""

    __slots__ = ("re", "im")

    def __init__(self, re, im=0):
        self.re, self.im = F(re), F(im)

    def __add__(self, o):
        return Gauss(self.re + o.re, self.im + o.im)

    def __mul__(self, o):
        return Gauss(self.re * o.re - self.im * o.im, self.re * o.im + self.im * o.re)

    def conj(self):
        return Gauss(self.re, -self.im)


POWER = [Gauss(1), Gauss(0, 1), Gauss(-1), Gauss(0, -1)]


def plane_covariances():
    """Covariances of faces and clovers of a free link field on the torus of side four.

    The propagator is one over the sum of the squared lattice momenta, without the zero mode.
    A clover is the mean of the four faces of its plane that contain the site.
    """
    planes = PAIRS
    corner = {p: ("X", p) for p in planes}
    labels = [("Y", p) for p in planes] + [corner[p] for p in planes]
    total = {(s, t): F(0) for s in labels for t in labels}
    for k in product(range(4), repeat=4):
        if not any(k):
            continue
        shift = [POWER[x % 4] for x in k]
        back = [POWER[-x % 4] for x in k]
        weight = F(1, sum(2 * (1 - s.re) for s in shift))
        rows = {}
        for mu, nu in planes:
            face = [Gauss(0) for _ in range(4)]
            face[nu] = shift[mu] + Gauss(-1)
            face[mu] = (shift[nu] + Gauss(-1)) * Gauss(-1)
            base = back[mu] * back[nu]
            mean = (Gauss(1) + back[mu]) * (Gauss(1) + back[nu]) * Gauss(F(1, 4))
            rows[("X", (mu, nu))] = [base * f for f in face]
            rows[("Y", (mu, nu))] = [mean * f for f in face]
        for s in labels:
            for t in labels:
                value = Gauss(0)
                for x, y in zip(rows[s], rows[t]):
                    value = value + x.conj() * y
                total[s, t] += value.re * weight
    return {key: value / 256 for key, value in total.items()}


def test_columns():
    cov = plane_covariances()
    kappa = cov[("Y", (0, 1)), ("Y", (0, 1))]
    check(0 < kappa < F(1, 2), "variance of a clover")
    for p in PAIRS:
        for q in PAIRS:
            same = p == q
            check(cov[("Y", p), ("Y", q)] == (kappa if same else 0), "clovers of different planes")
            check(cov[("X", p), ("Y", q)] == (kappa if same else 0), "a corner face against the clovers")
            check(cov[("X", p), ("Y", q)] - cov[("Y", p), ("Y", q)] == 0, "the difference is orthogonal")
    check(cov[("X", (0, 1)), ("X", (0, 1))] > kappa, "the difference is not zero")
    check(cov[("X", (0, 1)), ("X", (0, 2))] != 0, "the two spatial faces are correlated")


def rotation(rng, n=4):
    """A rational rotation by the Cayley transform."""
    while True:
        m = random_matrix(rng, n, n, 2)
        w = add(m, transpose(m), -1)
        if det(add(identity(n), w)) != 0:
            return mul(add(identity(n), w, -1), inverse(add(identity(n), w)))


def two_copies(m):
    out = zeros(12, 12)
    for i in range(6):
        for j in range(6):
            out[i][j] = out[6 + i][6 + j] = m[i][j]
    return out


def quadratic(g, x):
    return sum(x[i] * g[i][j] * x[j] for i in range(len(x)) for j in range(len(x)))


def test_action():
    rng = Random(16)
    for _ in range(3):
        two = random_matrix(rng, 2, 2)
        two = add(mul(two, transpose(two)), identity(2))
        a = zeros(12, 12)
        for s, t, i in product(range(2), range(2), range(6)):
            a[6 * s + i][6 * t + i] = two[s][t]
        b = random_matrix(rng, 12, 4)
        shift = mul(inverse(a), b)
        residual = random_matrix(rng, 4, 4)
        residual = add(mul(residual, transpose(residual)), identity(4))
        d = add(residual, mul(transpose(b), shift))
        g = zeros(16, 16)
        for i, j in product(range(12), repeat=2):
            g[i][j] = a[i][j]
        for i, j in product(range(12), range(4)):
            g[i][12 + j] = g[12 + j][i] = b[i][j]
        for i, j in product(range(4), repeat=2):
            g[12 + i][12 + j] = d[i][j]

        def action(u):
            r = two_copies(exterior_square(u))
            top = mul(add(r, identity(12), -1), shift)
            m = zeros(16, 16)
            for i, j in product(range(12), repeat=2):
                m[i][j] = r[i][j]
            for i, j in product(range(12), range(4)):
                m[i][12 + j] = top[i][j]
            for i in range(4):
                m[12 + i][12 + i] = F(1)
            return m, r

        u, v = rotation(rng), rotation(rng)
        check(mul(u, transpose(u)) == identity(4) and det(u) == 1, "a proper rotation")
        mu, ru = action(u)
        mv, _ = action(v)
        muv, _ = action(mul(u, v))
        check(mul(mul(transpose(mu), g), mu) == g, "the action keeps the Gram matrix")
        check(mul(mu, mv) == muv, "the action is a group law")
        naive = [row[:] for row in mu]
        for i, j in product(range(12), range(4)):
            naive[i][12 + j] = F(0)
        check(mul(mul(transpose(naive), g), naive) != g, "fixing the four spatial labels fails")


# ------------------------------------------------ 3. spin, reversal, births
def kron(a, b):
    return [[mulc(x, y) for x in ra for y in rb] for ra in a for rb in b]


def mulc(x, y):
    return x * y


def gauss_mul(a, b):
    n, m, l = len(a), len(b[0]), len(b)
    out = []
    for i in range(n):
        row = []
        for j in range(m):
            v = Gauss(0)
            for k in range(l):
                v = v + a[i][k] * b[k][j]
            row.append(v)
        out.append(row)
    return out


def gauss_equal(a, b, sign=1):
    return all(x.re == sign * y.re and x.im == sign * y.im for r, q in zip(a, b) for x, y in zip(r, q))


def clifford():
    one = [[Gauss(1), Gauss(0)], [Gauss(0), Gauss(1)]]
    s1 = [[Gauss(0), Gauss(1)], [Gauss(1), Gauss(0)]]
    s2 = [[Gauss(0), Gauss(0, -1)], [Gauss(0, 1), Gauss(0)]]
    s3 = [[Gauss(1), Gauss(0)], [Gauss(0), Gauss(-1)]]
    gamma = [kron(s1, s1), kron(s1, s2), kron(s1, s3), kron(s2, one)]
    five = gauss_mul(gauss_mul(gamma[0], gamma[1]), gauss_mul(gamma[2], gamma[3]))
    products = {}
    for k in range(5):
        for c in combinations(range(4), k):
            m = kron(one, one)
            for i in c:
                m = gauss_mul(m, gamma[i])
            products[c] = m
    # The charge matrix is a product of gammas with the symmetry types that the notes state.
    good = []
    for c, m in products.items():
        t = transpose(m)
        types = gauss_equal(t, m, -1)
        types = types and gauss_equal(gauss_mul(m, five), gauss_mul(five, m))
        for g in gamma:
            cg = gauss_mul(m, g)
            types = types and gauss_equal(transpose(cg), cg)
            cg5 = gauss_mul(cg, five)
            types = types and gauss_equal(transpose(cg5), cg5, -1)
        if types:
            good.append(m)
    check(len(good) == 1, "one charge matrix with these symmetries")
    return gamma, five, good[0], kron(one, one)


def test_spin():
    gamma, five, c, _ = clifford()
    # C times itself is a number, so it is proportional to its inverse.
    square = gauss_mul(c, c)
    check(all((x.re, x.im) == ((square[0][0].re, square[0][0].im) if i == j else (0, 0))
              for i, r in enumerate(square) for j, x in enumerate(r)), "square of the charge matrix")
    for i, j in combinations(range(4), 2):
        s = gauss_mul(gamma[i], gamma[j])
        check(gauss_equal(gauss_mul(s, c), gauss_mul(c, transpose(s)), -1), "a rotation keeps the pairing")
    for g in [five] + [gauss_mul(g, five) for g in gamma]:
        check(not gauss_equal(gauss_mul(g, c), gauss_mul(c, transpose(g)), -1), "a chiral generator does not")


def matchings(slots):
    if not slots:
        yield []
        return
    for k in range(1, len(slots)):
        for rest in matchings(slots[1:k] + slots[k + 1:]):
            yield [(slots[0], slots[k])] + rest


def test_four_points():
    """Four mass bilinears of a free adjoint Majorana field: the connected function is not zero.

    The covariance is slash(u)/|u|^4 times the inverse charge matrix, without the factor 1/pi^2.
    Slots 2v, 2v+1 belong to the vertex v. A Wick monomial has no contraction inside a vertex.
    """
    gamma, five, c, unit = clifford()
    norm = gauss_mul(c, c)[0][0]
    check(norm.im == 0 and abs(norm.re) == 1, "the inverse charge matrix is a sign times the charge matrix")

    def combine(terms):
        out = [[Gauss(0)] * 4 for _ in range(4)]
        for number, m in terms:
            out = [[x + Gauss(number) * y for x, y in zip(r, q)] for r, q in zip(out, m)]
        return out

    def covariance(u):
        square = sum(x * x for x in u)
        slash = combine([(x / square**2, g) for x, g in zip(u, gamma)])
        return combine([(norm.re, gauss_mul(slash, c))])

    vertex = {s: gauss_mul(c, combine([(F(1, 2), unit), (F(s, 2), five)])) for s in (1, -1)}

    def connected(points, signs):
        total = Gauss(0)
        for pairs in matchings(list(range(8))):
            if any(i // 2 == j // 2 for i, j in pairs):
                continue
            partner = {}
            for i, j in pairs:
                partner[i], partner[j] = j, i
            path, slot = [], 0
            while True:
                path.append((slot, slot ^ 1))
                slot = partner[slot ^ 1]
                if slot == 0:
                    break
            if len(path) < 4:
                continue
            flat = [k for pair in pairs for k in pair]
            sign = (-1) ** sum(flat[a] > flat[b] for a in range(8) for b in range(a + 1, 8))
            m = unit
            for enter, leave in path:
                b = vertex[signs[enter // 2]]
                m = gauss_mul(m, b if enter < leave else transpose(b))
                after = partner[leave]
                low, high = min(leave, after), max(leave, after)
                step = covariance([x - y for x, y in zip(points[low // 2], points[high // 2])])
                m = gauss_mul(m, step if leave < after else transpose(step))
            for i in range(4):
                # three colors run around the one cycle, and each vertex has the factor 1/2
                total = total + Gauss(F(3 * sign, 16)) * m[i][i]
        return total

    points = [[F(x) for x in y] for y in ((0, 0, 0, 0), (0, 1, 0, 0), (0, 0, 1, 0), (1, 0, 0, 1))]
    value = connected(points, (1, -1, 1, -1))
    check((value.re, value.im) == (F(-1, 12), 0), "the value -1/12 pi^-8 of Running, Theorem 4")
    doubled = connected([[2 * x for x in y] for y in points], (1, -1, 1, -1))
    check((doubled.re, doubled.im) == (F(-1, 12) / 2**12, 0), "its power of the distance")
    neutral = connected(points, (1, 1, 1, -1))
    check((neutral.re, neutral.im) == (0, 0), "zero for an unequal number of the two chiralities")


def test_signs():
    for j in range(8):
        order = list(range(2 * j))[::-1]
        inversions = sum(order[p] > order[q] for p in range(2 * j) for q in range(p + 1, 2 * j))
        check(inversions == j * (2 * j - 1), "inversions of the reversal")
        check((-1) ** inversions * (-1) ** j == 1, "j negative conjugate pairings are cancelled")


def test_births():
    rng = Random(3)
    for _ in range(5):
        widths = sorted({F(3) ** rng.randint(-4, 4) for _ in range(4)})
        steps = [w - v for w, v in zip(widths, [F(0)] + widths)]
        for i in range(len(widths)):
            for j in range(len(widths)):
                shared = sum(steps[k] for k in range(len(widths)) if k <= i and k <= j)
                check(shared == min(widths[i], widths[j]), "the increments give the smaller width")
                independent = widths[i] if i == j else F(0)
                check(i == j or shared != independent, "independent noise would lose the entry")
    for p in range(1, 6):
        u, v = F(3) ** p, F(1, 3) ** p
        check((u / v) ** 4 * 16 * v**2 * v**3 == 16 * u**4 * v, "volume of the strips")


# --------------------------------------------- 4. one estimate and one map
def poly_mul(p, q):
    out = [F(0)] * (len(p) + len(q) - 1)
    for i, x in enumerate(p):
        for j, y in enumerate(q):
            out[i + j] += x * y
    return out


def poly_diff(p, n):
    for _ in range(n):
        p = [k * x for k, x in enumerate(p)][1:] or [F(0)]
    return p


def poly_add(p, q):
    n = max(len(p), len(q))
    return [(p[i] if i < len(p) else F(0)) + (q[i] if i < len(q) else F(0)) for i in range(n)]


def poly_equal(p, q):
    return all(x == 0 for x in poly_add(p, [-x for x in q]))


def test_profiles():
    rng = Random(5)
    for p in range(1, 7):
        chi = [F(rng.randint(-3, 3)) for _ in range(9)]
        v = [F(rng.randint(-3, 3)) for _ in range(9)]
        right = [F(0)]
        for j in range(p + 1):
            term = poly_diff(poly_mul(poly_diff(chi, p - j), v), j)
            right = poly_add(right, [(-1) ** (p - j) * comb(p, j) * x for x in term])
        check(poly_equal(poly_mul(chi, poly_diff(v, p)), right), "moving the derivatives off the cutoff")
    delta = F(1, 32)
    for m in range(1, 40):
        shell = (2 * m + 1) ** 8 - (2 * m - 1) ** 8
        check(shell <= 16 * 3**7 * m**7, "size of a frequency shell")
    check(2 * (F(1, 4) - F(1, 32) - delta) == F(3, 8), "gap of the reflected profiles")


def test_evaluation():
    """The whole measured block in a toy law of one or two central signs."""

    def mean(f, n):
        return sum(F(f(*s)) for s in product((1, -1), repeat=n)) / 2**n

    first, second = (lambda s, t: 2 + 3 * s), (lambda s, t: 1 - 5 * t)
    joint = mean(lambda s, t: first(s, t) * second(s, t), 2)
    check(joint == mean(first, 2) * mean(second, 2), "separated groups factorize")
    check(mean(lambda s: s, 1) == 0 and mean(lambda s: s * s, 1) == 1, "overlapping groups do not")
    # Odd measured tags u, v with one contact c: a tag alone has mean zero, the pair has mean c.
    contact = F(3)
    alone, pair = F(0), contact
    check(pair != alone * alone, "a pair of tags is evaluated as a whole")


def test_center():
    """A center change of the links keeps every plaquette of the corrected background."""
    rng = Random(11)
    side, dim = 2, 3
    sites = list(product(range(side), repeat=dim))

    def step(x, mu):
        y = list(x)
        y[mu] = (y[mu] + 1) % side
        return tuple(y)

    for _ in range(4):
        lam = {(x, mu): rng.choice((0, 1)) for x in sites for mu in range(dim)}
        link = {e: rng.choice((1, -1)) for e in lam}
        moved = {e: (-1) ** lam[e] * link[e] for e in lam}
        for x in sites:
            for mu, nu in combinations(range(dim), 2):
                face = [(x, mu), (step(x, mu), nu), (step(x, nu), mu), (x, nu)]
                b = sum(lam[e] for e in face) % 2
                old = new = 1
                for e in face:
                    old, new = old * link[e], new * moved[e]
                check((-1) ** b * new == old, "corrected plaquette")
        # A loop that winds once is not bounded by a surface: its sign is a separate datum.
        loop = [((k, 0, 0), 0) for k in range(side)]
        sign = (-1) ** sum(lam[e] for e in loop)
        old = new = 1
        for e in loop:
            old, new = old * link[e], new * moved[e]
        check(new == sign * old, "response of a winding loop")


def test_orders():
    for m, q, p in product(range(6, 12), range(1, 5), range(1, 5)):
        if p <= q:
            check(4 * q - 1 + m * q - (m + 4) * q - 2 == -3, "summable shells of the joint test")
            check(4 * p - 1 - (4 * p + 2) == -3, "summable translates of the polynomial boxes")


if __name__ == "__main__":
    for test in (test_wick, test_value, test_columns, test_action, test_spin, test_four_points,
                 test_signs, test_births, test_profiles, test_evaluation, test_center, test_orders):
        before = COUNT
        test()
        print(f"{test.__name__[5:]:<14}{COUNT - before:>6}")
    print(f"{'all':<14}{COUNT:>6} exact comparisons, no failure")
