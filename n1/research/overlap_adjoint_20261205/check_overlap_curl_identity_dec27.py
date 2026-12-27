#!/usr/bin/env python3
"""Exact checks for overlap_curl_identity_dec27.md (standard library, exact numbers only)."""
from fractions import Fraction as Fr
from itertools import product
from math import factorial
import random

COUNT = 0


def check(condition, message):
    global COUNT
    COUNT += 1
    if not condition:
        raise AssertionError(message)


# ---------------------------------------------------------------------------------------------
# 1. The identity for bilocal integrals.  Coordinates: 0,1 = p_1,p_2 (d/dz_1, d/dz_2) and
#    2,3 = d_1,d_2 (d/dy_1, d/dy_2).  A term is
#    int dz int dx dy (D^a chi)(x-z) (x-y)_{z_i}^m (D^b theta)(y-z) (D^c g)(y) D^d X(x) D^e Y(y).
#    Integration by parts in x and y removes the derivatives of X and Y, the integral over z those
#    of theta.  What is left is a basis.
# ---------------------------------------------------------------------------------------------
ZERO = (0, 0, 0, 0)
C = Fr(3, 7)  # {q, Q_gamma} = C d_gamma, any nonzero number


def up(a, nu):
    return tuple(x + (i == nu) for i, x in enumerate(a))


def down(a, nu):
    return tuple(x - (i == nu) for i, x in enumerate(a))


def first(a):
    return next((i for i, x in enumerate(a) if x), None)


def normal(terms, i):
    """terms: list of (coefficient, (chi, m, theta, g, X, dX, Y, dY)); i is the index of z_i."""
    out, stack = {}, list(terms)
    while stack:
        c, (chi, m, th, g, X, dX, Y, dY) = stack.pop()
        if c == 0:
            continue
        nu = first(dX)
        if nu is not None:
            d = down(dX, nu)
            stack.append((-c, (up(chi, nu), m, th, g, X, d, Y, dY)))
            if nu == i and m:
                stack.append((-c * m, (chi, m - 1, th, g, X, d, Y, dY)))
            continue
        nu = first(dY)
        if nu is not None:
            d = down(dY, nu)
            stack.append((-c, (chi, m, up(th, nu), g, X, dX, Y, d)))
            stack.append((-c, (chi, m, th, up(g, nu), X, dX, Y, d)))
            if nu == i and m:
                stack.append((c * m, (chi, m - 1, th, g, X, dX, Y, d)))
            continue
        nu = first(th)
        if nu is not None:
            stack.append((-c, (up(chi, nu), m, down(th, nu), g, X, dX, Y, dY)))
            continue
        key = (chi, m, g, X, Y)
        out[key] = out.get(key, Fr(0)) + c
        if out[key] == 0:
            del out[key]
    return out


ODD = {"B": 0, "Q1B": 1, "Q2B": 1, "Q12B": 0, "E": 1, "Q1E": 0, "Q2E": 0, "Q12E": 1, "phi": 0, "a": 1}


def q_field(name, i, closed):
    """q on a field, as a list of (coefficient, name, derivative).  E = qB."""
    e = 0 if closed else 1
    d1, d2 = up(ZERO, 2), up(ZERO, 3)
    table = {
        "B": [(e, "E", ZERO)],
        "Q1B": [(C, "B", d1), (-e, "Q1E", ZERO)],
        "Q2B": [(C, "B", d2), (-e, "Q2E", ZERO)],
        "Q12B": [(C, "Q2B", d1), (-C, "Q1B", d2), (e, "Q12E", ZERO)],
        "phi": [],
        "a": [(1, "phi", up(ZERO, i))],
    }
    return table[name]


def q_term(terms, i, closed=True):
    out = []
    for c, (chi, m, th, g, X, dX, Y, dY) in terms:
        for k, name, d in q_field(X, i, closed):
            out.append((c * k, (chi, m, th, g, name, tuple(map(sum, zip(d, dX))), Y, dY)))
        sign = -1 if ODD[X] else 1
        for k, name, d in q_field(Y, i, closed):
            out.append((c * k * sign, (chi, m, th, g, X, dX, name, tuple(map(sum, zip(d, dY))))))
    return out


def scale(terms, s):
    return [(s * c, t) for c, t in terms]


def A(m, g=ZERO):
    """int g (x-y)_i^m [d_1 chi Q_2 B - d_2 chi Q_1 B](x) phi(y)"""
    return [(Fr(1), (up(ZERO, 2), m, ZERO, g, "Q2B", ZERO, "phi", ZERO)),
            (Fr(-1), (up(ZERO, 3), m, ZERO, g, "Q1B", ZERO, "phi", ZERO))]


def U(m, i, g=ZERO):
    return [(Fr(-1), (up(ZERO, 2), m, ZERO, g, "Q2B", ZERO, "a", ZERO)),
            (Fr(1), (up(ZERO, 3), m, ZERO, g, "Q1B", ZERO, "a", ZERO)),
            (1 / C, (up(ZERO, i), m, ZERO, g, "Q12B", ZERO, "phi", ZERO))]


def test_identity():
    for i in (0, 1):
        pg, ppg = up(ZERO, i), up(up(ZERO, i), i)
        for m in range(1, 7):
            left = scale(A(m - 1), Fr(m)) + scale(A(m, pg), Fr(-1))
            check(normal(left, i) == normal(q_term(U(m, i), i), i), "identity of Lemma 3")
            check(normal(left, i) != normal(scale(q_term(U(m, i), i), Fr(-1)), i), "sign control")
            # without qB = 0 the identity has the additional terms with E = qB
            extra = [(Fr(1), (up(ZERO, 2), m, ZERO, ZERO, "Q2E", ZERO, "a", ZERO)),
                     (Fr(-1), (up(ZERO, 3), m, ZERO, ZERO, "Q1E", ZERO, "a", ZERO)),
                     (1 / C, (up(ZERO, i), m, ZERO, ZERO, "Q12E", ZERO, "phi", ZERO))]
            full = normal(q_term(U(m, i), i, closed=False), i)
            check(full != normal(left, i), "closedness of B is used")
            check(normal(left + extra, i) == full, "terms with qB")
        left = A(0) + scale(A(2, ppg), Fr(-1, 2))
        right = q_term(U(1, i), i) + scale(q_term(U(2, i, pg), i), Fr(1, 2))
        check(normal(left, i) == normal(right, i), "(11)")
        # q of the shell with B is zero up to d_gamma d_delta antisymmetrized: A_0 is closed
        check(normal(q_term(A(0), i), i) == {}, "A_0 is closed")
        check(normal(q_term(A(3), i), i) == {}, "A_m is closed")


# ---------------------------------------------------------------------------------------------
# 2. The free coefficient.  On the real slice y_2 = conj z_1, y_1 = - conj z_2, and
#    s = z_1 y_2 - z_2 y_1 = |x|^2.  A function is a dict {k: polynomial}, meaning sum poly/s^k.
# ---------------------------------------------------------------------------------------------
def padd(p, q, c=1):
    r = dict(p)
    for k, v in q.items():
        r[k] = r.get(k, Fr(0)) + c * v
        if r[k] == 0:
            del r[k]
    return r


def pmul(p, q):
    r = {}
    for a, u in p.items():
        for b, v in q.items():
            k = tuple(x + y for x, y in zip(a, b))
            r[k] = r.get(k, Fr(0)) + u * v
    return {k: v for k, v in r.items() if v}


def pdiff(p, nu):
    return {down(k, nu): v * k[nu] for k, v in p.items() if k[nu]}


# variables z_1, z_2, y_1, y_2
VAR = [{up(ZERO, n): Fr(1)} for n in range(4)]
S = padd(pmul(VAR[0], VAR[3]), pmul(VAR[1], VAR[2]), -1)


def fdiff(f, nu):
    out = {}
    for k, p in f.items():
        a, b = pdiff(p, nu), {m: -k * v for m, v in pmul(p, pdiff(S, nu)).items()}
        if a:
            out[k] = padd(out.get(k, {}), a)
        if b:
            out[k + 1] = padd(out.get(k + 1, {}), b)
    return {k: p for k, p in out.items() if p}


def fzero(f):
    if not f:
        return True
    top, total = max(f), {}
    for k, p in f.items():
        for _ in range(top - k):
            p = pmul(p, S)
        total = padd(total, p)
    return not total


def sphere(p):
    """average over the unit sphere, z_1^a z_2^b y_1^c y_2^d with y_1 = -conj z_2, y_2 = conj z_1"""
    total = Fr(0)
    for (a, b, c, d), v in p.items():
        if a == d and b == c:
            total += v * (-1) ** c * Fr(factorial(a) * factorial(b), factorial(a + b + 1))
    return total


def test_free_coefficient():
    G = {1: {ZERO: Fr(1)}}
    p, d = (0, 1), (2, 3)
    box = {}
    for (n1, n2, sg) in ((d[0], p[1], 1), (d[1], p[0], -1)):
        for k, pol in fdiff(fdiff(G, n2), n1).items():
            box[k] = padd(box.get(k, {}), pol, sg)
    check(fzero(box), "eps d p is a multiple of the Laplacian")
    check(sphere(S) == 1, "s = 1 on the sphere")
    # int eps^{gamma delta} (d_gamma chi)(u) p_delta p_alpha G(u) l(u) du for radial chi and l linear:
    # d_gamma chi = chi'(s) d_gamma s, degree -4 in total with the measure, so it is
    # (pi^2 int chi'(s) ds) times the average of eps^{gamma delta} (d_gamma s) p_delta p_alpha G l.
    matrix = {}
    for alpha in (0, 1):
        for name, var in (("z1", 0), ("z2", 1), ("y1", 2), ("y2", 3)):
            total = Fr(0)
            for gam, dele, sg in ((0, 1, 1), (1, 0, -1)):
                f = fdiff(fdiff(G, p[alpha]), p[dele])
                for k, pol in f.items():
                    total += sg * sphere(pmul(pmul(pol, pdiff(S, d[gam])), VAR[var]))
            matrix[alpha, name] = total
    diag = matrix[0, "z1"]
    check(diag != 0 and matrix[1, "z2"] == diag, "the coefficient of C_0 is not zero")
    for alpha, name in ((0, "z2"), (1, "z1"), (0, "y1"), (0, "y2"), (1, "y1"), (1, "y2")):
        check(matrix[alpha, name] == 0, "no other term of first order")
    # the term of order zero is odd under u -> -u
    for alpha in (0, 1):
        for gam, dele in ((0, 1), (1, 0)):
            for k, pol in fdiff(fdiff(G, p[alpha]), p[dele]).items():
                for mon in pmul(pol, pdiff(S, d[gam])):
                    check(sum(mon) % 2 == 1, "parity of the term of order zero")
    return diag


# ---------------------------------------------------------------------------------------------
# 3. Multiplicities: invariant polynomials modulo the free equations, by characters.
# ---------------------------------------------------------------------------------------------
def characters(top, photon=False):
    """{(2 dim, 2 m_L, 2 m_R): number of color singlets} for 2 dim <= top; photon adds a free U(1) multiplet"""
    letters = []
    for n in range(top):
        for dim, jl, jr, odd in ((3 + 2 * n, n + 1, n, 1), (3 + 2 * n, n, n + 1, 1),
                                 (4 + 2 * n, n + 2, n, 0), (4 + 2 * n, n, n + 2, 0)):
            if dim > top:
                continue
            for ml, mr, c in product(range(-jl, jl + 1, 2), range(-jr, jr + 1, 2), (-1, 0, 1)):
                letters.append((dim, ml, mr, c, odd))
                if photon and c == 0:
                    letters.append((dim, ml, mr, c, odd))
    table = {(0, 0, 0, 0): 1}
    for dim, ml, mr, c, odd in letters:
        new = dict(table)
        for (a, l, r, k), v in table.items():
            n = 1
            while a + n * dim <= top and (n == 1 or not odd):
                key = (a + n * dim, l + n * ml, r + n * mr, k + n * c)
                new[key] = new.get(key, 0) + v
                n += 1
        table = new
    out = {}
    for (a, l, r, k), v in table.items():
        if k == 0:
            out[a, l, r] = out.get((a, l, r), 0) + v - table.get((a, l, r, 1), 0)
    return out


def test_multiplicities():
    ch = characters(9)

    def scalars(dim, weight):
        """left spin zero, right weight"""
        return ch.get((dim, 0, weight), 0) - ch.get((dim, 2, weight), 0)

    def types(dim, jl, jr):
        f = lambda l, r: ch.get((dim, l, r), 0)
        return f(jl, jr) - f(jl + 2, jr) - f(jl, jr + 2) + f(jl + 2, jr + 2)

    check([scalars(k, 4) for k in (6, 8)] == [0, 1], "one left scalar of weight two through dimension 4")
    check([scalars(k, 3) for k in (7, 9)] == [1, 2], "left scalars of weight 3/2 through dimension 9/2")
    check(types(7, 0, 3) == 1, "chi is unique")
    check(types(6, 0, 2) == 0 and types(8, 0, 2) == 1, "one field of type (0,1): the curl of R")
    check(types(8, 0, 4) == 1 and types(6, 0, 0) == 2, "tr Fbar Fbar of type (0,2), two scalars")
    # control: with an additional U(1) multiplet the multiplicities are larger
    ch, su2 = characters(8, photon=True), ch
    check(scalars(8, 4) >= 2 and types(7, 0, 3) >= 2 and types(8, 0, 2) >= 2, "control with U(1)")
    ch = su2
    dims = [sum(v for (a, l, r), v in ch.items() if a == k) for k in (6, 7, 8)]
    check(dims == [6, 24, 45 + 24], "6 fields of dimension 3, 24 of dimension 7/2, 69 of dimension 4")
    check(all(a in (0, 6, 7, 8, 9) for (a, l, r), v in ch.items() if v), "lowest dimensions 3 and 7/2")


# ---------------------------------------------------------------------------------------------
# 4. Amplitudes of the free fields.
# ---------------------------------------------------------------------------------------------
def test_amplitudes():
    rnd = random.Random(305)
    seen_c0 = seen_phi = 0
    for _ in range(200):
        u, ub, w, wb = ([Fr(rnd.randint(-9, 9)) for _ in range(2)] for _ in range(4))
        # index 0 is dotted plus, 1 is dotted minus
        c0 = (u[0] * w[1] - u[1] * w[0]) * wb[0] ** 3
        a_free = [u[k] * wb[0] ** 2 for k in (0, 1)]  # tr lambda_alpha Fbar_{++}
        mom = [u[k] * ub[0] + w[k] * wb[0] for k in (0, 1)]
        check(mom[0] * a_free[1] - mom[1] * a_free[0] == -c0, "C_0 is the curl of tr lambda Fbar")
        seen_c0 += c0 != 0
        # at ub_- = wb_- = 0 every variation of a free field under q vanishes; p_i phi does not
        bracket = u[0] * w[1] - u[1] * w[0]
        seen_phi += any((u[k] * ub[0] + w[k] * wb[0]) * bracket != 0 for k in (0, 1))
    check(seen_c0 > 100, "C_0 is not zero modulo the free equations, also on the zero set of the ideal")
    check(seen_phi > 100, "p_i tr(lambda lambda) is not a variation in the free theory")


# ---------------------------------------------------------------------------------------------
# 5. Powers of a_q.  eps stands for the exponent 1/100 of the notes, kept as a symbol (a, b) = a + b eps.
# ---------------------------------------------------------------------------------------------
class Power:
    """The bound M^(a + b eps)."""

    def __init__(self, a, b=0):
        self.a, self.b = Fr(a), Fr(b)

    def __mul__(self, other):
        return Power(self.a + other.a, self.b + other.b)

    def value(self, eps=Fr(1, 100)):
        return self.a + self.b * eps


LOW = {0: Fr(3), 1: Fr(7, 2)}  # lowest dimension, by parity
SHELL = Power(1)  # one derivative of the thin shell
PIECES = Power(4)  # the integral over the centers


def label(w):
    """(7), first bound: a fixed field of dimension w in the units of the thin scale"""
    return Power(w - 4, 2)


def pair_error(varpi):
    """(6)"""
    return Power(-(varpi + 1), 5)


def component(total):
    """Lemma 3 of Symmetry (P_q^C and M^eps) and |d_12| <= P_q^C, for the total weight w + |beta|,
    without the factor M^4 of the pieces, which (11) of Symmetry contains with its inverse"""
    return Power(4 - total, 2) * Power(-4, 1)


def conditions(w1, par1, w2, par2, varpi):
    return varpi + 1 <= LOW[par1] + LOW[par2] and max(w1, w2) <= varpi + 1


def test_powers():
    half = Fr(1, 2)
    products = [(Fr(9, 2), 1, Fr(3), 0, Fr(9, 2)), (Fr(9, 2), 1, Fr(7, 2), 1, Fr(4)), (Fr(5), 0, Fr(3), 0, Fr(4))]
    for w1, par1, w2, par2, varpi in products:
        check((2 * varpi) % 2 == (par1 + par2) % 2, "parity of the order")
        check(conditions(w1, par1, w2, par2, varpi), "(5)")
        n = w1 + w2 - 4
        error = PIECES * label(w1) * label(w2) * pair_error(varpi)
        check(error.a == n - varpi - 1 and error.b == 9, "error in (8)")
        for total in [LOW[(par1 + par2) % 2] + k for k in range(4)]:
            size = PIECES * label(w1) * label(w2) * component(total)
            check(size.a == n - total and size.b == 7, "components in (8)")
    # Lemma 2 (b): order one in g with varpi = 7/2 has the same error as order zero with 9/2
    check(conditions(Fr(9, 2), 1, Fr(3), 0, Fr(7, 2)), "(5) for |gamma| = 1")
    check(not conditions(Fr(9, 2), 1, Fr(3), 0, Fr(5, 2)), "(5) fails one order lower")
    check((Power(-1) * pair_error(Fr(7, 2))).value() == pair_error(Fr(9, 2)).value(), "error for |gamma| = 1")
    # with an additional U(1) multiplet the lowest dimensions are 2 and 3/2
    check(Fr(9, 2) + 1 > Fr(3, 2) + 2, "(5) fails with gauge-invariant letters")
    # Step 1
    upper = []
    for (w1, par1, w2, par2, varpi), orders in zip(products, ((0, 2), (1, 2), (1, 2))):
        for m in orders:
            kernel = SHELL * Power(-m)
            error = kernel * PIECES * label(w1) * label(w2) * pair_error(varpi)
            check(error.a <= -1, "error of a product in Step 1")
            upper.append(error)
            lowest = LOW[(par1 + par2) % 2]
            for total in [lowest + k for k in range(5)]:
                size = kernel * PIECES * label(w1) * label(w2) * component(total)
                if par1 != par2:  # A_m
                    if m == 2 or total > Fr(9, 2):
                        check(size.a <= -1, "A_2 is small and A_0 has weight at most 9/2")
                        upper.append(size)
                    else:
                        check(size.a >= 0, "terms that are kept")
                elif total > 5 - m:
                    check(size.a <= -1, "U_m has weight at most 5 - m")
                    upper.append(size)
                else:
                    check(size.a >= 0, "terms that are kept")
    # Step 3: |b_q| >= M^(-2 eps), |f_q| >= M^(-1-2 eps), Q has a^(-1/2), the inverse of I_q on dimension 9/2
    b_q = Power(-(4 - 4), -2)
    f_q = Power(-(4 - 3), -2)
    back = Power(-(Fr(9, 2) - 4), -2)
    lower = SHELL * Power(half) * b_q * f_q * back
    check((lower.a, lower.b) == (0, -6), "(18)")
    check(max(x.value() for x in upper) < lower.value(), "(15) contradicts (18)")
    check(max(x.value() for x in upper) == Fr(-91, 100), "the power in (15)")


def test_spin():
    """The exterior algebra of q, q' over the spin 3/2 of chi.  Basis: (word in q, q'), k for S_-^k chi."""

    def normal_word(word):
        if len(set(word)) < len(word):
            return 0, ()
        return (-1, ("q", "q'")) if word == ("q'", "q") else (1, word)

    def act(letter, v):
        out = {}
        for (word, k), c in v.items():
            s, w = normal_word((letter,) + word)
            if s:
                out[w, k] = out.get((w, k), 0) + s * c
        return {k: c for k, c in out.items() if c}

    def raise_(v):
        out = {}
        for (word, k), c in v.items():
            for n, letter in enumerate(word):
                if letter == "q":
                    s, w = normal_word(word[:n] + ("q'",) + word[n + 1:])
                    if s:
                        out[w, k] = out.get((w, k), 0) + s * c
            if k:  # S_+ S_-^k chi = k (2 j - k + 1) S_-^(k-1) chi with j = 3/2
                out[word, k - 1] = out.get((word, k - 1), 0) + c * k * (3 - k + 1)
        return {k: c for k, c in out.items() if c}

    def combine(*terms):
        out = {}
        for c, v in terms:
            for k, x in v.items():
                out[k] = out.get(k, 0) + c * x
        return {k: c for k, c in out.items() if c}

    chi, low = {((), 0): 1}, {((), 1): 1}
    for coefficient in range(-6, 7):
        e = combine((coefficient, act("q", chi)), (-1, act("q'", low)))
        check((raise_(e) == {}) == (coefficient == 3), "E is a highest weight vector exactly for the factor 3")
    e = combine((3, act("q", chi)), (-1, act("q'", low)))
    qb = act("q", act("q'", chi))
    check(qb != {} and act("q'", e) == combine((-3, qb)), "(4)")


def main():
    test_identity()
    diag = test_free_coefficient()
    test_multiplicities()
    test_amplitudes()
    test_powers()
    test_spin()
    print(f"PASS: {COUNT} exact comparisons; average for the free coefficient {diag}")


if __name__ == "__main__":
    main()
