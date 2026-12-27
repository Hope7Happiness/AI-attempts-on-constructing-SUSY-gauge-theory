"""Exact finite checks for overlap_chiral_ring_relation_dec27.md.  No estimate and no interacting statement is tested."""
from fractions import Fraction as Fr
from itertools import permutations, product
from math import comb, factorial

COUNT = 0


def check(ok, what):
    global COUNT
    COUNT += 1
    if not ok:
        raise SystemExit("FAIL: " + what)


# --- 1. multiplicities by characters.  Letters: (2 dim, 2 m_left, 2 m_right, color weight, charge, odd) -----------

def table(letters, top):
    """Color singlets by (2 dim, 2 m_left, 2 m_right, charge): multiplicities of weights"""
    t = {(0, 0, 0, 0, 0): 1}
    for dim, ml, mr, col, ch, odd in letters:
        new = dict(t)
        for (a, l, r, k, c), v in t.items():
            n = 1
            while a + n * dim <= top and (n == 1 or not odd):
                key = (a + n * dim, l + n * ml, r + n * mr, k + n * col, c + n * ch)
                new[key] = new.get(key, 0) + v
                n += 1
        t = new
    out = {}
    for (a, l, r, k, c), v in t.items():
        if k == 0 and v != t.get((a, l, r, 1, c), 0):
            out[a, l, r, c] = v - t.get((a, l, r, 1, c), 0)
    return out


def letters_full(top):
    out = []
    for n in range(top):
        for dim, jl, jr, odd, ch in ((3 + 2 * n, n + 1, n, 1, 1), (3 + 2 * n, n, n + 1, 1, -1),
                                     (4 + 2 * n, n + 2, n, 0, 0), (4 + 2 * n, n, n + 2, 0, 0)):
            if dim <= top:
                for ml, mr in product(range(-jl, jl + 1, 2), range(-jr, jr + 1, 2)):
                    out += [(dim, ml, mr, c, ch, odd) for c in (-1, 0, 1)]
    return out


def letters_coh(top):
    out = []
    for n in range(top):
        if 3 + 2 * n <= top:
            out += [(3 + 2 * n, ml, n, c, 1, 1) for ml in range(-(n + 1), n + 2, 2) for c in (-1, 0, 1)]
        if 4 + 2 * n <= top:
            out += [(4 + 2 * n, ml, n + 2, c, 0, 0) for ml in range(-n, n + 1, 2) for c in (-1, 0, 1)]
    return out


def left_types(t):
    """by (2 dim, 2 j_left, 2 m_right, charge)"""
    out = {}
    for (a, l, r, c), v in t.items():
        if l >= 0 and v != t.get((a, l + 2, r, c), 0):
            out[a, l, r, c] = v - t.get((a, l + 2, r, c), 0)
    return out


def sector(t, jl, mr, ch, top):
    out = {}
    for (a, l, m, c), v in t.items():
        if l == jl and m == mr and (c - ch) % 4 == 0 and 0 < a <= top:
            out[a] = out.get(a, 0) + v
    return dict(sorted(out.items()))


def test_multiplicities():
    top = 13
    weights = table(letters_full(top), top)
    full, coh = left_types(weights), left_types(table(letters_coh(top), top))
    totals = {}
    for (a, _, _, _), v in weights.items():
        totals[a] = totals.get(a, 0) + v
    check([totals.get(a, 0) for a in (6, 7, 8)] == [6, 24, 69], "numbers of free fields as in Short and Algebra")
    # one letter: q is the multiplication by one right spinor component, (n_left, n_right) are the degrees
    for n in range(8):
        for jl, jr in ((n, n + 1), (n + 2, n)):            # lambdabar -> Fbar, F -> lambda
            source, target = (jl + 1) * (jr + 1), (jl + 1) * (jr + 2)
            check(target - source == jl + 1, "one-letter cohomology: polynomials without that component")
    # Euler characteristic along q: (dim, right weight, charge) -> (dim + 1/2, weight - 1/2, charge + 1)
    lines = {(a + r, l, a - c) for (a, l, r, c) in list(full) + list(coh)}
    complete = 0
    for (inv1, l, inv2) in lines:
        if any(full.get((a, l, inv1 - a, a - inv2), 0) for a in (top - 1, top)):
            continue                                      # the line may go on above the top dimension
        x, y = (sum((-1) ** a * t.get((a, l, inv1 - a, a - inv2), 0) for a in range(top + 1)) for t in (full, coh))
        check(x == y, "Euler characteristics of the complex and of its cohomology agree")
        complete += 1
    check(complete > 20, "there are complete lines")
    expected = {
        # name: (2 j_left, 2 m_right, charge, 2 dim), multiplicities in the full space, in the cohomology
        "B": ((0, 4, 0, 8), {8: 1}, {8: 1}),
        "C": ((0, 3, 1, 9), {9: 2}, {9: 1}),
        "Z": ((3, 1, 2, 8), {8: 1}, {8: 1}),
        "above Z": ((3, 2, 1, 7), {}, {}),
        "X": ((3, 0, 3, 9), {9: 4}, {9: 1}),
        "T": ((2, 3, 1, 9), {9: 2}, {9: 2}),
        "above T": ((2, 4, 0, 8), {}, {}),
        "V": ((2, 2, 2, 10), {10: 7}, {10: 3}),
        "scalars": ((0, 0, 0, 12), {8: 4, 12: 20}, {12: 1}),
        "above the scalars": ((0, 1, -1, 11), {7: 2, 11: 9}, {11: 1}),
        "after the scalars": ((0, -1, 1, 13), None, {}),
    }
    for name, ((jl, mr, ch, t), f, h) in expected.items():
        if f is not None:
            check(sector(full, jl, mr, ch, t) == f, "multiplicities in the full space: " + name)
        check(sector(coh, jl, mr, ch, t) == h, "multiplicities in the free cohomology: " + name)
    # a class of right weight n and integer charge k has the dimension 2 n + 3 k / 2 (keys: 2 dim, 2 m_right)
    for (t, _, mr, ch), v in coh.items():
        if v:
            check((t - 2 * mr) % 3 == 0 and ((t - 2 * mr) // 3 - ch) % 4 == 0, "dimension of a class")
    # without the charge the bilinear itself is a second class among the scalars
    check(sum(v for (a, l, r, c), v in coh.items() if (l, r) == (0, 0) and 0 < a <= 12) == 2, "control: the charge is used")
    return full, coh


# --- 2. the kernel of the shell --------------------------------------------------------------------------------

def sphere_average(a, b):
    """average of |z1|^(2a) |z2|^(2b) over s = |z1|^2 + |z2|^2 = 1"""
    return Fr(factorial(a) * factorial(b), factorial(a + b + 1))


def test_kernel():
    """s = z1 y2 - z2 y1.  sum eps (d_g chi)(p_d p^A s^-1) = chi'(s) (-1)^J J! (J+1) Y^A s^(-J-1) up to one sign,
    with Y = (y2, -y1), the complex conjugate of z on the real slice."""
    values = set()
    for a1, a2 in product(range(9), repeat=2):
        j = a1 + a2
        if j > 8:
            continue
        for b1 in range(j + 1):
            b2 = j - b1
            avg = sphere_average(a1, a2) if (a1, a2) == (b1, b2) else Fr(0)
            kernel = (-1) ** j * factorial(j) * (j + 1) * avg
            derivative = factorial(a1) * factorial(a2) if (a1, a2) == (b1, b2) else 0
            if derivative:
                values.add(kernel / ((-1) ** j * derivative))
            else:
                check(kernel == 0, "(12): off the diagonal")
    check(len(values) == 1 and 0 not in values, "(12): one constant for all orders")


# --- 3. free brackets for su(2).  c^a_(ij) = p1^i p2^j c^a (odd), b^a_(ij) (even), lambda_1 = c_10, lambda_2 = c_01 --

EPS = {(0, 1, 2): 1, (1, 2, 0): 1, (2, 0, 1): 1, (0, 2, 1): -1, (2, 1, 0): -1, (1, 0, 2): -1}


def add(x, y, c=1):
    r = dict(x)
    for k, v in y.items():
        r[k] = r.get(k, 0) + c * v
        if r[k] == 0:
            del r[k]
    return r


def scal(x, c):
    return {k: v * c for k, v in x.items()} if c else {}


def total(it):
    r = {}
    for x in it:
        r = add(r, x)
    return r


def sort_odd(t):
    t, s = list(t), 1
    for i in range(len(t)):
        for j in range(len(t) - 1 - i):
            if t[j] > t[j + 1]:
                t[j], t[j + 1], s = t[j + 1], t[j], -s
    return (0, ()) if any(x == y for x, y in zip(t, t[1:])) else (s, tuple(t))


def mul(x, y):
    r = {}
    for (z, o, e), v in x.items():
        for (z2, o2, e2), w in y.items():
            s, t = sort_odd(o + o2)
            if s:
                k = ((z[0] + z2[0], z[1] + z2[1]), t, tuple(sorted(e + e2)))
                r[k] = r.get(k, 0) + s * v * w
                if r[k] == 0:
                    del r[k]
    return r


def cc(a, i, j):
    return {((0, 0), ((a, i, j),), ()): Fr(1)}


def bb(a, i, j):
    return {((0, 0), (), ((a, i, j),)): Fr(1)}


def zz(i, j):
    return {((i, j), (), ()): Fr(1)}


def shift(l, n):
    return (l[0], l[1] + (n == 0), l[2] + (n == 1))


def diff(x, n):
    r = {}

    def put(k, v):
        r[k] = r.get(k, 0) + v
        if r[k] == 0:
            del r[k]
    for (zp, o, e), v in x.items():
        if zp[n]:
            q = list(zp)
            q[n] -= 1
            put((tuple(q), o, e), v * zp[n])
        for i in range(len(o)):
            s, t = sort_odd(o[:i] + (shift(o[i], n),) + o[i + 1:])
            if s:
                put((zp, t, e), s * v)
        for i in range(len(e)):
            put((zp, o, tuple(sorted(e[:i] + (shift(e[i], n),) + e[i + 1:]))), v)
    return r


def diffs(x, i, j):
    for _ in range(i):
        x = diff(x, 0)
    for _ in range(j):
        x = diff(x, 1)
    return x


def letter_derivative(x, kind, l):
    r = {}
    for (zp, o, e), v in x.items():
        if kind == "c" and l in o:
            i = o.index(l)
            k = (zp, o[:i] + o[i + 1:], e)
            r[k] = r.get(k, 0) + (-1) ** i * v
        if kind == "b" and l in e:
            e2 = list(e)
            e2.remove(l)
            k = (zp, o, tuple(e2))
            r[k] = r.get(k, 0) + e.count(l) * v
    return {k: v for k, v in r.items() if v}


def euler(x, kind, a):
    ls = {l for (zp, o, e) in x for l in (o if kind == "c" else e) if l[0] == a}
    return total(scal(diffs(letter_derivative(x, kind, l), l[1], l[2]), (-1) ** (l[1] + l[2])) for l in ls)


def at0(x):
    return {k: v for k, v in x.items() if k[0] == (0, 0)}


def bracket(g, e_field, v_field, sgn=-1):
    """The derivation c^a -> E_b(g E), b^a -> sgn E_c(g E) of V at z = 0"""
    ge = mul(g, e_field)
    parity = (len(next(iter(e_field))[1]) + 1) % 2
    on_c = [euler(ge, "b", a) for a in range(3)]
    on_b = [euler(ge, "c", a) for a in range(3)]
    res = {}
    for (zp, o, e), v in v_field.items():
        for i, l in enumerate(o):
            new = at0(diffs(on_c[l[0]], l[1], l[2]))
            left, right = {((0, 0), o[:i], ()): Fr(1)}, {((0, 0), o[i + 1:], e): Fr(1)}
            res = add(res, mul(mul(left, new), right), v * ((-1) ** i if parity else 1))
        for i, l in enumerate(e):
            new = at0(diffs(on_b[l[0]], l[1], l[2]))
            left, right = {((0, 0), o, ()): Fr(1)}, {((0, 0), (), e[:i] + e[i + 1:]): Fr(1)}
            res = add(res, mul(mul(left, new), right), v * sgn * ((-1) ** len(o) if parity else 1))
    return res


def rank(vs):
    vs = [v for v in vs if v]
    keys = sorted({k for v in vs for k in v})
    m, r = [[v.get(k, Fr(0)) for k in keys] for v in vs], 0
    for col in range(len(keys)):
        p = next((i for i in range(r, len(m)) if m[i][col]), None)
        if p is None:
            continue
        m[r], m[p] = m[p], m[r]
        for i in range(r + 1, len(m)):
            if m[i][col]:
                f = m[i][col] / m[r][col]
                m[i] = [x - f * y for x, y in zip(m[i], m[r])]
        r += 1
    return r


def lam(a, al):
    return cc(a, 1 - al, al)


def sym(f, n):
    """components of a symmetrized tensor by the number of indices 2"""
    return [total(f(*i) for i in set(permutations([1] * k + [0] * (n - k)))) for k in range(n + 1)]


def comp(tensor, idx):
    k, n = sum(idx), len(idx)
    return scal(tensor[k], Fr(1, comb(n, k)))


def fields():
    f = {}
    e2 = ((0, 1), (-1, 0))
    f["S"] = total(mul(lam(a, 0), lam(a, 1)) for a in range(3))
    f["C"] = total(add(mul(lam(a, 1), bb(a, 1, 0)), mul(lam(a, 0), bb(a, 0, 1)), -1) for a in range(3))
    f["Z"] = sym(lambda i, j, k: total(mul(lam(a, i), diff(lam(a, k), j)) for a in range(3)), 3)
    f["X"] = sym(lambda i, j, k: total(scal(mul(mul(lam(p[0], i), lam(p[1], j)), lam(p[2], k)), s) for p, s in EPS.items()), 3)
    f["U"] = sym(lambda i, j: total(scal(mul(mul(lam(p[0], i), lam(p[1], j)), bb(p[2], 0, 0)), s) for p, s in EPS.items()), 2)
    f["T1"] = sym(lambda i, j: total(mul(lam(a, i), diff(bb(a, 0, 0), j)) for a in range(3)), 2)
    f["T2"] = sym(lambda i, j: total(mul(diff(lam(a, i), j), bb(a, 0, 0)) for a in range(3)), 2)
    f["G"] = sym(lambda i, j: total(scal(diff(comp(f["Z"], (al, i, j)), de), e2[de][al]) for al in (0, 1) for de in (0, 1)), 2)
    f["ppS"] = [diffs(f["S"], 2, 0), scal(diffs(f["S"], 1, 1), 2), diffs(f["S"], 0, 2)]
    return f


LINEAR = [zz(1, 0), zz(0, 1)]
QUADRATIC = [zz(2, 0), zz(1, 1), zz(0, 2)]
CUBIC = [zz(3, 0), zz(2, 1), zz(1, 2), zz(0, 3)]


def vector_field(g, x):
    """The derivation of the letters along eps^(ab) (p_b g) p_a at z = 0: g = monomial"""
    res = {}
    for kind in ("c", "b"):
        for (zp, o, e), v in x.items():
            word = o if kind == "c" else e
            for i, l in enumerate(word):
                field = cc(l[0], 0, 0) if kind == "c" else bb(l[0], 0, 0)
                moved = add(mul(diff(g, 1), diff(field, 0)), mul(diff(g, 0), diff(field, 1)), -1)
                new = at0(diffs(moved, l[1], l[2]))
                if kind == "c":
                    left, right = {((0, 0), o[:i], ()): Fr(1)}, {((0, 0), o[i + 1:], e): Fr(1)}
                else:
                    left, right = {((0, 0), o, ()): Fr(1)}, {((0, 0), (), e[:i] + e[i + 1:]): Fr(1)}
                res = add(res, mul(mul(left, new), right), v)
    return res


def test_brackets():
    f = fields()
    c, s = f["C"], f["S"]
    tests = [s, c] + f["Z"] + f["X"] + f["U"] + f["T1"] + f["T2"] + f["G"] + f["ppS"]
    check(all(tests), "none of the fields is zero")
    check(rank(f["Z"]) == 4 and rank(f["X"]) == 4, "spin 3/2")
    check(rank(f["U"] + f["G"] + f["ppS"]) == 9 and rank(f["T1"] + f["T2"]) == 6, "independent fields")
    signs = set()
    for g in LINEAR + QUADRATIC + CUBIC:
        for x in tests:
            left, right = bracket(g, c, x), vector_field(g, x)
            check(rank([left, right]) == rank([left]) == rank([right]) and bool(left) == bool(right), "C acts by a vector field")
            if left:
                key = next(iter(left))
                signs.add(left[key] / right[key])
    check(len(signs) == 1 and 0 not in signs, "one constant for all g and all fields")
    # the other relative sign of the two contractions would not give a vector field
    wrong = [bracket(QUADRATIC[1], c, x, +1) for x in f["T1"] + f["T2"]]
    check(all(bool(w) != bool(vector_field(QUADRATIC[1], x)) for w, x in zip(wrong[:3], f["T1"])), "control: sign")
    check(not any(bracket(g, c, s) for g in QUADRATIC), "left rotations of S")
    for name in ("Z", "X", "U", "T1", "T2", "G", "ppS"):
        moved = [bracket(g, c, x) for g in QUADRATIC for x in f[name]]
        check(rank(moved) == len(f[name]) == rank(moved + f[name]), "left rotations of " + name)
    # cubic g: from G to Z
    moved = [bracket(g, c, x) for g in CUBIC for x in f["G"]]
    ds = [diff(s, 0), diff(s, 1)]
    check(rank(moved) == 6 == rank(moved + f["Z"] + ds) and rank(moved + f["Z"]) == 6, "cubic g maps G onto Z and dS")
    moved = [bracket(g, c, x) for g in CUBIC for x in f["ppS"]]
    check(rank(moved) == 2 == rank(moved + ds), "cubic g maps ppS to dS only")
    # linear g: X with U, G, ppS
    s2 = mul(s, s)
    check(bool(s2), "S^2 is not zero")
    found = 0
    for g, x in product(LINEAR, f["X"]):
        for name in ("G", "ppS"):
            check(not any(bracket(g, x, v) for v in f[name]), "X has no contraction with G and ppS")
        for v in f["U"]:
            r = bracket(g, x, v)
            if r:
                check(rank([r, s2]) == 1, "{z X, U} is a multiple of S^2")
                found += 1
    check(found == 6, "{z X, U} is not zero")
    # an abelian group: no antisymmetric invariant of three colors, and three lambdas of one color
    check(not mul(mul(lam(0, 0), lam(0, 1)), lam(0, 0)), "control: one color")


# --- 4. dimensions and powers of M --------------------------------------------------------------------------------

def test_powers():
    half = Fr(1, 2)
    b, c, z, x, t, v = Fr(4), Fr(9, 2), Fr(4), Fr(9, 2), Fr(9, 2), Fr(5)

    def dim(e, f, m):
        return e + f - Fr(5, 2) - m
    # (dimension, right weight in halves, charge) of the result; Q lowers the charge, d has the weight -1/2, z too
    data = {"B": (b, 4, 0), "C": (c, 3, 1), "Z": (z, 1, 2), "X": (x, 0, 3), "T": (t, 3, 1), "V": (v, 2, 2)}

    def result(e, f, m):
        (we, re, ce), (wf, rf, cf) = data[e], data[f]
        return dim(we, wf, m), re + rf - 1 - m, (ce + cf - 1) % 4
    check(result("C", "Z", 2) == (z, 1, 2) and result("B", "Z", 2) == (z - half, 2, 1), "rotation of Z")
    check(result("C", "T", 2) == (t, 3, 1) and result("B", "T", 2) == (t - half, 4, 0), "rotation of T")
    check(result("C", "V", 3) == (Fr(4), 1, 2) and result("B", "V", 3) == (Fr(7, 2), 2, 1), "from V to Z")
    check(result("X", "V", 1) == (Fr(6), 0, 0) and result("Z", "V", 1) == (Fr(11, 2), 1, 3), "from X and V to the scalars")
    for e, prim, f, m in (("C", "B", "Z", 2), ("C", "B", "T", 2), ("C", "B", "V", 3), ("X", "Z", "V", 1)):
        w = result(e, f, m)[0]
        lam_e = Fr(3, 2) - m                                  # (7) in units of |E^| |V^|
        error_e = lam_e + 4 - (w + 1)                         # Theorem 2 of the expansion note, order w
        lam_p = lam_e - half                                  # |T^| <= M^(-1/2) |E^|, (8)
        error_p = lam_p + 4 - (w - half + 1)
        size = lam_e + 4 - w                                  # I_q on the top dimension
        check(error_e - size == -1 and error_p - size == -1, "the errors are smaller by one power of M")
    # the bound (8): |T^| <= M^(w_T - 4), |E^| >= M^(w_E - 4), w_E = w_T + 1/2
    for w_t, w_e in ((b, c), (z, x)):
        check((w_t - 4) - (w_e - 4) == -half, "(8)")
    # ring relation: order six, two fields of dimension three
    check(6 + 1 - (3 + 3) == 1, "remainder of the product of two bilinears")
    check(4 - 6 == -2, "size of Y_r")


def main():
    test_multiplicities()
    test_kernel()
    test_brackets()
    test_powers()
    print(f"PASS: {COUNT} exact comparisons")


if __name__ == "__main__":
    main()
