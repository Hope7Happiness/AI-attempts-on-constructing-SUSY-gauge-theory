"""Exact checks for the contact of one gluino bilinear beside measured rows.

Everything is done in rational or Gaussian rational numbers. The script tests the
finite identities of the note. It tests no estimate and no limit.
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


# ------------------------------------------------------------ matrices
def mul(a, b):
    cols = list(zip(*b))
    return [[sum((x * y for x, y in zip(r, c)), F(0)) for c in cols] for r in a]


def transpose(a):
    return [list(c) for c in zip(*a)]


def inverse(a):
    n = len(a)
    w = [r[:] + [F(int(i == j)) for j in range(n)] for i, r in enumerate(a)]
    for c in range(n):
        p = next((r for r in range(c, n) if w[r][c] != 0), None)
        if p is None:
            return None
        w[c], w[p] = w[p], w[c]
        q = w[c][c]
        w[c] = [x / q for x in w[c]]
        for r in range(n):
            if r != c and w[r][c] != 0:
                q = w[r][c]
                w[r] = [x - q * y for x, y in zip(w[r], w[c])]
    return [r[n:] for r in w]


def rank(a):
    a = [r[:] for r in a]
    done = 0
    for c in range(len(a[0])):
        p = next((r for r in range(done, len(a)) if a[r][c] != 0), None)
        if p is None:
            continue
        a[done], a[p] = a[p], a[done]
        for r in range(done + 1, len(a)):
            q = a[r][c] / a[done][c]
            a[r] = [x - q * y for x, y in zip(a[r], a[done])]
        done += 1
    return done


def random_matrix(rng, n, m, top=3):
    return [[F(rng.randint(-top, top)) for _ in range(m)] for _ in range(n)]


def skew(rng, n, terms):
    """A sum of the given number of random elementary skew forms, of rank at most twice this number."""
    out = [[F(0)] * n for _ in range(n)]
    for _ in range(terms):
        u, v = random_matrix(rng, 1, n)[0], random_matrix(rng, 1, n)[0]
        for i, j in product(range(n), repeat=2):
            out[i][j] += u[i] * v[j] - v[i] * u[j]
    return out


# ------------------------------------------------- a Grassmann algebra
# A polynomial is a dictionary from bit masks to numbers. Generators are ordered by their index.
def times(p, q):
    out = {}
    for a, x in p.items():
        for b, y in q.items():
            if a & b:
                continue
            swaps, high = 0, a >> 1
            while high:
                swaps += bin(high & b).count("1")
                high >>= 1
            out[a | b] = out.get(a | b, F(0)) + (-x * y if swaps & 1 else x * y)
    return {m: x for m, x in out.items() if x}


def plus(p, q, s=1):
    out = dict(p)
    for m, x in q.items():
        out[m] = out.get(m, F(0)) + s * x
    return {m: x for m, x in out.items() if x}


def scaled(c, p):
    return {m: c * x for m, x in p.items() if c * x}


def exponential(p):
    """The exponential of an even polynomial without constant term."""
    out, term, k = {0: F(1)}, {0: F(1)}, 0
    while term:
        k += 1
        term = scaled(F(1, k), times(term, p))
        out = plus(out, term)
    return out


def linear(coefficients, first):
    return {1 << (first + i): x for i, x in enumerate(coefficients) if x}


def quadratic(left, matrix, right, half=False):
    """The sum of left_i matrix_ij right_j for lists of odd polynomials."""
    out = {}
    for i, j in product(range(len(left)), range(len(right))):
        if matrix[i][j]:
            out = plus(out, scaled(matrix[i][j], times(left[i], right[j])))
    return scaled(F(1, 2), out) if half else out


def derivative(p, i):
    """The left derivative by the generator i."""
    out = {}
    for m, x in p.items():
        if m >> i & 1:
            below = bin(m & ((1 << i) - 1)).count("1")
            out[m ^ 1 << i] = -x if below & 1 else x
    return out


def integrate(p, n):
    """The coefficient of the product of the first n generators, on the left."""
    full = (1 << n) - 1
    return {m ^ full: x for m, x in p.items() if m & full == full}


def combine(matrix, vectors):
    """matrix times a column of odd polynomials."""
    out = []
    for row in matrix:
        total = {}
        for x, v in zip(row, vectors):
            if x:
                total = plus(total, scaled(x, v))
        out.append(total)
    return out


def substitute(p, n, images):
    """Replace the first n generators by odd polynomials in the others."""
    out = {}
    for m, x in p.items():
        term = {0: x}
        for i in range(n):
            if m >> i & 1:
                term = times(term, images[i])
        rest = m >> n << n
        out = plus(out, times(term, {rest: F(1)}))
    return out


def test_shift():
    """(7): the marked integral at fixed links, for regular and singular Dirac matrices."""
    rng = Random(27)
    n, equations, ordinary = 4, 3, 2
    singular = 0
    for trial in range(6):
        while True:
            c = skew(rng, n, 3)
            ci = inverse(c)
            if ci is not None:
                break
        s = skew(rng, n, trial % 3)
        singular += rank(s) < n
        d, b = mul(ci, s), skew(rng, n, 2)
        f, v = random_matrix(rng, equations, n), random_matrix(rng, ordinary, n)
        # Generators: letters 0..n-1, equation sources, ordinary sources.
        letters = [{1 << i: F(1)} for i in range(n)]
        xi = [{1 << (n + i): F(1)} for i in range(equations)]
        eta = [{1 << (n + equations + i): F(1)} for i in range(ordinary)]
        r = combine(transpose(v), eta)
        gaussian = quadratic(letters, s, letters, half=True)
        action = plus(plus(gaussian, quadratic(xi, mul(f, d), letters)), quadratic(r, IDENTITY[n], letters))
        # The centered bilinear: its fine contact is the reading of exp(theta C^-1 theta/2).
        contact = quadratic(letters, ci, letters, half=True)
        number = F(0)
        for i, j in product(range(n), repeat=2):
            number += b[i][j] * derivative(derivative(contact, j), i).get(0, F(0)) / 2
        mark = plus(quadratic(letters, b, letters, half=True), {0: number}, -1)
        left = integrate(times(mark, exponential(action)), n)

        # Phi(theta): use letters for the integration variables and new generators for theta.
        shift = n + equations + ordinary
        theta = [{1 << (shift + i): F(1)} for i in range(n)]
        phi = integrate(exponential(plus(gaussian, quadratic(theta, IDENTITY[n], letters))), n)
        phi = times(exponential(scaled(F(-1), quadratic(theta, ci, theta, half=True))), phi)
        phi = {m >> shift: x for m, x in phi.items()}
        kappa = combine(ci, [plus(x, y) for x, y in zip(combine(transpose(f), xi), r)])
        inside = times(quadratic(kappa, b, kappa, half=True), substitute(phi, n, r))
        bk = combine(transpose(b), kappa)
        for i, j in product(range(n), repeat=2):
            if b[i][j]:
                second = derivative(derivative(phi, j), i)
                inside = plus(inside, scaled(b[i][j] / 2, substitute(second, n, r)))
        for j in range(n):
            inside = plus(inside, times(bk[j], substitute(derivative(phi, j), n, r)))
        square = quadratic(combine(transpose(mul(f, d)), xi), ci, combine(transpose(f), xi), half=True)
        outer = plus(plus(square, quadratic(combine(transpose(f), xi), ci, r)), quadratic(r, ci, r, half=True))
        right = times(exponential(outer), inside)
        check(left == right, "the shift identity (7)")
        plain = integrate(exponential(action), n)
        check(plain == times(exponential(outer), substitute(phi, n, r)), "the same without a mark")
        # The part with two equations and no ordinary row.
        only = {m: x for m, x in quadratic(kappa, b, kappa, half=True).items() if m >> (n + equations) == 0}
        e = combine(ci, combine(transpose(f), xi))
        direct = quadratic(xi, mul(mul(f, mul(mul(transpose(ci), b), ci)), transpose(f)), xi, half=True)
        check(only == quadratic(e, b, e, half=True) == direct, "the contact polynomial (8)")
    check(singular >= 2, "singular Dirac matrices occur")


IDENTITY = {n: [[F(int(i == j)) for j in range(n)] for i in range(n)] for n in range(1, 9)}


# --------------------------------------------------- trees and transports
def q_mul(p, q):
    a, b, c, d = p
    e, f, g, h = q
    return (a * e - b * f - c * g - d * h, a * f + b * e + c * h - d * g,
            a * g - b * h + c * e + d * f, a * h + b * g - c * f + d * e)


def q_bar(p):
    return (p[0], -p[1], -p[2], -p[3])


def random_unit(rng):
    while True:
        v = [F(rng.randint(-3, 3)) for _ in range(4)]
        n = sum(x * x for x in v)
        if n:
            break
    # The square of a quaternion over its norm is a rational unit quaternion.
    s = q_mul(tuple(v), tuple(v))
    return tuple(x / n for x in s)


def adjoint(p):
    basis = [(F(0), F(1), F(0), F(0)), (F(0), F(0), F(1), F(0)), (F(0), F(0), F(0), F(1))]
    images = [q_mul(q_mul(p, e), q_bar(p))[1:] for e in basis]
    return transpose([list(v) for v in images])


def test_trees():
    """On nested ternary cells the descents cancel at one site."""
    rng = Random(3)
    dim, side = 2, 9
    sites = list(product(range(side), repeat=dim))
    link = {(x, mu): random_unit(rng) for x in sites for mu in range(dim)}

    def descent(corner, x, width):
        """Ordered product from the corner to x, by ternary places and in fixed order of the axes."""
        here, value, place = list(corner), (F(1), F(0), F(0), F(0)), width // 3
        while place:
            for mu in range(dim):
                digit = (x[mu] - corner[mu]) // place % 3
                for _ in range(digit * place):
                    value = q_mul(value, link[tuple(here), mu])
                    here[mu] += 1
            place //= 3
        check(tuple(here) == tuple(x), "end of the descent")
        return value

    profile = {x: F(rng.randint(-4, 4)) for x in sites}
    cells = [((0, 0), 9)] + [((3 * i, 3 * j), 3) for i, j in product(range(3), repeat=2)]
    inside = {q: [x for x in sites if all(q[0][m] <= x[m] < q[0][m] + q[1] for m in range(dim))] for q in cells}
    column = {(q, x): adjoint(descent(q[0], x, q[1])) for q in cells for x in inside[q]}
    for q, p in product(cells, repeat=2):
        common = [x for x in inside[q] if x in inside[p]]
        if not common:
            continue
        small = q if q[1] <= p[1] else p
        frames = [mul(column[q, x], transpose(column[p, x])) for x in common]
        check(all(m == frames[0] for m in frames), "one connector on the whole intersection")
        connector = mul(column[q, small[0]], transpose(column[p, small[0]]))
        check(frames[0] == connector, "it is the path between the two corners")
        total = [[sum(profile[x] * m[i][j] for x, m in zip(common, frames)) for j in range(3)] for i in range(3)]
        volume = sum(profile[x] for x in common)
        check(total == [[volume * y for y in row] for row in connector], "the weighted volume in (2)")
        if q == p:
            check(connector == IDENTITY[3], "no transport on one cell")
    # A cell that is not nested: the frame depends on the site.
    x, y = (2, 2), (2, 4)
    other = [mul(column[cells[0], z], transpose(adjoint(descent((1, 1), z, 9)))) for z in (x, y)]
    check(other[0] != other[1], "a displaced tree has no common connector")


# ------------------------------------------------------------------ spin
class Gauss:
    __slots__ = ("re", "im")

    def __init__(self, re, im=0):
        self.re, self.im = F(re), F(im)

    def __add__(self, o):
        return Gauss(self.re + o.re, self.im + o.im)

    def __mul__(self, o):
        return Gauss(self.re * o.re - self.im * o.im, self.re * o.im + self.im * o.re)

    def __eq__(self, o):
        return self.re == o.re and self.im == o.im


def g_mul(a, b):
    out = [[Gauss(0)] * len(b[0]) for _ in a]
    for i, k, j in product(range(len(a)), range(len(b)), range(len(b[0]))):
        out[i][j] = out[i][j] + a[i][k] * b[k][j]
    return out


def g_sum(terms):
    out = [[Gauss(0)] * 4 for _ in range(4)]
    for c, m in terms:
        c = c if isinstance(c, Gauss) else Gauss(c)
        out = [[x + c * y for x, y in zip(r, q)] for r, q in zip(out, m)]
    return out


def clifford():
    def kron(a, b):
        return [[x * y for x in r for y in q] for r in a for q in b]

    one = [[Gauss(1), Gauss(0)], [Gauss(0), Gauss(1)]]
    s1 = [[Gauss(0), Gauss(1)], [Gauss(1), Gauss(0)]]
    s2 = [[Gauss(0), Gauss(0, -1)], [Gauss(0, 1), Gauss(0)]]
    s3 = [[Gauss(1), Gauss(0)], [Gauss(0), Gauss(-1)]]
    gamma = [kron(s1, s1), kron(s1, s2), kron(s1, s3), kron(s2, one)]
    five = g_mul(g_mul(gamma[0], gamma[1]), g_mul(gamma[2], gamma[3]))
    unit = kron(one, one)
    found = []
    for k in range(5):
        for chosen in combinations(range(4), k):
            m = unit
            for i in chosen:
                m = g_mul(m, gamma[i])
            good = transpose(m) == g_sum([(-1, m)]) and g_mul(m, five) == g_mul(five, m)
            for g in gamma:
                cg = g_mul(m, g)
                good = good and transpose(cg) == cg and transpose(g_mul(cg, five)) == g_sum([(-1, g_mul(cg, five))])
            if good:
                found.append(m)
    check(len(found) == 1, "one charge matrix with the symmetries of Running (1)")
    square = g_mul(found[0], found[0])
    check(square == g_sum([(square[0][0], unit)]), "its square is a number")
    ci = g_sum([(Gauss(square[0][0].re), found[0])])
    check(g_mul(ci, found[0]) == unit, "its inverse")
    return gamma, five, unit, found[0], ci


def test_spin():
    gamma, five, unit, c, ci = clifford()
    minus = lambda m: g_sum([(-1, m)])
    marks = {mu: g_mul(c, g_mul(gamma[mu], five)) for mu in range(4)}
    halves = {s: g_mul(c, g_sum([(F(1, 2), unit), (F(s, 2), five)])) for s in (1, -1)}

    def contact(b):
        return g_mul(g_mul(transpose(ci), b), ci)

    for mu, b in marks.items():
        check(contact(b) == minus(g_mul(g_mul(gamma[mu], five), ci)), "spin matrix of the axial contact")
    for s, b in halves.items():
        p = g_sum([(F(1, 2), unit), (F(s, 2), five)])
        check(contact(b) == minus(g_mul(p, ci)), "spin matrix of the mass contact")
    for b in list(marks.values()) + list(halves.values()):
        check(transpose(contact(b)) == minus(contact(b)), "it is antisymmetric")
    # Covariance under spin rotations with rational half angles.
    for (i, j), (x, y) in product(combinations(range(4), 2), ((F(3, 5), F(4, 5)), (F(5, 13), F(12, 13)))):
        s = g_sum([(x, unit), (y, g_mul(gamma[i], gamma[j]))])
        back = g_sum([(x, unit), (-y, g_mul(gamma[i], gamma[j]))])
        check(g_mul(s, back) == unit, "inverse rotation")
        check(g_mul(g_mul(s, ci), transpose(s)) == ci, "the rotation keeps the pairing")
        for mu in range(4):
            turned = g_mul(g_mul(s, contact(marks[mu])), transpose(s))
            image = g_mul(g_mul(s, gamma[mu]), back)
            check(turned == minus(g_mul(g_mul(image, five), ci)), "the axial contact turns as a vector")
        for b in halves.values():
            check(g_mul(g_mul(s, contact(b)), transpose(s)) == contact(b), "the mass contact is a scalar")


# ---------------------------------------------------------------- powers
def test_powers():
    """The sums in the proof. The table of powers is an input: only its arithmetic is tested."""
    half = F(1, 2)

    def paths(m):
        return m * half + (m % 2)

    def terms(top, chiral_equal):
        for equations, ordinary, auxiliary in product(range(3), repeat=3):
            letters = 2 - equations - ordinary - auxiliary
            if letters < 0:
                continue
            for m in range(max(1, equations + ordinary), top):
                hits = equations + ordinary
                if hits:
                    power = paths(m) + 1 - equations
                elif auxiliary:
                    power = paths(m) + 1 + F(5, 2) * auxiliary - 4
                else:
                    power = paths(m) - (0 if chiral_equal else 1)
                yield (equations, ordinary, auxiliary, m), power

    zero = {key for key, power in terms(12, False) if power <= 0}
    check(zero == {(2, 0, 0, 2), (0, 0, 0, 2)}, "two exceptional terms for the axial fields")
    least = {key for key, power in terms(12, False) if power == half}
    check(least == {(0, 0, 0, 1), (0, 0, 1, 2)}, "the two cases with one half")
    zero = {key for key, power in terms(12, True) if power <= 0}
    check(zero == {(2, 0, 0, 2)}, "one exceptional term for the mass operators")
    check(min(power for key, power in terms(12, False) if power > 0) == half, "the next power")
    # Several bilinears with disjoint supports beside equations: hits[i] equations at the field i.
    for fields in (2, 3, 4):
        worst = 0
        for hits in product(range(3), repeat=fields):
            single, untouched = hits.count(1), hits.count(0)
            if single == 0 or single % 2:
                continue
            # Every path is a deletion: 5/2 - 1. An equation has 3/2 and the field at its site has 1.
            power = single * (F(5, 2) - 1) + single * (F(3, 2) + 1 - F(5, 2)) - untouched
            worst = max(worst, untouched)
            check(power >= 2 or untouched > 1, "single hits with at most one untouched field")
        check((worst <= 1) == (fields <= 3), "four fields can leave two untouched")


if __name__ == "__main__":
    for test in (test_shift, test_trees, test_spin, test_powers):
        before = COUNT
        test()
        print(f"{test.__name__[5:]:<10}{COUNT - before:>6}")
    print(f"{'all':<10}{COUNT:>6} exact comparisons, no failure")
