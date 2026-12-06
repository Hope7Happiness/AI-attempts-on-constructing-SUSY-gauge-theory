#!/usr/bin/env python3
"""Apply the four independently reviewed overlap partial statuses after publication."""
import argparse
import copy
import importlib.util
import json
from fractions import Fraction
from pathlib import Path
import subprocess

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
REPO = 'lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory'
ROUTE = 'adjoint_overlap'
BASE = '5c2e42f271f37b54ff561ee345f6cf74fc72be6c'
BASE_LEDGER = 'f43d0c9bc2c416be4e5b0a1a3fb83184e07c8a1b'
RESEARCH = 'n1/research/overlap_adjoint_20261205/'
RESEARCH_MERGE = '245d5cc73d3298447a1b54c5d444532614e69335'
RESEARCH_PR = 394
REVIEW = 'partial_status_scope_review_dec06.md'
REVIEW_BLOB = '61224c51789f3ab58ba9a34f380f5759db404b58'

# All twelve scientific texts are pinned in the independent review's table.
PINS = {
    'sources20_temporal_forms.md': 'b556461134bc79ebd40b319440b0d72159e09b34',
    'review20_acceptance.md': '504caad0e33c95ae4aa2b6cf44d56e88c97be008',
    'fixed_resolution_chiral_reflection.md': '1743e1bb948da72a89a92ebc8e1c9ba7e010c605',
    'fixed_resolution_chiral_reflection_review.md': 'a6085225857f4b6160529152864c834b5e5e3881',
    'dressed_spatial_subsequence.md': 'f6daab1ae8e44b69e9d3c9ce7d4bd2682ee21514',
    'dressed_spatial_subsequence_review.md': '5645642712e88535e42963914c0c664fac53be13',
    'entropy_spatial_sources.md': '883c122c085611095c954599890e1f64b28b2130',
    'entropy_spatial_sources_review.md': '9697655dc8d7d43bfe5757aab4e43fe480bf829b',
    'balanced_gluino_gauge_equation_limit.md': 'a5bf27aaa3672fb2993c3b609f656d1e554ded04',
    'balanced_gluino_gauge_equation_limit_review.md': '8961c36c50f811d97f4cbc3916130d5ff1f3300e',
    'physical_gluino_equation_contacts.md': '300320df98048a49fc8316a4abe5372381745765',
    'physical_gluino_equation_contacts_review.md': 'a187dedc2b47d339364fdf351804e67eb11edc53',
}
CLAIMS = {
    'B03': (('sources20_temporal_forms', 'fixed_resolution_chiral_reflection'),
            'The normalized prelimit forms are continuous in the ℓ¹ time-smearing norm. '
            'Each fixed integer shift is isometric. At zero mass the reflected Gram form is positive '
            'on the span of the vacuum and one positive Hermitian centered chiral bilinear.',
            'The massless continuity bound is finite-volume. Each admissible physical smearing defines its own two-dimensional span.',
            'Control the vanishing negative reflected defect for every joint physical word family.'),
    'B07': (('dressed_spatial_subsequence', 'entropy_spatial_sources'),
            'One fixed-spacing spatial subsequence gives all degrees of the massless dressed word algebra and '
            'bounded Borel local gauge spectators, preserving normalization, translations, graded products and contacts.',
            'The spacing, bare coupling and even thermal period are fixed. The local entropy bound controls the dressed rows.',
            'Extend to arbitrary raw, opposite-chirality words and control the B02 defect on the same subsequence.'),
    'D04': (('balanced_gluino_gauge_equation_limit',),
            'A single refinement subsequence gives projectively consistent gauge-cylinder probabilities and '
            'balanced equation/ordinary gluino coefficients on every fixed nested terminal grid.',
            'Use N=32·3ⁿ, β=3 log(N)/π², strictly zero bare mass, the original mixed contractions and the cross-resolution equation self-contact subtraction.',
            'Bound surplus ordinary gluino rows and extend the common limit in distributional spacetime test seminorms.'),
    'E10': (('physical_gluino_equation_contacts',),
            'The complete finite gluino equation insertion on transported rows has a prescribed mixed charge-matrix '
            'contact and an explicit equation self-contact subtraction through all kernel strata.',
            'Use the original undivided Majorana minors at physical block width b. Surplus ordinary rows retain their original unbounded coefficient.',
            'Establish both renormalized field equations in one continuum functional, all composite contacts and the current-channel equation-of-motion replacement.'),
}


def run(*args):
    return subprocess.check_output(args, cwd=ROOT).decode().strip()


def checked(condition, message):
    if not condition:
        raise ValueError(message)


def module(path):
    spec = importlib.util.spec_from_file_location('overlap_reassessment_manager', path)
    result = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(result)
    return result


def build(manager):
    raw = subprocess.check_output(['git', 'show', BASE + ':n1/milestones/ledger.json'], cwd=ROOT)
    checked(manager.git_blob(raw) == BASE_LEDGER, 'The published scoring baseline differs from its immutable blob.')
    data = json.loads(raw, parse_float=Fraction)
    outcome = copy.deepcopy(data)
    by_id = {item['id']: item for item in outcome['milestones']}
    source_ids = {source['id'] for source in outcome['evidence']}
    checked(run('git', 'show', '-s', '--format=%s', RESEARCH_MERGE).startswith('Merge pull request #394 '),
            'Unexpected research integration commit.')
    for rev in (BASE, RESEARCH_MERGE):
        if rev not in outcome['main_evidence_commits']:
            outcome['main_evidence_commits'].append(rev)
    outcome['assessed_main'] = RESEARCH_MERGE
    outcome['assessed_main_tree'] = run('git', 'rev-parse', RESEARCH_MERGE + '^{tree}')
    outcome['route_assessment_scopes'][ROUTE].update(assessed_main=RESEARCH_MERGE,
                                                    latest_scope_review_commit=RESEARCH_MERGE)

    def source(name, commit, blob, kind, number):
        path = RESEARCH + name
        identifier = commit + ':' + path
        checked(run('git', 'rev-parse', identifier) == blob, 'Scientific blob mismatch: ' + name)
        if identifier not in source_ids:
            outcome['evidence'].append(dict(id=identifier, path=path, commit=commit, blob_sha=blob,
                kind=kind, availability='assessed_main', pull_request=number,
                url='https://github.com/' + REPO + '/blob/' + commit + '/' + path))
            source_ids.add(identifier)
        return identifier

    review = source(REVIEW, RESEARCH_MERGE, REVIEW_BLOB, 'scope_review', RESEARCH_PR)
    for gate, (names, covered, hypotheses, missing) in CLAIMS.items():
        milestone = by_id[gate]
        state = milestone['routes'][ROUTE]
        checked(state['status'] == 'open' and milestone['weight'] == 1, gate + ' baseline changed.')
        refs = []
        for name in names:
            proof_file = name + '.md'
            scope_file = ('review20_acceptance' if name == 'sources20_temporal_forms' else name + '_review') + '.md'
            for filename, kind in ((proof_file, 'proof_note'), (scope_file, 'scope_review')):
                identifier = source(filename, BASE, PINS[filename], kind, None)
                refs.append(dict(source=identifier, sections='Entire file at the reviewed cutoff and source scope',
                                 scope=covered if kind == 'proof_note' else 'Independent review of ' + proof_file))
        refs.append(dict(source=review, sections=gate, scope=covered + ' Remaining condition: ' + missing))
        state.update(status='partial', partial_status_review=review, closure_note=covered,
                     remaining_condition=missing, next_action=missing)
        state['hypothesis_checks'].append(hypotheses)
        state['closure_evidence'].extend(refs)
        milestone['evidence'].extend(ref for ref in refs if ref not in milestone['evidence'])
    outcome['review_scope'] += (' The separately signed overlap reassessment accepts default partial '
        'status for B03, B07, D04 and E10. Its restricted temporal, spatial-limit, balanced continuum '
        'and equation-contact results each earn one half point. No atom has newly completed.')
    errors = manager.validate(outcome)
    checked(not errors, '\n'.join(errors))
    assessment = manager.assess(outcome)
    checked(assessment['route_scores'][ROUTE] == Fraction(204, 5)
            and assessment['route_credit_breakdown'][ROUTE]['completed_weight'] == Fraction(184, 5)
            and assessment['main_only_route_scores'][ROUTE] == Fraction(134, 5),
            'Wrong overlap total or evidence availability.')
    return outcome


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--write', action='store_true', help='Write the checked candidate on the original baseline.')
    args = parser.parse_args()
    manager = module(HERE / 'manage.py')
    outcome = build(manager)
    result = manager.assess(outcome)
    print('Overlap', result['route_scores'][ROUTE], 'main-only', result['main_only_route_scores'][ROUTE],
          'headline', result['headline_score'])
    if args.write:
        checked(manager.git_blob((HERE / 'ledger.json').read_bytes()) == BASE_LEDGER,
                'Reaudit the changed working ledger instead of overwriting it.')
        products = manager.products(outcome)
        for name, contents in {'ledger.json': manager.exact_json(outcome) + '\n', **products}.items():
            (HERE / name).write_text(contents)


if __name__ == '__main__':
    main()
