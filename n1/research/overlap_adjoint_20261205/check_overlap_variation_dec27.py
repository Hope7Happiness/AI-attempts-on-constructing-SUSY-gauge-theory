#!/usr/bin/env python3
"""Exact finite checks for the measured variations in issue 305.

Li Botao, operator. OpenAI Codex GPT-6 /root, 27 December 2026 UTC.
These tests cover finite identities, negative controls and source pins.
The analytic bounds and both limits require the cited proofs.
"""
from collections import Counter
from fractions import Fraction as Q
from hashlib import sha1
from itertools import combinations, permutations, product
from pathlib import Path
from random import Random
import re
import runpy
import unittest

ROOT = Path(__file__).resolve().parent

PINS = {
    "overlap_variation_calibration_dec27.md": "360329061f0690f8a7c174d59eeab8ac0d6a1a01",
    "overlap_variation_calibration_review_dec27.md": "37c6eba29c2c25f2f3af1a256c2362e2fe7d3422",
    "overlap_variation_collar_dec27.md": "30afa9221d0039ece64f9da0b28b25cc7f932016",
    "overlap_variation_collar_review_dec27.md": "dad6efb9ae99a3e5f518e3aaf9516ffeb39ff58d",
    "overlap_variation_count_dec27.md": "2e02a19713473f704c75dd4fd88e9b0fb9b8089c",
    "overlap_variation_count_review_dec27.md": "28ec055ef384c72994ba5b9d9bdb54456c298124",
    "overlap_variation_deletion_dec27.md": "9d55ce21d0122ce06d91e4024b8cc3c24b1a2f38",
    "overlap_variation_deletion_review_dec27.md": "06ab1cf68795daf43ceeb60bcda48912e27b87a5",
    "overlap_variation_euler_dec27.md": "c08038b71faec8e7415bd7c059c7329abe577ae2",
    "overlap_variation_euler_review_dec27.md": "342f94ca9e190b8c5f86a564a329ff6acbfd2fcd",
    "overlap_variation_graph_dec27.md": "ae47b6bfaefde288240025c3576c762f8f9ab318",
    "overlap_variation_graph_review_dec27.md": "0bc7e22fe87e049157948cafa526b7f042316dc2",
    "overlap_variation_incidence_dec27.md": "02ede945f88b2757c5fedf9d1f0454448adda994",
    "overlap_variation_incidence_review_dec27.md": "23e38a9123a5120ec312a658367802c0b5c1b865",
    "overlap_variation_output_dec27.md": "797288575d8246151fb0da4e30a300594f51e840",
    "overlap_variation_output_review_dec27.md": "ab6a1d57205fd507b0a4c61b3dc34d2b76d6736e",
    "overlap_variation_scope_dec27.md": "976e86c8785deb18fe1bbd484ceba4eea87d76e0",
    "overlap_variation_spin_dec27.md": "be65098bb0d708f185babdffaf05aed11c0ffb77",
    "overlap_variation_spin_review_dec27.md": "b6c05d076b596c9176ccf5a668fca0b6c29bc01a",
    "overlap_variation_spin_volume_dec27.md": "d74a183219329118aa63866e0ec8a220aae32de9",
    "overlap_variation_spin_volume_review_dec27.md": "12171fcf3ebafacf2cdc080dd1c4d41e95002144",
    "overlap_variation_test_dec27.md": "bbac3c67c66feaaab80ab5bd755b87d49e6ec1c9",
    "overlap_variation_test_review_dec27.md": "a035f2647477b27842da84aa6a50cceb5a0664a4",
    "overlap_variation_zero_dec27.md": "c9fda7d43d537854df5cdb593d15ebebfc653c5a",
    "overlap_variation_zero_review_dec27.md": "b49a6d22749f3451d5a9a7baa2d40782418e933e",
}

INPUTS = {
    "check_chiral_supercurrent_contact.py": "e4c82d7857da8254c9d8809fd35499b1822fa982",
    "check_double_current_legendre_contacts_dec08.py": "c1423ce284bebe5c62368488d952045f4b442675",
    "check_full_amputated_susy_contacts_dec07.py": "6728840864277de20ac5fe8b46d66eef88a9d36c",
    "check_full_source_legendre_axial_dec07.py": "394152980e48d91ff013443d881c3150be2de82a",
    "check_overlap_antiperiodic_dec25.py": "c8803e8c092a853e9a21ca2391c062212228b1a4",
    "check_overlap_antiperiodic_ward_dec25.py": "5b1ac53116719aa2ea439755fc59a7a0ccad4915",
    "check_overlap_ap_ward_dec25.py": "1737bf2b58b15876bce72acdba0c0238a31e5e02",
    "check_overlap_bilinear_measured_contact_dec27.py": "24677c297b586731da133f7ea1e1eef5cac3fdef",
    "check_overlap_charge_limits_dec26.py": "9ed5096b6a6d624a6227dbee4fa21b3310f534f1",
    "check_overlap_clover_dec23.py": "7f141971992d59d6d46dd20001a6d0ac47ec5859",
    "check_overlap_coincident_marks_dec26.py": "7b16de10f3a0e02c45f50ede8056226d012e404b",
    "check_overlap_coinciding_ward_dec25.py": "677cf2778f76c1a24f72579bbf73633a2ebf857e",
    "check_overlap_current_comparison_dec26.py": "7f1a74a6400ffa176dea36be5ae57026833c6d38",
    "check_overlap_current_contacts_cross_family_review_dec26.py": "7f6c3a68bd19586957eebdd45200f5cf2c5e58fd",
    "check_overlap_current_contacts_dec26.py": "77668d2fc0d20de09f185238dfedf327be0d7ed1",
    "check_overlap_diagonal_density_dec26.py": "6bd707868fcaac215ac8fd51e842d97cf4b8a22b",
    "check_overlap_dimension_four_dec27.py": "6e92bb95e250b2ad389f1275ba24be4c64bf918d",
    "check_overlap_division_joint_dec24.py": "d9525d79bc85854790d5aa6f262e0741f2542574",
    "check_overlap_energy_bounds_dec25.py": "eda08f741474bcd5afa5255441c7e9bf123285fb",
    "check_overlap_field_equations_dec26.py": "41354fb9aa336261430e9f06384bc1c321e2faed",
    "check_overlap_forward_cone_dec26.py": "4377c8aba6b0bf5f65904aa55f74778d73c84b96",
    "check_overlap_full_action_dec26.py": "f5cb0ce1b19e16584200b835afeeafb0175ecb51",
    "check_overlap_joint_covariance_cross_family_review_dec27.py": "0010c39e097f37f4026c797fc0cce61c0a053428",
    "check_overlap_joint_covariance_dec27.py": "ff9efe571cd948307209bc835b7b555e8ed39e08",
    "check_overlap_joint_schedule_dec26.py": "5227b80569c55122c7cd6165b709f4c02eb71cb0",
    "check_overlap_joint_stress_dec27.py": "9dba10684db9691d54f246d9142298a90094bb25",
    "check_overlap_joint_ward_dec26.py": "838f9c23be386947580fc330b215ae78925fad38",
    "check_overlap_marked_identity_dec26.py": "e2a5d968c39165941f1e6d5d3ee56072346f71a0",
    "check_overlap_microscopic_marks_dec26.py": "04f1a27ec11cecd99e46f902e0acb86c1ab9c626",
    "check_overlap_mixed_equation_dec25.py": "9dcef5e59d449a785be75f6afe1da1becbb44d48",
    "check_overlap_norm_charges_dec26.py": "1a22e4103af95a8e83bdfac8ef62021fa3849283",
    "check_overlap_occupied_words_dec24.py": "8ba8f1d3e7b93960e147d2a84dfd42fb059f96a6",
    "check_overlap_order_dec26.py": "d77a3f1340be6ef05d76de9fd04e2672ea5ad782",
    "check_overlap_original_current_dec27.py": "081c39b81864cab572cdd00d4c8d673b21736fd4",
    "check_overlap_physical_current_dec26.py": "45cc4afc6cbd3790f354f512cde9a4091d1b2f4a",
    "check_overlap_radial_dec23.py": "633a1fbf95e806e68c2292cd7a08edb82b5cc09f",
    "check_overlap_rotations_dec26.py": "973e8653962e46d7d90b7e3b568e8326f1456dc9",
    "check_overlap_running_witness_dec25.py": "9b8d9b460e007837e263a89be8dbdadf8cc632dc",
    "check_overlap_schedule_breaking_dec26.py": "d123031627cc6994050cd91dca9c8aba58a9a757",
    "check_overlap_schedule_coinciding_words_dec26.py": "ebae936a6beeab114ed6e3aeec07c57829e421be",
    "check_overlap_schedule_dec26.py": "622ade08b9a5405a1f8c9ebf5dc216ad551d5d27",
    "check_overlap_schedule_field_equations_dec26.py": "181a9a0ac0cf4287cc869d7ac43f43e6f510dd14",
    "check_overlap_schedule_generation_dec26.py": "474d50924866cfcbecd01d72961a24d4e23261e9",
    "check_overlap_schedule_null_operators_dec26.py": "50c2814e1ace45d3d71e2d704d7c68df0b4bce1b",
    "check_overlap_schedule_older_fields_dec26.py": "68f7226524d61a2c2e3ec2e79441e18e8c3f41a7",
    "check_overlap_schedule_operators_dec26.py": "563fae4be01888b2a5a51127b91016e2680bbc0e",
    "check_overlap_schedule_pair_contact_dec27.py": "f5ccbdae52fc604420fbae1e96a955798446419b",
    "check_overlap_schedule_reconstruction_dec27.py": "0c6e119682518206b2010a58008ef8d3b138820e",
    "check_overlap_schedule_regulator_parts_dec27.py": "aa84d5df16dee250be71c655c6fa58f3d35c08f7",
    "check_overlap_schedule_sectors_dec26.py": "f06ea42618697fac8291fa069a40c91dc3b54a48",
    "check_overlap_schedule_short_distance_dec26.py": "67cd6f0ad6e8db06c1c4ce2d34070e9a9e87cc7d",
    "check_overlap_schedule_symmetry_dec26.py": "2d2e46cacb66738f05bee529bd5ceaa7a40e8e2e",
    "check_overlap_sector_wick_dec26.py": "e2a444b2c22f85b14d32d9b705c762f3bf05985c",
    "check_overlap_slice_dec23.py": "753e13765c7df32d4b22a348952a99bc9ce60ef8",
    "check_overlap_spectrum_witness_dec25.py": "f1c8ccc2f8855e99257f93b8870220ddd8039e63",
    "check_overlap_spin_axis_dec25.py": "aeef3221179ab3cfdc3a4124e73b81f58fc41d00",
    "check_overlap_stress_generators_dec26.py": "7811006f3b2efdcb22bdd511f3a368a1fd62783a",
    "check_overlap_supercharge_action_dec25.py": "c90784960b6ef8f9d14e4511a67e3376ad761406",
    "check_overlap_supercharge_algebra_dec25.py": "3f56f659cc53a1e36aa10cb05ea15a543d1acdec",
    "check_overlap_ward_numbers_dec26.py": "82ae13a7e521ce9ca34fec4b87de5ffbbdc65f8a",
}


def blob(name):
    raw = (ROOT / name).read_bytes()
    return sha1(b"blob %d\0" % len(raw) + raw).hexdigest()


def checked(name):
    if blob(name) != INPUTS[name]:
        raise ValueError("changed dependency " + name)
    return runpy.run_path(str(ROOT / name))


alg = checked("check_overlap_dimension_four_dec27.py")
cur = checked("check_overlap_original_current_dec27.py")
add, scale, mul, exp, sub, solve = (alg[k] for k in
                                 ("add", "scale", "multiply", "exponential", "substitute", "solve"))
theta, wedge, left = (cur[k] for k in ("variable", "wedge", "left"))
spin = range(4)
pairs = list(combinations(spin, 2))
units = list(product(spin, repeat=2))


def matrix(f, n=4):
    return tuple(tuple(Q(f(i, j)) for j in range(n)) for i in range(n))


def unit(i, j):
    return matrix(lambda k, l: int((k, l) == (i, j)))


def transpose(A):
    return tuple(zip(*A, strict=True))


def plus(A, B, factor=1):
    return matrix(lambda i, j: A[i][j]+factor*B[i][j], len(A))


def times(c, A):
    return matrix(lambda i, j: c*A[i][j], len(A))


def mm(A, B):
    return tuple(tuple(sum(x*y for x, y in zip(r, col, strict=True))
                       for col in transpose(B)) for r in A)


def inverse(A):
    return transpose([solve(A, [int(i == j) for i in range(len(A))]) for j in range(len(A))])


def inner(A, B):
    return sum(x*y for r, s in zip(A, B, strict=True) for x, y in zip(r, s, strict=True))


def trace(A):
    return sum(r[i] for i, r in enumerate(A))


def quadratic(A, X):
    return add(*(scale(wedge(X[i], X[j]), A[i][j]) for i, j in units))


def act(g, f):
    return add(*(scale(wedge(theta(k), left(f, i)), g[i][k]) for i, k in units))


def contract(K, f):
    return add(*(scale(left(left(f, i), j), K[i][j]) for i, j in units))


def exterior(g):
    # Column ij is the variation of the ordered word X_i X_j.
    columns = [act(g, wedge(theta(i), theta(j))) for i, j in pairs]
    return transpose([tuple(col.get((1 << i) | (1 << j), Q(0)) for i, j in pairs)
                      for col in columns])


def signed_entry(A, i, j, k, l):
    def oriented(i, j):
        return (pairs.index((min(i, j), max(i, j))), 1 if i < j else -1)
    a, s = oriented(i, j)
    b, t = oriented(k, l)
    return s*t*A[a][b]


def skew(A):
    return plus(A, transpose(A), -1)


C = plus(skew(unit(0, 1)), skew(unit(2, 3)))
back = inverse(C)
identity = matrix(lambda i, j: i == j)


class Variation(unittest.TestCase):
    def test_source_pins(self):
        self.assertEqual((len(INPUTS), len(PINS)), (60, 25))
        for name, digest in {**PINS, **INPUTS}.items():
            self.assertEqual(blob(name), digest, name)
        docs = {name: (ROOT / name).read_text() for name in PINS}
        scope = docs["overlap_variation_scope_dec27.md"]
        self.assertIn("49a4c69fdd4827a889d211d4a3d30894d7c1f1dc", scope)
        counts = Counter()
        local = set()
        for name, doc in docs.items():
            self.assertIn("693327be07b624cd7c98344da10f6c6bab533fbb", doc)
            if "_scope_" in name:
                continue
            self.assertIn(PINS[name], scope)
            self.assertIn(name, scope)
            kind = "review" if "_review_" in name else "proof"
            if kind == "review":
                self.assertIn(PINS[name.replace("_review_", "_")], doc)
                self.assertIn("ACCEPT", doc.upper())
                self.assertRegex(doc, r"/root/(heat_audit|folded_review)")
            for m in re.finditer(r"\]\(([^):]+\.(?:md|py))\)", doc):
                f = m[1]
                local.add(f)
                digest = blob(f)
                match = re.match(r"\s+\*\*([a-f0-9]{40})\*\*", doc[m.end():])
                if match:
                    self.assertEqual(digest, match[1], (name, f))
                    counts[kind] += 1
                else:
                    self.assertEqual(kind, "review")
                    self.assertTrue(any(digest in text for text in docs.values()), f)
                    counts["repeated or commit link"] += 1
        self.assertEqual(counts, {"proof": 181, "review": 151, "repeated or commit link": 34})
        self.assertEqual(len(local), 73)

    def test_collar_curvature(self):
        # For z=exp(-t), d/dz=-exp(t)d/dt. Compute z times the
        # second z-derivative of exp(-t)(m+t)^m as a polynomial.
        from math import comb
        for j in range(1, 16):
            m = 2*j
            f = [comb(m, i)*m**(m-i) for i in range(m+1)] + [0, 0]
            first = [f[i]-(i+1)*f[i+1] for i in range(m+1)] + [0]
            d2 = [-(i+1)*first[i+1] for i in range(m)]
            p = [comb(m-2, i)*m**(m-2-i) for i in range(m-1)]
            self.assertEqual(d2, [-m*(x+y) for x, y in zip(p+[0], [0]+p, strict=True)])
            self.assertTrue(all(c < 0 for c in d2))
            self.assertEqual(8*m+j, 17*j)

    def test_conditional_haar_variation(self):
        # Laurent coefficients on a circle. Draw a sign conditioned
        # on U with bias cos(2x)/2. One common draw has square one.
        bias = {-2: Q(1, 4), 2: Q(1, 4)}
        missed = 0
        for n, v, k in product(range(-5, 6), repeat=3):
            for y in (-1, 1):
                prob = {0: Q(1, 2), **{a: y*x/2 for a, x in bias.items()}}
                d = -n-v-k
                z = y*prob.get(d, 0)
                weak = -(n+v)*z
                self.assertEqual(weak, (d+k)*z)
                missed += weak != k*z
        self.assertGreater(missed, 100)
        self.assertNotEqual(sum(bias[k]*bias[-k] for k in bias), 1)

    def test_double_deletion(self):
        # Incidence (2) and Euler (3), including a shared letter.
        changed = 0
        for i, j in pairs:
            K = skew(unit(i, j))
            for u, v in product(range(16), repeat=2):
                if u.bit_count() % 2:
                    continue
                T, Y = {u: Q(-2, 5)}, {v: Q(3, 7)}
                cross = add(*(scale(wedge(left(T, a), left(Y, b)), K[b][a]-K[a][b])
                              for a, b in units))
                output = wedge(T, contract(K, Y))
                delta = add(contract(K, wedge(T, Y)), scale(wedge(contract(K, T), Y), -1))
                self.assertEqual(delta, add(cross, output))
                changed += delta != add(scale(cross, Q(1, 2)), output)
                direct = add(left(left(wedge(T, Y), j), i),
                             scale(wedge(left(left(T, j), i), Y), -1))
                self.assertEqual(direct, add(wedge(left(T, i), left(Y, j)),
                                 scale(wedge(left(T, j), left(Y, i)), -1),
                                 wedge(T, left(left(Y, j), i))))
        self.assertGreater(changed, 0)

    def test_centered_integrations_by_parts(self):
        # Four lambda and four chi slots. Avoid any division by the
        # coefficient of the empty measurement, even at rank zero.
        lam = [theta(i) for i in spin]
        chi = [theta(4+i) for i in spin]
        images = {i: add(lam[i], chi[i]) for i in spin}
        saturated, trace_traps = 0, 0
        for A in (times(0, C), skew(unit(0, 3)), plus(C, skew(unit(0, 2)), Q(5, 9))):
            W = exp(add(scale(quadratic(A, lam), Q(1, 2)),
                        scale(quadratic(C, chi), -Q(1, 2))), 255)
            def coefficient(f):
                return wedge(W, f).get(255, Q(0))
            def center(f):
                return sub(f, images, 255)
            for i, j in units:
                g = unit(i, j)
                K = mm(g, back)
                t = {0: trace(g)}
                first = add(t, scale(quadratic(mm(transpose(g), A), lam), -1))
                second = add(t, quadratic(mm(transpose(g), C), chi))
                for m in range(16):
                    f = {m: Q(1)}
                    Y = center(f)
                    a, b = coefficient(wedge(first, Y)), coefficient(wedge(second, Y))
                    self.assertEqual(b, coefficient(center(contract(K, f))))
                    self.assertEqual(a+b, coefficient(center(act(g, f))))
                    saturated += not W.get(255, 0) and bool(a or b)
                    trace_traps += a != a + trace(g)*coefficient(Y)
        self.assertGreater(saturated, 0)
        self.assertGreater(trace_traps, 0)

    def test_count_with_odd_sources(self):
        # Slots 0..3 are spin components. The next four are odd
        # sources. A pair of them can carry a same-charge bilinear
        # of the opposite chirality as well as a scalar contact.
        x = [theta(i) for i in spin]
        y = [theta(4+i) for i in spin]
        plus_pair = wedge(y[0], y[1])
        minus_pair = wedge(y[2], y[3])
        trapped = wedge(plus_pair, x[2], x[3])
        opposite = wedge(minus_pair, x[0], x[1])
        S = add(*(wedge(y[i], x[i]) for i in spin),
                scale(wedge(y[0], y[2], x[1], x[3]), -2),
                scale(trapped, -5), scale(opposite, 3),
                scale(plus_pair, 13), scale(minus_pair, -7))
        T = exp(S, 255)
        for keep in ((0, 1), (2, 3), tuple(spin)):
            P = matrix(lambda i, j: i == j and i in keep)
            def count(f):
                return {m: c*sum((m >> (4+i)) & 1 for i in keep)
                        for m, c in f.items() if any(m & (1 << (4+i)) for i in keep)}
            defect = add(count(S), scale(act(P, S), -1))
            self.assertEqual(add(count(T), scale(act(P, T), -1)), wedge(defect, T))
            fields = add(defect, scale(count(add(scale(plus_pair, 13),
                                                   scale(minus_pair, -7))), -1))
            self.assertEqual(fields, scale(add(scale(trapped, -10), scale(opposite, -6)),
                                           int(0 in keep)-int(2 in keep)))
            for i, j in units:
                physical = left(left(T, i), j)
                single = left(left(S, i), j)
                cross = wedge(left(S, i), left(S, j))
                self.assertEqual(physical, wedge(add(single, scale(cross, -1)), T))
                if cross:
                    self.assertNotEqual(physical, wedge(add(single, cross), T))

    def test_symmetric_pairing_dimension(self):
        n = 0
        for i in spin:
            for j in range(i, 4):
                K = plus(unit(i, j), unit(j, i))
                g = mm(K, C)
                self.assertEqual(mm(g, back), K)
                self.assertEqual(plus(mm(transpose(g), C), mm(C, g)), times(0, identity))
                for m in range(16):
                    self.assertFalse(contract(K, {m: Q(1)}))
                n += 1
        self.assertEqual(n, 10)
        for i, j in pairs:
            K = skew(unit(i, j))
            self.assertEqual(contract(K, wedge(theta(i), theta(j))), {0: 2})
            self.assertEqual(plus(K, transpose(K)), times(0, identity))
        self.assertEqual(n+len(pairs), 16)

    def test_residue_and_two_position_differences(self):
        # Exact 1D residue sums. Four axes are independent. Keep the
        # residue box and the differentiated box distinct.
        failed_one_box = 0
        for L in (3, 5, 7, 9, 11):
            box = {i: Q(1, L) for i in range(-(L//2), L//2+1)}
            p = {0: Q(1)}
            for power in range(1, 9):
                q = Counter()
                for i, x in p.items():
                    for j, y in box.items():
                        q[i+j] += x*y
                p = dict(q)
                for r in range(L):
                    a = sum(x for i, x in p.items() if i % L == r)
                    d = sum(abs(p.get(i+1, 0)-p.get(i, 0))
                            for i in range(min(p)-1, max(p)+1) if i % L == r)
                    self.assertEqual(a, Q(1, L))
                    if power == 1:
                        failed_one_box += d*a**3 > Q(2, L**5)
                        continue
                    self.assertLessEqual(d*a**3, Q(2, L**5))
                    # After multiplying by L^(3/2), square before comparing.
                    self.assertLessEqual((d*a**3)**2 * L**3, Q(4, L**7))
                    self.assertEqual((a**4)**2 * L**3, Q(1, L**5))
            for d in range(L+1, 17*L):
                self.assertLessEqual((1+Q(d, L))**2, Q(4, L)*(1+d)**2)
        self.assertGreater(failed_one_box, 0)
        self.assertEqual(Q(-5, 2)+Q(-5, 2), -5)
        self.assertEqual(Q(-3, 2)+Q(-7, 2), -5)

    def test_flat_projection_defect(self):
        # A rank-one Laurent projection. Projection of a position
        # function does not mean projection by its zero-frequency
        # matrix at each separate site.
        rng = Random(30525)
        moved = 0
        for length in (6, 10, 14, 18):
            v = [Q(rng.randint(-31, 31), 17) for _ in range(length)]
            def s(i):
                j, r = divmod(i, length)
                return -v[r] if j % 2 else v[r]
            def e(i):
                return s(i), s(i-1)
            for i in range(-length, 2*length):
                x, y = e(i)
                self.assertEqual(((x+e(i+1)[1])/2, (y+e(i-1)[0])/2), e(i))
                defect = (x-(x+y)/2, y-(x+y)/2)
                self.assertEqual(defect, ((e(i+1)[1]-y)/2, (e(i-1)[0]-x)/2))
                self.assertEqual(e(i+length), (-x, -y))
                moved += x != y
        self.assertGreater(moved, 100)

    def test_signed_residual_with_hits(self):
        # The common reading is the sum of two entries. The raw
        # endpoint has its own hit functional at every level.
        rng = Random(30526)
        misses = Counter()
        for _ in range(42):
            steps = [tuple(Q(rng.randint(1, 8), 10) for _ in range(6)) for j in range(7)]
            def step(row, cost):
                x, y = row
                a, b, c, d, e, f = cost
                return (a*x+b*y, c*x+d*y), e*x+f*y
            def total(row, level):
                answer = 0
                for cost in steps[level:]:
                    row, hit = step(row, cost)
                    answer += hit
                return answer+2*row[0]-3*row[1]
            def split(normal, preserve_raw):
                row, acc = (Q(3), Q(-3)), 0
                for j, cost in enumerate(steps):
                    (x, y), hit = step(row, cost)
                    eta = x+y
                    acc += hit+total((0, eta), j+1)
                    if normal:
                        row = (x, y-eta) if preserve_raw else (x-eta, y)
                        self.assertEqual(sum(row), 0)
                    else:
                        row = (x, y+eta)
                return acc+total(row, len(steps))
            exact = total((Q(3), Q(-3)), 0)
            self.assertEqual(split(True, True), exact)
            # One first step has equal columns and kills the residual.
            initial, _ = step((Q(3), Q(-3)), steps[0])
            for label, value in (("lost sign", split(False, True)),
                                 ("projected raw", split(True, False))):
                self.assertEqual(value == exact, initial == (0, 0))
                misses[label] += value != exact
        self.assertEqual(misses, {"lost sign": 41, "projected raw": 41})

    def test_spin_telescope(self):
        # The same signed transports occur on the two sides of a
        # changed letter. No independence between copies is used.
        rng = Random(30527)
        def draw():
            return matrix(lambda i, j: Q(rng.randint(-4, 5), 7))
        def chain(seq):
            acc = identity
            for a in seq:
                acc = mm(acc, a)
            return acc
        for n in range(1, 10):
            path = [draw() for _ in range(n)]
            g = [draw() for _ in range(n+1)]
            reads = [chain(path[:j]+[g[j]]+path[j:]) for j in range(n+1)]
            diff = times(0, identity)
            for j, a in enumerate(path):
                change = plus(mm(a, g[j+1]), mm(g[j], a), -1)
                term = chain(path[:j]+[change]+path[j+1:])
                self.assertEqual(term, plus(reads[j+1], reads[j], -1))
                diff = plus(diff, term)
            self.assertEqual(diff, plus(reads[-1], reads[0], -1))
            self.assertNotEqual(diff, times(0, identity))

    def test_scale_sums_and_weight_four_boundary(self):
        # Use fortieth powers as scales, so all exponent tests are rational.
        ratios = [2, 3, 4, 3, 2, 5, 3, 4]
        mesh = [Q(1)]
        for base in ratios:
            mesh.append(mesh[-1]*base)
        for n in range(1, len(mesh)):
            first = sum((mesh[n]/mesh[l])**(-30)
                        for l in range(1, n+1))
            self.assertLessEqual(first, 1/(1-Q(1, 2**30)))
            # Twelfths for Deletion (9).
            lsum = sum((mesh[n]/mesh[l])**(-9)*mesh[l]**(-4) for l in range(1, n+1))
            self.assertEqual(lsum, mesh[n]**(-4)*sum((mesh[n]/mesh[l])**(-5)
                                                     for l in range(1, n+1)))
            self.assertLessEqual(lsum, mesh[n]**(-4)/(1-Q(1, 2**5)))
            osum = sum(mesh[l]**(-36)*(mesh[n]/mesh[l])**(-2) for l in range(n+1))
            self.assertEqual(osum, mesh[n]**(-2)*sum(mesh[l]**(-34) for l in range(n+1)))
        for count in range(1, 9):
            for dims in product([Q(3), Q(7, 2)], repeat=count):
                self.assertLessEqual(4+sum(x-4 for x in dims), 4-Q(count, 2))
        self.assertEqual(4+(4-4), 4)
        self.assertEqual(4+(Q(7, 2)-4)+(Q(9, 2)-4), 4)
        for a, b in product((Q(3), Q(7, 2)), repeat=2):
            joined = a+b-3
            self.assertIn(joined, (Q(3), Q(7, 2), Q(4)))
            self.assertEqual(a+b-8+(4-joined), -1)

    def test_all_difference_weights_and_scalar_restoration(self):
        # Three cells with a difference and an ordinary label in
        # each. Check every disjoint block including numbers.
        rng = Random(30528)
        low = 0b010101
        k = lambda m: (m & low).bit_count()
        def weight(f, c):
            return {m: x*c**k(m) for m, x in f.items()}
        for c in (Q(2), Q(5, 3), Q(1, 7)):
            f = {m: Q(rng.randint(1, 6), 4) for m in range(1, 64)}
            scalar = {m: Q(rng.randint(-12, 11), 5) for m in range(1, 64)
                      if m.bit_count() >= 2}
            E = exp(add(f, scalar))
            restored = mul(exp(weight(f, c)), exp(weight(scalar, c)))
            self.assertEqual(restored, weight(E, c))
            self.assertNotEqual(restored[63], E[63]*c)
            self.assertNotEqual(restored[63], mul(exp(weight(f, c)), exp(scalar))[63])
            for i, j in product(range(64), repeat=2):
                if not i & j:
                    self.assertEqual(k(i | j), k(i)+k(j))
                if i.bit_count() > 1:
                    self.assertLessEqual(k(i), 2*(i.bit_count()-1))
            # Each independently chosen difference has its own minus.
            result = Q(0)
            for m in range(8):
                values = [3+j if m & (1 << j) else 10+2*j for j in range(3)]
                result += (-1)**m.bit_count()*values[0]*values[1]*values[2]
            self.assertEqual(result, (10-3)*(12-4)*(14-5))

    def test_second_row_needs_control(self):
        for scale_index in (3, 13, 29, 103):
            primary = Q(2*scale_index+3, 7)
            secondary = -Q(2*scale_index, 7)
            self.assertEqual(primary+secondary, Q(3, 7))
            self.assertGreater(primary, Q(scale_index, 4))
            self.assertEqual((1+Q(1, scale_index)-1)*scale_index, 1)
        for i, j in units:
            g = unit(i, j)
            self.assertEqual(inner(exterior(g), exterior(g)), 2+int(i == j))
        # The faithful detector may be composed with a singular row map.
        g = unit(1, 2)
        self.assertNotEqual(exterior(g), times(0, exterior(g)))
        self.assertEqual(exterior(times(trace(g), identity)), times(0, exterior(g)))

    def test_order_units_and_recovery(self):
        rng = Random(30529)
        detections = Counter()
        for trial in range(48):
            g = unit(*units[trial]) if trial < 16 else matrix(
                lambda i, j: Q(rng.randint(-11, 13), 7))
            h, spacing = Q(2+trial, 7), Q(5, 9)
            alpha = times(h**2/(2*spacing**4), mm(C, g))
            self.assertEqual(times(2*spacing**4/h**2, mm(back, alpha)), g)
            D = mm(back, skew(matrix(lambda i, j: rng.randint(-5, 5))))
            self.assertEqual(mm(transpose(D), C), mm(C, D))
            B = plus(identity, D, -1)
            kernel = mm(B, back)
            self.assertEqual(transpose(kernel), times(-1, kernel))
            deletion = times(-2*spacing**4/h**2, mm(transpose(kernel), alpha))
            self.assertEqual(deletion, mm(B, g))
            detections["moved"] += deletion != mm(g, B)
            n = exterior(g)
            self.assertEqual(inner(n, n), 2*inner(g, g)+trace(g)**2)
            for i, j in pairs:
                v = skew(unit(i, j))
                expected = plus(mm(transpose(g), v), mm(v, g))
                for k, l in pairs:
                    self.assertEqual(signed_entry(n, k, l, i, j), expected[k][l])
            A = matrix(lambda i, j: i+1 if i == j else rng.randint(1, 8) if i < j else 0, 6)
            J = mm(A, n)
            Ai = inverse(A)
            got = mm(Ai, J)
            self.assertEqual(got, n)
            detections["right"] += mm(J, Ai) != n
            for i, j, k in permutations(spin, 3):
                self.assertEqual(signed_entry(got, k, j, i, j), g[i][k])
                self.assertEqual(signed_entry(got, i, j, i, j)+signed_entry(got, i, k, i, k)-
                                 signed_entry(got, j, k, j, k), 2*g[i][i])
        self.assertGreaterEqual(detections["moved"], 40)
        self.assertGreaterEqual(detections["right"], 40)


if __name__ == "__main__":
    unittest.main(verbosity=2)
