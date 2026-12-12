#!/usr/bin/env python3
"""Independent exact finite checks for the complete complex-link tube note.

This does not certify its infinite-dimensional analytic estimates.  All matrix
calculations retain the four spinor and three adjoint-color coordinates.  The
cell fixture retains all 81 sites and every shortest path to its center.
"""
from __future__ import annotations

from fractions import Fraction as F
from functools import lru_cache
from itertools import product
from pathlib import Path
import argparse
import hashlib
import json
import random


ROOT = Path(__file__).resolve().parent
DIM = 12
ORDER = 5
ZERO = (F(0), F(0))
ONE = (F(1), F(0))
assertions = 0


def check(value, label):
    global assertions
    assert value, label
    assertions += 1


def cadd(a, b):
    return (a[0] + b[0], a[1] + b[1])


def cmul(a, b):
    return (a[0] * b[0] - a[1] * b[1],
            a[0] * b[1] + a[1] * b[0])


def cscale(a, s):
    return (a[0] * s, a[1] * s)


def clean(a):
    return {k: v for k, v in a.items() if v != ZERO}


def madd(a, b):
    r = dict(a)
    for k, v in b.items():
        r[k] = cadd(r.get(k, ZERO), v)
    return clean(r)


def mscale(a, s):
    return clean({k: cscale(v, s) for k, v in a.items()})


def mmul(a, b):
    brow = {}
    for (k, j), v in b.items():
        brow.setdefault(k, []).append((j, v))
    r = {}
    for (i, k), v in a.items():
        for j, w in brow.get(k, ()):
            ij = (i, j)
            r[ij] = cadd(r.get(ij, ZERO), cmul(v, w))
    return clean(r)


def mt(a):
    return {(j, i): v for (i, j), v in a.items()}


def ms(a):
    return {(j, i): (v[0], -v[1]) for (i, j), v in a.items()}


I = {(i, i): ONE for i in range(DIM)}


def pzero():
    return [{} for _ in range(ORDER + 1)]


def pconst(a):
    return [a] + [{} for _ in range(ORDER)]


def padd(a, b):
    return [madd(x, y) for x, y in zip(a, b)]


def pscale(a, s):
    return [mscale(x, s) for x in a]


def pmul(a, b):
    r = pzero()
    for i, v in enumerate(a):
        if not v:
            continue
        for j, w in enumerate(b[:ORDER + 1 - i]):
            if w:
                r[i + j] = madd(r[i + j], mmul(v, w))
    return r


def pt(a):
    return [mt(x) for x in a]


def ps(a):
    """Coefficient adjoint, with the scalar variable reflected first."""
    return [ms(x) for x in a]


def pprod(factors):
    r = pconst(I)
    for v in factors:
        r = pmul(r, v)
    return r


def random_full_spin_color(seed):
    """The original spin-trivial 12 by 12 link action, no coordinates removed."""
    rng = random.Random(seed)
    color = {(i, j): (F(rng.randrange(-3, 4), 8),
                      F(rng.randrange(-3, 4), 8))
             for i in range(3) for j in range(3)}
    return clean({(3 * spin + i, 3 * spin + j): v
                  for spin in range(4) for (i, j), v in color.items()})


def linear_link(seed):
    return [I, random_full_spin_color(seed)] + [{} for _ in range(ORDER - 1)]


def encoded_seed(base, axis, orientation):
    code = sum((v + 1) * 3 ** j for j, v in enumerate(base))
    return 10000 + (code * 4 + axis) * 2 + orientation


sites = list(product((-1, 0, 1), repeat=4))
used_oriented_links = set()
path_counts = {}


@lru_cache(None)
def transport(site):
    nonzero = [j for j, v in enumerate(site) if v]
    if not nonzero:
        path_counts[site] = 1
        return pconst(I)
    result = pzero()
    count = 0
    for axis in nonzero:
        nxt = list(site)
        nxt[axis] = 0
        nxt = tuple(nxt)
        base = list(site)
        base[axis] = min(site[axis], 0)
        base = tuple(base)
        # The source Lemma 5.2 uses port 1 for a negative path step,
        # port 0 for a positive path step. The ports are independent.
        orientation = 1 if site[axis] > 0 else 0
        used_oriented_links.add((base, axis, orientation))
        link = linear_link(encoded_seed(base, axis, orientation))
        # Each distinct coordinate changes once: this recursion averages
        # all d! shortest ordered paths, each with weight 1/d!.
        result = padd(result, pmul(transport(nxt), link))
        count += path_counts[nxt]
    path_counts[site] = count
    return pscale(result, F(1, len(nonzero)))


def exact_scalar_checks():
    rho = F(1, 2 ** 8500)
    eta = F(1, 2 ** 210)
    guard_e = F(1, 2 ** 7000)
    check(204 + 2 + 423 + 3 * 213 == 1268, "full exponential moment")
    check(1268 < 1280, "moment margin")
    check(8 * rho < eta / 2, "coarse perturbation below half strip")
    check((1 + rho) ** 3 - 1 <= 8 * rho, "actual triple-link radius")
    check((1 + rho) ** 4 - 1 <= 15 * rho, "all length-four paths")
    check(30 * rho + 225 * rho ** 2 <= 45 * rho, "transpose Gram perturbation")
    check(3 * guard_e + 45 * rho < F(1, 2), "single global Gram branch")
    check(2 * 15 + 4 * 45 == 210, "normalized Q perturbation")
    check(210 < 2 ** 8, "Q dyadic bound")
    check((1 + 2 ** 8 * rho) ** 2 <= 2, "coarse sign factor two")
    check(2 ** 1283 * rho <= F(1, 2 ** 10), "both polarity inputs")
    check(F(32, 256) + F(1, 256 * 2 ** 10) <= 1,
          "noncommutative slack Lipschitz factor")
    check(1 - F(1, 512) + F(1, 1024) == 1 - F(1, 1024),
          "slack strict margin")
    check(F(2 ** 10, 16) + 2 ** 20 < 2 ** 21, "full polarity difference")
    check(2 * 2 ** 1304 + 6 * 2 ** 8 <= 2 ** 1306,
          "both lifted involution terms")
    check(2 ** 1306 + F(2 ** 1301, 2) <= 2 ** 1307, "full interface product")
    check(1307 - 8500 == -7193, "complex X variation")
    check((1 - F(1, 2 ** 7171)) ** 2 >= 1 - F(1, 2 ** 7170),
          "real gap conversion")
    check(1 - F(1, 2 ** 7171) + F(1, 2 ** 7193)
          <= 1 - F(1, 2 ** 7172), "uniform strict H2 bound")
    check(3585 - 7193 == -3608, "inverse relative perturbation")
    check(F(2 ** 3585, 1 - F(1, 2 ** 3608)) <= 2 ** 3586,
          "perturbed inverse")
    check(2 ** 3 * 2 ** 3586 * F(1, 2 ** 3590) == F(1, 2),
          "both complete source factors")
    c = F(1)
    from math import comb
    for n in range(33):
        check(c == F(comb(2 * n, n), 4 ** n), f"polarity coefficient {n}")
        check(0 < c <= 1, f"polarity coefficient bound {n}")
        c *= F(2 * n + 1, 2 * n + 2)


def exact_path_and_gram_checks():
    identity = pconst(I)
    links = [linear_link(900 + j) for j in range(4)]
    check(pmul(links[0], links[1]) != pmul(links[1], links[0]),
          "noncommuting full spin-color fixture")
    check(ps(links[0]) != pt(links[0]), "transpose distinct from adjoint")
    for n in range(1, 5):
        telescoped = pzero()
        for j in range(n):
            difference = padd(links[j], pscale(identity, -1))
            telescoped = padd(telescoped, pmul(pprod(links[:j]), difference))
        check(telescoped == padd(pprod(links[:n]), pscale(identity, -1)),
              f"full noncommutative path telescoping length {n}")

    forward = [linear_link(500 + j) for j in range(3)]
    backward = [linear_link(700 + j) for j in range(3)]
    coarse_forward = pprod(forward)
    coarse_backward = pprod(list(reversed(backward)))
    # The ice map swaps ports and takes their adjoints. Reversing the
    # backward product is essential to this exact identity.
    check(pprod([ps(x) for x in backward]) == ps(coarse_backward),
          "actual coarse forward map commutes with ice")
    check(pprod([ps(x) for x in reversed(forward)]) == ps(coarse_forward),
          "actual coarse backward map commutes with ice")
    check(pprod(backward) != coarse_backward, "wrong backward order detected")

    gram = pzero()
    for site in sites:
        t = transport(site)
        gram = padd(gram, pscale(pmul(t, pt(t)), F(1, 81)))
        from math import factorial
        check(path_counts[site] == factorial(sum(v != 0 for v in site)),
              f"all shortest paths retained at {site}")
        check(t[0] == I, f"physical identity profile at {site}")
    check(len(sites) == 81, "all sites retained")
    check(sum(path_counts.values()) == 633, "all 633 cell paths retained")
    check(len(used_oriented_links) == 216, "all used oriented links retained")
    check({orientation for _, _, orientation in used_oriented_links} == {0, 1},
          "both independent orientations retained")
    check(gram[0] == I, "complete Gram at identity")
    check(pt(gram) == gram, "plain-transpose Gram symmetric")
    check(ps(gram) != gram, "generic complex Gram is not Hermitian")

    # Compute the exact principal inverse-half Taylor coefficients of the
    # complete 12 by 12 Gram, without diagonalizing or deleting coordinates.
    one_minus_gram = padd(identity, pscale(gram, -1))
    inverse_half = pzero()
    power = identity
    c = F(1)
    for n in range(ORDER + 1):
        inverse_half = padd(inverse_half, pscale(power, c))
        power = pmul(power, one_minus_gram)
        c *= F(2 * n + 1, 2 * n + 2)
    check(pt(inverse_half) == inverse_half, "transpose branch symmetry")
    check(pmul(inverse_half, gram) == pmul(gram, inverse_half),
          "functional-calculus commutation")
    normalized_gram = pmul(pmul(inverse_half, gram), pt(inverse_half))
    for degree in range(ORDER + 1):
        check(normalized_gram[degree] == (I if degree == 0 else {}),
              f"full Q Q-transpose coefficient {degree}")

    # Form the full 12 by 972 cell row implicitly by its 81 complete
    # 12 by 12 blocks. Its product with its transpose is accumulated
    # without dropping any block, spinor, or adjoint-color coordinate.
    direct_normalized_gram = pzero()
    for site in sites:
        block = pscale(pmul(inverse_half, transport(site)), F(1, 9))
        direct_normalized_gram = padd(direct_normalized_gram,
                                      pmul(block, pt(block)))
    check(direct_normalized_gram == normalized_gram,
          "direct complete 12 by 972 normalized row identity")
    check(set(i for matrix in inverse_half for i, _ in matrix) == set(range(12)),
          "all twelve output coordinates retained")


def pin(path, expected_blob=None, receipt_path=None):
    content = path.read_bytes()
    git_blob = hashlib.sha1(f"blob {len(content)}\0".encode() + content).hexdigest()
    if expected_blob is not None:
        check(git_blob == expected_blob, f"immutable source {path.name}")
    if receipt_path is None:
        receipt_path = path.relative_to(ROOT).as_posix()
    return {"path": receipt_path, "bytes": len(content), "git_blob": git_blob,
            "sha256": hashlib.sha256(content).hexdigest()}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--donor-source-dir", type=Path,
                        default=ROOT / "complex_link_tube_inputs",
                        help="Pinned donor checkout root, or directory containing Lens.lean and Tag.lean")
    args = parser.parse_args()
    donor_directory = args.donor_source_dir
    if (donor_directory / "YM" / "CF" / "Tulip").is_dir():
        donor_directory = donor_directory / "YM" / "CF" / "Tulip"
    exact_scalar_checks()
    exact_path_and_gram_checks()
    sources = [
        pin(ROOT / "all_level_evaluated_constants_exact.md",
            "816210cdf16e5e9bb1e5354a81910ccc835db410"),
        pin(donor_directory / "Lens.lean",
            "69083f010e29ce3e954bf3bd0a579d8a6cfeaf8a",
            "donor:YM/CF/Tulip/Lens.lean"),
        pin(donor_directory / "Tag.lean",
            "c26046e436af8f19f1133603ec655b2ceb478573",
            "donor:YM/CF/Tulip/Tag.lean"),
    ]
    proof = pin(ROOT / "all_level_complex_link_tube_exact.md",
                "39b8b77a3fb4b2320bfddb5720c1f2ca22af16e1")
    receipt = {
        "status": "passed", "exact_assertions": assertions,
        "method": "Gaussian rational matrices, rational scalar inequalities, and formal Taylor coefficients",
        "matrix_output_dimension": DIM, "matrix_input_dimension": 81 * DIM,
        "sites": len(sites), "shortest_paths": sum(path_counts.values()),
        "independent_oriented_links_used": len(used_oriented_links),
        "formal_taylor_order": ORDER,
        "scope": "Finite algebra checks only; the separate signed review assesses analytic uniformity.",
        "proof": proof, "immutable_sources": sources,
        "checker": pin(Path(__file__).resolve()),
        "reviewer": "ChatGPT GPT-6 Astra Pro /root/gate_audit; AI review, not formal verification",
    }
    output = ROOT / "all_level_complex_link_tube_review_receipt.json"
    output.write_text(json.dumps(receipt, indent=2) + "\n")
    print(json.dumps({"status": "passed", "exact_assertions": assertions,
                      "receipt": str(output), "proof_sha256": proof["sha256"]}))


if __name__ == "__main__":
    main()
