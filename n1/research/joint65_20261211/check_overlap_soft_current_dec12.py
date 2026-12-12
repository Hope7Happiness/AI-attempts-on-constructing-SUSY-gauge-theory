"""Exact massless soft-current tests, including a four-zero-mode profile."""
from collections import Counter
from fractions import Fraction as F
from itertools import product
from pathlib import Path
from runpy import run_path

import sympy as s


counts = Counter()


def check(what, cond):
    assert cond, what
    counts[what] += 1


def pf(m):
    if not m.rows:
        return 1
    out = 0
    for j in range(1, m.rows):
        if m[0, j]:
            indices = [i for i in range(m.rows) if i not in (0, j)]
            out += (-1)**(j+1)*m[0, j]*pf(m.extract(indices, indices))
    return out


def profiles():
    donor = run_path(str(Path(__file__).resolve().parents[1]/"overlap_adjoint_20261205"
                        /"check_ward_mass_response.py"))
    gamma, chir, C = donor["donor_spin"]()
    eye = s.eye(4)
    # K = D^{-1}-1 on nonsingular summands. Use a real antisymmetric
    # spin matrix anticommuting with chirality and fixed by charge transpose.
    k = gamma[3]*chir
    check("charge", k.H == -k and k.T*C == C*k and k*chir == -chir*k)
    charge = s.diag(C, C)
    x, y = s.symbols("x y")
    a = s.diag(*([x]*4+[y]*4))
    # x,y are sqrt(1-m) factors. Use the actual congruence before expansion.
    for p, q, t in product([None, 0, 1, 3], [None, 0, 2], [0, s.Rational(3, 5)]):
        z = s.sqrt(1-t*t)
        rot = s.kronecker_product(s.Matrix([[z, t], [-t, z]]), eye)

        def block(n):
            return s.zeros(4) if n is None else (eye+n*k).inv()

        D = rot*s.diag(block(p), block(q))*rot.T
        check("circle", D+D.H == 2*D.H*D)
        check("skew", (charge*D).T == -charge*D)
        profile = s.Poly(pf(charge*(s.eye(8)-a*a+a*D*a)), x, y)
        M, L = s.symbols("M L")
        out = 0
        for (i, j), c in profile.terms():
            check("congruence parity", i % 2 == 0 == j % 2)
            out += c*(1-M)**(i//2)*(1-L)**(j//2)
        out = s.Poly(out, M, L)
        check("profile positivity", all(c >= 0 for c in out.coeffs()))
        uniform = s.Poly(out.as_expr().subs(L, M), M)
        p0, p1, p2 = (uniform.nth(j) for j in range(3))
        check("zero first derivative", p1 == 0)
        Hess = s.Matrix([[2*out.nth(2, 0), out.nth(1, 1)],
                         [out.nth(1, 1), 2*out.nth(0, 2)]])
        check("total quadratic", sum(Hess) == 2*p2)
        check("row nonnegativity", min(Hess*s.ones(2, 1)) >= 0)
        if p is not None and q is not None:
            K = D.inv()-s.eye(8)
            for i, j in product(range(2), repeat=2):
                b = K[4*i:4*i+4, 4*j:4*j+4]
                check("localized Hessian", 2*Hess[i, j] == p0*(b.H*b).trace())
            check("global trace", 4*p2 == p0*((D.H*D).inv().trace()-8))
        elif p is None and q is None:
            check("eight zero modes", p2 == 0 and Hess == s.zeros(2))
        else:
            n = p if p is not None else q
            check("four zero modes", p0 == 0 and p2 == 1/(1+s.Integer(n)**2))


def cap():
    for a, h in [(F(1, 3), F(1, 7)), (F(1, 2), F(1, 16))]:
        for s1 in (F(j, 336) for j in range(337)):
            top = 1/max(a, s1)**2
            hard = 1/s1**2 if s1 > h else 0
            cost = int(s1 <= h)/a**2+max(0, 1/max(h, s1)**2-1/a**2)
            check("cap error", abs(top-hard) <= cost)
            if 0 < s1 <= h:
                check("support weight", (1-h*h)/s1**2 <= 1/s1**2-1)
            for s2 in [F(0), F(1, 9), F(5, 8), F(1)]:
                check("slot pairing", abs(top-1/max(a, s2)**2)
                      <= 2*abs(s1-s2)*(1/max(a, s1)**3+1/max(a, s2)**3))


if __name__ == "__main__":
    profiles()
    cap()
    print(dict(counts))
    print("Exact finite checks passed:", sum(counts.values()))
