#!/usr/bin/env python3
"""Replay the C15/C17 default partial assessment from its immutable scoring baseline."""
import argparse
from fractions import Fraction
import json
from pathlib import Path
import runpy
import subprocess


HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
BASE = '320548f0cac30695c044055822db72e42cfc2136'
BASE_LEDGER = 'c714678e043e6826f2b22f1255166505fb614fb9'
RESEARCH = 'ab34ad288be3f76198814a383de415471c896e3c'
RESEARCH_PR = 408
ROUTE = 'adjoint_overlap'
DIRECTORY = 'n1/research/overlap_adjoint_20261205/'
# In each triple the order is proof, analytic review, and distinct signed gate review.
PINS = {
    'retained_weyl_pair_block': ('6e66725ef1824ed4255edcf3ded6056b7baed7a2',
                                 'adafb56f94697eb8a51bb75713c8145d4e406edf',
                                 '5706e1b885886d2cec0e993da72ebdb58ad7ede2'),
    'conditional_valence_blocking': ('4c77bd214c9a6da11759c2fcd14e61f6b4356c71',
                                     '512ea3e057440e43e354b04150e5e3ff3aba2470',
                                     'dacb3a470ca127d2ac6ea840f788670d97c55ac9'),
}
CLAIMS = {
    'C15': (
        'retained_weyl_pair_block',
        'Unintegrated pair transform and next-input bounds',
        'One coarse Weyl pair remains in the normalized marginal. The exact ternary step bounds every '
        'scalar, linear and quadratic coefficient of its retained-field logarithm on the next input domain.',
        'Keep the original massless vacuum and pull back the frame through the same blocking kernel. '
        'The additional valence rows annihilate the fine kernel; the two retained coordinates alone '
        'cannot saturate it. Uniform estimates use a positive physical valence mass floor, an input '
        'physical spacing bounded below and the stated budget on the physical row norms.',
        'Four unmodified rows may saturate a charged kernel. The full spin-color Grassmann algebra, '
        'local gauge-link dependence, running gauge couplings and all generated local interactions remain open.',
        'Control the next input for the unrestricted joint coarse interaction and its running gauge couplings.'),
    'C17': (
        'conditional_valence_blocking',
        'Conditional source tower and connected drift over blocking steps',
        'After all retained fermions are integrated, the normalized marked-source polynomial has one '
        'physical source radius through arbitrary finite gauge-blocking depth. The source increments '
        'are square summable in mean, and the expected norms of the conditional logarithmic drifts have '
        'a finite sum with a cutoff- and depth-independent bound.',
        'Use the same marked dictionary throughout conditional expectation, with at most three bare '
        'same-Weyl rows, positive physical valence masses and bounded physical row spacings. The '
        'analytic reviewer contributed the conditional-log argument; the separate signed scope '
        'reviewer independently checked the martingale and connected-drift estimates.',
        'A cutoff-uniform tail-decay rate, local effective interactions, complex gauge domains, '
        'derivative losses and cumulative bounds for unrestricted external sources remain open.',
        'Prove quantitative scale-tail and derivative-loss estimates for the full local effective interaction.'),
}


def git(*args):
    return subprocess.check_output(['git', *args], cwd=ROOT)


def require(condition, message):
    if not condition:
        raise ValueError(message)


def build(manager):
    raw = git('show', BASE + ':n1/milestones/ledger.json')
    require(manager['git_blob'](raw) == BASE_LEDGER, 'Incorrect prior ledger.')
    require(git('show', '-s', '--format=%s', RESEARCH).decode().startswith(f'Merge pull request #{RESEARCH_PR} '),
            'Incorrect research merge.')
    git('merge-base', '--is-ancestor', BASE, RESEARCH)
    data = json.loads(raw, parse_float=Fraction)
    before = manager['assess'](data)
    require(before['route_scores'][ROUTE] == Fraction(493, 10), 'Unexpected baseline score.')
    refs = {}
    suffixes = (('.md', 'proof_note'), ('_review.md', 'scope_review'), ('_scope_review.md', 'scope_review'))
    for stem, blobs in PINS.items():
        refs[stem] = []
        for (suffix, kind), expected in zip(suffixes, blobs, strict=True):
            path = DIRECTORY + stem + suffix
            ref = RESEARCH + ':' + path
            require(git('rev-parse', ref).decode().strip() == expected, 'Incorrect evidence pin for ' + path)
            data['evidence'].append(dict(id=ref, path=path, commit=RESEARCH, blob_sha=expected, kind=kind,
                                         availability='assessed_main', pull_request=RESEARCH_PR,
                                         url=f"https://github.com/{data['repository']}/blob/{RESEARCH}/{path}"))
            refs[stem].append(ref)
    for commit in (BASE, RESEARCH):
        if commit not in data['main_evidence_commits']:
            data['main_evidence_commits'].append(commit)
    data['assessed_main'] = RESEARCH
    data['assessed_main_tree'] = git('rev-parse', RESEARCH + '^{tree}').decode().strip()
    data['route_assessment_scopes'][ROUTE].update(assessed_main=RESEARCH, latest_scope_review_commit=RESEARCH)
    earned = {}
    for milestone in data['milestones']:
        for atom, weight in manager['atomic_entries'](milestone):
            gate = atom['id']
            if gate not in CLAIMS:
                continue
            stem, section, claim, checks, missing, action = CLAIMS[gate]
            state = atom['routes'][ROUTE]
            require(state['status'] == 'open' and 'grade' not in state, 'Unexpected baseline for ' + gate)
            proof, analysis, review = refs[stem]
            evidence = [dict(source=proof, sections=section, scope=claim),
                        dict(source=analysis, sections='Analytic review', scope=checks),
                        dict(source=review, sections=gate, scope=claim + ' Remaining condition: ' + missing)]
            state.update(status='partial', closure_note=claim, partial_status_review=review,
                         remaining_condition=missing, next_action=action)
            state['hypothesis_checks'].append(checks)
            state['closure_evidence'].extend(evidence)
            milestone['evidence'].extend(evidence)
            earned[gate] = weight * manager['grade_of'](state)
    require(earned == {'C15': 1, 'C17': 1}, 'Incorrect atomic contributions.')
    delta = sum(earned.values())
    data['review_scope'] += (' The signed C15 review awards one default partial point for next-input '
                             'control of one unintegrated coarse Weyl pair. The signed C17 review awards '
                             'one default partial point for a uniform marked-source radius and accumulated '
                             'conditional logarithmic drift after the retained fermions have been integrated.')
    errors = manager['validate'](data)
    require(not errors, '\n'.join(errors))
    after = manager['assess'](data)
    for key in ('route_scores', 'main_only_route_scores'):
        require(after[key] == before[key] | {ROUTE: before[key][ROUTE] + delta}, 'Incorrect ' + key)
    require(after['route_credit_breakdown'][ROUTE]['completed_weight'] == Fraction(184, 5),
            'Unexpected change to completed gate credit.')
    return data


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--write', action='store_true', help='Write only on the immutable PR 407 ledger.')
    args = parser.parse_args()
    manager = runpy.run_path(str(HERE / 'manage.py'))
    data = build(manager)
    print(manager['assess'](data)['route_scores'])
    if args.write:
        require(manager['git_blob']((HERE / 'ledger.json').read_bytes()) == BASE_LEDGER,
                'Reassess the changed live ledger instead of overwriting it.')
        for name, content in {'ledger.json': manager['exact_json'](data) + '\n', **manager['products'](data)}.items():
            (HERE / name).write_text(content)


if __name__ == '__main__':
    main()
