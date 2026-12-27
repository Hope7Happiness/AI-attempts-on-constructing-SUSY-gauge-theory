#!/usr/bin/env python3
"""Finite algebra for the original supercurrent comparisons on #305.

Li Botao, operator. OpenAI Codex GPT-6 /root, 27 December 2026 UTC.
The tests verify the stated finite examples and pins only. They do not
certify the analytic hypotheses, uniform estimates or a physical limit.
"""
from collections import Counter
from fractions import Fraction as Q
from hashlib import sha1
from itertools import combinations, combinations_with_replacement, permutations, product
from math import prod
from pathlib import Path
from random import Random
import re
import runpy
import unittest

ROOT = Path(__file__).resolve().parent
PINS = {
    "overlap_original_current_events_dec27.md": "066f39f36f9cdcb43d754ad9b3caa4b87225b948",
    "overlap_original_current_events_review_dec27.md": "d1e99fc4c84fbec3859f87140142330def4716e8",
    "overlap_original_current_exchange_dec27.md": "1904ba197dab1fed14f0a06c1fde489272d7218d",
    "overlap_original_current_exchange_review_dec27.md": "b7ecd94f210153cb7b1f5ab54969753f9f9fbdc5",
    "overlap_original_current_four_dec27.md": "bb8b8165a172ced83decfb314c9997e7bf02706b",
    "overlap_original_current_four_review_dec27.md": "6f6502adace3f9e87282755f551668a229906440",
    "overlap_original_current_generation_dec27.md": "45c85c32ba057f1bd0a1e7540d0cdb6a89bf64a1",
    "overlap_original_current_generation_review_dec27.md": "dc27f3018699db3b9d9f975350bb47c23d940972",
    "overlap_original_current_hybrid_dec27.md": "447ccfffabbbf4103f96167ce1f398de064e2c30",
    "overlap_original_current_hybrid_review_dec27.md": "626aaecdd4e72c083b20ed9e0a1ca57aceaccad2",
    "overlap_original_current_matrix_dec27.md": "acf29996bf35b5d5b40bd7b2b3ae0c87598527e7",
    "overlap_original_current_matrix_review_dec27.md": "950029ac1dafdb7f746abf15df11d40613d08834",
    "overlap_original_current_output_dec27.md": "147d23e999d9203fc71e0d7b3c264754b653770a",
    "overlap_original_current_output_review_dec27.md": "070ab677036acd870e7839353c6795ff6af8d97b",
    "overlap_original_current_prescription_dec27.md": "ead8c229f462735691838a261f357c34e3747886",
    "overlap_original_current_prescription_review_dec27.md": "d26248979a8f223b8adf28a19ed155767289e44c",
    "overlap_original_current_readings_dec27.md": "5664d2ed2b2f56c73257681c776f70dff3fe18a6",
    "overlap_original_current_readings_review_dec27.md": "2ec52826758400b28f6a0b467a5880b1d5999f05",
    "overlap_original_current_scope_dec27.md": "d11f75647da8decb9f2047ac11797820383bd0c8",
    "overlap_original_current_ward_dec27.md": "5ebe06f7204ec638758fd011d6a364b08e2ecc68",
    "overlap_original_current_ward_review_dec27.md": "d1942f9a6f2f6ee811534bbdbf013d027c68064f",
}

# Run at 29fa390443d01d241c27564e7b7f38d890ead01b. Verify their bytes here.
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
    "check_overlap_order_dec26.py": "d77a3f1340be6ef05d76de9fd04e2672ea5ad782",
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


def pinned(name):
    if blob(name) != INPUTS[name]:
        raise ValueError("changed input " + name)
    return runpy.run_path(str(ROOT / name))


ext = pinned("check_overlap_dimension_four_dec27.py")
spin = pinned("check_overlap_bilinear_measured_contact_dec27.py")
add, scale, mul, exp, log, sub = (ext[n] for n in (
    "add", "scale", "multiply", "exponential", "logarithm", "substitute"))
G, mm, lin, tr = (spin[n] for n in ("Gauss", "g_mul", "g_sum", "transpose"))
gamma, five, unit, charge, back = spin["clifford"]()
axes = range(4)
planes = list(combinations(axes, 2))
curves = [mm(gamma[i], gamma[j]) for i, j in planes]
zero = G(0)
chirality = [int(five[i][i].re) for i in axes]
full = (1 << 16) - 1


def negate(m):
    return lin([(-1, m)])


def elementary(i, j):
    return [[G(int((k, l) == (i, j)) - int((k, l) == (j, i))) for l in axes] for k in axes]


def rank(rows):
    """Row rank over the Gaussian rationals by restriction of scalars."""
    pivots = {}
    for row in rows:
        for twice in (False, True):
            v = {}
            for j, z in enumerate(row):
                a, b = (-z.im, z.re) if twice else (z.re, z.im)
                if a:
                    v[2*j] = a
                if b:
                    v[2*j+1] = b
            while v:
                p = min(v)
                c = v[p]
                if p not in pivots:
                    pivots[p] = {j: x/c for j, x in v.items()}
                    break
                for j, x in pivots[p].items():
                    v[j] = v.get(j, 0) - c*x
                    if not v[j]:
                        del v[j]
    if len(pivots) % 2:
        raise AssertionError("odd rational rank")
    return len(pivots)//2


def row(m):
    return [x for r in m for x in r]


def variable(i):
    return {1 << i: Q(1)}


def wedge(*args):
    out = {0: Q(1)}
    for a in args:
        out = mul(out, a, full)
    return out


def left(a, i):
    return {m ^ (1 << i): x*(-1)**((m & ((1 << i)-1)).bit_count())
            for m, x in a.items() if m & (1 << i)}


def dot(a, b):
    return sum(x*y for x, y in zip(a, b, strict=True))


def mv(a, v):
    return [dot(r, v) for r in a]


class OriginalCurrent(unittest.TestCase):
    def test_provenance(self):
        self.assertEqual((len(INPUTS), len(PINS)), (58, 21))
        for name, expected in {**PINS, **INPUTS}.items():
            self.assertEqual(blob(name), expected, name)
        scope = (ROOT / "overlap_original_current_scope_dec27.md").read_text()
        self.assertIn("29fa390443d01d241c27564e7b7f38d890ead01b", scope)
        counts = Counter()
        for name, pin in PINS.items():
            if "_scope_" in name:
                continue
            self.assertIn(pin, scope)
            self.assertIn(name, scope)
            doc = (ROOT / name).read_text()
            self.assertIn("693327be07b624cd7c98344da10f6c6bab533fbb", doc)
            kind = "review" if "_review_" in name else "proof"
            if kind == "review":
                self.assertIn(PINS[name.replace("_review_", "_")], doc)
                self.assertIn("ACCEPT", doc.upper())
                self.assertRegex(doc, r"/root/(folded_review|heat_audit)")
            else:
                self.assertIn(name.replace("_dec27.md", "_review_dec27.md"), PINS)
            links = list(re.finditer(r"\]\(([^):]+\.(?:md|py))\)", doc))
            for m in links:
                digest = re.match(r"(?:\*\*\s+at)?\s+\*\*([0-9a-f]{40})\*\*", doc[m.end():])
                self.assertIsNotNone(digest, (name, m[1]))
                self.assertEqual(blob(m[1]), digest[1], (name, m[1]))
                counts[kind] += 1
        self.assertEqual(counts, {"proof": 153, "review": 195})

    def test_two_projected_currents(self):
        # Actual two currents as maps on six curvature planes and four input spins.
        sharp, trace = [], []
        for (i, j), F in zip(planes, curves, strict=True):
            S = [mm(F, g) for g in gamma]
            T = [lin([(int(m == i), gamma[j]), (-int(m == j), gamma[i])]) for m in axes]
            s, t, k1, spacing_scale = Q(3, 7), Q(-2, 5), Q(1, 4), Q(7, 11)
            J = [lin([(s/spacing_scale, u), (t/spacing_scale, v)])
                 for u, v in zip(S, T, strict=True)]
            contract = lin([(1, mm(gamma[m], J[m])) for m in axes])
            flat = [lin([(Q(1, 4), mm(g, contract))]) for g in gamma]
            for m in axes:
                self.assertEqual(flat[m], lin([(t/(2*spacing_scale), mm(gamma[m], F))]))
                self.assertEqual(lin([(k1/(s-t/2), J[m]), (-k1/(s-t/2), flat[m])]),
                                 lin([(k1/spacing_scale, S[m])]))
                self.assertNotEqual(lin([(k1/(s+t/2), J[m]), (-k1/(s+t/2), flat[m])]),
                                    lin([(k1/spacing_scale, S[m])]))
            sharp.append(S)
            trace.append(flat)
        for sign in (-1, 1):
            slots = [a for a in axes if chirality[a] == sign]
            self.assertEqual(len(slots), 2)

            def rows(block):
                return [[m[mu][a][b] for m in block for b in slots]
                        for mu, a in product(axes, repeat=2)]

            S, T = rows(sharp), rows(trace)
            self.assertEqual((rank(S), rank(T), rank(S+T)), (6, 2, 8))
            # Spatial cyclic planes paired with the time planes, in increasing order.
            for i, j, k in [(0, 1, 2), (1, 2, 0), (2, 0, 1)]:
                for b in slots:
                    pure = [G((int(p == (i, j))-int(p == (j, i))+sign*int(p == (k, 3)))
                              * int(c == b)) for p in planes for c in slots]
                    self.assertEqual(rank(S+[pure]), 6)

    def test_bilinears_and_odd_generation(self):
        metric = [4 if j != 3 else -4 for i, j in planes]

        def plane(sign, i, j, k):
            return [int(p == (i, j))-int(p == (j, i))+sign*int(p == (k, 3)) for p in planes]

        partners = [negate(mm(curves[0], F)) for F in curves]
        bilinears = []
        for a, b in planes:
            u, v = plane(chirality[a], 0, 1, 2), plane(chirality[b], 0, 1, 2)
            h = dot([x*y for x, y in zip(metric, u, strict=True)], v)
            self.assertEqual(h, 4*(1-chirality[a]*chirality[b]))
            same = chirality[a] == chirality[b]
            self.assertEqual(h == 0, same)
            out = [sum((G(x*y)*(F[b][c] if same else G(z*int(c == b)))
                        for x, y, z, F in zip(metric, u, v, partners, strict=True)), zero)
                   for c in axes]
            self.assertEqual(out, [G(8*int(c == b)) for c in axes])
            # Convert the ordered field pair to the raw reading.
            bilinears.append([G(-int(a == i))*out[j] + G(int(a == j))*out[i] for i, j in planes])
        self.assertEqual(rank(bilinears), 6)
        self.assertEqual([r[i] for i, r in enumerate(bilinears)], [G(-8)]*6)
        line = mm(gamma[3], back)
        odd = []
        for sign, triple, b in product((-1, 1), [(0, 1, 2), (1, 2, 0), (2, 0, 1)], axes):
            a, c = next((a, c) for a, c in product(axes, repeat=2)
                        if chirality[a] == sign and line[a][b] == zero and line[a][c] != zero)
            letters = [line[a][c]*G(int(i == b)) + line[a][b]*G(-int(i == c)) for i in axes]
            odd.append([G(x)*y for x in plane(sign, *triple) for y in letters])
        self.assertEqual(rank(odd), 24)

    def test_directed_jets(self):
        # Pair-by-pair Wick signs on all axes. Remove the common pi^-2 only.
        columns = []
        for mu, g in enumerate(gamma):
            line = negate(mm(g, back))
            self.assertEqual(rank(line), 4)
            block = []
            for (a, b), (c, d) in product(planes, repeat=2):
                m = mm(mm(elementary(a, b), line), elementary(c, d))
                expected = [[zero]*4 for _ in axes]
                for sign, i, j, k, l in [(-1,a,c,b,d),(1,a,d,b,c),(1,b,c,a,d),(-1,b,d,a,c)]:
                    expected[k][l] = expected[k][l] + G(sign)*line[i][j]
                self.assertEqual(m, expected)
                block.append(row(m))
                columns.append([zero]*(16*mu)+row(m)+[zero]*(85-16*(mu+1)))
            self.assertEqual(rank(block), 16)
        self.assertEqual(rank(columns), 64)
        line = negate(mm(gamma[3], back))
        a, b = next((i, j) for i, j in product(axes, repeat=2) if line[i][j] != zero)
        for r, (p, q) in enumerate(combinations_with_replacement(planes, 2)):
            jet = [zero]*64
            if p == q:
                jet[48+4*a+b] = G(4 if 3 not in p else -4)
            columns.append(jet + [G(-int(i == r))*line[a][b] for i in range(21)])
        self.assertEqual(rank(columns), 85)
        self.assertEqual(rank(columns[:-1]), 84)

    def test_signed_moments(self):
        # Dilation in four dimensions in Four (2).
        def moment(n):
            return (4*2**4*Q(1, 2**(4+n))-1)/3
        self.assertEqual((moment(0), moment(2), moment(4)), (1, 0, Q(-1, 4)))
        for mu, nu in product(axes, repeat=2):
            for h, derivative in product((-3, 2), (1, 5)):
                self.assertEqual(int(mu == nu)*h*moment(0)+derivative*moment(2)/4,
                                 int(mu == nu)*h)
        eps = Q(1, 100)
        self.assertEqual(4-4+eps-1+7*eps/2, Q(-191, 200))
        self.assertLess(Q(-191, 200)+eps, -Q(4, 5))

    def test_six_readings(self):
        rng = Random(43)
        sites = range(3)
        colors = range(3)
        transport = [spin["adjoint"](spin["random_unit"](rng)) for _ in sites]
        profiles = [Q(1), Q(-2), Q(3)]
        for m in transport:
            self.assertEqual(spin["mul"](tr(m), m),
                             [[int(i == j) for j in colors] for i in colors])
        # An exact finite average on the proper signed permutations of color.
        frames = []
        for p, s in product(permutations(colors), product((-1, 1), repeat=3)):
            parity = (-1)**sum(p[i] > p[j] for i, j in combinations(colors, 2))
            if prod(s) == parity:
                frames.append((p, s))
        self.assertEqual(len(frames), 24)
        q = [variable(i+2) for i in axes]
        marks = wedge(variable(0), variable(1))
        data = [[[[Q(rng.randint(-7, 7)) for _ in colors] for _ in axes]
                 for _ in sites] for _ in range(2)]
        pair = {ij: Q(rng.randint(1, 7)) for ij in planes}
        base = sum(x*x for x in profiles)
        weight = Q(1, 5)**4
        shift = add(*(scale(wedge(q[i], q[j]), base*weight*x) for (i, j), x in pair.items()))
        rows = [[[sum(profiles[z]*mv(transport[z], data[l][z][i])[c] for z in sites)
                  for c in colors] for i in axes] for l in range(2)]

        def read(order, extra, number):
            acc = Counter()
            for p, s in frames:
                u = [add(*(scale(q[i], s[0]*rows[l][i][p[0]]) for i in axes)) for l in order]
                # Scale a^4 on the product of rows as a^2 on each.
                Z = exp(add(scale(wedge(variable(0), u[0]), Q(1, 25)),
                            scale(wedge(variable(1), u[1]), Q(1, 25)),
                            wedge(marks, add(extra, {0: number}))), full)
                acc.update(left(left(Z, 0), 1))
            return {m: x/len(frames) for m, x in acc.items() if m.bit_count() == 2 and x}

        measured = read([0, 1], shift, 9)
        self.assertEqual(len(measured), 6)
        self.assertEqual(measured, read([0, 1], shift, -14))
        self.assertEqual(scale(measured, -1), read([1, 0], scale(shift, -1), 9))
        for a, b in planes:
            form = (dot(rows[0][a], rows[1][b])-dot(rows[0][b], rows[1][a]))/3
            self.assertEqual(measured[(1 << (a+2)) | (1 << (b+2))],
                             weight*(base*pair[a, b]-form))
            self.assertNotEqual(form, 0)
            bump = wedge(q[a], q[b])
            changed = read([0, 1], add(shift, scale(bump, -weight*base)), 3)
            self.assertEqual(add(changed, scale(measured, -1)), scale(bump, -weight*base))

    def test_refinement_and_axial_signs(self):
        rng = Random(730)
        v = [[variable(3*i+c) for c in range(3)] for i in axes]
        rotations = [spin["adjoint"](spin["random_unit"](rng)) for _ in range(3)]
        weights = [Q(2, 5), Q(7, 10), Q(-1, 10)]
        self.assertEqual(sum(weights), 1)
        def transport(m, vec, sign):
            return [add(*(scale(u, sign*c) for u, c in zip(vec, r, strict=True))) for r in m]
        def metric(u, w):
            return add(*(wedge(x, y) for x, y in zip(u, w, strict=True)))
        for i, j in planes:
            coarse = metric(v[i], v[j])
            fine = add(*(scale(metric(transport(m, v[i], s), transport(m, v[j], s)), c)
                         for m, c, s in zip(rotations, weights, (1, -1, 1), strict=True)))
            self.assertEqual(coarse, fine)
            self.assertNotEqual(coarse, metric(transport(rotations[0], v[i], 1),
                                               transport(rotations[1], v[j], 1)))
        axial = [mm(mm(charge, g), five) for g in gamma]
        masses = [mm(charge, lin([(Q(1, 2), unit), (Q(s, 2), five)])) for s in (-1, 1)]
        directions = [[m[i][j] for i, j in planes] for m in axial+masses]
        self.assertEqual((rank(directions), rank(directions[:4])), (6, 4))
        for g, b in zip(gamma, axial, strict=True):
            moved = mm(mm(tr(back), negate(b)), back)
            self.assertEqual(moved, mm(mm(g, five), back))
            self.assertNotEqual(moved, mm(mm(tr(back), b), back))

    def transform(self, F, a):
        # F = log Z, quadratic source coefficient -a, sources 0,1 and fields 6,7.
        z, fields = [variable(i) for i in (0, 1)], [variable(i) for i in (6, 7)]
        derivative = [left(F, i) for i in (0, 1)]
        nonlin = [add(derivative[0], scale(z[1], a)), add(derivative[1], scale(z[0], -a))]
        sol = {0: {}, 1: {}}
        for _ in range(6):
            b, c = [sub(u, sol, full) for u in nonlin]
            sol = {0: scale(add(fields[1], scale(c, -1)), 1/a),
                   1: scale(add(b, scale(fields[0], -1)), 1/a)}
        self.assertEqual([sub(u, sol, full) for u in derivative], fields)
        value = add(sub(F, sol, full), *(scale(wedge(sol[i], fields[i]), -1) for i in (0, 1)))
        stationary = {6+i: sub(u, {0: {}, 1: {}}, full) for i, u in enumerate(derivative)}
        for i in (0, 1):
            self.assertEqual(left(value, i+6), sol[i])
            self.assertEqual(sub(sol[i], stationary, full), {})
        self.assertEqual(sub(value, stationary, full), sub(F, {0: {}, 1: {}}, full))
        return value, sol

    def test_exchange_and_stationary_restriction(self):
        a, b, d = (Q(24, j**7) for j in (2, 3, 4))
        det = a*d-b**2
        self.assertEqual(det, 24**2*(Q(1, 8**7)-Q(1, 9**7)))
        self.assertGreater(det, 0)
        self.assertGreater(b*b/a, 0)
        for c in (b, Q(-5, 7)):
            F = {3: -a, 9: -b, 6: c, 12: -d, 15: Q(13, 17)}
            self.assertEqual(log(exp(F, full), full), F)
            K, sol = self.transform(F, a)
            self.assertEqual((sol[0][4], sol[1][8]), (-c/a, -b/a))
            self.assertEqual(K[12], -d+b*c/a)
            self.assertEqual(K[12]-F[12], b*c/a)
            self.assertNotEqual(K[12], F[12])
            if c == b:
                self.assertEqual(K[12], -det/a)
                self.assertLess(K[12], 0)
            self.assertEqual(left(left(K, 3), 2), scale(left(left(K, 2), 3), -1))

    def test_mixed_correction_before_integration(self):
        # Two probe sources 0,1, marks 2,3, equation slots 4,5, fields 6,7.
        # The fibers have a common vacuum normalization but distinct quadratic readings.
        weights = Q(1, 3), Q(2, 3)
        a = sum(p*r for p, r in zip(weights, (2, 7), strict=True))
        for s, t in [(2, -3), (-4, 9), (8, 5)]:
            Fs = [{3: -Q(r), 9: -Q(i+2), 6: Q(3-i), 12: -Q(7), 15: Q(2),
                   17: Q(1+i), 34: Q(-2), 51: Q(4-i)} for i, r in enumerate((2, 7))]
            mixed = [{60: Q(s)}, {60: Q(t)}]
            def average(ps):
                return add(*(scale(p, w) for p, w in zip(ps, weights, strict=True)))
            zs = [exp(f, full) for f in Fs]
            Z = average(zs)
            raw = average([wedge(z, exp(l, full)) for z, l in zip(zs, mixed, strict=True)])
            removed = average([wedge(z, exp(l, full), exp(scale(l, -1), full))
                               for z, l in zip(zs, mixed, strict=True)])
            self.assertEqual(removed, Z)
            change = add(raw, scale(Z, -1))
            self.assertNotEqual(wedge(raw, exp(scale(average(mixed), -1), full)), Z)
            self.assertEqual(set(change), {60, 63})
            for i in (2, 3, 4, 5):
                self.assertEqual(sub(change, {i: {}}, full), {})
            K, inv = self.transform(log(Z, full), a)
            KR, inv_r = self.transform(log(raw, full), a)
            self.assertNotEqual(inv, inv_r)
            diff = add(KR, scale(K, -1))
            quotient = wedge(change, exp(scale(log(Z, full), -1), full))
            self.assertEqual(diff, sub(quotient, inv, full))
            self.assertNotEqual(diff, sub(change, inv, full))
            self.assertNotEqual(diff, scale(sub(quotient, inv, full), -1))
            norm_diff = add(diff, scale(sub(quotient, {0: {}, 1: {}}, full), -1))
            self.assertNotEqual(norm_diff, diff)
            self.assertEqual(set(norm_diff), {60 | 192})

    def test_surviving_pairs_and_multiplicities(self):
        # Arbitrary losses to numbers, identifications and repeated close factors.
        labels = range(6)
        pairs = [(1 << i) | (1 << j) for i, j in combinations(labels, 2)]
        repeated = pairs + pairs[::2] + [7, 7, 11, 35]
        checked = 0
        for remaining in range(64):
            for parts in ext["partitions"](remaining):
                checked += 1
                counts = Counter(ext["event"](pair, parts) for pair in pairs)
                all_counts = Counter(ext["event"](e, parts) for e in repeated)
                for i, j in combinations(range(len(parts)), 2):
                    crossed = (1 << i) | (1 << j)
                    self.assertEqual(counts[crossed], parts[i].bit_count()*parts[j].bit_count())
                    self.assertGreaterEqual(all_counts[crossed], counts[crossed])
                    self.assertGreater(counts[crossed], 0)
                for e in repeated:
                    active = e & ~remaining == 0 and not any(e & ~p == 0 for p in parts)
                    self.assertEqual(bool(ext["event"](e, parts)), active)
        self.assertEqual(checked, 877)
        self.assertEqual(ext["event"](7, (1, 2)), 0)
        self.assertEqual(ext["event"](7, (7, 8)), 0)
        self.assertEqual(ext["event"](7, (3, 4)), 3)

    def test_incident_derivatives(self):
        # Taylor jets at one point through second order, including repetitions.
        def jets(factors):
            out = [Q(1), Q(0), Q(0)]
            for v, d, e in factors:
                a, b, c = out
                out = [a*v, a*d+b*v, a*e+2*b*d+c*v]
            return out

        one, close, other = (1, 0, 0), (Q(1, 3), 2, -3), (Q(3, 7), -1, 2)
        far = (1-close[0], -close[1], -close[2])
        base = [(2, 3, 5), other]
        for n in range(1, 6):
            complete = jets([far]*n+base)
            incident = [Q(0)]*3
            for mask in range(1, 1 << n):
                correction = jets([close if mask & (1 << i) else one for i in range(n)]+base)
                for i in range(3):
                    incident[i] += (-1)**mask.bit_count()*correction[i]
            self.assertEqual(complete, [x+y for x, y in zip(jets(base), incident, strict=True)])
            self.assertNotEqual(complete[1], far[0]**n*jets(base)[1])
            self.assertEqual(jets([far]*n+[(0, 0, 0)]+base), [0, 0, 0])
        self.assertNotEqual(jets([far, far]+base), jets([far]+base))
        # The exact change of weight bound under two successive replacements.
        for dims in product((Q(3), Q(7, 2), Q(4), Q(9, 2)), repeat=3):
            for orders in product(range(3), repeat=2):
                inner = 4+sum(x-4 for x in dims[:2])-orders[0]
                outer = 4+(inner-4)+(dims[2]-4)-orders[1]
                self.assertEqual(outer+sum(orders), 4+sum(x-4 for x in dims))

    def test_unmodified_bosonic_contact(self):
        # Polarization covers every quadratic monomial in the six planes.
        for p, q in combinations_with_replacement(range(6), 2):
            coeff = [int(k == p)+int(k == q) for k in range(6)]
            field = [[sum(x*(int((i, j) == t)-int((j, i) == t))
                          for x, t in zip(coeff, planes, strict=True)) for j in axes] for i in axes]
            slash = lin(list(zip(coeff, curves, strict=True)))
            norm2 = sum(dot(r, r) for r in field)
            for nu in axes:
                fermion_shift = lin([(2, mm(mm(slash, gamma[nu]), slash))])
                stress = lin([(4*dot(field[nu], field[mu])-int(mu == nu)*norm2, gamma[mu])
                              for mu in axes])
                self.assertEqual(fermion_shift, stress)
                if p == q:
                    self.assertNotEqual(fermion_shift, negate(stress))

    def test_grassmann_velocity_and_derivative_order(self):
        # A fermion derivative and a link derivative with odd left velocity.
        theta = [variable(i) for i in axes]
        for i, j, k, l in permutations(axes):
            self.assertEqual(wedge(theta[i], theta[j]), scale(wedge(theta[j], theta[i]), -1))
            for mask in range(16):
                Y = {mask: Q(7, 3)}
                d = lambda x: left(x, k)
                self.assertEqual(scale(d(wedge(theta[i], Y)), -1), wedge(theta[i], d(Y)))
                self.assertEqual(left(left(Y, i), j), scale(left(left(Y, j), i), -1))
                self.assertEqual(left(wedge(theta[k], Y), k),
                                 add(Y, scale(wedge(theta[k], left(Y, k)), -1)))
                # Berezin integration by parts on a nonsingular or saturated top term.
                for p in ({0: 1}, {0: 1, 15: 1}, wedge(theta[k], theta[l])):
                    self.assertEqual(wedge(left(p, k), Y).get(15, 0),
                                     -wedge(p, left(Y, k)).get(15, 0))

    def test_weak_haar_product(self):
        # Restrict Haar translation to a circle orbit. The Borel coefficient is
        # the indicator of (0,pi). On e^(in x) the pairing with its derivative
        # is 1-(-1)^n. The factors i cancel in the ratios for nonzero modes.
        trap = 0
        for n, r in product(range(-8, 9), repeat=2):
            m = n+r
            if not m:
                continue
            jump = (-1 if m % 2 else 1)-1
            weak_whole = -Q(n, m)*jump
            ordinary = Q(r, m)*jump
            self.assertEqual(weak_whole, ordinary-jump)
            trap += weak_whole != ordinary
        self.assertGreater(trap, 0)

    def test_ward_support_and_sign(self):
        # Four-axis antiperiodic shifts. Check the orientation by summing by parts.
        sites = list(product(range(2), range(4), range(2), range(2)))
        sizes = (2, 4, 2, 2)
        def shift(v, x, mu, step, spin=True):
            y = list(x)
            wraps, y[mu] = divmod(y[mu]+step, sizes[mu])
            return (-1 if spin and wraps % 2 else 1)*v[tuple(y)]
        rng = Random(29)
        f = {x: Q(rng.randint(-5, 8)) for x in sites}
        S = {x: Q(rng.randint(-9, 6)) for x in sites}
        B = {x: Q(rng.randint(-3, 2)) for x in sites}
        velocity = {x: f[x]*S[x] for x in sites}
        g, a = Q(3, 5), Q(2, 17)
        for mu in axes:
            for x in sites:
                self.assertEqual(shift(f, x, mu, 1)*shift(S, x, mu, 1),
                                 shift(velocity, x, mu, 1, spin=False))
            def D(v, x, mu=mu):
                return (shift(v, x, mu, 1)-shift(v, x, mu, -1))/(2*a)
            current = sum(a*D(f, x)*S[x] for x in sites)
            variation = sum(f[x]*(a*D(S, x)+B[x]) for x in sites)/g
            defect = sum(f[x]*B[x] for x in sites)
            self.assertEqual(current, defect-g*variation)
            self.assertNotEqual(current, -defect-g*variation)
            self.assertNotEqual(current, defect+g*variation)
        # Central difference on a cubic, including the exact 1/6.
        for x in (-2, 0, 3):
            self.assertEqual(((x+a)**3-(x-a)**3)/(2*a)-3*x*x, a*a*Q(6, 6))

    def test_gauge_row_not_discarded(self):
        # A small coefficient need not suppress an unbounded gauge row.
        for n in (7, 101, 10**6):
            q, gauge, sharp, trace = 1+Q(1, n), Q(n), Q(7), Q(3)
            r = 1-Q(1, n*n)
            e = [n, -n, 1, 2, -3, q-1]
            ell = [n**2, -n**2, -1, 2, -3, 3]
            ratios = [Q(-2), Q(3), Q(-4), Q(5), Q(-2), 1-r]
            terms = [e[i]*gauge-ratios[i]*sharp-ell[i]*trace for i in range(6)]
            combined = sum(terms)-(q-1)*gauge
            self.assertEqual(combined-r*sharp, -sharp-trace)
            self.assertEqual(sum(terms)-combined, 1)
            self.assertNotEqual(sum(terms)-r*sharp, -sharp-trace)


if __name__ == "__main__":
    unittest.main(verbosity=2)
