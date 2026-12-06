#!/usr/bin/env python3
"""Replay the signed D01/E07 partial-status reassessment of the adjoint overlap route."""
import argparse
import json
from fractions import Fraction
from pathlib import Path
import runpy
import subprocess

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
BASE = 'ef7650bd159166a631c49e343df59d09f58ce263'
BASE_LEDGER = 'c58416a17bb0d0eb02cd253b934b9b6b4b162752'
GHOST_PROOF = '4213b81e9e8bc7bd2fbf98516ab76115e48694c3'
REVIEW_MERGE = '5f17e3dc2178d484df3300248314b1abc383ce5e'
REVIEW_PR = 399
ROUTE = 'adjoint_overlap'
DIRECTORY = 'n1/research/overlap_adjoint_20261205/'
REVIEW = 'chiral_two_point_and_breaking_scope_review.md'
REVIEW_BLOB = '3ed30c886f804869332b8f37d924e77ac31d99ec'
PINS = {
    'D01': ('chiral_two_point_spectral_variation', '1bcbf1a3c107dd80a44f891f6471bb1472694882',
            '10f2cee2ba2f0edaf5e5e78f1a800ed50a1941a8'),
    'E07': ('one_susy_ghost_chiral_index_selection', 'e8c4b51bd6fdf69a43b60394a8247383a88a06a5',
            '193becea645c2c8a7fe00f47688aab319a18dfac'),
}
CLAIMS = {
    'D01': (
        'For two ordinary same-Weyl rows the sum of absolute fine spectral-band contributions is bounded '
        'by the physical quadrature norms times the spectator supremum divided by N. Including the '
        'blocking contact, the normalized channel converges to zero under joint spacetime refinement.',
        'Use the original massless, zero-center thermal law on the unit physical torus. The spectral '
        'variation estimate applies to factorized test rows and measurable spectral bands, including '
        'moving infrared windows. For general smooth two-site tests the diagonal contact bound applies.',
        'Control the opposite-Weyl propagating block and the other renormalized gauge-invariant two-point functions.'),
    'E07': (
        'For 4h+1 ordinary same-Weyl rows and a separated opposite-Weyl supersymmetry ghost, each '
        'admissibility-collar force vanishes before Haar integration and the full signed breaking '
        'vanishes after integration in every fine index sector. For 4h+3 rows the matching-Weyl '
        'ghost component has zero integrated breaking even without separation.',
        'Use zero bare mass and external center background, a smooth gauge spectator and the original '
        'Wick contacts. In the separated case the ghost support misses the links in the rows and '
        'spectator, and its derivative stencil misses the fermion supports. The coupling factors, '
        'full link sum, thermal seam and original vacuum normalization are retained.',
        'Control unrestricted charge-allowed contractions, the reconstruction variation and differentiated '
        'fermion minors for the full physical source class on one trajectory.'),
}


def git(*args):
    return subprocess.check_output(['git', *args], cwd=ROOT)


def require(condition, message):
    if not condition:
        raise ValueError(message)


def build(manager):
    raw = git('show', BASE + ':n1/milestones/ledger.json')
    require(manager['git_blob'](raw) == BASE_LEDGER, 'The scientific scoring baseline has changed.')
    data = json.loads(raw, parse_float=Fraction)
    before = manager['assess'](data)
    require(before['route_scores'][ROUTE] == Fraction(204, 5), 'Unexpected prior overlap score.')
    sources = {item['id']: item for item in data['evidence']}

    def evidence(revision, pr, name, expected, kind):
        path = DIRECTORY + name
        ref = revision + ':' + path
        require(git('rev-parse', ref).decode().strip() == expected, 'Incorrect scientific pin: ' + name)
        if ref not in sources:
            item = dict(id=ref, path=path, commit=revision, blob_sha=expected, kind=kind, availability='assessed_main',
                        pull_request=pr, url='https://github.com/' + data['repository'] + '/blob/' + revision + '/' + path)
            data['evidence'].append(item)
            sources[ref] = item
        return ref

    require(git('show', '-s', '--format=%s', REVIEW_MERGE).decode().startswith(f'Merge pull request #{REVIEW_PR} '),
            'The review must be the verified research integration commit.')
    for revision in (BASE, GHOST_PROOF, REVIEW_MERGE):
        if revision not in data['main_evidence_commits']:
            data['main_evidence_commits'].append(revision)
    data['assessed_main'] = REVIEW_MERGE
    data['assessed_main_tree'] = git('rev-parse', REVIEW_MERGE + '^{tree}').decode().strip()
    data['route_assessment_scopes'][ROUTE].update(assessed_main=REVIEW_MERGE, latest_scope_review_commit=REVIEW_MERGE)
    scope = evidence(REVIEW_MERGE, REVIEW_PR, REVIEW, REVIEW_BLOB, 'scope_review')
    for record in data['milestones']:
        gate = record['id']
        if gate not in CLAIMS:
            continue
        covered, hypotheses, missing = CLAIMS[gate]
        stem, proof_blob, analytic_blob = PINS[gate]
        commit, number = (GHOST_PROOF, 396) if gate == 'E07' else (REVIEW_MERGE, REVIEW_PR)
        proof = evidence(commit, number, stem + '.md', proof_blob, 'proof_note')
        analytic = evidence(commit, number, stem + '_review.md', analytic_blob, 'scope_review')
        refs = [dict(source=proof, sections='Original thermal measure and physical source estimates', scope=covered),
                dict(source=analytic, sections='Full analytic scope review', scope=hypotheses),
                dict(source=scope, sections=gate, scope=covered + ' Remaining condition: ' + missing)]
        state = record['routes'][ROUTE]
        require(state['status'] == 'open' and record['weight'] == 2, gate + ' baseline differs.')
        state.update(status='partial', closure_note=covered, partial_status_review=scope,
                     remaining_condition=missing, next_action=missing)
        state['hypothesis_checks'].append(hypotheses)
        state['closure_evidence'].extend(refs)
        record['evidence'].extend(refs)
    data['review_scope'] += (' The signed D01 and E07 review accepts the same-Weyl physical two-row spectral '
                             'estimate and the restricted one-ghost Ward cancellation. Each contributes one '
                             'point of default partial credit. Their remaining physical channels stay open.')
    errors = manager['validate'](data)
    require(not errors, '\n'.join(errors))
    after = manager['assess'](data)
    for key in ('route_scores', 'main_only_route_scores'):
        require(after[key] == before[key] | {ROUTE: before[key][ROUTE] + 2}, key + ' delta mismatch.')
    require(after['route_credit_breakdown'][ROUTE]['completed_weight'] == Fraction(184, 5),
            'Unexpected change to completed gates.')
    return data


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--write', action='store_true', help='Write only on the immutable PR 397 scoring baseline.')
    args = parser.parse_args()
    manager = runpy.run_path(str(HERE / 'manage.py'))
    data = build(manager)
    print(manager['assess'](data)['route_scores'])
    if args.write:
        require(manager['git_blob']((HERE / 'ledger.json').read_bytes()) == BASE_LEDGER,
                'Reassess the changed live ledger instead of overwriting it.')
        for name, text in {'ledger.json': manager['exact_json'](data) + '\n', **manager['products'](data)}.items():
            (HERE / name).write_text(text)


if __name__ == '__main__':
    main()
