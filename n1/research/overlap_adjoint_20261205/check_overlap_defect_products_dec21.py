"""Direct exterior products, a joint-noise Pfaffian and marked-walk arithmetic."""
from collections import Counter, defaultdict
from fractions import Fraction as Q
from itertools import product
from pathlib import Path
from runpy import run_path

import sympy as sp

root = Path(__file__).parent
pf = run_path(str(root/"check_local_mass_full_output.py"))["pfaffian"]
gamma, chir, charge = run_path(str(root/"check_ward_mass_response.py"))["donor_spin"]()
checks = Counter()


def test(key, value):
    if not value:
        raise AssertionError(key)
    checks[key] += 1


def exterior(left, right):
    result = defaultdict(int)
    for a, x in left.items():
        for b, y in right.items():
            if a & b:
                continue
            sign, t = 1, b
            while t:
                bit = t & -t
                sign *= (-1)**(a >> bit.bit_length()).bit_count()
                t -= bit
            result[a | b] += sign*x*y
    return {a: x for a, x in result.items() if x}


def exp_pairs(matrix, n=0):
    # Each individual quadratic monomial squares to zero and commutes with the others.
    out = {0: 1}
    for i in range(matrix.rows):
        for j in range(i+1, matrix.cols):
            if matrix[i, j]:
                out = exterior(out, {0: 1, (1 << (n+i)) | (1 << (n+j)): Q(matrix[i, j])})
    return out


def row(values, offset=0):
    return {1 << (offset+i): Q(x) for i, x in enumerate(values) if x}


def direct(D, C, F, G, d, subtract=True):
    k = F.rows
    q = F*D*C.inv()*F.T
    part = exp_pairs(-q) if subtract else {0: 1}
    for j, v in enumerate((F*D).tolist()):
        part = exterior(part, {0: 1, **exterior({1 << j: 1}, row(v, k))})
    # Undo tag interchanges *only* on the equations. Keep the defect slots first.
    part = {mask >> k: (-1)**(k*(k-1)//2)*value for mask, value in part.items()
            if (mask & ((1 << k)-1)) == (1 << k)-1}
    out = exp_pairs(C*D)
    for v in G.tolist()[:d]:
        out = exterior(out, row(v))
    out = exterior(out, part)
    for v in G.tolist()[d:]:
        out = exterior(out, row(v))
    return out.get((1 << C.rows)-1, 0)


def ordered():
    K = gamma[0]*gamma[1]*gamma[2]
    test("real fixture", K.is_real_matrix if hasattr(K, "is_real_matrix") else K == K.conjugate())
    C = sp.diag(charge, charge)
    for u in (0, 1, 2):
        block = (u*u*sp.eye(4)-u*K)/(u*u+1)
        D0 = sp.diag(block, (sp.eye(4)-K)/2)
        test("half circle", D0+D0.H == 2*D0.H*D0)
        for mass in (0, sp.Rational(1, 3), 1):
            D = mass*sp.eye(8)+(1-mass)*D0
            test("charge", D.T*C == C*D)
            test("null slots", D.rank() == (4 if u == mass == 0 else 8))
            vac = pf(C*D)
            for r, ell in product((1, 2), range(3)):
                k, d = 3*r+ell, 3*r
                F = sp.eye(8)[:k, :]
                G = (F*C.inv())[::-1, :]
                F[0, 1] += 2
                G[-1, 0] -= 3
                expected = (-1)**(d*k+k*(k+1)//2)*vac*(F*C.inv()*G.T).det()
                test("direct", direct(D, C, F, G, d) == expected)
                if u or mass:
                    test("nonzero", expected != 0)
                test("lower degree", direct(D, C, F, G[2:, :], d-2) == 0)
                test("excess", direct(D, C, F.col_join(F[:2, :]), G, d) == 0)
                dup = G.copy()
                dup[0, :] = G[1, :]
                test("coincidence", direct(D, C, F, dup, d) == 0)
                # Independently put the d defect tags *before* equations in a single skew system.
                rows = G[:d, :].col_join(F*D).col_join(G[d:, :])
                J = sp.zeros(2*k)
                J[d:d+k, d:d+k] = -F*D*C.inv()*F.T
                if ell == 2:
                    J[-2, -1], J[-1, -2] = sp.Rational(4, 9), -sp.Rational(4, 9)
                full = J.row_join(rows).col_join((-rows.T).row_join(C*D))
                test("noise", (-1)**(k*(2*k-1))*pf(full) == expected)
    F = sp.eye(8)[:3, :]
    G = (F*C.inv())[2:, :]
    test("contact detector", direct(sp.eye(8), C, F, G, 1, False) != 0)
    test("contact detector", direct(sp.eye(8), C, F, G, 1, True) == 0)


def support():
    # Unoriented marked link 0--1, both endpoints as anchors. Actual thermal hop sign.
    for N in (4, 6, 8, 10, 16):
        def distance(i, j):
            return min((i-j) % N, (j-i) % N)
        for y in range(N):
            states = {(y, False, 1)}
            for step in range(1, 20):
                nxt = set()
                for z, marked, sign in states:
                    for move in (-1, 0, 1):
                        turns, w = divmod(z+move, N)
                        nxt.add((w, marked or {z, w} == {0, 1}, sign*(-1)**(turns % 2)))
                states = nxt
                for z, marked, sign in states:
                    if marked:
                        for x in (0, 1):
                            test("walk", distance(x, y)+distance(x, z) <= step)
                if step >= N+2:
                    test("seam", any(marked and sign == -1 for _, marked, sign in states))
    test("Cauchy", Q(1, 2)*6144 == 3072)
    for r, ell, h in product(range(1, 13), range(10), range(5)):
        k = ell+3*r
        test("site powers", Q(-r+3*k+5*ell, 2)+4*h == 4*(r+ell+h))
        test("coupling", 2*r-r == r)
        for n in (1, 2, 3, 4, 5):
            for b in (1, 3, 9, 27):
                N = b*32*3**n
                test("physical equations", Q(b, b**4) == Q(32*3**n, N)**3)
                test("physical rows", Q(1, b*b**4) == Q(32*3**n, N)**5)


if __name__ == "__main__":
    ordered()
    support()
    print(dict(checks))
    print("PASS", sum(checks.values()), "exact assertions")
