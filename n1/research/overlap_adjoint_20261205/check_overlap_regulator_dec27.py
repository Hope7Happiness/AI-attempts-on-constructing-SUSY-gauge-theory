#!/usr/bin/env python3
"""Finite controls for the charged contact, bare trace and collar estimates.

Run python3 -I -B -W error with SymPy 1.14. Tests use exact arithmetic.
They do not establish decay estimates, integration bounds or any limit.
"""

from collections import Counter
from fractions import Fraction as Q
from hashlib import sha1
from itertools import combinations, product
from math import prod
from pathlib import Path

from sympy import I, Matrix, Rational, diag, expand, eye, pi, simplify, symbols, zeros


PINS = {
    "overlap_complete_breaking_dec26.md": "5a929d45142dc5b2042a37236fb186f63c0bc7cb",
    "overlap_composite_contacts_dec25.md": "02e29204efe6f5ff3735143eb36d3046fb870056",
    "overlap_current_comparison_matching_dec26.md": "9c23f465cfcad44dbf2c060a7dcee0ae5415b5a1",
    "overlap_current_comparison_window_dec26.md": "30e69f27b1122fcdf20d753172373db4d7d575d8",
    "overlap_current_phase_dec25.md": "74ff4c73469dbef9ecc1b11e5e54a8da1c763000",
    "overlap_full_action_flux_dec26.md": "9316e4b64ba9e0dbcae94c8efed73b8657c4bad3",
    "overlap_gram_current_dec25.md": "7ecbab3ee4ef257b869ea60f1e3562b8c0e60005",
    "overlap_gram_plane_dec25.md": "c278ff8605df25b6f17d1f8dacf7f1de356e0ef6",
    "overlap_joint_schedule_limits_dec26.md": "61cffc261002b5877ff8a6035100c614e8fbff8b",
    "overlap_marginal_current_dec27.md": "ded8854379930864d38f6ac3f2b21acf75ce1a54",
    "overlap_occupied_startup_dec24.md": "71c4234fcddd2237c65bbe7ace0651e1700e4e4d",
    "overlap_occupied_words_dec24.md": "72170af7001bbbb355ebe1409d7f09eb4df5b1f1",
    "overlap_order_integration_dec26.md": "b02b1eb09ca4622023ba5ec0ac1bf3cbfb7130e9",
    "overlap_order_marks_dec26.md": "8f15ec7cbb92f9f578b34d0b69d17cec24aed34b",
    "overlap_original_current_matrix_dec27.md": "acf29996bf35b5d5b40bd7b2b3ae0c87598527e7",
    "overlap_physical_current_line_dec26.md": "033ce6d20691f5d7dcf0cb69eda3142b63755f15",
    "overlap_regulator_contact_dec27.md": "0ffe727ea77ee197c1e3dd19444332640ebde5b7",
    "overlap_regulator_support_dec27.md": "23f311b25a13055655190bd1f424938a5f5b4290",
    "overlap_regulator_trace_dec27.md": "ddbd7eeca8e73e6c5bfd441a3d6dbb4200ff4f2b",
    "overlap_running_witness_dec25.md": "fc25eb5e0e1942bc56f8295f3e91f6762e24fed1",
    "overlap_schedule_bands_dec26.md": "74bd292239c35addb62e0774ca61a0914f78a452",
    "overlap_schedule_breaking_dec26.md": "0992360b2935d173f30409d694a615f25f76e188",
    "overlap_schedule_columns_dec26.md": "0af3494e8e99bbc22130965f8848da43fbe0af50",
    "overlap_schedule_common_dec26.md": "c07cdcd69795530093b3566ba10ce8640ca61923",
    "overlap_schedule_field_equations_dec26.md": "674823e519b703f01a1f50f78ac91f3258a65b38",
    "overlap_schedule_limits_dec26.md": "6cb1cb6755310124994ad9b99596bf95b2c66336",
    "overlap_schedule_older_fields_dec26.md": "9619a59c52f07cfea9d24405b46bfa1a675e0575",
    "overlap_schedule_products_dec26.md": "6e9b4c707fe61b3e652d119cd70eb058fc749b41",
    "overlap_schedule_reflection_dec26.md": "beb174559c379ad9e4ffc9b8e89671e49aeee1ba",
    "overlap_schedule_regulator_parts_dec27.md": "c842152274a6436ce4f478aa7aa5ff5cf396eec9",
    "overlap_schedule_step_dec26.md": "6733e4b85872a5f19ef58c725d7b51242c4d2bd8",
    "overlap_supercharge_algebra_dec25.md": "5d6e73239bb2937d3225e85794f27910c7446791",
    "overlap_supercurrent_separated_dec25.md": "c7243f773b7215c5e43a3654569860108ad099b8",
    "overlap_trace_constant_dec27.md": "5281b99e49c98f2f83a373c617becd99e0ef1b46",
    "overlap_variation_collar_dec27.md": "30afa9221d0039ece64f9da0b28b25cc7f932016",
    "overlap_variation_graph_dec27.md": "ae47b6bfaefde288240025c3576c762f8f9ab318",
    "overlap_variation_incidence_dec27.md": "02ede945f88b2757c5fedf9d1f0454448adda994",
    "overlap_variation_output_dec27.md": "797288575d8246151fb0da4e30a300594f51e840",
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


def spin():
    # Fixed Euclidean spin coordinates, in the order of the two Weyl blocks.
    sigma = [Matrix([[0, 1], [1, 0]]), Matrix([[0, -I], [I, 0]]), diag(1, -1)]
    gamma = [zeros(2).row_join(-I*s).col_join((I*s).row_join(zeros(2))) for s in sigma]
    gamma.append(zeros(2).row_join(eye(2)).col_join(eye(2).row_join(zeros(2))))
    J = diag(I*sigma[1], I*sigma[1])
    chirality = prod(gamma, start=eye(4))
    C = -J*chirality
    frame = C*gamma[3]
    eps = (1, 1, 1, -1)
    for a, b in product(range(4), repeat=2):
        check("Clifford", gamma[a]*gamma[b] + gamma[b]*gamma[a] == 2*int(a == b)*eye(4))
    check("charge matrix", C.T == -C and C*C == -eye(4) and chirality**2 == eye(4))
    check("reflection of ordered pair", frame.T*C*frame == -C)
    for s in (1, -1):
        P = (eye(4) + s*chirality)/2
        check("Weyl reflection", frame.T*C*P*frame == -C*(eye(4)-P))
        # Differentiate the ordered pair by left deletion of either position.
        left = (C*P - (C*P).T)/2
        check("ordered left derivative", left == C*P and C.inv()*left == P)
        check("reversed spin contraction", sum((C*P)[i,j]*(C.inv()*P)[j,i]
                                              for i,j in product(range(4), repeat=2)) == 2)
        for a, g in enumerate(gamma):
            check("reflection frame", g.conjugate()*frame == eps[a]*frame*g)
            check("symmetric vector slots", (g*C.inv()).T == g*C.inv())
        for a, b in combinations(range(4), 2):
            # A real unit two-form on each of the six planes separately.
            F = gamma[a]*gamma[b]
            S = [F*g for g in gamma]
            T = [int(k == a)*gamma[b]-int(k == b)*gamma[a] for k in range(4)]
            for k, g in enumerate(gamma):
                check("two spin components", 2*T[k]+S[k] == g*F)
                for vector in (S, T):
                    check("joint reflection", eps[a]*eps[b]*vector[k].conjugate()*frame
                          == eps[k]*frame*vector[k])
            for vector, factor in ((S, 0), (T, 2)):
                trace = sum((g*v*P for g, v in zip(gamma, vector)), zeros(4))
                check("trace of clover", trace == factor*F*P)
            for output in (1, -1):
                out = (eye(4)+output*chirality)/2
                # Field order supplies i^2 for the two deleted letters.
                check("charged gluino contact", 2*I**2*out*F*C.inv()*left
                      == -2*int(output == s)*F*P)


def transport():
    # Contact (6). Noncommuting forward maps already contain the volume.
    # Read the full interval and invert in the opposite order.
    top = 7
    U = [Matrix([[j+1, 1], [2*j+3, j+4]]) for j in range(top)]
    z = [Matrix([j-3, 2*j+1]) for j in range(top)]
    c = zeros(2, 1)
    v = zeros(2, 1)
    lift = eye(2)
    for j in reversed(range(top)):
        c = U[j]*c + z[j]
        lift = lift*U[j].inv()
        v -= lift*z[j]
        check("inverse lift", v == -lift*c)
        check("interval cancellation", prod(U[j:], start=eye(2))*v+c == zeros(2, 1))
    check("detect reversal", prod(reversed(U), start=eye(2))*v+c != zeros(2, 1))
    # Trace (4). Keep both entries of the charged block as well as the
    # two different endpoint weights. M is the physical forward product.
    for L, depth in product((3, 5, 9), range(1, 8)):
        a0, h, beta0 = Rational(3, 2), Rational(7, 5), 23
        a = a0/L**depth
        G, K, M = eye(2), 1, eye(2)
        for j in range(depth):
            step = eye(2)+Matrix([[-3, 3], [3, -3]])/(j+9)**2
            ratio = Rational(beta0+j+1, beta0+j)
            scalar = Rational(j+11, j+10)
            G = G*step
            K *= scalar
            M = M*step*ratio*scalar/L**3
        check("signed direction", G*Matrix([1, 1]) == Matrix([1, 1]))
        for x in (Matrix([1, 0]), Matrix([0, 1])):
            bare = x*a/(beta0+depth)
            ref = h**2*M*bare/a**4
            check("charged block conversion", ref == h**2*K*G*x/(a0**3*beta0))
            check("charged block inverse", a**4*M.inv()*ref/h**2 == bare)


def coarse_anchor():
    # A signed hopping stencil at the first root o with spin letter x=o+h.
    # The joining weight can depend on x mod L and y-x, where y is the
    # second root. A nonconstant choice of anchor depends on y-o.
    # Truncating x or y to the cell in addition to o would spoil the sum.
    stencils = [
        {-1: -1, 1: 1}, {0: 1, 1: -1}, {-1: 1, 0: -2, 1: 1},
        {-2: 2, 0: -3, 1: -4, 3: 5},
    ]
    for L, p, stencil in product((3, 5, 9), (1, 2, 3), stencils):
        totals = [Q(0), Q(0)]
        by_letter = Counter()
        clipped = Q(0)
        for o, h, d in product(range(L), stencil, range(-3, 4)):
            x = o+h
            y = x+d
            value = stencil[h]*(1+(x % L)**p)*(d+5)**2
            fraction = Q(1, 2+(y-o)**2)
            totals[0] += fraction*value
            # Translate the entire configuration with y as the root.
            shift = (y//L)*L
            other = stencil[h]*(1+((x-shift) % L)**p)*((y-shift)-(x-shift)+5)**2
            totals[1] += (1-fraction)*other
            by_letter[(x % L, d)] += fraction*value+(1-fraction)*other
            if 0 <= x < L:
                clipped += value
        check("all anchors", sum(totals) == 0)
        check("root restriction detected", clipped != 0)
        for term in by_letter.values():
            check("fixed letter", term == 0)
    # Product differences, central Dirac and Wilson force on a constant test.
    # Use both orientations of each plane and a separate spin slot.
    for L in (3, 5, 7):
        for sign in (1, -1):
            x = [sign*(2*j*j-3*j+1) for j in range(L)]
            diff = [Q(x[(j+1) % L]-x[(j-1) % L], 2) for j in range(L)]
            for k in range(L):
                check("central difference transpose",
                      sum(diff[j]*x[(j+k) % L] for j in range(L))
                      == -sum(x[j]*diff[(j+k) % L] for j in range(L)))
                incidence = sum(x[j]*(int(j == k)-int((j+1) % L == k)) for j in range(L))
                check("plaquette incidence", incidence == x[k]-x[(k-1) % L])
            check("constant test", sum(diff) == 0 and sum(x[j]-x[j-1] for j in range(L)) == 0)


def charge_and_forcing():
    for n in range(10):
        for charges in product((-1, 1), repeat=n):
            t = sum(charges)
            for output, pair in product((-1, 1), repeat=2):
                balances = (t-output+2*pair) % 4 == 0
                check("charged test selection", balances == ((t+output) % 4 == 0))
                # The neutral mask contributes no charge. Its extra derivative
                # contains the gauge velocity and the reflected spinor.
                if t % 4 == 0:
                    check("neutral mask derivative", (t-output-output) % 4 == 2)
    for size in range(1, 10):
        for failures in product((0, 1), repeat=size):
            first = [failures[k]*prod(1-x for x in failures[:k]) for k in range(size)]
            check("first failed face", sum(first) == int(any(failures)))
    eta = Q(1, 100)
    check("pair weight", Q(9, 2)+3-4 == Q(7, 2))
    check("pair convolution", -Q(3, 2)+eta+1+eta < -Q(1, 3)
          and 4-Q(7, 2)-1+eta < -Q(1, 3))
    check("upward tail", -Q(1, 3)-Q(1, 2)+eta < -Q(1, 4))
    for p, q in product(range(1, 11), repeat=2):
        e, e1 = Q(p, 1000), Q(q, 1000)
        y = -1+2*e-(1-2*e1)
        check("masked relevant term", y == -2+2*e+2*e1 and y+1+2*e < -Q(1, 20))
    # Compare the two powers after bounding the subpower factors by x^(1/8).
    check("collar margin", max(-1+Q(1, 8), -Q(1, 2)+Q(1, 8)) < -Q(1, 3))


def coefficients():
    beta, slope, r, W, ov = symbols("beta slope r W ov")
    w = 2*slope*W/(beta-2*slope)+r
    equation = W+w-ov
    f = 2*slope/beta
    target = -(1-f)*r-f*ov
    check("collar force identity", simplify(-w+f*equation-target) == 0)
    check("overlap sign detected", simplify(-w+f*equation-target-2*f*ov) != 0)
    # A generic linear effective five-vector and the same gauge equation.
    g = Matrix([1, 3, -2, 5, 7])
    def read(a):
        e = a[-1]/g[-1]
        x = a-e*g
        return Matrix([e, x[2]-x[0], x[3]-x[1]])
    check("gauge normalization", read(g) == Matrix([1, 0, 0]))
    for j in range(5):
        for k in range(5):
            R, O = eye(5)[:, j], eye(5)[:, k]
            B = -f*g-(1-f)*R-f*O
            check("projected collar", (read(B)+f*read(g)+(1-f)*read(R)+f*read(O)).applyfunc(expand)
                  == zeros(3, 1))
    A, B, k1, u1, u2, contact, scale = symbols("A B k1 u1 u2 contact scale", nonzero=True)
    # Here u2 denotes the conjugated coefficient of the reflected trace.
    force = -2*contact*k1/(scale*beta)
    trace = 2*contact*u2/scale
    check("enclosure sign", simplify(-force-trace*k1/(beta*u2)) == 0)
    check("trace ratio", simplify((beta*u2/k1).subs(u2, k1*B/(beta*A))-B/A) == 0)
    sq = 4*3*Rational(3, 16)/pi**4
    check("squared anomaly", sq == (3/(2*pi**2))**2 and sq/16 == (3/(8*pi**2))**2)
    check("bare coupling conversion", simplify(u2/u1/(4/(beta-2*slope))
          - (1-f)*k1/u1*beta*u2/k1/4) == 0)


if __name__ == "__main__":
    inputs()
    spin()
    transport()
    coarse_anchor()
    charge_and_forcing()
    coefficients()
    for name, count in COUNT.items():
        print(name, count)
    print("PASS", sum(COUNT.values()), "finite checks in", len(COUNT), "groups")
