#!/usr/bin/env python3
"""Finite coefficient and support checks for the dimension-four products on #305.

Li Botao, operator. OpenAI Codex GPT-6 /root, 27 December 2026 UTC.
No continuum estimate, spectral assertion or grade is checked by this program.
"""
from collections import Counter
from fractions import Fraction as Q
from functools import reduce
from hashlib import sha1
from itertools import combinations, permutations, product
from math import comb, factorial, prod
from operator import or_
from pathlib import Path
from random import Random
import re
import unittest


ROOT = Path(__file__).resolve().parent
PINS = {
    "overlap_dimension_four_applications_dec27.md": "b489b2071233e84bd24a85cc9af2ab35f85c9fd4",
    "overlap_dimension_four_applications_review_dec27.md": "c06fa713dbef02ddac24cf2d9c767c9a28874263",
    "overlap_dimension_four_batches_dec27.md": "ba74552ecbb592d43686ca57ebbec53f13af80ee",
    "overlap_dimension_four_batches_review_dec27.md": "2e5e0e159256a9305016268a06712c06a941155c",
    "overlap_dimension_four_calibration_dec27.md": "005e1429218d42647c56bf88729d238c50d185de",
    "overlap_dimension_four_calibration_review_dec27.md": "7058c3f9e7e11d5bc34239890439d5afcd67e92e",
    "overlap_dimension_four_comparison_dec27.md": "059e53b25251c0012c822f718b9d97aac76d3d14",
    "overlap_dimension_four_comparison_review_dec27.md": "e32acdffa37636b5147b789a3f2dac02fcf45357",
    "overlap_dimension_four_divergence_dec27.md": "71d640ee932dc2de52bf463b869c987f9352bda4",
    "overlap_dimension_four_divergence_review_dec27.md": "48b04c4d3cdcac8d9d66817fb20528065e7387bc",
    "overlap_dimension_four_equations_dec27.md": "e274999cd9f2af8bd57680f3514074f4d4e91ee5",
    "overlap_dimension_four_equations_review_dec27.md": "82daa6b3c1f4f572f99eb11612bcfd36e9c32bf0",
    "overlap_dimension_four_flow_dec27.md": "1aced2b0d770cb076a955e07a2a9d94aa9c2a93e",
    "overlap_dimension_four_flow_review_dec27.md": "421c1f5144a1dce1877dfd8ac3b5c5180a75f270",
    "overlap_dimension_four_grids_dec27.md": "cd6add3563fd637761cadf3a77022d4973799f95",
    "overlap_dimension_four_grids_review_dec27.md": "74286256d41480cf233cb28039943dab602e7f97",
    "overlap_dimension_four_groups_dec27.md": "e274a34ca30089e3c2e336a0411326d7452bdaed",
    "overlap_dimension_four_groups_review_dec27.md": "ac237d60b28f135ecf45292d030556ba7fb8472e",
    "overlap_dimension_four_higher_dec27.md": "b448f04f8c820d78d8810906af272f5c8cb17be9",
    "overlap_dimension_four_higher_review_dec27.md": "1ca9e6c93217428ec5f5a391f146a3ce67269b34",
    "overlap_dimension_four_inverse_dec27.md": "61e94acd67b5cf80edba0475679ed38182c2cc8e",
    "overlap_dimension_four_inverse_review_dec27.md": "8dfb7ccbe3380e515fa790071e8bd70754975413",
    "overlap_dimension_four_numbers_dec27.md": "8e8a8195463204d1f36d2e93d6d8deba526de73f",
    "overlap_dimension_four_numbers_review_dec27.md": "17c946a3df77c3aa08affa12bd3f2a64a24df28e",
    "overlap_dimension_four_packing_dec27.md": "b0c7ae6605ab2910323cfb94ea11509d58cb1a3a",
    "overlap_dimension_four_packing_review_dec27.md": "188b4e384385080012271544d2ce417331a5ecec",
    "overlap_dimension_four_planes_dec27.md": "979fba2686e3c288d1874050027cc99cd451dcd0",
    "overlap_dimension_four_planes_review_dec27.md": "837c85e57ce96b3a44f58e31822297ae93f943c2",
    "overlap_dimension_four_sectors_dec27.md": "70ea52c6917bcfa1e91eb9951500127561852a50",
    "overlap_dimension_four_sectors_review_dec27.md": "a9dbf3599cf361f1d5583ba4bc36fa7628ee7580",
    "overlap_dimension_four_separation_dec27.md": "cacbe29b11589ba46b46b6a466c998cac785a9ef",
    "overlap_dimension_four_separation_review_dec27.md": "423f4cf580f6735ddc627dbfd074d595f7ff3283",
    "overlap_dimension_four_stability_dec27.md": "53ca13eca07363abcf7cf8c168a544aa1d5a3b15",
    "overlap_dimension_four_stability_review_dec27.md": "c373d04ff4eb2ee50860f641219579dc17e7d816",
    "overlap_dimension_four_stencils_dec27.md": "8b1d81a1c0ab3a65a4de21e7a34e29d429e23149",
    "overlap_dimension_four_stencils_review_dec27.md": "b29af54e626d79729e352241d1cac5559433314b",
    "overlap_dimension_four_stress_dec27.md": "394760428ddbeb1081768dadd0f44ae3843ed453",
    "overlap_dimension_four_stress_review_dec27.md": "8aa054d71422ec875e1cdcd474154aed86557918",
    "overlap_dimension_four_tuning_dec27.md": "1b545525fcc98ddd1f6e21da4fd9fce570d5c25b",
    "overlap_dimension_four_tuning_review_dec27.md": "1b6a6621a96769a4bdecaec1f67bc740695e0aed",
    "overlap_dimension_four_unequal_dec27.md": "92cfda36cfd3a8d442f6fa89b96aa5e70f46613b",
    "overlap_dimension_four_unequal_review_dec27.md": "3940b4a09770f76d0b4a083788e2e74e09889db1",
    "overlap_dimension_four_volume_dec27.md": "3c92ee439af322716b14d5bf81bbfe63c4451c87",
    "overlap_dimension_four_volume_review_dec27.md": "a57675e5fedea0a7f205e901672228789608f00a",
}

# Executed on 55e81f64ea134121184072f965d4b108e409535e. Here check the bytes only.
INPUTS = {
    "check_overlap_antiperiodic_dec25.py": "c8803e8c092a853e9a21ca2391c062212228b1a4",
    "check_overlap_antiperiodic_ward_dec25.py": "5b1ac53116719aa2ea439755fc59a7a0ccad4915",
    "check_overlap_ap_ward_dec25.py": "1737bf2b58b15876bce72acdba0c0238a31e5e02",
    "check_overlap_charge_limits_dec26.py": "9ed5096b6a6d624a6227dbee4fa21b3310f534f1",
    "check_overlap_clover_dec23.py": "7f141971992d59d6d46dd20001a6d0ac47ec5859",
    "check_overlap_current_comparison_dec26.py": "7f1a74a6400ffa176dea36be5ae57026833c6d38",
    "check_overlap_diagonal_density_dec26.py": "6bd707868fcaac215ac8fd51e842d97cf4b8a22b",
    "check_overlap_division_joint_dec24.py": "d9525d79bc85854790d5aa6f262e0741f2542574",
    "check_overlap_energy_bounds_dec25.py": "eda08f741474bcd5afa5255441c7e9bf123285fb",
    "check_overlap_forward_cone_dec26.py": "4377c8aba6b0bf5f65904aa55f74778d73c84b96",
    "check_overlap_full_action_dec26.py": "f5cb0ce1b19e16584200b835afeeafb0175ecb51",
    "check_overlap_joint_covariance_cross_family_review_dec27.py": "0010c39e097f37f4026c797fc0cce61c0a053428",
    "check_overlap_joint_covariance_dec27.py": "ff9efe571cd948307209bc835b7b555e8ed39e08",
    "check_overlap_joint_schedule_dec26.py": "5227b80569c55122c7cd6165b709f4c02eb71cb0",
    "check_overlap_joint_ward_dec26.py": "838f9c23be386947580fc330b215ae78925fad38",
    "check_overlap_microscopic_marks_dec26.py": "04f1a27ec11cecd99e46f902e0acb86c1ab9c626",
    "check_overlap_norm_charges_dec26.py": "1a22e4103af95a8e83bdfac8ef62021fa3849283",
    "check_overlap_order_dec26.py": "d77a3f1340be6ef05d76de9fd04e2672ea5ad782",
    "check_overlap_physical_current_dec26.py": "45cc4afc6cbd3790f354f512cde9a4091d1b2f4a",
    "check_overlap_radial_dec23.py": "633a1fbf95e806e68c2292cd7a08edb82b5cc09f",
    "check_overlap_rotations_dec26.py": "973e8653962e46d7d90b7e3b568e8326f1456dc9",
    "check_overlap_running_witness_dec25.py": "9b8d9b460e007837e263a89be8dbdadf8cc632dc",
    "check_overlap_schedule_dec26.py": "622ade08b9a5405a1f8c9ebf5dc216ad551d5d27",
    "check_overlap_schedule_field_equations_dec26.py": "181a9a0ac0cf4287cc869d7ac43f43e6f510dd14",
    "check_overlap_schedule_generation_dec26.py": "474d50924866cfcbecd01d72961a24d4e23261e9",
    "check_overlap_schedule_older_fields_dec26.py": "68f7226524d61a2c2e3ec2e79441e18e8c3f41a7",
    "check_overlap_schedule_operators_dec26.py": "563fae4be01888b2a5a51127b91016e2680bbc0e",
    "check_overlap_schedule_pair_contact_dec27.py": "f5ccbdae52fc604420fbae1e96a955798446419b",
    "check_overlap_schedule_reconstruction_dec27.py": "0c6e119682518206b2010a58008ef8d3b138820e",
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
    "check_overlap_coincident_marks_dec26.py": "7b16de10f3a0e02c45f50ede8056226d012e404b",
    "check_overlap_coinciding_ward_dec25.py": "677cf2778f76c1a24f72579bbf73633a2ebf857e",
    "check_overlap_current_contacts_cross_family_review_dec26.py": "7f6c3a68bd19586957eebdd45200f5cf2c5e58fd",
    "check_overlap_current_contacts_dec26.py": "77668d2fc0d20de09f185238dfedf327be0d7ed1",
    "check_overlap_joint_stress_dec27.py": "9dba10684db9691d54f246d9142298a90094bb25",
    "check_overlap_schedule_null_operators_dec26.py": "50c2814e1ace45d3d71e2d704d7c68df0b4bce1b",
    "check_overlap_schedule_regulator_parts_dec27.py": "aa84d5df16dee250be71c655c6fa58f3d35c08f7",
    "check_overlap_ward_numbers_dec26.py": "82ae13a7e521ce9ca34fec4b87de5ffbbdc65f8a",
    "check_overlap_schedule_breaking_dec26.py": "d123031627cc6994050cd91dca9c8aba58a9a757",
    "check_overlap_schedule_coinciding_words_dec26.py": "ebae936a6beeab114ed6e3aeec07c57829e421be",
    "check_overlap_field_equations_dec26.py": "41354fb9aa336261430e9f06384bc1c321e2faed",
}


def blob(path):
    body = path.read_bytes()
    return sha1(b"blob %d\0" % len(body) + body).hexdigest()


def subsets(mask):
    """Nonempty subsets of a bit mask."""
    part = mask
    while part:
        yield part
        part = (part - 1) & mask


def bits(mask):
    while mask:
        bit = mask & -mask
        yield bit.bit_length() - 1
        mask -= bit


def union(sets):
    return reduce(or_, sets, 0)


def partitions(mask):
    if not mask:
        yield ()
        return
    root = mask & -mask
    for block in subsets(mask):
        if block & root:
            for rest in partitions(mask ^ block):
                yield (block,) + rest


def components(mask, bonds):
    """Transitive closure, allowing a bond to meet more than two positions."""
    answer = []
    while mask:
        current = mask & -mask
        while True:
            extended = current | union(edge for edge in bonds if edge & current)
            if current == extended:
                break
            current = extended
        assert current & mask == current
        answer.append(current)
        mask ^= current
    return tuple(answer)


def shuffle(left, right):
    if left & right:
        return 0
    return (-1) ** sum((right & ((1 << i) - 1)).bit_count() for i in bits(left))


def add(*args):
    out = Counter()
    for a in args:
        out.update(a)
    return {k: v for k, v in out.items() if v}


def scale(a, c):
    return {k: v*c for k, v in a.items() if v*c}


def multiply(a, b, odd=0):
    out = Counter()
    for i, x in a.items():
        for j, y in b.items():
            if not i & j:
                out[i | j] += x*y*shuffle(i & odd, j & odd)
    return {k: v for k, v in out.items() if v}


def exponential(a, odd=0):
    assert 0 not in a
    out = term = {0: Q(1)}
    degree = 0
    while term:
        degree += 1
        term = scale(multiply(term, a, odd), Q(1, degree))
        out = add(out, term)
    return out


def logarithm(a, odd=0):
    assert a[0] == 1
    delta = {i: x for i, x in a.items() if i}
    out = {}
    term = delta
    degree = 1
    while term:
        out = add(out, scale(term, Q((-1)**(degree-1), degree)))
        term = multiply(term, delta, odd)
        degree += 1
    return out


def substitute(a, maps, odd=0):
    """Evaluate ordered multilinear monomials. Multiplication requires square-zero images."""
    out = {}
    for initial, coeff in a.items():
        term = {0: coeff}
        for i in bits(initial):
            term = multiply(term, maps.get(i, {1 << i: 1}), odd)
        out = add(out, term)
    return out


def solve(matrix, vector):
    rows = [[Q(x) for x in row]+[Q(v)] for row, v in zip(matrix, vector, strict=True)]
    for i in range(len(rows)):
        pivot = next(j for j in range(i, len(rows)) if rows[j][i])
        rows[pivot], rows[i] = rows[i], rows[pivot]
        rows[i] = [x/rows[i][i] for x in rows[i]]
        for j in range(len(rows)):
            if i != j:
                rows[j] = [x-rows[j][i]*y for x, y in zip(rows[j], rows[i], strict=True)]
    return tuple(row[-1] for row in rows)


def apply_matrix(matrix, vector):
    return tuple(sum(x*y for x, y in zip(row, vector, strict=True)) for row in matrix)


def combine(x, y, factor=1):
    return tuple(a + factor*b for a, b in zip(x, y, strict=True))


def dotweights(a, b, height):
    """Weighted norm with union multiplication for commuting idempotents."""
    total = Counter()
    for i, x in a.items():
        for j, y in b.items():
            total[i | j] += x*y
    return sum(abs(x)*height**i.bit_count() for i, x in total.items())


def mobius(values):
    """Coefficient of every square-free term of a function on a Boolean cube."""
    return {mask: sum((-1)**((mask ^ subset).bit_count()) * values[subset]
                      for subset in (0, *subsets(mask))) for mask in range(len(values))}


def switch_norm(a, height):
    return sum(abs(x)*height**mask.bit_count() for mask, x in a.items())


def event(event_labels, positions):
    """Position indices meeting the surviving event, with their original tags."""
    if event_labels & ~union(positions):
        return 0
    hit = sum(1 << i for i, tag in enumerate(positions) if tag & event_labels)
    return hit if hit.bit_count() >= 2 else 0


def interval_cluster(vertices, edges):
    groups = [{x} for x in vertices]
    for edge in edges:
        incident = [g for g in groups if any(x in edge for x in g)]
        if incident:
            groups = [g for g in groups if g not in incident]+[set.union(*incident)]
    return {frozenset(g) for g in groups}


def raw_packing(flags, records):
    # Each record is (required good, enlarged, original packing support,
    # assigned, negative tests).  A numerical record has only the second.
    cover = assigned = 0
    for good, _, pack, yes, no in records:
        if (good | no) & flags or pack & cover or yes & ~flags:
            return False
        cover |= pack
        assigned |= yes
    return assigned == flags


def restored_packing(flags, records, edges, *, exclusions=True, negative=True):
    """Perform the regular split, then reassemble the enlarged packing clusters."""
    waiting = []
    for component in components((1 << len(records))-1, edges):
        block = [records[i] for i in bits(component)]
        good, enlarged, pack, _, _ = map(union, zip(*block, strict=True))
        if not pack and not good:
            continue
        if not pack and not flags & enlarged:  # chi_X
            continue
        waiting.append((enlarged, block))      # original packing or chi_R-chi_X
    intersections = [(1 << i) | (1 << j) for i, j in combinations(range(len(waiting)), 2)
                     if waiting[i][0] & waiting[j][0]]
    outer = all_assigned = 0
    for c in components((1 << len(waiting))-1, intersections):
        support = union(waiting[i][0] for i in bits(c))
        local = [r for i in bits(c) for r in waiting[i][1]]
        assigned = union(r[3] for r in local)
        if not assigned or (support & flags) != assigned or support & outer:
            return False
        packing = 0
        for good, _, pack, yes, no in local:
            if (negative and assigned & no) or assigned & good:
                return False
            if (exclusions and pack & packing) or yes & ~assigned:
                return False
            packing |= pack
        outer |= support
        all_assigned |= assigned
    return flags == all_assigned


class Products(unittest.TestCase):
    def test_pins(self):
        self.assertEqual(len(INPUTS), 50)
        for name, expected in INPUTS.items():
            self.assertEqual(blob(ROOT/name), expected, name)
        self.assertEqual(len(PINS), 44)
        for name in PINS:
            if "_review_" not in name:
                self.assertIn(name.replace("_dec27.md", "_review_dec27.md"), PINS)
        links = Counter()
        for name, expected in PINS.items():
            self.assertEqual(blob(ROOT/name), expected, name)
            doc = (ROOT/name).read_text(encoding="utf-8")
            self.assertIn("693327be07b624cd7c98344da10f6c6bab533fbb", doc)
            kind = "review" if "_review_" in name else "proof"
            if kind == "review":
                self.assertIn(PINS[name.replace("_review_", "_")], doc)
                self.assertRegex(doc, r"/root/(?:folded_review|heat_audit)")
                self.assertIn("ACCEPT", doc.upper())
            for filename in re.findall(r"\]\(([^):]+\.(?:md|py))\)", doc):
                self.assertIn(blob(ROOT/filename), doc, (name, filename))
                links[kind] += 1
            if kind == "proof":
                items = re.findall(r"^\* \[.*?\]\(([^)]+\.md)\)\s+\*\*([0-9a-f]{40})\*\*\.",
                                   doc, re.M)
                self.assertEqual(len(items), len(re.findall(r"^\* \[", doc, re.M)))
                for filename, digest in items:
                    self.assertEqual(blob(ROOT/filename), digest, (name, filename))
        self.assertEqual(dict(links), {'proof': 326, 'review': 395})

    def test_stencils_and_probe_spaces(self):
        planes = list(combinations(range(4), 2))
        curvatures = {tuple(sorted((x, y))) for x, y in product(planes, repeat=2)}
        oriented = set(product(range(4), repeat=3))
        first = {(j, mu, i): -1 for i, mu, j in oriented}
        self.assertEqual((len(curvatures), len(oriented)), (21, 64))
        self.assertEqual(set(first), oriented)
        self.assertEqual(sum(first.values()), -64)
        even = 6 + 6*4 + len(curvatures) + len(oriented)
        odd = 24 + 24*4 + 196
        self.assertEqual((even, even-40, odd, odd-136), (115, 75, 316, 180))
        for m in range(1, 14):
            # Count ordered powers by recurrence, including the zero jet.
            powers = [1]+[0]*4
            for _ in range(4*(m-1)):
                for k in range(1, 5):
                    powers[k] += powers[k-1]
            self.assertEqual(sum(powers), comb(4*m, 4))
            rows = 75 + 6*powers[1] + sum(powers)
            if m in (2, 3):
                self.assertEqual(rows, {2: 169, 3: 618}[m])
                self.assertEqual(180+24*powers[1], {2: 276, 3: 372}[m])

    def test_contact_weights(self):
        # Twice dimensions.  Use the integer parity filtration, including numbers.
        possible = {}
        for j, b in product(range(13), range(8)):
            if j+b == 0:
                continue
            top = 8-j-2*b
            self.assertEqual(top, 7*j+6*b-8*(j+b-1))
            allowed = [(w, k) for w in (6, 7, 8) for k in range(4)
                       if w % 2 == j % 2 and w+2*k <= top]
            if allowed:
                possible[j, b] = allowed
            numbers = [k for k in range(7) if not j % 2 and 2*k <= top]
            self.assertEqual(bool(numbers), not j % 2 and j+2*b <= 8)
            if (j, b) == (6, 0):
                self.assertEqual(numbers, [0, 1])
        self.assertEqual(possible, {(0, 1): [(6, 0)], (1, 0): [(7, 0)],
                                    (2, 0): [(6, 0)]})
        for n in range(2, 9):
            for delta in product((6, 7, 8, 9), repeat=n):
                if delta.count(9) > 1:
                    continue
                top = 8+sum(d-8 for d in delta)
                self.assertLessEqual(top, 9)
                self.assertEqual(top % 2, sum(d % 2 for d in delta) % 2)
                if top >= 8:
                    self.assertTrue(top == 8 or (top == 9 and delta.count(9) == 1))

    def test_composed_weights(self):
        rng = Random(391)
        for _ in range(800):
            n = rng.randrange(2, 8)
            partition = rng.choice(list(partitions((1 << n)-1)))
            dims = [rng.choice((6, 7, 8, 9, 10, 12)) for _ in range(n)]
            tops = [8+sum(dims[i]-8 for i in bits(b)) for b in partition]
            orders = [rng.randrange(max(1, t//2+1)) for t in tops]
            outs = [t-2*k-2*rng.randrange(3) for t, k in zip(tops, orders, strict=True)]
            original = 8+sum(d-8 for d in dims)
            self.assertEqual(8+sum(t-8 for t in tops), original)
            self.assertLessEqual(8+sum(t-8 for t in outs)+2*sum(orders), original)
            self.assertEqual(sum(t-8 for t in tops),
                             sum((w-8)+(t-w-2*k)+2*k
                                 for t, w, k in zip(tops, outs, orders, strict=True)))

    def test_source_order_and_restriction(self):
        for n in range(2, 7):
            full = (1 << n)-1
            for blocks in partitions(full):
                for odd in range(full+1):
                    seq = [i for b in blocks for i in bits(b & odd)]
                    expected = (-1)**sum(i > j for i, j in combinations(seq, 2))
                    result = {0: 1}
                    for b in blocks:
                        result = multiply(result, {b: 1}, odd)
                    self.assertEqual(result, {full: expected})
                    reflected = [i for b in reversed(blocks) for i in reversed(list(bits(b & odd)))]
                    self.assertEqual((-1)**sum(i > j for i, j in combinations(reflected, 2)),
                                     expected*(-1)**comb(odd.bit_count(), 2))
        self.assertEqual(multiply({2: 1}, {1: 1}, 3), {3: -1})
        self.assertEqual(multiply({1: 1}, {1: 1}, 3), {})

    def test_low_substitution_and_numbers(self):
        # Positions 0,1,2,3 odd and 4,5 bilinear, two disjoint odd pairs.
        odd = 15
        degree = {16: Q(2), 32: Q(-4), 48: Q(6), 3: Q(7), 12: Q(1, 3)}
        z = exponential(degree, odd)
        self.assertEqual(logarithm(z, odd), degree)
        for a, b in product((-3, 2, 5), (-4, 1, 8)):
            maps = {4: {16: 1, 3: -a}, 5: {32: 1, 12: -b}}
            inverse = {4: {16: 1, 3: a}, 5: {32: 1, 12: b}}
            self.assertEqual(substitute(substitute(z, maps, odd), inverse, odd), z)
            exponent = substitute(degree, maps, odd)
            self.assertEqual(exponent[3], 7-2*a)
            self.assertEqual(exponent[15], 6*a*b)
            # Keep only the actual odd inputs for an algebra substitution.
            # A sum of two disjoint even monomials need not be square-zero.
            active = {4: {3: -a}, 5: {12: -b}}
            self.assertEqual(exponential(substitute(degree, active, odd), odd),
                             substitute(z, active, odd))
            self.assertNotEqual(exponential(exponent, odd), substitute(z, maps, odd))
            for sub in subsets(63):
                restrict = lambda d: {i: x for i, x in d.items() if not i & ~sub}
                self.assertEqual(restrict(exponential(exponent, odd)),
                                 exponential(restrict(exponent), odd))

    def test_compensated_flow(self):
        # W=(exp(a)-1)y+y^2 exp(2a)+mean*a, so (d_a-y d_y)W=mean+y.
        # Compensation is integrated on the moving argument after shifting a by -x.
        one = {0: 1}
        a, y, x = ({1 << i: Q(i+1, 2) for i in r}
                   for r in (range(2), range(2, 4), range(4, 7)))

        def value(a, y, mean):
            return add(multiply(add(exponential(a), scale(one, -1)), y),
                       multiply(multiply(y, y), exponential(scale(a, 2))), scale(a, mean))

        for mean in (0, Q(7, 3)):
            y1 = multiply(exponential(x), y)
            old = value(a, y, mean)
            after = value(add(a, scale(x, -1)), y1, mean)
            scalar = add(scale(x, mean), y1, scale(y, -1))
            self.assertEqual(old, add(after, scalar))
            self.assertEqual(exponential(old), multiply(exponential(after), exponential(scalar)))
            self.assertNotEqual(old, add(after, scale(scalar, -1)))
            self.assertNotEqual(old, add(after, scale(x, mean), multiply(x, y)))
            self.assertNotEqual(old, add(value(add(a, scale(x, -1)), y, mean), scalar))
            if mean:
                self.assertNotEqual(old, add(after, y1, scale(y, -1)))

    def test_finite_calibration(self):
        # A compensating change must reach the numerical exponent too.
        matrix = tuple(tuple((i+1)**j for j in range(6)) for i in range(6))
        old = (2, -1, 0, 7, 3, -5)
        error = (1, 0, 3, -1, -1, -2)
        for m in (2, 5, 11, 17):
            delta = tuple(Q(e, m) for e in error)
            target = combine(apply_matrix(matrix, old), apply_matrix(matrix, delta))
            self.assertEqual(solve(matrix, target), combine(old, delta))
            # A bare coefficient m^8 canceling against its number.
            strength = Q(m**8)
            raw, number = {1: strength}, {1: -strength}
            shift = {0: {1: 1, 6: Q(1, m)}}
            projected = substitute(raw, shift)
            self.assertEqual(add(projected, substitute(number, shift)), {})
            self.assertEqual(add(projected, number), {6: m**7})

    def test_lift_and_difference(self):
        # Matrix on the lifted coordinates includes the sum over L^4 children.
        # First two components read the lift.  The third is the complement.
        ratios = (3, 5, 9, 7, 11, 13)
        matrices = [((L**4, L), (1, 2*L**4)) for L in ratios]
        top = (Q(2), Q(-3), Q(7, 5))
        force = [(Q(j-2), Q(3-j), Q(j+1, 4)) for j in range(len(ratios))]

        def step(j, vector):
            x, y = apply_matrix(matrices[j], vector[:2])
            z = vector[2]
            return (x+z, y-(j+2)*z, z/ratios[j])

        for depth in range(1, len(ratios)+1):
            z = [None]*depth+[top[:2]]
            remainder = [None]*depth+[top[2]]
            for j in reversed(range(depth)):
                v = combine(step(j, (0, 0, remainder[j+1])), force[j])
                z[j], remainder[j] = v[:2], v[2]
            lifted = [(Q(0), Q(0))]
            for j in range(depth):
                lifted.append(solve(matrices[j], combine(lifted[j], z[j], -1)))

            def propagate(correction):
                vector = combine(top, correction+(Q(0),))
                chain = [vector]
                for j in reversed(range(depth)):
                    vector = combine(step(j, vector), force[j])
                    chain.insert(0, vector)
                return chain
            ok = propagate(combine(lifted[-1], z[-1], -1))
            self.assertEqual(ok, [v+(r,) for v, r in zip(lifted, remainder, strict=True)])
            self.assertNotEqual(propagate(lifted[-1])[0][:2], (0, 0))
            self.assertNotEqual(propagate(combine(lifted[-1], z[-1]))[0][:2], (0, 0))
        v = (Q(3), Q(2))
        self.assertNotEqual(solve(matrices[0], solve(matrices[1], v)),
                            solve(matrices[1], solve(matrices[0], v)))

    def test_regular_split_and_flags(self):
        # Four sites, two regular supports and a scalar position.  Optional
        # marked and unmarked packing records include original negative tests.
        choices = [(0, 0, 0, 0, 0)]
        for a in (1, 2, 4, 8):
            for b in (1, 2, 4, 8):
                if a != b:
                    choices.append((0, a | b, a | b, a, b))
        regular = [(1, 3, 0, 0, 0), (8, 12, 0, 0, 0), (0, 6, 0, 0, 0)]
        counts = Counter()
        for marked, unmarked in product(choices, repeat=2):
            records = regular+[marked, unmarked]
            for flags in range(16):
                expected = raw_packing(flags, records)
                for edges in ([], [3], [5, 6], [7], [9, 6] if marked[2] else [6]):
                    self.assertEqual(restored_packing(flags, records, edges), expected)
                    counts[expected] += 1
                    if expected and unmarked[2] and flags & regular[0][1]:
                        counts["supplied"] += 1
        self.assertTrue(all(counts[k] for k in (True, False, "supplied")))
        # Without the original exclusion an overlap on a good site would pass.
        overlap = [(0, 3, 3, 1, 2), (0, 6, 6, 4, 2)]
        self.assertFalse(restored_packing(5, overlap, []))
        self.assertTrue(restored_packing(5, overlap, [], exclusions=False))
        # A second record supplies a flag forbidden by the first enlarged record.
        forbidden = [(0, 3, 1, 1, 2), (0, 2, 2, 2, 0)]
        self.assertFalse(restored_packing(3, forbidden, []))
        self.assertTrue(restored_packing(3, forbidden, [], negative=False))
        # Apparent extra exclusion on a regular enlargement would lose this term.
        supplied = [(1, 3, 0, 0, 0), (0, 2, 2, 2, 0)]
        self.assertTrue(restored_packing(2, supplied, []))
        self.assertFalse(restored_packing(2, supplied[:1], []))

    def test_event_components_and_tags(self):
        # A missing endpoint deletes an event. An internal event has no
        # surviving crossing. Test independently of the composition law.
        self.assertEqual(event(3, (3, 4)), 0)
        self.assertEqual(event(7, (1, 2)), 0)
        for blocks in partitions(31):
            owners = {j: i for i, block in enumerate(blocks) for j in bits(block)}
            for e in range(1, 32):
                incident = {owners[j] for j in bits(e)}
                expected = sum(2**i for i in incident) if len(incident) > 1 else 0
                self.assertEqual(event(e, blocks), expected)
        rng = Random(472)
        for n in range(2, 8):
            mask = (1 << n)-1
            for blocks in partitions(mask):
                m = len(blocks)
                vertices = (1 << m)-1
                events = [rng.randrange(1, mask+1) for _ in range(9)]
                merged = rng.choice(list(partitions(vertices)))
                tags = tuple(union(blocks[i] for i in bits(g)) for g in merged)
                for e in events:
                    self.assertEqual(event(e, tags), event(event(e, blocks), merged))
                bonds = [event(e, blocks) for e in events]
                actual = {frozenset(bits(c)) for c in components(vertices, bonds)}
                direct = interval_cluster(range(m), [list(bits(b)) for b in bonds])
                self.assertEqual(actual, direct)
                pairs = Counter(event((1 << i) | (1 << j), blocks)
                                for i, j in combinations(range(n), 2))
                for i, j in combinations(range(m), 2):
                    self.assertEqual(pairs[(1 << i) | (1 << j)],
                                     blocks[i].bit_count()*blocks[j].bit_count())
                for i, b in enumerate(blocks):
                    shortened = blocks[:i]+blocks[i+1:]
                    self.assertTrue(all(not event(e, shortened) for e in events if e & b))
        self.assertEqual(prod(Q(1, 2) for e in (5, 6) if event(e, (3, 4))), Q(1, 4))
        self.assertEqual(prod(Q(1, 2) for e in (5, 6) if event(e, (1, 4))), Q(1, 2))

    def test_grid_average_and_alias(self):
        # Exact cyclic phase group.  Reduce integral powers by residues, no floating FFT.
        # A complete sum is zero unless the nonconstant orbit has length one.
        for n in (9, 27, 45, 81):
            for width in range(1, n+1):
                if n % width:
                    continue
                grid = tuple(range(0, n, n//width))
                translated = Counter((x+offset) % n for x in grid for offset in range(n))
                self.assertEqual(translated, Counter({x: width for x in range(n)}))
                for k in range(-2*n, 2*n+1):
                    phases = Counter((k*x) % n for x in grid)
                    self.assertEqual(len(set(phases.values())), 1)
                    coarse = phases[0] if len(phases) == 1 else 0
                    fine = Q(width, n)*n if k % n == 0 else 0
                    self.assertEqual(coarse-fine, width if k % width == 0 and k % n else 0)
        # Multiplication by the local piece and translation averaging do not commute.
        values, piece = [3, 0, 2, 1, 0, 1], [1, 0, 0, 0, 0, 0]
        first = [Q(sum(values), 6)*p for p in piece]
        last = [Q(sum(v*p for v, p in zip(values, piece, strict=True)), 6)]*6
        self.assertNotEqual(first, last)

    def test_incremental_numerical_grid(self):
        rng = Random(8583)

        def avg(v):
            return (Q(sum(v), len(v)),)*len(v)

        def total(v):
            return tuple(map(sum, zip(*v, strict=True))) if v else (0,)*7

        for top in range(1, 13):
            full, local = ([tuple(rng.randrange(-9, 10) for _ in range(7))
                            for _ in range(top+1)] for _ in range(2))
            for s in range(top+1):
                raw = combine(total(full[s:]), avg(total(local)), -1)
                remainder = combine(total(full[s:]), total(local[s:]), -1)
                aliases = combine(total(local[s:]), avg(total(local[s:])), -1)
                self.assertEqual(raw, combine(combine(remainder, aliases),
                                              avg(total(local[:s])), -1))
            old = tuple(range(7))
            change = combine(total(full), avg(total(local)), -1)
            correct = combine(old, change)
            self.assertNotEqual(correct, combine(correct, avg(old), -1))
            self.assertEqual(combine(old, (0,)*7), old)

    def test_switch_algebra(self):
        rng = Random(2607)
        for m in range(1, 7):
            a, b = ([rng.randrange(-8, 9) for _ in range(1 << m)] for _ in range(2))
            c = [x*y for x, y in zip(a, b, strict=True)]
            ma, mb, mc = map(mobius, (a, b, c))
            for mask in range(1 << m):
                self.assertEqual(sum(mc[i] for i in (0, *subsets(mask))), c[mask])
                self.assertEqual(mc[mask], sum(x*y for i, x in ma.items()
                                                for j, y in mb.items() if i | j == mask))
            self.assertLessEqual(switch_norm(ma, 1), 3**m*max(map(abs, a)))
            for k in (1, 3, 5, 11):
                self.assertEqual(dotweights(ma, mb, k), switch_norm(mc, k))
                self.assertLessEqual(dotweights(ma, mb, k), switch_norm(ma, k)*switch_norm(mb, k))
        self.assertEqual(dotweights({1: 1}, {1: 1}, 7), 7)
        self.assertNotEqual(dotweights({1: 1}, {1: 1}, 7), 49)
        self.assertGreater(dotweights({1: 1}, {1: 1}, Q(1, 2)), Q(1, 4))

    def test_unequal_levels_and_ties(self):
        # All schedules here are eighth powers, so the gain is rational.
        sizes = [1, 3, 15, 45, 315, 945, 10395]
        early = 1
        for t in range(early, len(sizes)):
            for q in range(early, t+1):
                for s in range(q+1):
                    weight = Q(sizes[t], sizes[max(s, early)])
                    old = Q(sizes[s], sizes[t])
                    segment = Q(sizes[s], sizes[q])
                    changed = Q(sizes[q], sizes[t])
                    self.assertLessEqual(weight*old, 1)
                    self.assertEqual(segment*changed, old)
                    if s < q:
                        ratio = Q(sizes[s+1], sizes[s])
                        self.assertEqual(Q(sizes[s+1], sizes[q])*changed, ratio*old)
                    for l in range(s, t+1):
                        step = Q(sizes[l], sizes[s])
                        self.assertLessEqual(weight/Q(sizes[t], sizes[max(l, early)]), step)
                        for m in (2, 3, 7):
                            self.assertLessEqual(step**(32+m)*sizes[s]**m, step**32*sizes[l]**m)
        for levels in product(range(1, 5), repeat=4):
            base = tuple(sorted(range(4), key=lambda i: -levels[i]))
            for order in permutations(range(4)):
                current = base
                for j in order:
                    current = tuple(i for i in current if i != j)
                    self.assertEqual(current, tuple(i for i in base if i in current))
                self.assertEqual(current, ())

    def test_mask_derivative_and_ward_sign(self):
        # On one transition slice P=x(1-x), phi=x^k.
        for x in (Q(1, 7), Q(1, 3), Q(2, 5)):
            for k in range(1, 9):
                p, dp = x*(1-x), 1-2*x
                lhs = p*k*x**(k-1)
                differentiated = (k+1)*x**k-(k+2)*x**(k+1)
                self.assertEqual(lhs, differentiated-dp*x**k)
                self.assertNotEqual(lhs, differentiated)
                self.assertNotEqual(lhs, differentiated+dp*x**k)
                # Two crossing original labels give P^2, including the factor 2.
                both = (k+2)*x**(k+1)-2*(k+3)*x**(k+2)+(k+4)*x**(k+3)
                self.assertEqual(both, p*lhs+2*p*dp*x**k)
                self.assertNotEqual(both, p*lhs+p*dp*x**k)

    def test_variation_in_a_nonlinear_step(self):
        # Divide residual by the small parameter and compare to the ordered telescope.
        for n in range(2, 7):
            old = tuple(Q(i+2, i+1) for i in range(n))
            new = tuple(Q(2*i-3, i+1) for i in range(n))
            for w in (Q(1), Q(1, 31), Q(1, 729)):
                for r in (Q(1), Q(1, 7), Q(1, 79)):
                    d = tuple((-1)**i*w for i in range(n))
                    change = tuple((i+1)*r*w for i in range(n))
                    gain = tuple(Q(2-i, 3)*r*w for i in range(n))
                    baseline = combine(old, d)
                    adjusted = combine(combine(old, change), combine(d, gain))

                    def telescope(a, b):
                        return sum(prod(a[:i])*(a[i]-b[i])*prod(b[i+1:]) for i in range(n))

                    diff = prod(adjusted)-prod(combine(old, change))-prod(baseline)+prod(old)
                    two = telescope(adjusted, baseline)-telescope(combine(old, change), old)
                    self.assertEqual(diff, two)
                    self.assertLessEqual(abs(diff), (n+8)**(n+2)*r*w)
                    # Do not multiply independent losses into the same varied slot.
                    self.assertEqual(telescope(new, old), prod(new)-prod(old))

    def test_odd_reprojection(self):
        # A normal derivative at two surviving positions can acquire a
        # tangential component when the first comes from two original labels.
        for m, n in product(range(1, 6), repeat=2):
            pulled = (Q(1),)*m+(Q(-1),)*n
            tangent = sum(pulled)/len(pulled)
            self.assertEqual(tangent, Q(m-n, m+n))
            self.assertEqual(sum(x-tangent for x in pulled), 0)
            if m == 2 and n == 1:
                self.assertEqual(tangent, Q(1, 3))
        # Mock complement containing the entire unweighted lower column.
        def projection(v):
            return (3*v[1], v[1], -2*v[1])
        for m in (1, 3, 9, 81, 729):
            v = (m**18, Q(2, 5), -3)
            null = projection(v)
            self.assertEqual(projection(null), null)
            self.assertEqual(projection(combine(v, null, -1)), (0, 0, 0))
            self.assertEqual(null, projection((0, Q(2, 5), -3)))

    def test_normal_jets_and_proper_contacts(self):
        # Independently choose polynomials in barycenter x and difference u.
        # At y=z=x, d/du at fixed x equals (-d_y+d_z)/2.
        for a, b in product(range(6), repeat=2):
            for k in range(5):
                for x in (Q(-2), Q(1, 2), Q(3)):
                    terms = range(max(0, k-b), min(k, a)+1)
                    direct = sum(comb(a, i)*comb(b, k-i)*(-1)**i *
                                 x**(a+b-k)*factorial(k)*Q(1, 2**k) for i in terms)
                    composed = sum(comb(k, i)*(-1)**i*
                                   prod(range(a-i+1, a+1))*prod(range(b-(k-i)+1, b+1)) *
                                   x**(a+b-k)*Q(1, 2**k) for i in terms)
                    self.assertEqual(direct, composed)
        for n in range(1, 7):
            # Recover one output and one unit coefficient on each incident set.
            # The proper terms are read on the remaining original spectator lists.
            matrix = ((Q(5), Q(3)), (Q(-2), Q(1)))
            odd = 0b101011
            supplied, recovered = {}, {}
            for mask in range(1, 1 << n):
                supplied[mask] = Q(mask-3, 7), Q(2-mask, 11)
                def read(values, j):
                    return tuple(shuffle(j & odd, (mask ^ j) & odd) *
                                 (mask ^ j | 1)*v for v in apply_matrix(matrix, values[j]))
                total = tuple(map(sum, zip(*(read(supplied, j) for j in subsets(mask)), strict=True)))
                for j in subsets(mask):
                    if j != mask:
                        total = combine(total, read(recovered, j), -1)
                recovered[mask] = solve(matrix, total)
            self.assertEqual(supplied, recovered)

    def test_graded_contact_order_and_scalar_sector(self):
        for n in range(2, 7):
            full = (1 << n)-1
            for odd in range(1 << n):
                for a in subsets(full):
                    for b in subsets(full ^ a):
                        c = full ^ a ^ b
                        ab = shuffle(a & odd, (b | c) & odd)*shuffle(b & odd, c & odd)
                        ba = shuffle(b & odd, (a | c) & odd)*shuffle(a & odd, c & odd)
                        sign = (-1)**((odd & a).bit_count()*(odd & b).bit_count())
                        self.assertEqual(ab, sign*ba)
        # A toy linear stress number with zero contraction on the generated
        # source. Keep all odd permutations. This is not a tensor calculation.
        variables = [{1 << i: 1} for i in range(4)]
        theta = [multiply(variables[0], variables[i], 15) for i in (1, 2)]
        u = [variables[2], variables[1]]
        terms = [multiply(t, s, 15) for t, s in zip(theta, u, strict=True)]
        self.assertNotEqual(terms[0], {})
        self.assertEqual(add(*terms), {})
        self.assertNotEqual(add(terms[0], scale(terms[1], -1)), {})


if __name__ == "__main__":
    unittest.main(verbosity=2)
