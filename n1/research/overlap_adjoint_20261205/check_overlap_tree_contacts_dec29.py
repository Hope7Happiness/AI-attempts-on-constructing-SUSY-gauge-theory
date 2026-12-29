"""Exact finite tests for mixed ternary contacts with one varied path.

This exercises physical block factors, signs and discrete geometry only.
No sampled gauge history is used to check an analytic estimate.
"""

from collections import Counter
from fractions import Fraction as Q
from hashlib import sha1
from itertools import permutations, product
from math import prod
from pathlib import Path

HERE = Path(__file__).resolve().parent
BASE = "e7758092e7679d1179aee672917a0d07d1e8872e"
BLOBS = {
    "overlap_coincident_marks_source_dec26.md": "4a7b02bd999b354ad9bae84ba4b2abece8858b4b",
    "overlap_completed_calibration_dec28.md": "c6cecfe8646bb7ec0c93585b7b1e3e3b778b9154",
    "overlap_division_forest_dec25.md": "9417225582a158e7f1eb2ebd5f8e1df18fb2499b",
    "overlap_division_graphs_dec25.md": "aa92b448538733531227348424686c86db543746",
    "overlap_division_joint_dec24.md": "a6eabf5dfdace4684494449f516d7c7c81bdc2af",
    "overlap_division_widths_dec25.md": "9bf16fb3d6a8b0ed05467a775553da470bc5698c",
    "overlap_equation_compensation_dec29.md": "135e0e1d0b065a72ff01951ebdb0f3161d69d2d5",
    "overlap_joint_kernel_dec24.md": "50907fe5a28c16106122195226200267b9c534e8",
    "overlap_joint_schedule_contacts_dec26.md": "24bc7c181e95df09246f538a18e4f703027665f6",
    "overlap_joint_schedule_limits_dec26.md": "61cffc261002b5877ff8a6035100c614e8fbff8b",
    "overlap_joint_schedule_ordinary_dec26.md": "661f48fbbcb25b807c71b6268f17e5e6370aefa1",
    "overlap_joint_schedule_sewing_dec26.md": "599d8226d8e7f5990d673531c3631825515b9c8b",
    "overlap_joint_schedule_table_dec26.md": "e740066ac9bbe1c41b68ec70286c9397fefc5486",
    "overlap_joint_schedule_variation_dec26.md": "12bdbf486f0432f8c14c37b4f4e2107536bf0b27",
    "overlap_local_ward_coefficients_dec28.md": "5f5045f046215936ef2077bd1f3862057f91c112",
    "overlap_local_ward_count_dec28.md": "6fe99629fe49e47eff333bb7e856a4a6966047c8",
    "overlap_local_ward_curvature_pairs_dec28.md": "d822a111342b8fb3abadd5dc4c1e28337bb57624",
    "overlap_marginal_current_dec27.md": "ded8854379930864d38f6ac3f2b21acf75ce1a54",
    "overlap_marked_clover_dec29.md": "469c57e93bb9c063db6802c9ac06e4dbb7a154b1",
    "overlap_marked_match_dec29.md": "b562eba52e41c09a317dc27ea0ccd7f427798285",
    "overlap_marked_shift_dec29.md": "eac67e380862a511e810d2f1a3d88c773aae6ff4",
    "overlap_marked_transport_dec29.md": "7b07887228391c13993ede273bcf76d724252bdf",
    "overlap_measured_endpoints_dec27.md": "95053738d7184cde5fc35e2dade4b754733fb6aa",
    "overlap_measured_nested_dec27.md": "907afb36d315d9771b3f07f3d11f3f81864091a0",
    "overlap_measured_networks_dec27.md": "87fce4392b9473174e14d323c690590e144650d0",
    "overlap_microscopic_marks_graph_dec26.md": "634e9b24acb79b9589793c1cc9b97306c9a27d8e",
    "overlap_microscopic_marks_passage_dec26.md": "a77fcfe5a7fd0940fa4e20453389234f87b0aa31",
    "overlap_microscopic_marks_paths_dec26.md": "81a2c532adc7f1fc7f9876c390b4c3911c732cd9",
    "overlap_mixed_family_dec25.md": "5f0685ba0bccbb970885783c60819db6a08d3579",
    "overlap_occupied_chain_dec24.md": "c9c0d637e7553f0a75746d932f12cff6a0d4211e",
    "overlap_occupied_words_dec24.md": "72170af7001bbbb355ebe1409d7f09eb4df5b1f1",
    "overlap_physical_current_line_dec26.md": "033ce6d20691f5d7dcf0cb69eda3142b63755f15",
    "overlap_reconstruction_averages_dec27.md": "1f1bea2ee7e6304f2bd9331ce4772bb3f89e8c82",
    "overlap_schedule_products_dec26.md": "6e9b4c707fe61b3e652d119cd70eb058fc749b41",
    "overlap_shrinking_compensation_dec29.md": "97addb8a77c43de5fb668a888a82190b0acfb446",
    "overlap_shrinking_marks_dec29.md": "9bcab9bb6acfe24578b36b458f9c23ad45182cfa",
    "overlap_shrinking_means_dec29.md": "3e3cf7065f4b697a8704ac3f0f717d492a8c4747",
    "overlap_spectrum_limits_dec25.md": "2f19428dc3e6a3ba6589a983ed6b1277fa321221",
    "uv20_exact_blocking.md": "f1c9be16f985bef85869c7c86f04981537aa3ca4",
}
COUNTS = Counter()


def check(test, label, detail=()):
    if not test:
        raise AssertionError((label, detail))
    COUNTS[label] += 1


def sources():
    for name, expected in BLOBS.items():
        data = (HERE / name).read_bytes()
        got = sha1(b"blob %d\0" % len(data) + data).hexdigest()
        check(got == expected, "upstream sources", (name, got))


def move(v, axis, length=1):
    return tuple(x + (length if i == axis else 0) for i, x in enumerate(v))


def root(v, h):
    return tuple(x - x % h for x in v)


def digits(h, v, stop=1):
    """Actual triple links expanded to fine unit steps, in outward order."""
    w = root(v, h)
    while h > stop:
        h //= 3
        for axis in range(4):
            for _ in range(h * ((v[axis] // h) % 3)):
                yield (w, axis)
                w = move(w, axis)
    if w != root(v, stop):
        raise AssertionError((w, v, stop))


def blocking(h, v):
    """Independent last-step recursion with increasing coordinate order."""
    if h == 1:
        return []
    c = root(v, 3)
    out = []
    for x, i in blocking(h // 3, tuple(t // 3 for t in v)):
        for l in range(3):
            out.append((move(tuple(3*t for t in x), i, l), i))
    for i in range(4):
        while c[i] != v[i]:
            out.append((c, i))
            c = move(c, i)
    return out


def cell(side):
    return product(range(side), repeat=4)


def forest():
    n = 9
    edges = set()
    previous = {}
    for v in cell(n):
        path = list(digits(n, v))
        check(path == blocking(n, v), "recursive triple links", v)
        for start, i in path:
            end = move(start, i)
            check(previous.setdefault(end, start) == start, "fine predecessor", end)
            edges.add((start, i))
        for l in [1, 3, 9]:
            pre = list(digits(n, v, l))
            check(path == pre + list(digits(l, v)), "actual prefix", (v, l))
    check(len(edges) == n**4 - 1 == len(previous), "fine tree size")
    for v in cell(n):
        check(set(digits(3, v)) <= edges, "nested subcell", v)

    # All internal three-cell trees on a periodic grid and every one-star choice.
    internal = {e for v in cell(n) for e in digits(3, v)}
    grid = {tuple(3*t for t in v) for v in cell(3)}
    check(len(internal) == n**4 - len(grid), "periodic forest size")
    for o in grid:
        for i in range(4):
            check(all((move(o, i, j), i) in internal for j in [0, 1]),
                  "internal grid clip", (o, i))
        parent = {}

        def find(v):
            while v in parent:
                v = parent[v]
            return v

        star = {(tuple(x % n for x in move(o, i, -1)), i) for i in range(4)}
        for v, i in internal | star:
            w = tuple(x % n for x in move(v, i))
            u, z = find(v), find(w)
            check(u != z, "fine forest including seams", (o, v, w))
            parent[u] = z
        check(len(parent) == len(internal) + 4, "crossings into one vertex", o)


# SO(3) rotations in the adjoint, generators in the real Lie algebra.
ONE = ((1, 0, 0), (0, 1, 0), (0, 0, 1))
ZERO = ((0, 0, 0),) * 3
ROT = (ONE, ((0, -1, 0), (1, 0, 0), (0, 0, 1)),
       ((1, 0, 0), (0, 0, -1), (0, 1, 0)),
       ((0, 0, 1), (0, 1, 0), (-1, 0, 0)))
GEN = ((0, -1, 0), (1, 0, 0), (0, 0, 0))


def transpose(a):
    return tuple(zip(*a, strict=True))


def mul(a, b):
    return tuple(tuple(sum(x*y for x, y in zip(r, s, strict=True))
                       for s in transpose(b)) for r in a)


def add(a, b, sign=1):
    return tuple(tuple(x + sign*y for x, y in zip(r, s, strict=True))
                 for r, s in zip(a, b, strict=True))


def link(e):
    v, i = e
    return ROT[(1 + 3*i + sum((j+2)*x for j, x in enumerate(v))) % 4]


def matrix(path, at=None):
    out = ONE
    hit = at is None
    for e in path:
        if e == at:
            out = mul(out, GEN)
            hit = True
        out = mul(out, link(e))
    return out if hit else ZERO


def residual():
    # Conjugation at an actual external root preserves all selected clips.
    o = (0, 0, 0, 0)
    subgroup = [ONE, ((1, 0, 0), (0, -1, 0), (0, 0, -1)),
                ((-1, 0, 0), (0, 1, 0), (0, 0, -1)),
                ((-1, 0, 0), (0, -1, 0), (0, 0, 1))]
    total = ZERO
    for k in subgroup:
        total = add(total, k)
        rotations = {o: k}
        for v in cell(3):
            for e in digits(3, v):
                w = move(*e)
                u = link(e)
                r = rotations[e[0]]
                s = mul(transpose(u), mul(r, u))
                check(rotations.setdefault(w, s) == s, "propagated stabilizer")
                check(mul(mul(r, u), transpose(s)) == u, "fixed edge readings")
    check(total == ZERO, "no fixed adjoint")
    # A separate exposed loop can obstruct the same rotation.
    v = move(o, 0)
    w = move(o, 1)
    a = matrix([(o, 0), (v, 1)])
    b = matrix([(o, 1), (w, 0)])
    check(any(mul(k, mul(a, transpose(b))) != mul(mul(a, transpose(b)), k)
              for k in subgroup), "extra loop obstruction")


def births():
    # Squared row weights from the original 81-site coisometry and dilation.
    a = Q(1, 162)
    levels = [3**i for i in range(9)]

    def squared(h, l):
        weight = a*h
        while h > l:
            weight *= Q(1, 81*3)
            h //= 3
        return weight

    for h, k in product(levels, repeat=2):
        u = min(h, k)
        mass = Q(0)
        for l in levels:
            if l > u:
                break
            check(squared(h, l) == a*l**5/h**4, "single row birth power")
            if l == 1:
                continue
            value = a*l**5/(3*h**2*k**2)
            check(value**2 == squared(h, l)*squared(k, l)/9,
                  "ordered common covariance")
            check(value/l**4 == a*l/(3*h**2*k**2), "spreading one birth")
            mass += (u//l)**4 * value
        check(mass == a*(u-1)*u**4/(2*h*h*k*k), "unmarked noise mass", (h, k))

    # Common level 3 of unequal roots. Test one mark, then both, on each bond.
    for v in [(8, 7, 5, 4), (10, 13, 9, 17), (21, 8, 16, 25)]:
        left = list(digits(27, v, 3))
        right = list(digits(9, v, 3))
        tail = list(digits(3, v))
        full = left + tail
        other = right + tail
        check(full == blocking(27, v) and other == blocking(9, v),
              "common birth corner")
        x, y = matrix(left), matrix(right)
        check(mul(x, transpose(y)) == mul(matrix(full), transpose(matrix(other))),
              "passive cancellation")
        for e in full:
            r = matrix(tail)
            dr = matrix(tail, e)
            first = mul(matrix(left, e), transpose(y))
            second = mul(x, transpose(matrix(right, e)))
            extended = mul(matrix(full, e), transpose(matrix(other)))
            extended2 = mul(matrix(full), transpose(matrix(other, e)))
            lost = mul(mul(x, mul(dr, transpose(r))), transpose(y))
            check(add(extended, first, -1) == lost, "one marked prefix", e)
            check(add(extended, extended2) == add(first, second),
                  "two marked prefixes", e)
            check((lost != ZERO) == (e in tail), "spurious marked common tail", e)
            if e in tail:
                check(first == second == ZERO, "no physical mark after birth", e)
            u, du = link(e), mul(GEN, link(e))
            check(add(transpose(du), mul(mul(transpose(u), du), transpose(u))) == ZERO,
                  "inverse sign")
    v = (1, 0, 0, 0)
    e = next(digits(3, v))
    check(matrix(digits(3, v, 3), e) == ZERO and matrix(digits(3, v), e) != ZERO,
          "equal-level missing tangent")


def sign(seq):
    return (-1)**sum(x > y for i, x in enumerate(seq) for y in seq[i+1:])


def field_order():
    # Pair indices 0,1 are E,Y. Indices 2,3 and 4,5 are independent births.
    # The active Y is index 6. Recursively delete pairs from the actual list.
    passive = [(0, 1), (2, 3), (4, 5)]
    oriented = {x: (y, 1) for x, y in passive} | {y: (x, -1) for x, y in passive}

    def extract(seq, partners):
        if not seq:
            return 1
        target, orientation = partners[seq[0]]
        j = seq.index(target)
        return (-orientation)*(-1)**(j-1)*extract(seq[1:j] + seq[j+1:], partners)

    both = oriented | {7: (6, 1), 6: (7, -1)}
    for seq in permutations(range(7)):
        j = seq.index(6)
        rem = seq[:j] + seq[j+1:]
        # Reorient each noise pair to original relative order. The matrix
        # changes sign once for each reversal. The mixed pair stays E first.
        order = [6, 0, 1]
        noise = 1
        for x, y in passive[1:]:
            if seq.index(x) > seq.index(y):
                x, y = y, x
                noise *= -1
            order.extend([x, y])
        expected = -noise * sign([seq.index(i) for i in order])
        check((-1)**j * extract(rem, oriented) == expected, "active field deletion")
        for pos in range(8):
            marked = seq[:pos] + (7,) + seq[pos:]
            check((-1)**pos * extract(marked, both) == -expected, "new equation field sign")
    for q, d, g, kappa in product([Q(6, 7), Q(1), Q(8, 7)],
                                 [Q(2, 9), Q(11, 7)], [Q(1, 9), Q(2, 13)], [Q(1, 8)]):
        alpha = d * (g - 2*kappa/q)
        for i, j in product([0, 1], repeat=2):
            check(-i*q*(d*g-alpha) + 2*j*d*kappa == 2*d*kappa*(j-i),
                  "simultaneous current signs")


def geometry():
    # Project the time lines to axes 1,4. Even an intersection in this
    # projection suffices for the exception, regardless of axes 2,3.
    width, b, cap = 81, 9, 2
    lines = {}
    for x, t in product(range(6*b-2, width+2), repeat=2):
        lines[x, t] = {(v[0], v[3]) for v, i in digits(width, (x, 0, 0, t)) if i == 3}
    for x, t in product(range(6*b, width), repeat=2):
        for shift in [0, cap]:
            if (x-shift) % b == 0:
                continue
            piece = {(x-shift, j) for j in range(t-4*b, t-3*b)}
            for dx, dt in product(range(-2, 3), repeat=2):
                check(piece.isdisjoint(lines[x+dx, t+dt]), "offset private time segment",
                      (x, t, dx, dt, shift))
    # Private penultimate line of the six-run path against the four-run one.
    for t, dt in product(range(3*cap+3, width), range(-2, 3)):
        for corner in range(t+dt-3*cap):
            check(corner != t-cap, "four versus six")
    for power in range(1, 7):
        b = 3**power
        check(2*sum(3**i for i in range(power)) == b-1, "low digit time deficit")
        for u in [b, b*b, b*b*3]:
            for offset in [-b*2-1, -1, 0, 1, b-2]:
                count = (offset+u-1)//b - (offset-1)//b
                check(count*b <= u+b, "residue strip")


def dyadic_counts():
    n = 54
    for v in [(26, 26, 26, 26), (13, 17, 4, 12), (9, 15, 22, 8)]:
        for l in [1, 3, 9, 27]:
            for side in [0, 1]:
                shift = (41, 52, 13, 7)
                endpoints = [tuple((s+x) % n for s, x in zip(shift, move(w, i, side), strict=True))
                             for w, i in digits(27, v, l)]
                check(len(endpoints) == len(set(endpoints)), "fine coincidence multiplicity")
                for h in [1, 3, 9]:
                    for offset in [(0, 0, 0, 0), (45, 45, 9, 9), (45, 0, 18, 18)]:
                        distances = Counter()
                        for w in cell(h):
                            u = tuple((s+x) % n for s, x in zip(offset, w, strict=True))
                            for z in endpoints:
                                dist = max(min(abs(x-y), n-abs(x-y))
                                           for x, y in zip(z, u, strict=True))
                                distances[dist] += 1
                        for r in [0, 1, 2, 4, 8, 16, 32]:
                            # Split according to which side of the cell size
                            # contains the radius. Count integer points only.
                            count = sum(c for d, c in distances.items() if d <= r)
                            if r < h:
                                bound = 16 * (h+2*r) * (2*r+1)**4
                            else:
                                bound = 16 * (r+1) * h**4
                            check(count <= bound, "near and far shell counts",
                                  (v, l, side, h, r, count, bound))


def budgets():
    for j in range(10):
        z = 3**j
        p = Q(1, z*z)
        check(p*p*z**4 == 1, "unrestricted squared root cost")
        check(p*p*z == Q(1, z**3), "aligned squared root cost")
        for m in range(4):
            kk = 3**(j+m)
            h = 3**m
            check(Q(h, kk)**2 == p, "width masses")
    for b in range(1, 5):
        for offsets in product(range(-3, 4), repeat=b):
            q = prod(Q(1, 9**abs(j)) for j in offsets)
            check(q <= Q(1, 9**max(map(abs, offsets))), "largest width offset")
    for k in range(1, 8):
        minimum = 3**(4*k)
        h = 3**k
        check(Q(h**5, minimum**2) == Q(1, 3**(3*k)), "short root payment")
        check(Q(h**3, minimum) == Q(1, 3**k), "free short path and cut")
    p0 = Q(3, 2) - Q(1, 10**9)
    check(Q(1, 2)-Q(2, 10**9)-100*(3-2*p0) > Q(2, 5), "tangent exponent margin")


if __name__ == "__main__":
    for test in [sources, forest, residual, births, field_order, geometry,
                 dyadic_counts, budgets]:
        test()
    for name, count in sorted(COUNTS.items()):
        print(f"{name} = {count}")
    print("PASS", sum(COUNTS.values()), "finite checks")

