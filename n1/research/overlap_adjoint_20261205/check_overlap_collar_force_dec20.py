"""Exact arithmetic for the original six-face collar force, issue #305.

Li Botao, operator. OpenAI Codex GPT-6 /root.
"""
from collections import Counter
from fractions import Fraction as Q
from itertools import product
from pathlib import Path
from runpy import run_path

lib = run_path(str(Path(__file__).with_name("check_overlap_collar_dec19.py")))
unit, adj, mul, word = (lib[x] for x in ("unit", "adj", "mul", "word"))
checks = Counter()


def test(key, value):
    if not value:
        raise AssertionError(key)
    checks[key] += 1


def descent():
    # Model the fixed Taylor and gradient constants by arbitrary rationals.
    for j, b, c, d, s in product((1, 2, 127, 81103, 2**54),
                                (0, 1, 205, 10**9, 10**33), (1, 2, 55, 791),
                                (1, 8, 270), (0, Q(1, 37), Q(1, 2), 1)):
        f = s*c*(j*j+b)
        eps = Q(1, 120*(c+d))
        step = eps*f/(j**3+b*j)
        test("chart", step <= Q(1, 120*j) <= Q(1, 58))
        test("margin", Q(1, j)-step >= Q(1, 2*j))
        test("Taylor", f*step-d*(j**3+b)*step*step/2 >= f*step/2)


def balance():
    def decay(q, p, r):
        return (Q(3, 2)-r)*q-Q(7, 6)*(1-q/(2*p))
    p = Q(53, 40)
    test("fraction", decay(Q(3, 5), p, 0) == -Q(2, 795))
    test("first", decay(1, p, Q(4, 5)) == -Q(7, 265))
    test("threshold", decay(Q(56, 93), Q(4, 3), 0) == 0)
    test("margin power", decay(1, Q(4, 3), Q(37, 48)) == 0)
    test("strict", Q(7, 12) < Q(3, 5) < Q(56, 93) and Q(37, 48) < Q(4, 5) < Q(5, 6))
    for i, j, k in product(range(1, 12), range(12), range(1, 12)):
        q, r, p = Q(i, 11), Q(j, 11), 1+Q(k, 36)
        h = 1-q/(2*p)
        l = (Q(3, 2)-r)*q/h
        test("Holder", h*(l-Q(7, 6)) == decay(q, p, r))
        test("moderate", (1-r/2)*q-Q(7, 6) <= decay(q, p, r))
        test("log", 7*q/6+Q(7, 3)*h <= Q(7, 2))
        a = (2-r)*q
        if a < p:
            test("shortening", a*Q(2, 3)-Q(7, 6) < 0 and (a-p)*Q(2, 3) < 0)
    for i in range(80):
        l = Q(7*i, 480)
        test("surface", 4-3*l-(Q(7, 6)-l) >= Q(1, 2))


def transported():
    # Quaternion generators e_i/2 represent -i sigma_i/2.
    generators = [tuple(Q(j == i, 2) for j in range(4)) for i in (1, 2, 3)]
    norm2 = lambda x: sum(v*v for v in x)
    for i in range(1, 16):
        u = unit(Q(i, 1187), Q(2-i, 1701), Q(3+i, 2877))
        a = (0, Q(1, 17), Q(3, 11), Q(2, 13))
        b = (0, Q(1, 4), Q(-1, 7), Q(5, 19))
        rot = word(adj(u), b, u)
        test("transport", rot[0] == 0 and norm2(rot) == norm2(b))
        for v in generators:
            test("generator", norm2(v) == Q(1, 4) and mul(v, v)[0] == -Q(1, 4))
            # X(U^{-1}) = -U^{-1} T and X(U) = T U.
            left, right = word(v, u, adj(u)), word(u, adj(u), v)
            test("inverse", left == right == v)
        for beta in (1, 2, 9, 5000):
            g2 = Q(4, beta)
            force = [g2*(x+y)/2 for x, y in zip(a, rot)]
            test("site pair", norm2(force) <= g2*g2*(norm2(a)+norm2(b))/2)


if __name__ == "__main__":
    descent()
    balance()
    transported()
    print("PASS collar force", sum(checks.values()), dict(checks))
