#!/usr/bin/env python3
"""Replay the default partial assessment of B09, B10, D02 and E15 on the adjoint overlap route."""
import argparse
from fractions import Fraction
import json
from pathlib import Path
import runpy
import subprocess

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
ROUTE = 'adjoint_overlap'
BASE = '0acc69808af8b13c9debd8e7877c358b0773c0d3'
BASE_LEDGER = '72df410036568f99c02d03ffa18bf4588875d404'
RESEARCH = '87398827de511ce65aa1c63c0bcf69700bc5cd09'
RESEARCH_PR = 405
DIRECTORY = 'n1/research/overlap_adjoint_20261205/'
# Historical entries already registered keep their original evidence IDs and metadata.
SOURCES = {
    'uv20_exact_blocking': ('6893ea6b1ddaade4a07e1bf34d35a4c49ae75095', 321, 'f1c9be16f985bef85869c7c86f04981537aa3ca4'),
    'review20_acceptance': ('5c2e42f271f37b54ff561ee345f6cf74fc72be6c', 392, '504caad0e33c95ae4aa2b6cf44d56e88c97be008'),
    'four_space_reflected_spatial_words': ('9e2c304a0486e29dbb836d120b43c9756568f90c', 402, 'e6bc5f14af2224481749680b5a6e9ccca0993ea5'),
    'four_space_reflected_spatial_words_review': ('9e2c304a0486e29dbb836d120b43c9756568f90c', 402, '1d10332966f253aeb920f9967b13be8714990295'),
    'mixed_susy_ghost_chiral_bracket_hierarchy': ('798dabeac642e787ed73229b653cbe9c64ab2b51', 398, '04dec21c4a673b66b2005e420b144d1c67918191'),
    'chiral_bilinear_separation_law': ('5c2e42f271f37b54ff561ee345f6cf74fc72be6c', 392, '8293366e08570ef85a84c8eb35f9a8f85281594c'),
    'temporal_bracket_chiral_mass_profiles': ('569616e2e8ea068660a78af1a216ebce55d594b7', 401, '4b46c97a65c48a73057fabbb276a0561a7f601f8'),
    'temporal_bracket_chiral_mass_profiles_review': ('569616e2e8ea068660a78af1a216ebce55d594b7', 401, 'd3044f5c30d0a54b16e094073e1f9e8de4a0a800'),
    'reflected_blocking_and_bracket_scope_review': (RESEARCH, RESEARCH_PR, '7e3d33d44df00bfbb8236a3ef6a2ed01204fe76c'),
    'fixed_distance_ward_volume': (RESEARCH, RESEARCH_PR, 'de226220e090f1900c02f9c4ab9d61177ef32bfa'),
    'fixed_distance_ward_volume_review': (RESEARCH, RESEARCH_PR, 'eb027f98c2f2fc1b92f75930fddf71e60ca589c1'),
    'fixed_distance_ward_volume_scope_review': (RESEARCH, RESEARCH_PR, '225dece79924f86cdb30e525c850286d1a3af6ec'),
    'physical_valence_rows': (RESEARCH, RESEARCH_PR, '1cb1330193a9581b41e857bd4e9ce38fbb9566d5'),
    'physical_valence_rows_review': (RESEARCH, RESEARCH_PR, 'aac22a1c3250b5c57ac8f728a76a05439f4eb547'),
    'physical_valence_rows_scope_review': (RESEARCH, RESEARCH_PR, 'a57bc865e3ab6c08adb2485ffce1ad2e32e11975'),
}
CLAIMS = {
    'B09': (
        'One bare coupling per spacing gives a zero fitted mass at physical distance one third in every '
        'stated thermal box. On the expanding diagonal the previously established gauge, contact, '
        'center and common-profile reflection tests retain their limits on the original subsequence.',
        'Periodic gauge links and antiperiodic gluinos define the same massless thermal vacuum. The '
        'finite Ward determinant is nonzero on all the stated boxes. Full-density reweighting controls '
        'the physical tests on the prescribed volume window, including saturated configurations.',
        'Uniform interacting conditioning, a matched physical interaction scale, arbitrary ordinary '
        'sources and full reflection positivity on that trajectory remain open.',
        'Bound the Ward determinant at the running coupling and control the remaining physical sources.',
        ('fixed_distance_ward_volume', 'fixed_distance_ward_volume_review'),
        'fixed_distance_ward_volume_scope_review'),
    'B10': (
        'Inserting each whole reflected polynomial before normalized physical blocking preserves its '
        'finite integral, including every source coefficient. In both descriptions the common-profile '
        'spatial Wilson dictionary has the same positive semidefinite limiting Gram matrix.',
        'Use the exact Haar and Majorana disintegration and the original thermal vacuum. Contact and '
        'axial factors stay inside the pushforward, including vacuum-null fields. Positivity uses the '
        'joint four-space limit for the stated spatial words and common time profile.',
        'Arbitrary independent time profiles, odd and saturated reflected source families, and a '
        'complete renormalized all-scale comparison with its counterterms remain uncontrolled.',
        'Establish the full reflected source comparison and match the all-scale counterterms.',
        ('uv20_exact_blocking', 'review20_acceptance', 'four_space_reflected_spatial_words',
         'four_space_reflected_spatial_words_review'),
        'reflected_blocking_and_bracket_scope_review'),
    'D02': (
        'Fixed positive physical valence masses give uniform four-gluino exchange bounds and one '
        'refinement with distributional limits at each fixed degree for at most three bare same-Weyl '
        'rows. Two such bare rows with two matched valence rows yield a strictly nonzero finite-cutoff example.',
        'Keep the original massless vacuum and gauge-covariant valence tests. Their massive inverses '
        'cancel physical row factors in the upper bound. At most three unmodified rows cannot saturate '
        'a singular kernel. The analytic reviewer contributed to the link-locality proof; the separate '
        'scope reviewer independently checked it and the four-row determinant bounds.',
        'Four unmodified rows can saturate a charge-four kernel. Their physical normalization, the '
        'zero valence-mass limit, and nonvanishing of a separated continuum four-point function remain open.',
        'Control the unmodified charge-four numerator and establish the separated continuum limit.',
        ('physical_valence_rows', 'physical_valence_rows_review'),
        'physical_valence_rows_scope_review'),
    'E15': (
        'On time-independent separated chiral mass profiles and smooth spatial gauge spectators the '
        'temporal mixed supersymmetry bracket agrees with its tested gauge, translation and equation '
        'terms. The residual vanishes also on the allowed saturated channels.',
        'Use an odd number of centered same-Weyl mass bilinears, the original antiperiodic spin seam '
        'and undivided Berezin coefficients. Site gauge invariance removes the spatial-link term, the '
        'periodic time sum cancels the clover contact, and skew translation and the projected equation '
        'give the same zero on these profiles.',
        'A renormalized master identity on arbitrary spacetime profiles, control of every allowed '
        'counterterm and quantum anomaly matching for all residual channels remain open.',
        'Control the mixed-bracket residual for time-dependent physical sources with the full counterterm set.',
        ('mixed_susy_ghost_chiral_bracket_hierarchy', 'chiral_bilinear_separation_law',
         'temporal_bracket_chiral_mass_profiles', 'temporal_bracket_chiral_mass_profiles_review'),
        'reflected_blocking_and_bracket_scope_review'),
}


def git(*args):
    return subprocess.check_output(['git', *args], cwd=ROOT)


def require(condition, message):
    if not condition:
        raise ValueError(message)


def build(manager):
    raw = git('show', BASE + ':n1/milestones/ledger.json')
    require(manager['git_blob'](raw) == BASE_LEDGER, 'Incorrect scoring baseline.')
    data = json.loads(raw, parse_float=Fraction)
    before = manager['assess'](data)
    require(before['route_scores'][ROUTE] == Fraction(234, 5), 'Incorrect prior score.')
    git('merge-base', '--is-ancestor', BASE, RESEARCH)
    require(git('show', '-s', '--format=%s', RESEARCH).decode().startswith(f'Merge pull request #{RESEARCH_PR} '),
            'Incorrect scientific integration commit.')
    data['assessed_main'] = RESEARCH
    data['assessed_main_tree'] = git('rev-parse', RESEARCH + '^{tree}').decode().strip()
    data['route_assessment_scopes'][ROUTE].update(assessed_main=RESEARCH, latest_scope_review_commit=RESEARCH)
    known = {item['id']: item for item in data['evidence']}
    refs = {}
    for name, (commit, pr, blob) in SOURCES.items():
        path = DIRECTORY + name + '.md'
        ref = commit + ':' + path
        require(git('rev-parse', RESEARCH + ':' + path).decode().strip() == blob, 'Incorrect scientific pin: ' + name)
        if ref in known:
            require(known[ref]['blob_sha'] == blob and known[ref]['availability'] == 'assessed_main',
                    'Incorrect historical source: ' + name)
        else:
            require(git('rev-parse', ref).decode().strip() == blob, 'Incorrect historical pin: ' + name)
            kind = 'scope_review' if name.endswith('_review') else 'proof_note'
            data['evidence'].append(dict(id=ref, path=path, commit=commit, blob_sha=blob, kind=kind,
                                         availability='assessed_main', pull_request=pr,
                                         url=f"https://github.com/{data['repository']}/blob/{commit}/{path}"))
        refs[name] = ref
        if commit not in data['main_evidence_commits']:
            data['main_evidence_commits'].append(commit)
    if BASE not in data['main_evidence_commits']:
        data['main_evidence_commits'].append(BASE)
    earned = {}
    for milestone in data['milestones']:
        for atom, weight in manager['atomic_entries'](milestone):
            gate = atom['id']
            if gate not in CLAIMS:
                continue
            claim, checks, missing, action, files, review = CLAIMS[gate]
            state = atom['routes'][ROUTE]
            require(state['status'] == 'open' and 'grade' not in state, 'Unexpected initial status for ' + gate)
            evidence = [dict(source=refs[name], sections='Application to ' + gate, scope=SOURCE_SCOPE[name])
                        for name in files]
            evidence.append(dict(source=refs[review], sections=gate, scope=claim + ' Remaining condition: ' + missing))
            state.update(status='partial', closure_note=claim, partial_status_review=refs[review],
                         remaining_condition=missing, next_action=action)
            state['hypothesis_checks'].append(checks)
            state['closure_evidence'].extend(evidence)
            milestone['evidence'].extend(evidence)
            earned[gate] = weight * manager['grade_of'](state)
    half = Fraction(1, 2)
    require(earned == {'B09': half, 'B10': half, 'D02': 1, 'E15': half}, 'Incorrect atomic contributions.')
    data['review_scope'] += (' Signed scope reviews accept B09 for the common thermal Ward trajectory, '
                             'B10 for the reflected-form equality through exact blocking, D02 for the '
                             'fixed-mass valence-source hierarchy and E15 for the restricted temporal mixed '
                             'bracket. Their default partial contributions are 0.5, 0.5, 1 and 0.5.')
    errors = manager['validate'](data)
    require(not errors, '\n'.join(errors))
    after = manager['assess'](data)
    for key in ('route_scores', 'main_only_route_scores'):
        require(after[key] == before[key] | {ROUTE: before[key][ROUTE] + sum(earned.values())}, 'Incorrect ' + key)
    require(after['route_credit_breakdown'][ROUTE]['completed_weight'] == Fraction(184, 5), 'Completed weight changed.')
    return data


SOURCE_SCOPE = {
    'fixed_distance_ward_volume': 'Volume-independent massless Ward fit at fixed physical distance and stability of earlier limits.',
    'fixed_distance_ward_volume_review': 'Independent analysis of the thermal residues, exceptional couplings and the allowed volume window.',
    'uv20_exact_blocking': 'Exact normalized blocking of reflected insertions and every coefficient of their source polynomial.',
    'review20_acceptance': 'Verified Haar and Majorana normalization, zero-density strata and original anomalous source transport.',
    'four_space_reflected_spatial_words': 'Positive limiting Gram matrices for spatial Wilson words with the specified common profile.',
    'four_space_reflected_spatial_words_review': 'Independent analysis of the finite spectral bound and its four-space limit.',
    'physical_valence_rows': 'Physical fixed-mass valence-row bounds, link locality, unsaturated kernels and joint subsequential distributions.',
    'physical_valence_rows_review': 'Analytic review of the covariance, physical locality and common refinement. The reviewer contributed to the link-locality argument.',
    'mixed_susy_ghost_chiral_bracket_hierarchy': 'Undivided mixed-bracket identity and fine-index-sector support.',
    'chiral_bilinear_separation_law': 'Strict positivity of the integrated charged cofactor for the stated separated positive profiles.',
    'temporal_bracket_chiral_mass_profiles': 'Absolute temporal cancellation on separated same-Weyl mass profiles including allowed charged sectors.',
    'temporal_bracket_chiral_mass_profiles_review': 'Independent analytic review of the temporal clover sum, equation insertion and translation comparison.',
}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--write', action='store_true', help='Write only on the immutable PR 403 scoring baseline.')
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
