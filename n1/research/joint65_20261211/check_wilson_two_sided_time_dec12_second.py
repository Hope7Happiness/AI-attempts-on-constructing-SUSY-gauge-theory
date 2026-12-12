#!/usr/bin/env python3
"""Exact diagnostics for the full fixed-roster two-sided time theorem.

This reconstructed checker is not the unattached automation author's script.
All matrices retain every entry. These are finite diagnostics, not a physical
Haar integration or proof of the uniform analytic transfer inputs.
"""

from collections import Counter
from fractions import Fraction
from hashlib import sha1, sha256
from itertools import product
import json
from pathlib import Path


ROOT = Path(__file__).resolve().parent
COUNTS = Counter()


def check(condition, category):
    if not condition:
        raise AssertionError(category)
    COUNTS[category] += 1


def transpose(a):
    return [list(row) for row in zip(*a)]


def multiply(a, b):
    return [[sum(a[i][h] * b[h][j] for h in range(len(b)))
             for j in range(len(b[0]))] for i in range(len(a))]


def trace(a):
    return sum(a[i][i] for i in range(len(a)))


def compositions(total, length):
    if length == 1:
        yield (total,)
        return
    for first in range(total + 1):
        for remaining in compositions(total - first, length - 1):
            yield (first,) + remaining


def check_provenance():
    manifest = json.loads((ROOT / 'wilson_two_sided_time_dec12_second_sources.json').read_text())
    for item in manifest['inputs']:
        data = (ROOT / item['path']).read_bytes()
        actual = sha1(b'blob ' + str(len(data)).encode() + b'\0' + data).hexdigest()
        check(actual == item['git_blob'], 'immutable_input_blob')
    check(manifest['original_proposal']['id'] == 7655913308, 'proposal_identity')
    check(manifest['input_main'] == 'ed62429208e2c7aa478ad453887eff4bdad61bb3', 'input_main_identity')
    return sha256(manifest['original_proposal']['body'].encode()).hexdigest()


def check_noncommuting_two_sided_q4():
    # rho = diag(b_i^8)/Z.  No fractional powers need evaluation:
    # rho^(1/8) X rho^(1/8) = diag(b_i) X diag(b_i)/Z^(1/4).
    # Squaring the q=4 interpolation inequality removes its remaining root.
    for seed in range(240):
        b = [1 + seed % 4, 2 + (3 * seed + 1) % 5, 3 + (5 * seed + 2) % 6]
        x = [[((7 * seed + 11 * i + 13 * j + 3 * i * j) % 19) - 9
              for j in range(3)] for i in range(3)]
        a = [[b[i] * x[i][j] * b[j] for j in range(3)] for i in range(3)]
        ata = multiply(transpose(a), a)
        lhs = trace(multiply(ata, ata))
        xtx = multiply(transpose(x), x)
        xxt = multiply(x, transpose(x))
        xtx2 = multiply(xtx, xtx)
        xxt2 = multiply(xxt, xxt)
        right1 = sum(b[i] ** 8 * xtx2[i][i] for i in range(3))
        right2 = sum(b[i] ** 8 * xxt2[i][i] for i in range(3))
        check(lhs * lhs <= right1 * right2, 'full_noncommuting_q4')


def check_chain_weights():
    for k in range(3, 101):
        r = k - 1
        weights = [Fraction(0) for _ in range(r)]
        for j in range(1, r):
            left, right = Fraction(r - j, r), Fraction(j, r)
            check(left > 0 and right > 0 and left + right == 1,
                  'positive_chain_edge_weights')
            weights[j - 1] += left
            weights[j] += right
        check(all(w == Fraction(r - 1, r) for w in weights),
              'complete_chain_vertex_exponents')
        check(1 - Fraction(k - 2, k - 1) == Fraction(1, k - 1),
              'square_endpoint_integrability_margin')
        check(Fraction(2 * (k - 1), k - 2) > 2,
              'strict_exponent_range')
    # Integer-power form of every weighted AM-GM edge in these ranges.
    for r in range(2, 24):
        for j in range(1, r):
            for x, y in product(range(1, 9), repeat=2):
                check((x + y) ** r >= x ** (r - j) * y ** j,
                      'exact_edge_majorant')
    # Compare the entire chain, retaining all vertices and edges.
    for r in range(2, 21):
        for seed in range(40):
            gaps = [1 + (seed * (j + 3) + 7 * j * j) % 23 for j in range(r)]
            left = 1
            right = 1
            for j in range(r - 1):
                left *= (gaps[j] + gaps[j + 1]) ** r
            for d in gaps:
                right *= d ** (r - 1)
            check(left >= right, 'complete_chain_majorant')


def check_gap_placements_and_close_pairs():
    # Exhaust all three offsets for k=3,4 and all nonnegative extra gaps
    # of total 0,...,6. Every original center gap is at least three.
    for k in (3, 4):
        for extra in range(7):
            n = 3 * k + extra
            for rest in compositions(extra, k):
                d = tuple(3 + e for e in rest)
                largest = max(range(k), key=lambda i: d[i])
                check(k * d[largest] >= n, 'largest_gap')
                centers = [0]
                for gap in d[:-1]:
                    centers.append(centers[-1] + gap)
                for cut in range(1, (n - 1) // k + 1):
                    close = any(min(abs(centers[i] - centers[j]),
                                    n - abs(centers[i] - centers[j])) <= cut
                                for i in range(k) for j in range(i))
                    short = any(d[i] <= cut for i in range(k) if i != largest)
                    check(not close or short, 'near_pair_has_nonlargest_short_gap')
                for offsets in product((0, 1, 2), repeat=k):
                    # Twice the true transfer gaps, avoiding half-integers.
                    s2 = tuple(2 * d[i] + offsets[(i + 1) % k] - offsets[i]
                               for i in range(k))
                    check(sum(s2) == 2 * n and min(s2) >= 4,
                          'all_half_step_gap_conservation')
                    for i in range(k):
                        adjacent = s2[i - 1] + s2[i]
                        center_adjacent = d[i - 1] + d[i]
                        check(adjacent <= 2 * n and 4 * center_adjacent <= 3 * adjacent,
                              'two_sided_holder_exponent_domain')
                    # Half of every gap is assigned to each neighbor.
                    check(sum(Fraction(s2[i - 1] + s2[i], 4 * n)
                              for i in range(k)) == 1,
                          'full_holder_budget')
                    for beta in (4, 8, 16, 32):
                        paid = Fraction(0)
                        unused = Fraction(0)
                        for i in range(k):
                            allocation = Fraction(s2[i - 1] + s2[i], 4 * n)
                            exponent = 1 / allocation
                            if exponent <= beta:
                                paid += allocation
                            else:
                                check(Fraction(s2[i], 4 * n) >= Fraction(1, n),
                                      'short_gap_right_budget')
                                paid += Fraction(1, n)
                                unused += allocation - Fraction(1, n)
                        check(paid + unused == 1 and unused >= 0,
                              'mixed_low_high_exponent_budget')


def check_contact_exponent_and_profile_norms():
    for k in range(2, 101):
        check(Fraction(k, 2) + 2 * k == Fraction(5 * k, 2),
              'full_contact_curvature_and_spin_cost')
    # Joint profiles need not factor. Test finite-sum Cauchy on full arrays.
    for seed in range(80):
        values = [((seed * 13 + j * 7 + j * j) % 29) - 14 for j in range(23)]
        profile = [((seed * 5 + j * 11 + 3 * j * j) % 31) - 15 for j in range(23)]
        pair = sum(a * b for a, b in zip(values, profile))
        check(pair * pair <= sum(a * a for a in values) * sum(b * b for b in profile),
              'complete_joint_profile_cauchy')


def main():
    proposal_digest = check_provenance()
    check_noncommuting_two_sided_q4()
    check_chain_weights()
    check_gap_placements_and_close_pairs()
    check_contact_exponent_and_profile_norms()
    output = {
        'status': 'passed',
        'checker': Path(__file__).name,
        'checker_sha256': sha256(Path(__file__).read_bytes()).hexdigest(),
        'proof_sha256': sha256((ROOT / 'wilson_two_sided_time_dec12_second.md').read_bytes()).hexdigest(),
        'source_manifest_sha256': sha256((ROOT / 'wilson_two_sided_time_dec12_second_sources.json').read_bytes()).hexdigest(),
        'proposal_body_sha256': proposal_digest,
        'assertions': dict(sorted(COUNTS.items())),
        'total_assertions': sum(COUNTS.values()),
        'author_reported_unreplayed_assertions': 1109775,
        'scope': 'Exact finite algebra and input provenance. No physical Haar integration, analytic input proof or Lean replay.',
    }
    print(json.dumps(output, indent=2, sort_keys=True))


if __name__ == '__main__':
    main()
