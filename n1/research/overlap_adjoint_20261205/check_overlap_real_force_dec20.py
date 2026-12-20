"""Exact finite arithmetic for the convolution-force comparison in #305.

Li Botao, OpenAI Codex GPT-6 /root. No inference of uniform Haar bounds.
"""
from collections import Counter
from fractions import Fraction as Q
from itertools import combinations, product
from pathlib import Path
from runpy import run_path

quaternions = run_path(str(Path(__file__).with_name("check_overlap_collar_dec19.py")))
unit, adj, word = (quaternions[key] for key in ("unit", "adj", "word"))
checks = Counter()


def test(key, statement):
    if not statement:
        raise AssertionError(key)
    checks[key] += 1


def powers():
    test("selected", 2 - Q(7, 6) - 1 == -Q(1, 6))
    test("integrate", 2 - Q(7, 6) == Q(5, 6))
    test("Holder", Q(3, 4) * Q(5, 6) == Q(5, 8))
    test("logs", Q(3, 4) * Q(7, 3) + Q(3, 4) == Q(5, 2))
    test("threshold", Q(8, 5) * Q(5, 8) == 1)
    test("threshold logs", -5 * Q(5, 8) + Q(5, 2) == -Q(5, 8))
    test("union", Q(3, 2) * Q(5, 8) - 1 == -Q(1, 16) > -Q(1, 6))
    for j in range(1, 60):
        delta = Q(j, 180)
        test("trace exponent", 3 * delta - 1 < 0)
        test("surface power", Q(j, 30) / 6 - 1 < 0)
    # Check the squared Holder estimate in a six-entry model after
    # bounding A^2 by min(J^4, J^3 Delta).
    for h, seed in product((1, 3, 17, 511), range(40)):
        js = [1 + (seed * (i+3) + i**2) % 29 for i in range(6)]
        ds = [(seed + 9*i**2) % 37 for i in range(6)]
        xs = [min(j, h) for j in js]
        ys = [min(d, j, h) for j, d in zip(js, ds)]
        # Young with a nontrivial rescaling, two applications of AM-GM.
        for x, y in zip(xs, ys):
            test("Young", (3*x*x + y*y)**2 >= 16*x**3*y)
        for j, d in zip(js, ds):
            test("two force bounds", min(j**4, j**3*d) == j**3 * min(j, d))
            test("fourth moment tail", int(d > h) * d**2 * h**2 <= d**4)
    for d, t in product((1, 17, 200, 2**78), (2, 4, 65, 2**46)):
        u = t**2 * d**4
        test("trace price", t**4 * d**8 == u**2)


def tails():
    # Negative derivative of 2*C*(u+C)*exp(T^3-u/C).
    for t, c, k in product((1, 2, 17, 50), (1, 3, 249), (1, 4, 17)):
        u = c*(t**3 + (k+6)*(t-1))
        test("shift", t**3 - Q(u, c) == -(k+6)*(t-1))
        test("excess primitive", Q(2*c*(u+c), c) - 2*c == 2*u)
        test("second moment", u*u + 2*c*(u+c) == (u+c)**2 + c*c)
        test("bounded gain", u <= c*(k+7)*t**3)
    for b, d in product(range(1, 70), range(0, 140, 7)):
        j = b + d
        test("selected split", j*j <= 2*(b*b+d*d))
        test("coefficient", Q(4, b) <= Q(8, 1+b))


def incidence():
    n = 3
    def shift(x, mu):
        return tuple((v + (j == mu)) % n for j, v in enumerate(x))

    faces = Counter()
    sites = Counter()
    for x in product(range(n), repeat=4):
        for mu, nu in combinations(range(4), 2):
            links = [(x, mu), (shift(x, mu), nu), (shift(x, nu), mu), (x, nu)]
            test("boundary", len(set(links)) == 4)
            faces.update(links)
        for mu in range(4):
            sites.update(((x, mu), (shift(x, mu), mu)))
    test("face incidence", len(faces) == 4*n**4 and set(faces.values()) == {6})
    test("site incidence", sites == Counter({key: 2 for key in faces}))
    norm2 = lambda x: sum(z*z for z in x)
    for s in range(1, 20):
        u = unit(Q(s, 89), Q(3-s, 17), Q(s-1, 37))
        v = (0, Q(3-s, 21), Q(3, 91), Q(2*s+1, 79))
        w = (0, Q(41, 53), Q(s, 51), Q(3-s, 11))
        y = word(adj(u), w, u)
        test("adjoint", y[0] == 0 and norm2(w) == norm2(y))
        for i, j, beta in product((0, 1), (0, 1), (1, 2, 19, 271)):
            g2 = Q(4, beta)
            out = [g2*(i*a+j*b)/2 for a, b in zip(v, y)]
            test("physical pair", norm2(out) <= g2**2*(i*norm2(v)+j*norm2(w))/2)


if __name__ == "__main__":
    powers()
    tails()
    incidence()
    print("PASS", sum(checks.values()), dict(checks))
