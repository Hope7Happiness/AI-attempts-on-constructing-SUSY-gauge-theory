#!/usr/bin/env python3
"""Exact finite controls for Jets, Integrated, Series and Weights.

Requires SymPy 1.14. No analytic bound, infinite series or Ward limit is
certified by these finite examples.
"""
from collections import Counter
from fractions import Fraction as Q
from functools import lru_cache
from hashlib import sha1
from itertools import combinations, product
from pathlib import Path

from sympy import (Matrix, Poly, Rational, diff, expand, eye, factorial2,
                   hessian, symbols, zeros)


PINS = {
    "overlap_complete_breaking_dec26.md": "5a929d45142dc5b2042a37236fb186f63c0bc7cb",
    "overlap_current_comparison_matching_dec26.md": "9c23f465cfcad44dbf2c060a7dcee0ae5415b5a1",
    "overlap_division_linear_dec24.md": "46cb5a1bb46922831f48fca12c52cc5c390f9c41",
    "overlap_division_local_dec24.md": "4eaabd8fabdb19f3d377fe7701b94e11e091efe7",
    "overlap_joint_schedule_limits_dec26.md": "61cffc261002b5877ff8a6035100c614e8fbff8b",
    "overlap_occupied_bands_dec24.md": "f7332454fb005e30cec2a97a8cb97eaced2631b5",
    "overlap_occupied_components_dec24.md": "78e89b5f5123d3c7a9104642d7f2c4751a5217e4",
    "overlap_occupied_determinant_dec24.md": "99ccc444c8cc938df7160bc6f07061d8c77ef898",
    "overlap_occupied_ends_dec24.md": "3c27ff60b3809220492baf75556549295d15ff1b",
    "overlap_occupied_generated_dec24.md": "a13af93f6505d5b66921d18e16d2f1fcfe3a5bcb",
    "overlap_occupied_inherited_dec24.md": "69098102f891afa35f8f070a4ebdbe44ab4218f6",
    "overlap_occupied_integrand_dec24.md": "2d7533f6e81eb64d8a9b608248764072445d4367",
    "overlap_occupied_mixed_dec24.md": "0acf56e684731b3bb5b6cabfb00e02c4c1bd8326",
    "overlap_occupied_reset_dec24.md": "24c9d1a2838b102f244d857bf10b0a29ab61f043",
    "overlap_occupied_running_dec24.md": "52565373e8e22a80c3396679b6485691534042a8",
    "overlap_occupied_startup_dec24.md": "71c4234fcddd2237c65bbe7ace0651e1700e4e4d",
    "overlap_occupied_stationary_dec24.md": "be6db9289afcec35ad04616a858153b785a437dd",
    "overlap_occupied_trajectory_dec24.md": "861e6c03a5bd8857304e336f339076d1115f7b58",
    "overlap_occupied_wave_dec24.md": "98e52052436fd601bd05b5449c38bdfced0c89c0",
    "overlap_occupied_words_dec24.md": "72170af7001bbbb355ebe1409d7f09eb4df5b1f1",
    "overlap_original_current_matrix_dec27.md": "acf29996bf35b5d5b40bd7b2b3ae0c87598527e7",
    "overlap_physical_current_line_dec26.md": "033ce6d20691f5d7dcf0cb69eda3142b63755f15",
    "overlap_regulator_jets_dec27.md": "2e87e557dde4e78770cd8285c1c4b6620f25e8f2",
    "overlap_regulator_series_dec27.md": "846a39c71e69c3248e3d7b912c5f57b4b6e2c7f9",
    "overlap_regulator_step_dec27.md": "5cdfc0906422c190f402475b07b9f321b0151269",
    "overlap_regulator_support_dec27.md": "23f311b25a13055655190bd1f424938a5f5b4290",
    "overlap_regulator_trace_dec27.md": "ddbd7eeca8e73e6c5bfd441a3d6dbb4200ff4f2b",
    "overlap_regulator_weights_dec27.md": "56cc8e48f68d61a2cff39613d2a56eb4ef582ecc",
    "overlap_running_witness_dec25.md": "fc25eb5e0e1942bc56f8295f3e91f6762e24fed1",
    "overlap_schedule_breaking_dec26.md": "0992360b2935d173f30409d694a615f25f76e188",
    "overlap_schedule_common_dec26.md": "c07cdcd69795530093b3566ba10ce8640ca61923",
    "overlap_schedule_limits_dec26.md": "6cb1cb6755310124994ad9b99596bf95b2c66336",
    "overlap_schedule_regulator_parts_dec27.md": "c842152274a6436ce4f478aa7aa5ff5cf396eec9",
    "overlap_supercurrent_separated_dec25.md": "c7243f773b7215c5e43a3654569860108ad099b8",
    "overlap_variation_graph_dec27.md": "ae47b6bfaefde288240025c3576c762f8f9ab318",
    "overlap_variation_incidence_dec27.md": "02ede945f88b2757c5fedf9d1f0454448adda994",
    "overlap_variation_output_dec27.md": "797288575d8246151fb0da4e30a300594f51e840",
    "overlap_window_loop_dec25.md": "adfd5193f2963937adb8c996f1ea587c3362ee59",
    "overlap_window_match_dec25.md": "e3d30da0d8f82675dcd1fe6be16ec830ece9209b",
    "overlap_window_tree_dec25.md": "002b3d6d8e26d18537b122bae1a9df1d572a4d68",
    "ward20_current_and_defect.md": "b329e53892664337843c780a5750c964309e57af",
}


COUNT = Counter()


def check(name, test):
    if not test:
        raise AssertionError(name)
    COUNT[name] += 1


def inputs():
    for name, pin in PINS.items():
        data = (Path(__file__).resolve().parent / name).read_bytes()
        check("input blobs", sha1(b"blob %d\0" % len(data) + data).hexdigest() == pin)


def lattice():
    # The binomial basis has forward difference with coefficient one.
    # Build all four spaces, without deleting any Bianchi equation.
    def basis(degree, form):
        return [(t, a) for t in combinations(range(4), form)
                for a in product(range(degree+1), repeat=4) if sum(a) <= degree]
    spaces = [basis(3-p, p) for p in range(4)]
    ops = []
    for domain, target in zip(spaces, spaces[1:]):
        mat = zeros(len(target), len(domain))
        for k, (t, a) in enumerate(domain):
            for u in range(4):
                if a[u] and u not in t:
                    j = tuple(sorted(t+(u,)))
                    b = tuple(a[i]-int(i == u) for i in range(4))
                    mat[target.index((j, b)), k] += (-1)**j.index(u)
        ops.append(mat)
    for i, mat in enumerate(ops):
        check("polynomial ranks", mat.rank() == (34, 26, 4)[i])
    for a, b in zip(ops, ops[1:]):
        check("gradient or Bianchi zero", (b*a).is_zero_matrix)
        check("exactness on polynomial jets", a.rank()+b.rank() == b.cols)
    # Affine spin and profile displacements. A signed second divided
    # difference kills every allowed affine argument for any common shift.
    for L, u, v in product((3, 9, 27), range(-4, 5), range(-3, 4)):
        for p in (0, 1):
            value = sum(c*(Q(u+i, L)+v)**p for i, c in enumerate((1, -2, 1)))
            check("affine displacement", value == 0)
        second = sum(c*(Q(u+i, L)+v)**2 for i, c in enumerate((1, -2, 1)))
        check("quadratic displacement", second == Q(2, L*L))
    # Sum child exponents in half units to keep powers integral.
    for k in (2, 3):
        check("higher curvature order", 8-3-4*k <= -3)
    check("spin displacement order", 8-9-2 == -3)


@lru_cache(None)
def diagrams(n):
    # All partial Wick matchings of n ordered positions.
    if n == 0:
        return ((),)
    return matchings(tuple(range(n)))


@lru_cache(None)
def matchings(word):
    if not word:
        return ((),)
    first, rest = word[0], word[1:]
    out = list(matchings(rest))
    for j, second in enumerate(rest):
        for part in matchings(rest[:j]+rest[j+1:]):
            out.append(((first, second),)+part)
    return tuple(out)


def cumulants():
    # (field arity, explicit power of beta). At most two unmarked
    # vertices fit. Test each matching against subtraction of products
    # before counting explicit powers or external arguments.
    vertices = ((1, 0), (2, 0), (3, 1), (4, 1))
    retained = set()
    for degree in (1, 2, 3):
        for n in range(3):
            for others in product(vertices, repeat=n):
                q = sum(p for _, p in others)
                owners = [0]*degree+[i for i, (k, _) in enumerate(others, 1) for _ in range(k)]
                if len(owners)-2*q > 3:
                    continue
                for pairs in diagrams(len(owners)):
                    joins = {tuple(sorted((owners[i], owners[j])))
                             for i, j in pairs if owners[i] != owners[j]}
                    component = {0}
                    for _ in range(n):
                        for i, j in joins:
                            if i in component or j in component:
                                component.update((i, j))
                    coeff = 1
                    if n == 1:
                        coeff -= int(not joins)
                    if n == 2:
                        coeff -= sum(all(s not in edge for edge in joins) for s in range(3))
                        coeff += 2*int(not joins)
                    check("connected subtraction", coeff == int(len(component) == n+1))
                    if not coeff:
                        continue
                    r = q-len(pairs)
                    external = len(owners)-2*len(pairs)
                    retained.add((r, external))
                    check("joined grade", r <= 0 and 0 <= external <= 3+2*r)
                    if r == 0:
                        check("trees only", len(pairs) == n == q and len(joins) == n)
    check("complete degree list", retained == {(0, 1), (0, 2), (0, 3), (-1, 0), (-1, 1)})


def gaussian():
    # Two real slice variables with a nondiagonal covariance and one
    # external field. Compare expansion at the linear response to direct
    # recentering at the stationary point with its varying Hessian.
    x, y, b = symbols("x y b")
    variables = (x, y)
    def gradient(f):
        return Matrix([diff(f, v) for v in variables])
    def evaluate(g, at):
        return g.subs(dict(zip(variables, at)), simultaneous=True)
    for index, C in enumerate((Matrix([[2, 1], [1, 3]]),
                               Matrix([[3, -1], [-1, 2]]),
                               Matrix([[1, 0], [0, 2]]))):
        @lru_cache(None)
        def wick(r, s):
            if r == s == 0:
                return 1
            if (r+s) % 2:
                return 0
            if r == 0:
                return factorial2(s-1)*C[1,1]**(s//2)
            return (((r-1)*C[0,0]*wick(r-2, s) if r >= 2 else 0)
                    + (s*C[0,1]*wick(r-1, s-1) if s else 0))
        d = index+1
        response = Matrix([d*b, (d-2)*b])
        def mean(f):
            terms = Poly(evaluate(f, Matrix(variables)+response), x, y).terms()
            return expand(sum(coeff*wick(*pair) for pair, coeff in terms))
        def cov(f, g):
            return expand(mean(f*g)-mean(f)*mean(g))
        g1 = x+d*y-b
        g2 = -x*x+2*x*y+d*y*b+b*b
        g3 = d*x**3+x*y*b-y**2*b+2*b**3
        s3 = x**3-2*d*x*y*y+y*b*b+b*x*x
        s4 = x*x*y*y-d*y**4+x*b**3-2*x*x*b*b
        w1 = d*x-y+b
        w2 = x*y+3*y*y-d*b*x
        h1, h2 = w1-s3, w2-s4
        # Series (3), and independently divide the two finite series.
        third = mean((g1-mean(g1))*(h1-mean(h1))**2)
        a = [mean(g1), expand(mean(g2)+cov(g1, h1)),
             expand(mean(g3)+cov(g2, h1)+cov(g1, h2)+third/2)]
        den = [1, mean(h1), mean(h2+h1**2/2)]
        raw = [mean(g1), mean(g2+g1*h1), mean(g3+g2*h1+g1*(h2+h1**2/2))]
        for j in range(3):
            check("normalized Gaussian series", expand(raw[j]-sum(
                  a[i]*den[j-i] for i in range(j+1))) == 0)
            check("retained degrees", set(k[0] for k in Poly(a[j], b).monoms())
                  <= set(range((j+1) % 2, j+2, 2)))
        at = lambda g: evaluate(g, response)
        da = -C*at(gradient(s3))
        dda = -C*(at(gradient(s4))+at(hessian(s3, variables))*da)
        for j, t in enumerate([at(g1), at(g2)+gradient(g1).dot(da),
                               at(g3)+at(gradient(g2)).dot(da)+gradient(g1).dot(dda)]):
            check("stationary response", expand(t-a[j].coeff(b, j+1)*b**(j+1)) == 0)
        # At degree zero and one in b the inverse Hessian is C plus dC.
        dC = -C*at(hessian(s3, variables))*C
        def contraction(A, f):
            return (A*hessian(f, variables)).trace()
        def tad(A, f):
            return gradient(contraction(A, f))/2
        t0 = gradient(w1)-tad(C, s3)
        t1 = at(gradient(w2)-tad(C, s4))-tad(dC, s3)
        loop0 = contraction(C, g2)/2+gradient(g1).dot(C*t0)
        loop1 = (at(contraction(C, g3))/2+contraction(dC, g2)/2
                 +at(gradient(g2)).dot(C*t0)+gradient(g1).dot(dC*t0+C*t1))
        check("flat fluctuation", expand(loop0-a[1].coeff(b, 0)) == 0)
        check("linear fluctuation", expand(loop1-b*a[2].coeff(b, 1)) == 0)
        check("half covariance required", expand(third) != 0)
        for i in range(7):
            # Five derivatives after the one derivative on the scalar.
            f = (x+b)**i*(y-b)**(6-i)
            for j, u in enumerate(variables):
                lhs = cov(u, f)
                rhs = sum(C[j,k]*mean(diff(f, v)) for k, v in enumerate(variables))
                for k in range(6):
                    check("conditional scalar derivative", expand(diff(lhs-rhs, b, k)) == 0)


def gauge():
    # Force, collar and overlap are rows 2, 3, 5 of the zero-based list.
    # Work with signed rational coefficients, including a nonzero last
    # coordinate. The normal form removes the whole equation, once.
    for beta, h in product((17, 23, 47, 113, 487), (1, 2, 3)):
        rows = [Matrix([j-1, 3*j-h, 4-j, (j-1)**2, h-j])/beta for j in range(6)]
        rows[3] = Matrix([0, 0, 0, 0, -2*h])/beta
        O1, O3 = eye(5)[:,2], eye(5)[:,4]
        E2 = O3-rows[2]-rows[3]-rows[5]
        E1 = O1+E2+sum(rows, zeros(5, 1))
        q = E1[4]/E2[4]
        def read(v):
            return Matrix([v[2]-v[0], v[3]-v[1]])
        check("force collar overlap signs", beta*E2 == Matrix([-5, 2*h-21, -1, -17, beta+7]))
        check("profile signs", read(Matrix([2, 3, 5, 7, 11])) == Matrix([3, 4]))
        u = read(E1-q*E2)
        es = [row[4]/E2[4] for row in rows]
        ks = [read(r-e*E2) for r,e in zip(rows, es)]
        check("signed equation removal", sum(es) == q-1 and
              sum(ks, zeros(2, 1)) == u-Matrix([1, 0]))
        check("signed weights", sum(k[1]/u[1] for k in ks) == 1)
        for e, k, row in zip(es, ks, rows):
            check("last coordinate", (row-e*E2)[4] == 0)
            check("subleading mixing", beta**2*(k-read(row)) == -beta*e*read(beta*E2))
            for sharp, trace in product(range(-2, 3), repeat=2):
                s = Rational(sharp, 1)/(u[0]-u[1]/2)
                t = Rational(trace, 1)/u[1]-s/2
                lhs = -k[0]*s-k[1]*t
                rhs = -(k[0]-k[1]/2)*sharp/(u[0]-u[1]/2)-k[1]*trace/u[1]
                check("both projections", lhs == rhs)
                check("single physical element", (lhs+(k[0]-k[1]/2)*s)*u[1] == -k[1]*trace)
    # Two orders of taking limits in (4). Use a triangular family of
    # synthetic increments, with a nonempty lower interval.
    for root in (5, 7, 11):
        for m in range(1, 16):
            ratio = Q(2, root)
            for stop in (m+1, m+3, m+9):
                terms = [Q((-1)**k*(1+int(k > m)), root**k) for k in range(stop+1)]
                check("increment tail", abs(sum(terms[m+1:])) <= ratio**(m+1)/(1-ratio))
                x = [terms[j]/root**j for j in range(stop+1)]
                c = x[0]
                for j in range(1, stop+1):
                    c = c/root+x[j]
                    check("ordered partial lift", c*root**j == sum(terms[:j+1]))
                check("constant collar", Q(-2, root**stop)*root**stop == -2)


if __name__ == "__main__":
    inputs()
    lattice()
    cumulants()
    gaussian()
    gauge()
    for name, count in COUNT.items():
        print(name, count)
    print("PASS", sum(COUNT.values()), "finite checks in", len(COUNT), "groups")
