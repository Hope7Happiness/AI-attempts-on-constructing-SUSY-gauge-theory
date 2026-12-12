"""Exact rational checks of fixed_output_dec12.md, independent of a gauge simulation."""
from collections import Counter
from fractions import Fraction as F
from itertools import product
from pathlib import Path
from runpy import run_path

# Use the reviewed exterior engine as a plain library under isolated Python.
lib = run_path(str(Path(__file__).with_name("check_product_wick_dec12.py")))
put, mul, expnil, pair_rows, pair_eval, inverse = (
    lib[n] for n in ("put", "mul", "expnil", "pair_rows", "pair_eval", "inverse"))
checks = Counter()


def test(name, ok):
    if not ok:
        raise AssertionError(name)
    checks[name] += 1


def add(a, b, s=1):
    p = a.copy()
    for m, c in b.items():
        put(p, m, s*c)
    return p


def sc(a, s):
    return {k: v*s for k, v in a.items() if v*s}


def transpose(A):
    return [list(r) for r in zip(*A)]


def times(A, B):
    return [[sum(x*y for x, y in zip(r, c)) for c in zip(*B)] for r in A]


def mat(A, B, a=1, b=1):
    return [[a*x+b*y for x, y in zip(r, s)] for r, s in zip(A, B)]


def diag(z):
    return [[v*int(i == j) for j in range(len(z))] for i, v in enumerate(z)]


def kron(A, B):
    return [[x*y for x in r for y in s] for r in A for s in B]


def variables(first, n):
    return [{1 << i: F(1)} for i in range(first, first+n)]


def apply(A, x):
    a = []
    for r in A:
        p = {}
        for c, z in zip(r, x):
            p = add(p, z, c)
        a.append(p)
    return a


def form(x, A, y):
    p = {}
    for t, z in zip(x, apply(A, y)):
        p = add(p, mul(t, z))
    return p


def integrate(p, n):
    return {m >> n: x for m, x in p.items() if (m+1) % (1 << n) == 0}


def fermions(s, b):
    # Four charge pairs and two retained pairs, with four left-source tags.
    # A zero in the first two masses leaves one pair orthogonal to Q.
    J = [[0, 1], [-1, 0]]
    eye = diag([1, 1])
    I, C = diag([1]*4), kron(diag([1]*4), J)
    Cc = kron(eye, J)
    Ci = transpose(C)
    c = F(b-1, 2*b)
    sb = F(1, b*c)
    r = {9: 3, 81: 9}[b]
    q = [[F(3, 5), F(4, 5), 0, 0], [0, 0, F(4, 5), F(-3, 5)]]
    p = times(transpose(q), q)
    Q = kron(q, eye)
    test("coisometry", times(q, transpose(q)) == eye and times(Cc, Q) == times(Q, C))
    d = [diag([1, 2, 1, 3]), diag([0, 0, 1, 3])]
    Fm = [[1, 0, 0, 0, 0, 1, 0, 0], [0, 1, 0, 0, 0, 0, 0, 1],
          [0, 0, 1, 0, 1, 0, 0, 0], [0, 0, 0, 1, 0, 0, 1, 0]]
    L = mat(d[0], p, 1, sb)
    G = kron(inverse(L), eye)
    Dp = kron(mat(eye, times(times(q, inverse(L)), transpose(q)), 1/c, -sb/c), eye)
    det = ((L[0][0]*L[1][1]-L[0][1]**2)*(L[2][2]*L[3][3]-L[2][3]**2))
    shifted = c**2*det
    # Direct exponential with both signs. The pair count is even in each space.
    fine = variables(0, 8)
    chi = variables(8, 4)
    eta = variables(12, 4)
    res = [add(u, v, F(-1, r)) for u, v in zip(chi, apply(Q, fine))]
    kernel = sc(expnil(sc(form(res, Cc, res), s/(2*c))), c**2)
    test("kernel body", kernel[0] == c**2)
    swapped = [add(u, v, F(-1, r)) for u, v in
               zip(variables(0, 4), apply(Q, variables(4, 8)))]
    test("terminal normalization", integrate(sc(expnil(sc(
        form(swapped, Cc, swapped), s/(2*c))), c**2), 4) == {0: 1})
    direct = []
    for m in d:
        A = sc(form(fine, kron(m, J), fine), F(s, 2))
        full = expnil(add(A, form(eta, Fm, fine)))
        direct.append(integrate(mul(kernel, full), 8))
    test("singular lifted body", not direct[1].get(0))
    test("saturated coefficient", direct[1].get(48, 0) != 0)
    out_chi = variables(0, 4)
    out_eta = variables(4, 4)
    T = [sc(w, 1/(r*c)) for w in apply(times(G, transpose(Q)), out_chi)]
    out = sc(form(out_chi, times(Cc, Dp), out_chi), F(s, 2))
    mix = form(out_eta, Fm, T)
    contact = form(out_eta, times(times(times(Fm, G), Ci), transpose(Fm)), out_eta)
    stationary = sc(expnil(add(add(out, mix), contact, F(s, 2))), shifted)
    for m in range(256):
        test("stationary contact", direct[0].get(m) == stationary.get(m))

    # Shift at the positive stationary reference even for the singular history.
    # Keep the external eight coordinates separate from the sixteen slots of the eight formal pairs.
    cov = [[-s*x for x in row] for row in times(G, Ci)]
    shifted_fine = [add(a, {k << 16: v for k, v in t.items()})
                    for a, t in zip(pair_rows(cov), T)]
    correction = sc(form(shifted_fine, kron(mat(d[1], d[0], 1, -1), J),
                         shifted_fine), F(s, 2))
    raw = form(variables(20, 4), Fm, shifted_fine)
    # Apply the product expectation by multiplying the individual bilinears
    # and evaluating pairs not used by any future factor.
    def local_exp(a):
        left = Counter()
        for m in a:
            for i in range(8):
                left[i] += int(bool(m & (3 << (2*i))))
        result = {0: 1}
        for m, val in sorted(a.items()):
            result = add(result, mul(result, {m: val}))
            for i in range(8):
                bits = 3 << (2*i)
                if not m & bits:
                    continue
                left[i] -= 1
                if not left[i]:
                    reduced = {}
                    for z, u in result.items():
                        if (z & bits) in (0, bits):
                            put(reduced, z & ~bits, u)
                    result = reduced
        return pair_eval(result, 8)
    rough = sc(mul(expnil(out), local_exp(add(correction, raw))), shifted)
    for m in range(256):
        test("singular history", direct[1].get(m) == rough.get(m))
    for t in [F(1, 8), F(1, 20)]:
        before = add(sc(direct[0], 1-t), direct[1], t)
        after = add(sc(stationary, 1-t), rough, t)
        test("tagged mixture", before == after and before[0] == (1-t)*shifted)


def inequalities():
    for j in range(1, 18):
        b = 3**j
        c = F(b-1, 2*b)
        snext = F(2, 3*b-1)
        A = 8*(3*b-1)*(3*b)**4
        test("coefficient", b*snext == 1/(1+c) and snext/2 >= F(1, A))
        for alpha in [F(1, 2*A), F(1, 28*A)]:
            test("gap constant", b*alpha <= 1/(2*c))
        for x, y, z in product(range(-3, 4), repeat=3):
            lhs = y*y+(x*x+z*z)/c
            rhs = b*snext*(y+x)**2
            test("residual", lhs-rhs == (x-c*y)**2/(c*(1+c)) + z*z/c and lhs >= rhs)
    # Exact positivity bound underlying the sharp event estimate.
    for labels in product((0, F(1, 3), 1), repeat=4):
        for keep in range(16):
            moments = floor = 1
            for j, a in enumerate(labels):
                if keep >> j & 1:
                    moments *= 1+13*a
                    floor *= 13*int(a == 1)
            test("event", moments >= floor)


if __name__ == "__main__":
    for sign, width in product((-1, 1), (9, 81)):
        fermions(sign, width)
    inequalities()
    print("fixed output", dict(checks), "total", sum(checks.values()))
