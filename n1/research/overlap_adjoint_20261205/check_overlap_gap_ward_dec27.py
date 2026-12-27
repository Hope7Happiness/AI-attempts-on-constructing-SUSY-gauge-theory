#!/usr/bin/env python3
"""Exact finite controls for the common gap and joint Ward identities.

Use python3 -I -B -W error. No analytic limit is a test here.
"""

from collections import Counter
from fractions import Fraction as F
from functools import lru_cache
from hashlib import sha1
from itertools import combinations, permutations, product
from math import factorial, prod
from pathlib import Path


PINS = {
    "../mass_gap_20261227/gap_curl_locality_dec27.md": "245ece04edc5cc37323482d22c8e54d2e7b28239",
    "../mass_gap_20261227/gap_nonvanishing_dec27.md": "db9b5c803b8e8a260c570a14ef044d43b34a7564",
    "../mass_gap_20261227/gap_sector_dec27.md": "83446d92ef8b538238f644477c7d1870041ae275",
    "../mass_gap_20261227/gap_separated_descent_dec27.md": "a046b43518cbd0b8e5e67475ab84aad0e2a076db",
    "overlap_diagonal_density_charges_dec26.md": "f0725bfdee9839073c1b6a4699f8b62d2b297e58",
    "overlap_diagonal_density_fibers_dec26.md": "8b774d4f37e5013115ad45d2af33023fc6f9d25b",
    "overlap_diagonal_density_tempered_dec26.md": "d86d12b4a6a882aa7330ddf524ee465583071b7c",
    "overlap_dimension_four_applications_dec27.md": "b489b2071233e84bd24a85cc9af2ab35f85c9fd4",
    "overlap_dimension_four_batches_dec27.md": "ba74552ecbb592d43686ca57ebbec53f13af80ee",
    "overlap_fields_all_dimensions_dec25.md": "62a24320746e84e9a011578754baed6f9886bbbd",
    "overlap_full_action_contacts_dec26.md": "8bfeb1bac0f827d795692e19a75b7237e6197959",
    "overlap_full_action_covariance_dec26.md": "1557853631869268666bd7bf68d3ff42cfce6106",
    "overlap_full_action_orders_dec26.md": "5abf7d1955d0baebcec3ca7903501f2fb9090f2a",
    "overlap_full_action_outer_dec26.md": "f6e016a76ac6be44a09e20404bb25294e8abe6dc",
    "overlap_full_action_selection_dec26.md": "c47c278f5e4a4b6394f08b686e5bd419a4420732",
    "overlap_full_action_ward_dec26.md": "607f2d52319db1f4cb2e03dc23d88e2f89852852",
    "overlap_gap_ward_connected_dec27.md": "33a85666600d0352851d8284d1390686ac34eefa",
    "overlap_gap_ward_lift_dec27.md": "2bfc7e92992d2c84b69b37cf0fcae96265a36942",
    "overlap_gap_ward_measured_dec27.md": "c764b5046916274e977075e67ae988b315510e36",
    "overlap_gap_ward_null_dec27.md": "f02861e403875725d3b58c508a34430e15121453",
    "overlap_gap_ward_ordered_dec27.md": "b2bf9f90cbcfe5e63dd023f240339b1b9c12dd95",
    "overlap_gap_ward_subtraction_dec27.md": "227151097cddfcf5ebc03654df07c4e3d850f2dc",
    "overlap_gap_ward_uniform_dec27.md": "a2a80e3ffc7dbffc004a23dcb4d8cdf2b03a9052",
    "overlap_joint_covariance_evaluation_dec27.md": "b05723c06ecd352845b0eed53e1d945ec387f16e",
    "overlap_joint_covariance_graph_dec27.md": "94b7a370eb5b569bb98d6f5b590e25df6b9037e5",
    "overlap_joint_covariance_motion_dec27.md": "2abc5d845f10834a53ddbcb38f20336ddba59775",
    "overlap_joint_schedule_contacts_dec26.md": "24bc7c181e95df09246f538a18e4f703027665f6",
    "overlap_joint_schedule_limits_dec26.md": "61cffc261002b5877ff8a6035100c614e8fbff8b",
    "overlap_joint_schedule_sewing_dec26.md": "599d8226d8e7f5990d673531c3631825515b9c8b",
    "overlap_joint_schedule_table_dec26.md": "e740066ac9bbe1c41b68ec70286c9397fefc5486",
    "overlap_joint_schedule_volume_dec26.md": "48faa6d0fc2eb97759fbc6e3de2f1ade5411e5a2",
    "overlap_joint_stress_jets_dec27.md": "9ed6805a35efc5960c8a3c0f82d055fb0dea1b38",
    "overlap_joint_stress_measured_dec27.md": "4ce4f2a83f8b636b03723e37bc880a1b0f563936",
    "overlap_mixed_saturation_dec25.md": "1972710290d70692250ab243de52412510168aec",
    "overlap_original_current_events_dec27.md": "066f39f36f9cdcb43d754ad9b3caa4b87225b948",
    "overlap_original_current_matrix_dec27.md": "acf29996bf35b5d5b40bd7b2b3ae0c87598527e7",
    "overlap_original_current_prescription_dec27.md": "ead8c229f462735691838a261f357c34e3747886",
    "overlap_original_current_ward_dec27.md": "5ebe06f7204ec638758fd011d6a364b08e2ecc68",
    "overlap_schedule_axial_anomaly_dec27.md": "d517f1289ea54951a6948ee0fa24ee3da62a02f3",
    "overlap_schedule_charge_equivariance_dec27.md": "774f7d196de902755b396a1c8f978bb5ead849b0",
    "overlap_schedule_derivatives_dec26.md": "fbdcb76d2c635202ced943ba9b9ca62f88abf29e",
    "overlap_schedule_expansion_operators_dec27.md": "f372b94642123f4cdaf66743b9c0386515359e29",
    "overlap_schedule_field_equations_dec26.md": "674823e519b703f01a1f50f78ac91f3258a65b38",
    "overlap_schedule_null_operators_dec26.md": "bd745e458279910f444eaa5ad59139a968b680b9",
    "overlap_schedule_operators_dec26.md": "5fdc4007b02847b5bae766d53876d553a19fee4e",
    "overlap_schedule_pair_contact_dec27.md": "4dbf7a9d6d18680eb6120b44600230a80212d871",
    "overlap_schedule_reflection_dec26.md": "beb174559c379ad9e4ffc9b8e89671e49aeee1ba",
    "overlap_schedule_sectors_dec26.md": "6796a9758621aeedf3eb7ae0f3dc992f681d19de",
    "overlap_schedule_short_distance_dec26.md": "405ee400d23b32b4ea4bdf69bd671c8a1e94a5e2",
    "overlap_schedule_symmetry_dec26.md": "3d37f7dc1b91786a7556e9a66f32785911267f97",
    "overlap_schedule_translations_dec26.md": "5f988c639db34254db83b538ce41e709b3d2a66e",
    "overlap_variation_incidence_dec27.md": "02ede945f88b2757c5fedf9d1f0454448adda994",
    "ward20_current_and_defect.md": "b329e53892664337843c780a5750c964309e57af",
}


COUNT = Counter()


def check(name, ok):
    if not ok:
        raise AssertionError(name)
    COUNT[name] += 1


def inputs():
    for name, pin in PINS.items():
        data = (Path(__file__).resolve().parent / name).read_bytes()
        check("pinned inputs", sha1(b"blob %d\0" % len(data) + data).hexdigest() == pin)


def scaling():
    # The two light coordinates are multiplied by t and 1/t.
    # All integer momenta are in units epsilon/3, epsilon=1/t.
    for t in (2, 3, 4, 8, 16):
        for a, x, y, z in product(range(1, 7), *[range(-6, 7)] * 3):
            m = a*a - x*x - y*y - z*z
            if m < 0:
                continue
            p, q = a+x, a-x
            energy, momentum = p*t*t + q, p*t*t - q  # denominator 6*t*t
            perp2 = 4*t*t*(y*y + z*z)
            check("boost norm", energy**2 - momentum**2 - perp2 == 4*t*t*m)
            # 0 <= p0 - |p| <= p0 - px = 2q/(6t²).
            check("aperture", 0 <= energy-momentum <= 24 and perp2 <= 144*t*t
                  and 0 < energy <= 24*t*t)
    # Substitute the proposed majorant and divide by the next one,
    # comparing exponents at consecutive n, before taking limits.
    for degree in range(56, 113):
        for n in range(30):
            for alpha in (2, 3, 12):
                lhs = -12*alpha - 25*(n+1)
                nonlinear = F(12*alpha + 24*n + 6*(-12*alpha-25*n), 5)
                tail = F((12-3*degree)*alpha + (24-3*degree)*n, 5)
                check("induction", nonlinear-lhs == 25-F(n, 5)
                      and tail-lhs == 25 + F((72-3*degree)*alpha + (149-3*degree)*n, 5)
                      and tail-lhs < 0)


@lru_cache(None)
def parts(word):
    if not word:
        return ((),)
    i, rest = word[0], word[1:]
    rows = []
    for p in parts(rest):
        rows.append(((i,),)+p)
        for j, block in enumerate(p):
            rows.append(p[:j]+((i,)+block,)+p[j+1:])
    return tuple(rows)


def sign(word, odd):
    flips = sum(i > j and i in odd and j in odd
                for a, i in enumerate(word) for j in word[a+1:])
    return (-1)**flips


def connected():
    # Independent sides with generic even block moments. Put the
    # original odd labels back in order after projecting each block.
    for n in range(2, 8):
        word = tuple(range(n))
        for cut in range(1, n):
            for odd in (word[::2], word, word[1:-1], ()):
                def moment(block):
                    if sum(i in odd for i in block) % 2:
                        return 0
                    return 1 + sum((i+2)**(k+1) for k, i in enumerate(block))

                def project(block):
                    left = tuple(i for i in block if i < cut)
                    right = tuple(i for i in block if i >= cut)
                    return moment(left)*moment(right)

                total = 0
                for p in parts(word):
                    factor = (-1)**(len(p)-1)*factorial(len(p)-1)
                    total += (factor * sign(sum(p, ()), odd) *
                              prod(project(b) for b in p))
                check("log of projected moments", total == 0)
        # Distinct sectors with unit mass and opposite means.
        mixed = sum((-1)**(len(p)-1)*factorial(len(p)-1) *
                    prod((1+(-1)**len(b))//2 for b in p)
                    for p in parts(word))
        if n % 2 == 0:
            check("mixture negative control", mixed != 0)
    for n in range(1, 7):
        for split in range(n+1):
            # Account also for shuffles when the sides interleave.
            for left in combinations(range(n), split):
                right = tuple(i for i in range(n) if i not in left)
                word = left + right
                for mask in range(1 << n):
                    odd = {i for i in range(n) if (mask >> i) & 1}
                    exterior = 1
                    seen = set()
                    for i in word:
                        if i in odd:
                            exterior *= (-1)**sum(j > i for j in seen)
                            seen.add(i)
                    check("odd shuffle", exterior == sign(word, odd))


def degrees():
    # Twice each weight. Test all monomials in this finite box.
    for curv, plus, minus, k in product(range(4), range(7), range(7), range(7)):
        w = 4*curv + 3*(plus+minus) + 2*k
        q = plus-minus
        check("inversion", (2*(k+minus)-q-w) % 4 == 0)
    strict = set()
    for s in (1, 2):
        for a, spectator in product(range(0, 17), range(-10, 11)):
            h = a + s + spectator
            for out, k in product(range(6, 19), range(7)):
                if s == 2 and k == 0:  # orbital term handled at k=1
                    continue
                drop = a+s-out-2*k
                if drop < 0 or drop % 4:
                    continue
                check("no small drop", (a >= 8+s or drop == 0))
                if drop:
                    strict.add((s, a))
                b = out + spectator
                # Restrict to one ray. Before restriction the merged
                # momentum is p0+p1. A geometric series gives W_B.
                for p0, p1 in ((2, -2), (3, 2), (-1, -2)):
                    p2 = -p0-p1
                    multiplier = (p0+2*p1)**k
                    change = 0
                    for j in range(12):
                        term = multiplier*(p0+p1)**j
                        if 2*(k+j) <= h:
                            change -= term
                        if 2*j <= b:
                            change += term
                    remainder = -multiplier*sum((-p2)**j for j in range(12)
                                                  if b < 2*j <= b+drop)
                    check("Taylor remainder", change == remainder)
    check("sharp cutoffs", [min(a for t, a in strict if t == s)
                             for s in (1, 2)] == [9, 10])
    # Nonzero homogeneous polynomial, permitted on the input but
    # excluded on the two weight-three outputs.
    for a, b in product(range(-4, 5), repeat=2):
        if a or b:
            value = a**4 + 2*a*a*b*b + b**4
            def truncation(bound):
                return sum(c for j, c in enumerate((1, 0, a*b, 0, value)) if j <= bound)
            check("strict band", truncation(4)-truncation(2) == (a*a + b*b)**2 > 0)


def exponential():
    for n in range(1, 9):
        word = tuple(range(n))
        # Inverse numerical change. Unused labels go to the old
        # product. Test each nonempty subset of converted labels.
        for p in parts(word):
            if any(len(b) == 1 for b in p):
                continue
            values = [1+sum(b) for b in p]
            inv = sum(prod(x*sgn for x, sgn in zip(values, signs))
                      for signs in product((-1, 1), repeat=len(p)))
            check("inverse on disjoint blocks", inv == 0)


def lift():
    # Apply the Euclidean free Laplacian on every homogeneous
    # monomial. The leading monomial is distinct for every input.
    for degree in range(15):
        columns = {}
        for i in range(degree+1):
            for j in range(degree+1-i):
                for k in range(degree+1-i-j):
                    alpha = (i, j, k, degree-i-j-k)
                    terms = {tuple(v+2*(p == q) for p, v in enumerate(alpha))
                             for q in range(4)}
                    leading = max(terms)
                    check("Laplacian independent top",
                          leading == (i+2, *alpha[1:]) and leading not in columns)
                    columns[leading] = terms
    # Doubled weights. The old derivative loss is a multiple of four.
    for s, a, out, k in product((1, 2), range(3, 25), range(6, 21), range(8)):
        loss = a+s-out-2*k
        if loss < 0 or loss % 4:
            continue
        for levels, spectators in product(range(5), (-14, -3, 0, 9)):
            j = levels+loss//4
            budget = out+4*j+spectators
            h = a+4*levels+s+spectators
            check("lifted degree", h == budget+2*k)
            # Distinct nonzero coefficients detect even a one-term error.
            def truncation(bound):
                return sum(3**d for d in range(26) if 2*d <= bound)
            lhs = sum(3**d for d in range(26) if 2*(d+k) <= h)
            band = sum(3**d for d in range(26) if budget-loss < 2*d <= budget)
            check("equation band",
                  lhs == truncation(budget) and
                  lhs-truncation(budget-loss) == band)
    # Along one scalar source direction, two noncommuting linear
    # contact matrices act on three fields. Integrate the number
    # by convolution independently of endpoint evaluation.
    # The connected polynomial is x*x/2 + y*z + z*z.
    for x, y, z in product(range(-2, 3), repeat=3):
        def linear(v):
            a, b, c = v
            return (y*b+z*c, z*a, y*a+z*b)
        def pair(u, v):
            a, b, c = u
            d, e, f = v
            return a*d+b*f+c*e+2*c*f
        phi = [(x, 0, 0)]
        for i in range(1, 11):
            old = linear(phi[-1])
            direction = (0, y, z) if i == 1 else (0, 0, 0)
            phi.append(tuple((F(b)-a)/i for a, b in zip(old, direction)))
        for i in range(1, 11):
            endpoint = sum(pair(phi[j], phi[i-j]) for j in range(i+1))/2
            rate = pair(phi[i-1], (0, y, z))
            rate -= sum(pair(phi[j], linear(phi[i-1-j])) for j in range(i))
            check("two null directions", endpoint-rate/i == 0)


def measured():
    # Actual noncommuting unit quaternions in SU(2), including
    # a non-central rotation with four nonzero components.
    def mul(a, b):
        r, i, j, k = a
        s, x, y, z = b
        return (r*s-i*x-j*y-k*z, r*x+i*s+j*z-k*y,
                r*y+j*s+k*x-i*z, r*z+k*s+i*y-j*x)
    def inv(a):
        r, i, j, k = a
        return (r, -i, -j, -k)
    def act(a, u, b):
        return mul(mul(a, u), inv(b))
    qs = [(1, 0, 0, 0), (0, 1, 0, 0), (0, 0, 1, 0), (0, 0, 0, 1),
          (F(1, 2),)*4, (F(3, 5), F(-4, 5), 0, 0)]
    fail = 0
    for a, b, c in product(qs, repeat=3):
        for u, v in zip(qs, reversed(qs)):
            left, right = act(a, u, b), act(b, v, c)
            check("frame and reversal",
                  mul(left, right) == act(a, mul(u, v), c) and
                  inv(left) == act(b, inv(u), a))
            fail += mul(left, act(qs[0], v, c)) != act(a, mul(u, v), c)
    check("missing endpoint detected", fail > 0)
    # Track the exponent in units theta/4. Include balanced kernel
    # pairs, neutral contractions, raw pairs and labels with mixing.
    bad = 0
    for plus, minus in product(range(13), repeat=2):
        index = plus-minus
        if index % 4:
            continue
        for neutral, mixed, noise, j in product(range(4), range(3), range(3),
                                                range(-2, 3)):
            centered = (plus+neutral)-(minus+neutral)
            charge = centered-4*j
            exponent = index+charge-centered
            check("tilt on occupied slots", exponent == charge and
                  (charge-centered) % 4 == 0)
            bad += (exponent-2*(noise+mixed)) != charge
    check("rotating raw contacts detected", bad > 0)
    # On [0,1], f=x**r, Psi=x_i**a*x_j**b*(1-x_i)*(1-x_j).
    for r, a, b in product(range(1, 9), range(8), range(8)):
        t = r+a+b
        norm = F(1, t)-F(2, t+1)+F(1, t+2)
        first = (r+a)*norm-F(1, t+1)+F(1, t+2)
        second = (r+b)*norm-F(1, t+1)+F(1, t+2)
        check("point compensation", first+second == r*norm and r*norm != 0)


def measured_order():
    # Integer Fourier polynomials on the two-torus. The derivative
    # along a divergence-free shear is divided by i. The integral
    # is its constant coefficient. Different shears do not commute.
    def add(*terms):
        c = Counter()
        for row, s in terms:
            for key, v in row.items():
                c[key] += s*v
        return {key: v for key, v in c.items() if v}
    def mul(a, b):
        c = Counter()
        for (k, l), s in a.items():
            for (m, n), t in b.items():
                c[k+m, l+n] += s*t
        return {key: v for key, v in c.items() if v}
    def deriv(i, f):
        k, l = ((1, 0), (0, 1), (-1, 1), (1, -1), (-1, 0))[i]
        return {(m+k, n+l): (l*m-k*n)*v for (m, n), v in f.items()
                if l*m != k*n}
    unit = {(0, 0): 1}
    L = [{(0, 0): i+1, (1, i % 2): 2, (-1, -1): i-3} for i in range(5)]
    def W(i, f):
        return add((mul(L[i], f), 1), (deriv(i, f), -1))
    def ordered(R, a, f):
        if not R:
            return mul(a, f).get((0, 0), 0)
        *others, j = R
        value = ordered(others, a, W(j, f))
        if (da := deriv(j, a)):
            value -= ordered(others, da, f)
        for p, i in enumerate(others):
            value -= ordered(others[:p]+others[p+1:], mul(a, deriv(j, L[i])), f)
        return value
    def times(R, f):
        for i in R:
            f = mul(L[i], f)
        return f
    densities = [{(0, 0): 1, (-1, 0): 2, (0, 1): -3},
                 {(-1, -1): 3, (1, 1): 4, (-2, 1): 1}]
    failures = 0
    for f in densities:
        for i, j in permutations(range(5), 2):
            comm = add((W(i, W(j, f)), 1), (W(j, W(i, f)), -1))
            expected = add((mul(deriv(j, L[i]), f), 1),
                           (mul(deriv(i, L[j]), f), -1),
                           (deriv(i, deriv(j, f)), 1),
                           (deriv(j, deriv(i, f)), -1))
            check("weighted commutator", comm == expected)
            failures += (W(i, W(j, f)).get((0, 0), 0) !=
                         times([i, j], f).get((0, 0), 0))
        for n in range(1, 6):
            for word in permutations(range(n)):
                check("ordered transpose",
                      ordered(word, unit, f) == times(word, f).get((0, 0), 0))
    check("earlier variation detected", failures > 0)
    # Generic completed coefficients in every support. Extract all
    # incident parts by the alternating sum and reassemble by (7).
    def subs(R):
        for n in range(len(R)+1):
            yield from combinations(R, n)
    def omit(R, A):
        return tuple(i for i in R if i not in A)
    T, C = {}, {}
    for R in subs(tuple(range(5))):
        T[R] = add((times(R, densities[1]), 1),
                   (densities[0], 2**len(R)+sum(3**i for i in R)))
        C[R] = add(*[(times(A, T[omit(R, A)]), (-1)**len(A))
                     for A in subs(R)])
        check("joint incidence inversion",
              add(*[(times(A, C[omit(R, A)]), 1) for A in subs(R)]) == T[R])
        for word in (R, tuple(reversed(R))):
            value = sum(ordered(A, unit, C[omit(R, A)]) for A in subs(word))
            check("completed weighted identity", value == T[R].get((0, 0), 0))


def odd_variations():
    # Four odd directions acting by left deletion and ordered
    # multiplication on a four-generator exterior algebra. Two
    # more odd places at the left carry the independent markers.
    def step(mask, j, create):
        if bool(mask & (1 << j)) == create:
            return mask, 0
        return mask ^ (1 << j), (-1)**((mask & ((1 << j)-1)).bit_count())
    def apply(mask, ops):
        value = 1
        for j, create in reversed(ops):
            mask, s = step(mask, j, create)
            value *= s
        return mask if value else 0, value
    for base, i, j in product(range(16), range(2, 6), range(2, 6)):
        mask = base << 2
        for first, second in product((True, False), repeat=2):
            u, v = (i, first), (j, second)
            a, b = (0, True), (1, True)
            out, value = apply(mask, (a, u, b, v))
            free, s = apply(mask, (a, b, u, v))
            rev, t = apply(mask, (b, v, a, u))
            other, r = apply(mask, (a, b, v, u))
            check("ordered marker sign", (out, value) == (free, -s) and
                  (rev, t) == (other, r))
            check("marked odd bracket", (value-t) == -(i == j and first != second)
                  and (not (value-t) or (out or rev) == mask+3))


if __name__ == "__main__":
    inputs()
    scaling()
    connected()
    degrees()
    exponential()
    lift()
    measured()
    measured_order()
    odd_variations()
    for name, count in COUNT.items():
        print(name, count)
    print("PASS", sum(COUNT.values()), "finite checks in", len(COUNT), "groups")
