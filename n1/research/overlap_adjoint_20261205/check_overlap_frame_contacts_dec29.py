"""Exact finite identities for the unprojected adjoint and moving grid.

The 24 rotations test the first two adjoint moments. No finite graph
calculation checks the signed renormalization or a uniform analytic bound.
"""

from collections import Counter
from fractions import Fraction
from hashlib import sha1
from itertools import permutations, product
from pathlib import Path
import re


HERE = Path(__file__).resolve().parent
BASE = "e0646ad9f8fbb8ad3c196405c1ec596eccec7bdb"
BLOBS = {
    "full_amputated_susy_contacts_dec07.md": "73708757cad3fc2c050edf3ba5194a867465bc37",
    "overlap_breaking_multiple_sites_dec28.md": "75387e15416917a6020e86a828ced895a453cea2",
    "overlap_coincident_marks_source_dec26.md": "4a7b02bd999b354ad9bae84ba4b2abece8858b4b",
    "overlap_division_linear_dec24.md": "46cb5a1bb46922831f48fca12c52cc5c390f9c41",
    "overlap_division_local_dec24.md": "4eaabd8fabdb19f3d377fe7701b94e11e091efe7",
    "overlap_division_widths_dec25.md": "9bf16fb3d6a8b0ed05467a775553da470bc5698c",
    "overlap_equation_compensation_dec29.md": "135e0e1d0b065a72ff01951ebdb0f3161d69d2d5",
    "overlap_joint_schedule_local_dec26.md": "b2fa9955f2a05b98345fa2e6112b989148dfae21",
    "overlap_joint_schedule_passage_dec26.md": "38643b7d3b4d7afff33f193983795526fad3569c",
    "overlap_joint_schedule_sewing_dec26.md": "599d8226d8e7f5990d673531c3631825515b9c8b",
    "overlap_joint_schedule_variation_dec26.md": "12bdbf486f0432f8c14c37b4f4e2107536bf0b27",
    "overlap_joint_schedule_volume_dec26.md": "48faa6d0fc2eb97759fbc6e3de2f1ade5411e5a2",
    "overlap_local_ward_curvature_pairs_dec28.md": "d822a111342b8fb3abadd5dc4c1e28337bb57624",
    "overlap_marked_clover_dec29.md": "469c57e93bb9c063db6802c9ac06e4dbb7a154b1",
    "overlap_marked_shift_dec29.md": "eac67e380862a511e810d2f1a3d88c773aae6ff4",
    "overlap_marked_transport_dec29.md": "7b07887228391c13993ede273bcf76d724252bdf",
    "overlap_measured_endpoints_dec27.md": "95053738d7184cde5fc35e2dade4b754733fb6aa",
    "overlap_measured_networks_dec27.md": "87fce4392b9473174e14d323c690590e144650d0",
    "overlap_microscopic_marks_graph_dec26.md": "634e9b24acb79b9589793c1cc9b97306c9a27d8e",
    "overlap_occupied_inherited_dec24.md": "69098102f891afa35f8f070a4ebdbe44ab4218f6",
    "overlap_order_kernels_dec26.md": "2defd13a61842e148cf526e84dd05a93ce149c19",
    "overlap_reconstruction_tied_dec27.md": "044669d66363ac6297c56219124327b2c4d32600",
    "overlap_schedule_columns_dec26.md": "0af3494e8e99bbc22130965f8848da43fbe0af50",
    "overlap_schedule_products_dec26.md": "6e9b4c707fe61b3e652d119cd70eb058fc749b41",
    "overlap_schedule_step_dec26.md": "6733e4b85872a5f19ef58c725d7b51242c4d2bd8",
    "overlap_shrinking_marks_dec29.md": "9bcab9bb6acfe24578b36b458f9c23ad45182cfa",
    "overlap_shrinking_means_dec29.md": "3e3cf7065f4b697a8704ac3f0f717d492a8c4747",
    "overlap_tree_compensation_dec29.md": "bdde4318db7ec198bf1a20bff8d3df3245aca2c5",
    "overlap_tree_estimates_dec29.md": "5ec76d727a134f452ecfd854b676cf77ab9a4c61",
    "overlap_tree_singleton_dec29.md": "1b1d9c8d085702d4c9260b48cb692042bbadcca7",
}
COUNTS = Counter()


def check(value, name, context=()):
    if not value:
        raise AssertionError((name, context))
    COUNTS[name] += 1


def pins():
    linked = set()
    for p in HERE.glob("overlap_frame_*_dec29.md"):
        src = p.read_text(encoding="utf-8")
        check(BASE in src, "input revision", p)
        for name in re.findall(r"\]\(([^:)]+?\.md)\)", src):
            if name.startswith("overlap_frame_"):
                check((HERE / name).is_file(), "internal link", name)
            else:
                linked.add(name)
    check(linked == set(BLOBS), "all linked inputs", linked ^ set(BLOBS))
    for name, expected in BLOBS.items():
        data = (HERE / name).read_bytes()
        check(sha1(b"blob %d\0" % len(data) + data).hexdigest() == expected,
              "input blobs", name)


def dot(x, y):
    return sum(a*b for a, b in zip(x, y, strict=True))


def cross(x, y):
    return tuple(x[k-2]*y[k-1] - y[k-2]*x[k-1] for k in range(3))


def transpose(a):
    return tuple(zip(*a, strict=True))


def act(a, x):
    return tuple(dot(r, x) for r in a)


def mul(a, b):
    return tuple(act(transpose(b), r) for r in a)


def scale(a, k):
    return tuple(tuple(k*x for x in r) for r in a)


def gen(v):
    x, y, z = v
    return ((0, -z, y), (z, 0, -x), (-y, x, 0))


def flat(a):
    return tuple(v for row in a for v in row)


I = ((1, 0, 0), (0, 1, 0), (0, 0, 1))
V = (2, -3, 7)
U = (-4, 5, 11)
ROT = tuple(
    a for p in permutations(I) for s in product((-1, 1), repeat=3)
    if (a := tuple(tuple(v*f for v in r) for f, r in zip(s, p, strict=True)))
    and cross(a[0], a[1]) == a[2]
)


def frames():
    check(len(set(ROT)) == 24, "proper rotations")
    for i, j in product(range(3), repeat=2):
        check(sum(g[i][j] for g in ROT) == 0, "first moment")
        for k, l in product(range(3), repeat=2):
            check(sum(g[i][j]*g[k][l] for g in ROT) == 8*(i == k)*(j == l),
                  "second moment")
    # At a held vertex the transformed edge and the free rotation are tied.
    for a in ROT:
        for g in ROT:
            e = mul(a, transpose(g))
            check(mul(transpose(e), a) == g, "rooted orbit")
            check(act(e, act(g, V)) == act(a, V), "held reading")
            check(cross(act(g, V), act(g, U)) == act(g, cross(V, U)),
                  "bracket transport")
        check(sum(dot(act(mul(a, transpose(g)), act(g, V)), act(a, V))
                  for g in ROT) == 24*dot(V, V), "held average nonzero")
    # The covariant function U-U^T at identity has a nonzero derivative.
    check(transpose(I) == I and transpose(gen(V)) == scale(gen(V), -1)
          and dot(flat(gen(V)), flat(gen(V))) == 2*dot(V, V), "first jet")


def derivatives():
    # Transport left, right, and inverse tangents in the actual order.
    for a, b in product(ROT, repeat=2):
        p = mul(a, b)
        inv = transpose(p)
        for v in I:
            left = mul(a, mul(gen(v), b))
            check(left == mul(gen(act(a, v)), p), "left change of site")
            check(left == mul(p, gen(act(transpose(b), v))),
                  "right change of site")
            back = scale(mul(mul(inv, left), inv), -1)
            check(back == transpose(left), "inverse sign")
            check(mul(left, inv) == scale(mul(p, back), -1),
                  "shared inverse cancellation")
            check(dot(flat(mul(left, inv)), flat(mul(left, inv))) == 2,
                  "one side survives")
            check(mul(p, gen(v)) == mul(a, mul(gen(act(b, v)), b)),
                  "other velocity endpoint")


def moving_sum():
    # Cut before and after the same middle factor, with fixed outer frames.
    # The second application reuses the full product in inverse orientation.
    for k in range(7):
        a, b, c = (ROT[(j*k + 3*j + 1) % 24] for j in (1, 2, 3))
        original = mul(a, mul(b, c))
        for v in (*I, V):
            xy = xx = yy = both = repeated = 0
            for g, h in product(ROT, repeat=2):
                p = mul(a, transpose(g))
                q = mul(mul(g, b), transpose(h))
                r = mul(h, c)
                check(mul(p, mul(q, r)) == original, "fixed through product")
                first = mul(p, mul(gen(v), mul(q, r)))
                second = mul(p, mul(q, mul(gen(v), r)))
                first = flat(mul(first, transpose(original)))
                second = flat(mul(second, transpose(original)))
                xy += dot(first, second)
                xx += dot(first, first)
                yy += dot(second, second)
                comb = tuple(7*x-3*y for x, y in zip(first, second, strict=True))
                both += dot(comb, comb)
                repeated += dot(first, first)
            check(xy == 0, "different vertex cross term")
            check(xx == yy == 24**2*2*dot(v, v), "two norms")
            check(repeated != xy, "repeated vertex exception")
            check(both == 49*xx+9*yy, "weighted grid square")


def step(v, i):
    return v[:i] + (v[i]+1,) + v[i+1:]


def digit_path(v, h):
    u = tuple(x - x % h for x in v)
    yield u
    while h > 1:
        h //= 3
        for i in range(4):
            for _ in range(h*((v[i]//h) % 3)):
                u = step(u, i)
                yield u
    check(u == v, "digit endpoint")


def forest():
    # In one cell give a unique incoming bond to every noncorner site.
    for h in (3, 9):
        parents = {}
        for v in product(range(h), repeat=4):
            walk = tuple(digit_path(v, h))
            for u, z in zip(walk, walk[1:]):
                check(parents.setdefault(z, u) == u, "unique parent")
            for sub in (1, 3):
                small = tuple(digit_path(v, sub))
                check(walk[-len(small):] == small, "nested subpath")
            for i in range(4):
                for sign in (-1, 1):
                    line = [tuple((sign*j if i == l else 0) for l in range(4))
                            for j in range(h)]
                    common = set(walk) & set(line)
                    check(len(common) > 0 and set(walk[:len(common)]) == common
                          and walk[:len(common)] == tuple(line[:len(common)]),
                          "axis and tree share a prefix")
        check(len(parents) == h**4-1, "cell tree size")
        for k in range(1, 5):
            # The k incoming last bonds end at one vertex, on the torus.
            n = 3*h
            pred = [tuple(((n-1) if j == i else 0)//h for j in range(4))
                    for i in range(k)]
            check(len(set(pred) | {(0, 0, 0, 0)}) == k+1, "distinct parent cells")


def arithmetic():
    eps = Fraction(1, 10**9)
    p = Fraction(3, 2)-eps
    check(206 + 300*(1-2*p) < -393, "far shells")
    check(100*(3-2*p)+2*eps < Fraction(1, 10), "near shells")
    check(36+19 < 60 and 60+6-100 < -1, "medium side")
    check(24+2 < 50 < 80, "forest size")
    for b in range(1, 25):
        for q in range(120, 120+80*(b+1), 80):
            ranges = [q+77+80*j for j in range(b)]
            check(any(all(u <= v or u >= v+80 for u in ranges)
                      for v in range(120, 120+80*(b+1), 80)), "choice of scale")
        for l in range(2, b+1):
            for left in range(1, b-l+2):
                remaining = [left, b-left-l+2] + [1]*(l-2)
                check(sum(remaining) == b and
                      sum(2*k-1 for k in remaining) == 2*b-l <= 2*b-2,
                      "joined increment")
    for g, kap, q, d in product((Fraction(1, 5), Fraction(7, 13)),
                                 (Fraction(1, 4), Fraction(3, 8)),
                                 (Fraction(3, 4), 1, Fraction(5, 4)),
                                 (Fraction(1, 2), Fraction(4, 3))):
        alpha = d*(g-2*kap/q)
        for i, j in product(range(2), repeat=2):
            check(-i*q*(d*g-alpha)+j*2*d*kap == 2*d*kap*(j-i),
                  "separate incidence signs")


if __name__ == "__main__":
    pins()
    frames()
    derivatives()
    moving_sum()
    forest()
    arithmetic()
    for name, count in sorted(COUNTS.items()):
        print(f"{count:8} {name}")
    print(f"PASS {sum(COUNTS.values())} exact checks")
