#!/usr/bin/env python3
"""Replay the four-space default partial assessment from its immutable scoring baseline."""
import argparse
from fractions import Fraction
import json
from pathlib import Path
import runpy
import subprocess


HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
BASE = 'f6ae3eeab22b34c15b52add1ade27b3ef27b2b0c'
BASE_LEDGER = '003b984671c5b4b4166d2c1991b23e61735b793c'
RESEARCH = '9e2c304a0486e29dbb836d120b43c9756568f90c'
RESEARCH_PR = 402
ROUTE = 'adjoint_overlap'
DIRECTORY = 'n1/research/overlap_adjoint_20261205/'
BALANCED = 'four_space_balanced_equations'
CENTER = 'four_space_center_surfaces'
REFLECTED = 'four_space_reflected_spatial_words'
# Each triple pins, in order, the proof, its analytic review and its scientific scoring review.
PINS = {
    BALANCED: ('2360875ccd895312c3a81387a997aa24de145a33', '3ad3f07de42db7e3bf598b3e375995ce6beebcc6',
               'd32c8bdab37f6d9bafd137376ac839241bff7287'),
    CENTER: ('9074d76da1b1626eeeea8346bf2be0b8ad9de9d7', 'ef6486e253e1d4190185ea8db11b53aeafaf3b43',
             'ca4dfb8fd051df39d41ffb23f1e27f60f8e5f6ee'),
    REFLECTED: ('e6bc5f14af2224481749680b5a6e9ccca0993ea5', '1d10332966f253aeb920f9967b13be8714990295',
                '39c6cee993010619808bd1dd177d0302f2de2fef'),
}
CLAIMS = {
    'D03': (
        BALANCED,
        'Physical spacetime contacts',
        'On arbitrary compactly supported smooth joint position tests, balanced equation and ordinary gluino '
        'rows admit order-zero distributions with explicit mixed charge contacts on the pairing diagonals. '
        'Two excess ordinary rows of one Weyl chirality vanish in the limit.',
        'The equation-equation contact is subtracted in the stated scheme. The mixed contact is retained. '
        'Each paired site has cell volume a^4, and each pairing is bounded by its diagonal test L1 norm '
        'times the charge-matrix norm to the pairing degree and the gauge-cylinder suprema.',
        'The opposite-Weyl, higher ordinary-surplus and general composite insertions require uniform '
        'spacetime bounds and compatible coincident extensions.',
        'Establish uniform spacetime seminorm bounds and contact subtractions for the remaining physical insertions.'),
    'D06': (
        BALANCED,
        'Translated physical gauge tests and physical spacetime contacts',
        'The joint four-space law of the translated gauge cylinders and balanced equation contacts is '
        'invariant under every common continuous spacetime translation.',
        'Approximate each real translation by fine-lattice translations preserving the finite law. The '
        'smeared error is bounded by the cylinder supremum times the L1 difference of translated tests. '
        'The same shift preserves each mixed pairing diagonal and its constant charge coefficient.',
        'General rotations of the fixed-axis polygons, Spin(4) covariance of the full fluctuating source '
        'hierarchy, and anisotropy counterterms and source mixing remain uncontrolled.',
        'Control rotated physical readings and anisotropy and source mixing for the full hierarchy.'),
    'D07': (
        REFLECTED,
        'Exact transfer of the reflected average and strictly positive-time smooth probes',
        'On the joint four-space hierarchy, the reflected Gram matrix is positive semidefinite for '
        'each finite dictionary of spatial Wilson words with a common positive-time smearing. Each '
        'such dictionary admits a smooth compact positive-time profile with this property.',
        'Use the original massless thermal gauge marginal, bounded spatial words and exact time '
        'translation and reflection. In the specified profile the two finite reflected spectral '
        'errors vanish as the spacing decreases and the physical time period diverges. Smooth '
        'approximation preserves the null space and positivity on its finite-dimensional complement.',
        'Arbitrary positive-time histories, independent time profiles, odd gluino reflection and '
        'the full zero-mode-saturated and contact contributions remain open.',
        'Establish reflected lower bounds for arbitrary physical histories and the full graded source form.'),
    'D10': (
        BALANCED,
        'Translated physical gauge tests and physical spacetime contacts',
        'One joint vanishing-spacing and expanding-volume subsequence yields all translated axis-aligned '
        'gauge-cylinder moments and balanced equation contacts on compact four-space tests.',
        'Use the original massless, zero-center thermal SU(2) law with periodic gauge links and an '
        'antiperiodic gluino, spacing 1/(32*3^n), physical side 3^n and beta=3 log(1/a)/pi^2. Fixed '
        'supports eventually avoid the seam. Undivided contractions include every fine kernel stratum '
        'for the stated insertions. Prescribed coincident gauge products have their own cylinder readings.',
        'The full generating hierarchy, including four charged ordinary rows and higher surplus '
        'insertions, and a fixed interacting physical-scale condition remain open. Uniqueness and '
        'nondegeneracy of the gauge law have not been proved.',
        'Control the remaining ordinary-source sectors on this trajectory and certify a physical interaction scale.'),
    'D11': (
        CENTER,
        'Open paths at fixed grid vertices and compact background on the actual gauge measure',
        'At zero theta the compact exact center-background change preserves the complete vacuum integral '
        'and adjoint sources. Fundamental SU(2) transports survive the joint limit, and a closed polygon '
        'disjoint from the center surface acquires its mod-two linking sign.',
        'The background is the coboundary of the bond intersections with a specified compact dual '
        'three-chain. Multiplying links by these central signs preserves Haar and the entire twisted '
        'weight on every kernel stratum. The translated-loop collision sets are Lebesgue-null also '
        'in the independent gauge positions of each mixed pairing diagonal.',
        'Nonexact thermal flux, physical renormalization conditions, a renormalized interaction witness '
        'and reflection-positive reconstruction of the full source family remain open.',
        'Control nonexact sectors and match the physical renormalization and reconstruction data on this trajectory.'),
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
    require(before['route_scores'][ROUTE] == Fraction(214, 5), 'Unexpected baseline score.')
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
                        dict(source=analysis, sections='Independent analytic review', scope=checks),
                        dict(source=review, sections=gate, scope=claim + ' Remaining condition: ' + missing)]
            state.update(status='partial', closure_note=claim, partial_status_review=review,
                         remaining_condition=missing, next_action=action)
            state['hypothesis_checks'].append(checks)
            state['closure_evidence'].extend(evidence)
            milestone['evidence'].extend(evidence)
            earned[gate] = weight * manager['grade_of'](state)
    require(earned == {'D03': 1, 'D06': Fraction(1, 2), 'D07': Fraction(1, 2), 'D10': 1, 'D11': 1},
            'Incorrect atomic contributions.')
    delta = sum(earned.values())
    data['review_scope'] += (' The signed D03, D06 and D10 review accepts the balanced contact extension, '
                             'continuous translation invariance and the joint expanding-box limit of the '
                             'restricted four-space hierarchy. Their respective default partial contributions '
                             'are 1, 0.5 and 1 point. A separate signed D11 review awards 1 default partial '
                             'point for compact exact center-background covariance of the vacuum and '
                             'fundamental transports on the same limit. A third signed review awards D07 0.5 '
                             'point for reflected positivity of common-profile spatial Wilson dictionaries.')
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
    parser.add_argument('--write', action='store_true', help='Write only on the immutable PR 400 ledger.')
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
