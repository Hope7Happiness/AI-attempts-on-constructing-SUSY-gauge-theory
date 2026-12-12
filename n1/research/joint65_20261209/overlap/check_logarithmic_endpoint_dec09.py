#!/usr/bin/env python3
"""Exact finite controls for the logarithmic endpoint, not a gauge simulation.

Run from a repository checkout, or pass --source-root to the downloaded
immutable source files. An optional --external-source-root supplies the
separate donor checkout. Its absence is explicitly reported, not counted
as a verified donor blob. The analytic pressure and all-cutoff theorems
are written arguments; this checks only their finite algebraic assembly.
"""

import argparse
from fractions import Fraction
from functools import reduce
from hashlib import sha1
from itertools import combinations, combinations_with_replacement, product
import json
from math import gcd
from pathlib import Path


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--source-root', type=Path, default=Path.cwd())
    parser.add_argument('--external-source-root', type=Path)
    parser.add_argument('--output', type=Path)
    args = parser.parse_args()
    counts = {}

    def check(condition, group):
        if not condition:
            raise AssertionError(group)
        counts[group] = counts.get(group, 0) + 1

    manifest = json.loads(
        Path(__file__).with_name('logarithmic_endpoint_sources.json').read_text()
    )
    source_validation = {
        'repository_sources_verified': 0,
        'external_sources_verified': 0,
        'external_sources_skipped': [],
    }
    for source in manifest['sources'] + manifest['additional_sources']:
        external = source.get('repository', manifest['source_repository']) != \
            manifest['source_repository']
        source_root = (args.external_source_root or args.source_root) \
            if external else args.source_root
        path = source_root / source['path']
        if not path.is_file():
            path = source_root / Path(source['path']).name
        if external and not path.is_file() and args.external_source_root is None:
            source_validation['external_sources_skipped'].append({
                'repository': source['repository'],
                'commit': source['commit'],
                'path': source['path'],
                'reason': ('Donor source is absent. Supply --external-source-root '
                           'to verify the immutable donor blob.'),
            })
            continue
        raw = path.read_bytes()
        actual = sha1(b'blob ' + str(len(raw)).encode() + b'\0' + raw).hexdigest()
        check(actual == source['blob'], 'immutable_source_blobs')
        source_validation['external_sources_verified' if external else
                          'repository_sources_verified'] += 1
    source_validation['all_sources_verified'] = not \
        source_validation['external_sources_skipped']

    # Four equal singular slots have Pfaffian factor s^2. Marking a
    # complete four-slot block replaces it by
    # c_b^2 [s^2(1+2t)+t^2], with t=(b*c_b)^(-1).
    # This is the full positive product, including exact zero slots.
    values = [Fraction(0), Fraction(1, 5), Fraction(1, 2),
              Fraction(3, 5), Fraction(4, 5), Fraction(1)]
    for spectrum in combinations_with_replacement(values, 3):
        for b in [3, 9, 27]:
            c_b = Fraction(b - 1, 2*b)
            t = 1 / (b*c_b)
            for q in range(4):
                r = 4*q
                retained = reduce(lambda a, s: a*s*s, spectrum[q:], Fraction(1))
                for selected in combinations(range(3), q):
                    density = Fraction(1)
                    for i, s in enumerate(spectrum):
                        density *= (c_b*c_b*(s*s*(1+2*t)+t*t)
                                    if i in selected else s*s)
                    prefactor = Fraction(b+1, 2*b)**(r//2)
                    check(density <= prefactor*retained, 'full_rank_product')
                    if sum(s == 0 for s in spectrum) > q:
                        check(density == 0, 'retained_zero_implies_zero_density')
                    if sum(s == 0 for s in spectrum) <= q and all(
                        s != 0 or i in selected for i, s in enumerate(spectrum)
                    ):
                        check(density > 0, 'saturated_zero_blocks_retained')

                    for eta in [Fraction(1, 4), Fraction(1, 2), Fraction(3, 4)]:
                        capped = reduce(lambda a, s: a*max(s, eta)**2,
                                        spectrum, Fraction(1))
                        for h in [eta/2, eta/3]:
                            low_count = 4*sum(s <= h for s in spectrum)
                            k = max(0, low_count-r)
                            upper = eta**(-r//2)*capped*(h/eta)**(k//2)
                            check(density <= upper, 'capped_source_count_bound')

    # Jensen's entropy inequality is checked without decimal logarithms.
    # Raising its exponentiated form to the common rational denominator
    # makes it an exact rational arithmetic comparison.
    for density in product([Fraction(0), Fraction(1, 4), Fraction(1, 2),
                            Fraction(1)], repeat=3):
        if not any(density):
            continue
        for gauge in [(1, 1, 1), (1, 2, 3)]:
            gauge_total = sum(gauge)
            partition = sum(g*t for g, t in zip(gauge, density))
            probabilities = [Fraction(g)*t/partition
                             for g, t in zip(gauge, density)]
            denominator = 1
            for probability in probabilities:
                denominator = denominator*probability.denominator // gcd(
                    denominator, probability.denominator
                )
            lhs = Fraction(1)
            for probability, t in zip(probabilities, density):
                if t:
                    lhs *= (1/t)**int(probability*denominator)
            rhs = (Fraction(gauge_total)/partition)**denominator
            check(lhs <= rhs, 'exact_entropy_jensen')

    check(4*Fraction(-1, 30) == Fraction(-2, 15), 'exponent_arithmetic')
    check(Fraction(1, 30)-Fraction(1, 6) == Fraction(-2, 15),
          'exponent_arithmetic')
    check(Fraction(-1, 5)+Fraction(1, 15) == Fraction(-2, 15),
          'exponent_arithmetic')
    check(Fraction(-2, 15)-1 == Fraction(-17, 15), 'exponent_arithmetic')

    for b in [3, 9, 27, 81, 243]:
        N = 32*b
        c_b = Fraction(b-1, 2*b)
        t = 1/(b*c_b)
        actual = c_b**4*((1+t)**2+t*t*N**4)**2
        declared = (Fraction(N+32, 2*N)**2+1024*N*N)**2
        check(actual == declared, 'fixed_rank_nonimplication_identity')
        check(actual >= 2**20*N**4, 'fixed_rank_nonimplication_lower_bound')

    result = {
        'status': 'passed',
        'counts': counts,
        'total_assertions': sum(counts.values()),
        'scope': ('Exact finite product, zero-slot, entropy, exponent and fixed-rank '
                  'controls. No physical gauge integration or continuum proof is '
                  'executed; those bounds are analytic and source-pinned.'),
        'input_commit': manifest['input_commit'],
        'source_validation': source_validation,
    }
    rendered = json.dumps(result, indent=2) + '\n'
    if args.output:
        args.output.write_text(rendered)
    print(rendered, end='')


if __name__ == '__main__':
    main()
