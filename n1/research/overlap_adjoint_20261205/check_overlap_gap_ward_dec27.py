#!/usr/bin/env python3
"""Exact finite controls for Uniform, Connected and Subtraction.

Use python3 -I -B -W error. No analytic limit is a test here.
"""

from collections import Counter
from fractions import Fraction as F
from functools import lru_cache
from hashlib import sha1
from itertools import combinations, product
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
    "overlap_full_action_contacts_dec26.md": "8bfeb1bac0f827d795692e19a75b7237e6197959",
    "overlap_full_action_covariance_dec26.md": "1557853631869268666bd7bf68d3ff42cfce6106",
    "overlap_full_action_orders_dec26.md": "5abf7d1955d0baebcec3ca7903501f2fb9090f2a",
    "overlap_gap_ward_connected_dec27.md": "33a85666600d0352851d8284d1390686ac34eefa",
    "overlap_gap_ward_subtraction_dec27.md": "227151097cddfcf5ebc03654df07c4e3d850f2dc",
    "overlap_gap_ward_uniform_dec27.md": "a2a80e3ffc7dbffc004a23dcb4d8cdf2b03a9052",
    "overlap_joint_stress_jets_dec27.md": "9ed6805a35efc5960c8a3c0f82d055fb0dea1b38",
    "overlap_schedule_axial_anomaly_dec27.md": "d517f1289ea54951a6948ee0fa24ee3da62a02f3",
    "overlap_schedule_charge_equivariance_dec27.md": "774f7d196de902755b396a1c8f978bb5ead849b0",
    "overlap_schedule_derivatives_dec26.md": "fbdcb76d2c635202ced943ba9b9ca62f88abf29e",
    "overlap_schedule_expansion_operators_dec27.md": "f372b94642123f4cdaf66743b9c0386515359e29",
    "overlap_schedule_null_operators_dec26.md": "bd745e458279910f444eaa5ad59139a968b680b9",
    "overlap_schedule_operators_dec26.md": "5fdc4007b02847b5bae766d53876d553a19fee4e",
    "overlap_schedule_pair_contact_dec27.md": "4dbf7a9d6d18680eb6120b44600230a80212d871",
    "overlap_schedule_sectors_dec26.md": "6796a9758621aeedf3eb7ae0f3dc992f681d19de",
    "overlap_schedule_symmetry_dec26.md": "3d37f7dc1b91786a7556e9a66f32785911267f97",
    "overlap_schedule_translations_dec26.md": "5f988c639db34254db83b538ce41e709b3d2a66e",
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


if __name__ == "__main__":
    inputs()
    scaling()
    connected()
    degrees()
    exponential()
    for name, count in COUNT.items():
        print(name, count)
    print("PASS", sum(COUNT.values()), "finite checks in", len(COUNT), "groups")

