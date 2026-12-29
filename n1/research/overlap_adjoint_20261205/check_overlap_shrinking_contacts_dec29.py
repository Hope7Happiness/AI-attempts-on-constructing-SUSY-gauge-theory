"""Finite regressions for shrinking marked contacts at the original six-run paths.

No random inputs or external packages. The tests check finite geometry,
budget and sign identities. They do not sample the physical gauge law.
"""

from collections import Counter
from fractions import Fraction as Q
from hashlib import sha1
from itertools import combinations_with_replacement, permutations, product
from math import prod
from pathlib import Path


HERE = Path(__file__).resolve().parent
BASE = "1f554a028a72c328167720bf4911ef8d508b64ac"
BLOBS = {
    "check_overlap_equation_compensation_dec29.py": "88f09f63249e009a4503a8911fb0f3b7af479698",
    "overlap_coincident_marks_source_dec26.md": "4a7b02bd999b354ad9bae84ba4b2abece8858b4b",
    "overlap_equation_compensation_dec29.md": "135e0e1d0b065a72ff01951ebdb0f3161d69d2d5",
    "overlap_joint_schedule_contacts_dec26.md": "24bc7c181e95df09246f538a18e4f703027665f6",
    "overlap_joint_schedule_local_dec26.md": "b2fa9955f2a05b98345fa2e6112b989148dfae21",
    "overlap_joint_schedule_ordinary_dec26.md": "661f48fbbcb25b807c71b6268f17e5e6370aefa1",
    "overlap_joint_schedule_table_dec26.md": "e740066ac9bbe1c41b68ec70286c9397fefc5486",
    "overlap_joint_schedule_variation_dec26.md": "12bdbf486f0432f8c14c37b4f4e2107536bf0b27",
    "overlap_local_ward_count_dec28.md": "6fe99629fe49e47eff333bb7e856a4a6966047c8",
    "overlap_local_ward_curvature_pairs_dec28.md": "d822a111342b8fb3abadd5dc4c1e28337bb57624",
    "overlap_local_ward_curvature_paths_dec28.md": "151334623f3acf48507d995828297f12dbb144bb",
    "overlap_marked_clover_dec29.md": "469c57e93bb9c063db6802c9ac06e4dbb7a154b1",
    "overlap_marked_match_dec29.md": "b562eba52e41c09a317dc27ea0ccd7f427798285",
    "overlap_marked_shift_dec29.md": "eac67e380862a511e810d2f1a3d88c773aae6ff4",
    "overlap_marked_transport_dec29.md": "7b07887228391c13993ede273bcf76d724252bdf",
    "overlap_measured_endpoints_dec27.md": "95053738d7184cde5fc35e2dade4b754733fb6aa",
    "overlap_measured_networks_dec27.md": "87fce4392b9473174e14d323c690590e144650d0",
    "overlap_microscopic_marks_graph_dec26.md": "634e9b24acb79b9589793c1cc9b97306c9a27d8e",
    "overlap_microscopic_marks_passage_dec26.md": "a77fcfe5a7fd0940fa4e20453389234f87b0aa31",
    "overlap_schedule_columns_dec26.md": "0af3494e8e99bbc22130965f8848da43fbe0af50",
    "overlap_schedule_products_dec26.md": "6e9b4c707fe61b3e652d119cd70eb058fc749b41",
    "overlap_schedule_step_dec26.md": "6733e4b85872a5f19ef58c725d7b51242c4d2bd8",
    "overlap_six_run_fluctuation_dec27.md": "f671c1ed56068fb658a51b015a4610d5b145c6d8",
    "overlap_spectrum_hybrid_dec25.md": "2d4ef2eb175175fe914cc68da798f009c1262496",
    "overlap_spectrum_local_dec25.md": "af006d4f00404d74786b2e850dc0c08e95e4c1a1",
}
COUNTS = Counter()
ORDER = (1, 2, 0, 3)


def check(condition, group, detail=()):
    if not condition:
        raise AssertionError((group, detail))
    COUNTS[group] += 1


def pins():
    for name, expected in BLOBS.items():
        data = (HERE / name).read_bytes()
        identity = sha1(b"blob %d\0" % len(data) + data).hexdigest()
        check(identity == expected, "base sources", (name, expected, identity))


def step(x, axis, n=1):
    return tuple(z + (n if i == axis else 0) for i, z in enumerate(x))


def add(x, y):
    return tuple(a + b for a, b in zip(x, y, strict=True))


def legs(corner, z, cap):
    # The corner and offset are in a lift. Axis names in the paper start at 1.
    lengths = (z[1], z[2], max(0, z[0] - cap), max(0, z[3] - cap),
               min(z[0], cap), min(z[3], cap))
    x = corner
    out = []
    for a, length in zip(ORDER + (0, 3), lengths, strict=True):
        out.append((x, a, length))
        x = step(x, a, length)
    check(x == add(corner, z), "walk endpoints", (corner, z, cap))
    return out


def edges(run, period):
    x, a, length = run
    return [(tuple(t % period for t in step(x, a, j)), a) for j in range(length)]


def path(runs, period):
    return [e for run in runs for e in edges(run, period)]


def relative(p, q):
    # Out from corner X and back to corner Y. Cancel only identical edges
    # with opposite orientation in the common suffix.
    k = 0
    for left, right in zip(reversed(p), reversed(q)):
        if left != right:
            break
        k += 1
    return [(e, 1) for e in p[:len(p)-k]] + [
        (e, -1) for e in reversed(q[:len(q)-k])]


def common_sites():
    h = 27
    n = 32 * 3 * h
    for base in ((0, 0, 0, 0), (n-51, n-21, n-4, n-1)):
        for idx in product(range(3), repeat=4):
            small = add(base, tuple(h*i for i in idx))
            differing = [a for a in ORDER if idx[a]]
            for z in product((8, 19), repeat=4):
                site = add(small, z)
                big_z = tuple(w-u for w, u in zip(site, base, strict=True))
                for cap in (2, 4):
                    p = path(legs(base, big_z, cap), n)
                    q = path(legs(small, z, cap), n)
                    red = relative(p, q)
                    check(len(p) == len(set(p)) and len(q) == len(set(q)),
                          "no self repetition")
                    if not differing or differing[-1] == 1:
                        connector = edges((base, 1, small[1]-base[1]), n)
                        check(red == [(e, 1) for e in connector], "straight connector")
                        check(relative(q, p) == [(e, -1) for e in reversed(connector)],
                              "reverse connector")
                        continue
                    a = differing[-1]
                    # Axis-a interval before the common terminal runs, independent
                    # construction from the last unequal coordinates.
                    origin = list(base)
                    for j in ORDER[:ORDER.index(a)]:
                        origin[j] = site[j] - (cap if j in (0, 3) else 0)
                    line = edges((tuple(origin), a, small[a]-base[a]), n)
                    uses = Counter(p + q)
                    check(len(line) >= h and all(uses[e] == 1 for e in line),
                          "unique unequal-axis interval", (idx, z, a))
                    check(all(e[0][1] == site[1] % n for e in line),
                          "free transverse coordinate")
                    check(all(max(j, len(line)-1-j) >= (h-1)//2
                              for j in range(len(line))), "one cut leaves a side")


def different_sites():
    # Test the private final stretches with endpoint offsets through distance 2.
    # Earlier first-axis runs are at the two corner times, away from these cuts.
    n, cap = 32 * 81, 7
    for low in ((0, 0, 0, 0), (n-4, n-3, n-10, n-18)):
        for z in ((24, 24, 24, 24), (47, 29, 65, 60)):
            a = legs(low, z, cap)
            for d in product(range(-2, 3), repeat=4):
                if not any(d):
                    continue
                b = legs(add(low, (3, 6, 0, 3)),
                         add(add(z, d), (-3, -6, 0, -3)), cap)
                chosen = a[5] if any(d[:3]) else a[4]
                line = edges(chosen, n)
                other = set(path(b, n))
                check(len(line) == cap and not other.intersection(line),
                      "private last or penultimate", (low, z, d))


def cut_budget():
    # Projection to one run coordinate. Enumerate the cell, the run,
    # the cut, both endpoints and periodically wrapped instances.
    for n in (19, 31, 73):
        for h in (1, 3, 9, 15):
            for radius in (0, 1, 4):
                allowed = {i % n for i in range(-radius, h+radius)}
                for length in (0, 1, 3, n//2, n-1, n):
                    for start in range(n):
                        bonds = [(start+i) % n for i in range(length)]
                        for direction in (-1, 1):
                            count = sum(x in allowed or (x+direction) % n in allowed
                                        for x in bonds)
                            check(count <= h+2*radius+1, "periodic cut count",
                                  (n, h, radius, start, length, direction, count))
    for size in range(2, 11):
        for sides in combinations_with_replacement((1, 3, 9, 27, 81), size):
            # The charge for a two-cycle is independent of the cut. For
            # longer cycles include every possible first use of its endpoint.
            base = Q(min(sides)**4, prod(z*z for z in sides))
            if size == 2:
                check(base == Q(min(sides), max(sides))**2, "free pair cost")
            else:
                for h in sides:
                    check(base * h <= Q(1, max(sides)), "one moving cut per cycle", sides)


def square_sums():
    # With three fixed transverse coordinates, each column has k/h allowed
    # finer cells and each row has at most one parent. Work on several large
    # cells of each scale. The signed weights need not be constant on a cell.
    for power in range(6):
        ratio = 3**power
        small = [((j*41 + 3) % 23) - 10 for j in range(17*ratio)]
        large = [((j*17 + 5) % 13) - 6 for j in range(17)]
        incidence = [(j, j//ratio) for j in range(len(small))]
        lhs = Q(sum(abs(small[i]*large[j]) for i, j in incidence), ratio**2)
        bound_sq = Q(sum(x*x for x in small)*sum(x*x for x in large), ratio**3)
        check(lhs*lhs <= bound_sq, "aligned root contraction", ratio)
        # Equality at constant absolute entries, including the h=k case.
        check(Q(len(incidence), ratio**2)**2 == Q(len(small)*len(large), ratio**3),
              "sharp root norm", ratio)
        check(Q(1, ratio**3) <= Q(1, 5**(2*power)), "geometric majorant", ratio)

    for count in (1, 2, 3, 8, 18, 57):
        rows = [[Q(1, 5**abs(i-j)) for j in range(count)] for i in range(count)]
        check(max(map(sum, rows)) < Q(3, 2), "width kernel row sums", count)
        for seed in range(11):
            u = [(i + 3*seed)**2 % 23 for i in range(count)]
            v = [(i*7 - seed)**2 % 29 for i in range(count)]
            value = sum(rows[i][j]*u[i]*v[j] for i, j in product(range(count), repeat=2))
            check(value**2 <= Q(9, 4)*sum(x*x for x in u)*sum(x*x for x in v),
                  "width contraction", (count, seed))

    # Relative mass p(h,k) and the localized AB cost by active cardinality.
    for hi, ki in product(range(9), repeat=2):
        h, k = 3**hi, 3**ki
        u = min(h, k)
        mass = Q(u, max(h, k))**2
        b = Q(1, h*h*k*k)
        for r in (0, 1, u**4//3, u**4):
            check(r*b*b <= mass**2/u**4, "localized two-label cost")
        check(u**4*b == mass, "normalized common site mass")
    for L in (3, 9, 27, 81):
        # Raised to the fifth power for the dimensional exponents.
        check(Q(L**6, L**14) == Q(1, L**8), "mixed total exponent")
        check(Q(1, L**14) <= Q(1, L**8), "linear step reserve")
        check(Q(1, L**14)**2 == Q(1, L**28), "stopped singleton product")


def transpose(a):
    return tuple(zip(*a, strict=True))


def mm(a, b):
    bt = transpose(b)
    return tuple(tuple(x[0]*y[0] + x[1]*y[1] + x[2]*y[2] for y in bt) for x in a)


def neg(a):
    return tuple(tuple(-x for x in row) for row in a)


def summed(ms):
    return tuple(tuple(sum(m[i][j] for m in ms) for j in range(3)) for i in range(3))


def rotations():
    for sig in permutations(range(3)):
        parity = (-1)**sum(sig[i] > sig[j] for i in range(3) for j in range(i+1, 3))
        for signs in product((-1, 1), repeat=3):
            if parity * prod(signs) == 1:
                yield tuple(tuple(int(sig[i] == j)*signs[i] for j in range(3)) for i in range(3))


def tangent():
    # Exact finite average on the orientation-preserving signed permutations.
    # This tests the group identities, not the continuous replacement theorem.
    group = tuple(rotations())
    unit = ((1, 0, 0), (0, 1, 0), (0, 0, 1))
    zero = ((0, 0, 0),)*3
    check(len(set(group)) == 24, "finite rotation group")
    gen = tuple(tuple(tuple(int(i == k and j == (k+1) % 3)
                            - int(j == k and i == (k+1) % 3)
                            for j in range(3)) for i in range(3)) for k in range(3))
    for u in group:
        check(mm(u, transpose(u)) == unit, "orthogonal rotation")
        for total in group:
            halves = [(l, mm(transpose(mm(l, u)), total)) for l in group]
            check({r for _, r in halves} == set(group), "fixed total Haar change")
            check(all(mm(mm(l, u), r) == total for l, r in halves), "same repeated total")
        for t in gen:
            for g in (t, mm(mm(u, t), transpose(u))):
                # Right and left endpoint generators. Fix a nontrivial total.
                for total in group[::7]:
                    d, inv = [], []
                    for l in group:
                        r = mm(transpose(mm(l, u)), total)
                        forward = mm(mm(l, g), mm(u, r))
                        backward = neg(mm(mm(transpose(total), forward), transpose(total)))
                        check(forward == mm(mm(mm(l, g), transpose(l)), total),
                              "transported endpoint generator")
                        check(backward == transpose(forward), "inverse tangent sign")
                        d.append(forward)
                        inv.append(backward)
                    check(summed(d) == zero and summed(inv) == zero,
                          "single tangent average")
                    check(any(summed([mm(x, transpose(x)) for x in d])[i][i] > 0
                              for i in range(3)), "two tangents are different")
    for i, j, p, q in product(range(3), repeat=4):
        value = Q(sum(x[i][p] * x[j][q] for x in group), len(group))
        check(value == Q(int(i == j and p == q), 3), "one common color average")


def incidence():
    for h, k in product((1, 3, 9, 81), repeat=2):
        factor = Q(min(h, k)**4, h*h*k*k)
        if h == k:
            check(factor == 1, "nonvanishing shrinking plateau")
        for d, q, g, kap in product((Q(1), Q(5, 2)), (Q(2, 3), Q(1), Q(7, 6)),
                                     (Q(1, 9), Q(3, 8)), (Q(1, 4), Q(1, 3))):
            coef = d*(g-2*kap/q)
            for sign, left, right in product((-1, 1), (0, 1), (0, 1)):
                common = sign*factor
                bare = d*g*common
                mixed = bare + coef*(-common)
                shift = -2*d*kap*common
                check(-q*left*mixed - right*shift == 2*d*kap*(right-left)*common,
                      "weighted marked incidence")


def main():
    pins()
    common_sites()
    different_sites()
    cut_budget()
    square_sums()
    tangent()
    incidence()
    print(f"Source base {BASE}")
    for key, value in sorted(COUNTS.items()):
        print(f"{key}  {value}")
    print(f"PASS {sum(COUNTS.values())} checks in {len(COUNTS)} groups")


if __name__ == "__main__":
    main()
