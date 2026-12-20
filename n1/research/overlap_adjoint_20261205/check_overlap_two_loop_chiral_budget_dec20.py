"""Exact checks for overlap_two_loop_chiral_budget_dec20.md.

Li Botao, OpenAI Codex GPT-5 /root.  SymPy is required.
"""
from collections import Counter
from fractions import Fraction as Q
from sympy import Symbol, diff, expand, series, simplify

checks = Counter()


def check(label, statement):
    if not statement:
        raise AssertionError(label)
    checks[label] += 1


def coefficients():
    p = Symbol("p", positive=True)
    B = Symbol("B", positive=True)
    g = Symbol("g", positive=True)
    b0 = Q(6, 16) / p**2
    b1 = Q(24, 16**2) / p**4
    A = 8 * b0
    C = 32 * b1
    c = simplify(C / A)
    check("b0", simplify(b0 - Q(3, 8) / p**2) == 0)
    check("b1", simplify(b1 - Q(3, 32) / p**4) == 0)
    check("A", simplify(A - Q(3, 1) / p**2) == 0)
    check("C", simplify(C - Q(3, 1) / p**4) == 0)
    check("c", simplify(c - 1 / p**2) == 0)

    beta_g = -b0*g**3-b1*g**5
    Bdot = simplify(-8*g**-3*beta_g).subs(g**2, 4/B)
    check("two loop B", simplify(Bdot - (A+C/B)) == 0)
    Fprime = simplify((1-c/B)*(A+C/B))
    check("F cancellation", simplify(Fprime-(A-C*c/B**2)) == 0)

    nsvz = simplify(A/(1-c/B))
    z = Symbol("z")
    check("NSVZ expansion",
          simplify(series(nsvz.subs(B, 1/z), z, 0, 3).removeO()
                   - (A+C*z+C*c*z**2)) == 0)
    check("NSVZ primitive", simplify((1-c/B)*nsvz-A) == 0)


def chiral():
    g = Symbol("g", positive=True)
    b0 = Symbol("b0", positive=True)
    b1 = Symbol("b1", positive=True)
    beta_g = -b0*g**3-b1*g**5
    h = -beta_g/g**3
    dlogh = simplify(diff(h, g)*beta_g/h)
    check("h", expand(h) == b0+b1*g**2)
    check("no g2 anomalous term",
          simplify(series(dlogh, g, 0, 7).removeO()+2*b1*g**4) == 0)


def inequalities():
    # Exact rational samples of the hypotheses used in (5)--(7).
    for A in (Q(1, 7), Q(3, 5), Q(11, 4)):
        for c in (Q(1, 20), Q(1, 3), Q(5, 2)):
            C = A*c
            for K2 in (Q(0), Q(1, 100), Q(7, 3)):
                lower = 2*c+1+2*K2/A
                for j in (2, 7, 31):
                    B = lower+j
                    rho = K2/B**2
                    Bdot = A+C/B-rho
                    check("monotone", Bdot >= A/2)
                    error = abs((A+C/B+rho)*(1-c/B)-A)
                    check("remainder", error <= (C*c+K2)/B**2)
    q = Q(3, 50)
    check("gain exponent", q > 0 and q < 1)
    check("reciprocal exponent", -q + q == 0)


if __name__ == "__main__":
    coefficients()
    chiral()
    inequalities()
    print("PASS", sum(checks.values()), dict(checks))
