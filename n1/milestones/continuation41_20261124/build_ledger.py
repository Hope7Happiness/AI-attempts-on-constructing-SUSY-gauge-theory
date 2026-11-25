#!/usr/bin/env python3
"""Append reviewed goal41 evidence without changing any milestone or score.

Author: ChatGPT, GPT-6 Astra Pro, /root; operator Li Botao.
This is an accounting/provenance builder, not mathematical verification.
The default requires all three immutable, separately reviewed packets.
"""
from pathlib import Path
import argparse
import copy
import hashlib
import importlib.util
import json

HERE = Path(__file__).resolve().parent


def load(path):
    return json.loads(path.read_text())


def digest(data):
    return {'bytes': len(data), 'git_blob': hashlib.sha1(
        b'blob ' + str(len(data)).encode() + b'\0' + data).hexdigest(),
        'sha256': hashlib.sha256(data).hexdigest()}


def exact_append(destination, incoming, key=None):
    before = copy.deepcopy(destination)
    for record in incoming:
        if key is not None:
            matches = [item for item in destination if item[key] == record[key]]
            assert len(matches) <= 1
            if matches:
                assert matches[0] == record, ('conflicting identity', record[key])
                continue
        elif record in destination:
            continue
        destination.append(copy.deepcopy(record))
    assert destination[:len(before)] == before


def frozen(milestone):
    return {key: value for key, value in milestone.items()
            if key not in {'evidence', 'input_notes'}}


def kind(path):
    name = Path(path).name
    if name == 'README.md':
        return 'status_note'
    if name.endswith('.md'):
        return 'scope_review' if 'review' in name else 'proof_note'
    if name.endswith('.py'):
        return 'verification_script'
    if name.endswith('certificate.json'):
        return 'finite_certificate'
    if name.endswith('.json'):
        return 'verification_record'
    raise ValueError(path)


def write(path, value):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(value, ensure_ascii=False, indent=2) + '\n')


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--prepare', action='store_true',
                        help='Build only the existing 716-record union; register no new packets')
    args = parser.parse_args()
    input_files = {'base': ('base575.json', 'fb699eba7cd7d666fb4fd6b575b505843ac87d52'),
                   'own': ('own693.json', 'cccaf8478f4964dc914879ff6bed8f3a2a506885'),
                   'canonical': ('canonical598.json', '31fbb957081002731fb73ab039fc95714fb9db8d')}
    source = {}
    for label, (name, expected) in input_files.items():
        path = HERE / 'inputs' / name
        assert digest(path.read_bytes())['git_blob'] == expected, name
        source[label] = load(path)
    base, own, canonical = (source[label] for label in ('base', 'own', 'canonical'))
    assert [len(x['evidence']) for x in (base, own, canonical)] == [575, 693, 598]
    assert canonical['evidence'][:575] == base['evidence']
    own_records = {record['id']: record for record in own['evidence']}
    canonical_records = {record['id']: record for record in canonical['evidence']}
    assert own_records.keys() & canonical_records.keys() == {record['id'] for record in base['evidence']}
    assert all(own_records[record['id']] == canonical_records[record['id']] == record
               for record in base['evidence'])
    result = copy.deepcopy(own)
    for key in base:
        if key in {'evidence', 'assessment_updates', 'evidence_branches', 'milestones'}:
            continue
        if key == 'review_scope':
            assert canonical[key] == base[key] and own[key].startswith(base[key])
        else:
            assert own[key] == canonical[key] == base[key], key
    for key in ('evidence', 'assessment_updates', 'evidence_branches'):
        exact_append(result[key], canonical[key], 'id' if key == 'evidence' else None)
    assert len(result['evidence']) == 716
    for original, preserved, incoming, combined in zip(
            base['milestones'], own['milestones'], canonical['milestones'], result['milestones'], strict=True):
        assert frozen(original) == frozen(preserved) == frozen(incoming)
        for key in ('evidence', 'input_notes'):
            assert incoming[key][:len(original[key])] == original[key]
            assert all(value in preserved[key] for value in original[key])
            exact_append(combined[key], incoming[key])
    initial_union = copy.deepcopy(result)
    config = None
    new_records, packet_summaries = [], []
    if not args.prepare:
        config = load(HERE / 'builder_input.json')
        assert len(config['packets']) == 3
        assert all(packet['ready'] for packet in config['packets'])
        by_milestone = {m['id']: m for m in result['milestones']}
        for packet in config['packets']:
            receipt = load(HERE / packet['receipt'])
            assert len(receipt['commit']) == len(receipt['tree']) == 40
            assert receipt['pr'] == 80 and receipt['score_change'] == 0
            entries = []
            for file in receipt['files']:
                path = file['path']
                assert path.startswith(packet['prefix'])
                if {'input', 'inputs'} & set(Path(path).parts):
                    continue
                entries.append({'id': receipt['commit'] + ':' + path,
                    'path': path, 'commit': receipt['commit'], 'blob_sha': file['sha'],
                    'availability': 'open_pull_request', 'pull_request': 80,
                    'kind': kind(path), 'url': 'https://github.com/' + result['repository']
                    + '/blob/' + receipt['commit'] + '/' + path})
            assert len(entries) == packet['expected_eligible_count']
            assert any(e['kind'] == 'proof_note' for e in entries)
            assert any(e['kind'] == 'scope_review' for e in entries)
            exact_append(result['evidence'], entries, 'id')
            new_records.extend(entries)
            exact_append(result['evidence_branches'], [{
                'pull_request': 80, 'commit': receipt['commit'],
                'state_at_assessment': 'open', 'branch': receipt['branch']}])
            exact_append(result['assessment_updates'], [{
                'commit': receipt['commit'],
                'previous_assessment': '510b290145227725715cff8cd36b0842652beb48',
                'summary': packet['summary'] + ' Every frozen criterion, entire route record and prior evidence object is preserved; scores remain25/26/40.',
                'route_point_deltas': {r['id']: 0 for r in result['routes']}}])
            for milestone_id in packet['milestones']:
                milestone = by_milestone[milestone_id]
                exact_append(milestone['evidence'], [{'source': e['id'],
                    'sections': packet['sections'], 'scope': packet['scope']} for e in entries])
                exact_append(milestone['input_notes'], [packet['note']])
            packet_summaries.append({'key': packet['key'], 'commit': receipt['commit'],
                'tree': receipt['tree'], 'eligible_records': len(entries),
                'files': len(receipt['files']), 'review_claim': 'Separately attributed mathematical reviews remain at the immutable packet pin.'})
    assert len(result['milestones']) == 75
    assert sum(len(m['routes']) for m in result['milestones']) == 225
    assert result['evidence'][:693] == own['evidence']
    assert all(record in result['evidence'] for record in canonical['evidence'])
    assert len({r['id'] for r in result['evidence']}) == len(result['evidence'])
    for old, incoming, current in zip(own['milestones'], canonical['milestones'], result['milestones'], strict=True):
        assert frozen(old) == frozen(incoming) == frozen(current)
        for key in ('evidence', 'input_notes'):
            assert current[key][:len(old[key])] == old[key]
            assert all(value in current[key] for value in incoming[key])
    manager_path = HERE / 'inputs' / 'manage.py'
    spec = importlib.util.spec_from_file_location('goal41_unchanged_manager', manager_path)
    manager = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(manager)
    assert manager.validate(result) == []
    assert manager.assess(result) == manager.assess(own) == manager.assess(canonical)
    scores = {route['id']: sum(m['weight'] for m in result['milestones']
               if m['routes'][route['id']]['status'] == 'complete') for route in result['routes']}
    assert scores == {'native_original': 25, 'native_corners': 26, 'wilson_majorana': 40}
    stage = HERE / ('preparatory' if args.prepare else 'stage') / 'n1' / 'milestones'
    write(stage / 'ledger.json', result)
    (stage / 'manage.py').write_bytes(manager_path.read_bytes())
    for name, content in manager.products(result).items():
        (stage / name).write_text(content)
    assert digest((stage / 'assessment.json').read_bytes())['git_blob'] == 'e28fe3f28260cc4fa3f0dbc7969bb96ac854e729'
    # Frozen material includes complete route records and all criterion/dependency fields.
    frozen_bytes = json.dumps([frozen(m) for m in result['milestones']],
                             sort_keys=True, ensure_ascii=False, separators=(',', ':')).encode()
    report = {'human_operator': 'Li Botao', 'author': 'ChatGPT, GPT-6 Astra Pro, /root',
        'date': '2026-11-24 America/Los_Angeles', 'preparatory_only': args.prepare,
        'source_ledgers': {label: {'file': name, 'git_blob': sha} for label, (name, sha) in input_files.items()},
        'counts': {'base': 575, 'preserved_own': 693, 'canonical': 598,
                   'canonical_appended': 23, 'union_before_new_science': 716,
                   'new_records': len(new_records), 'total': len(result['evidence']),
                   'frozen_milestones': 75, 'entire_route_records': 225},
        'candidate': digest((stage / 'ledger.json').read_bytes()),
        'assessment': digest((stage / 'assessment.json').read_bytes()),
        'frozen_fields_sha256': hashlib.sha256(frozen_bytes).hexdigest(),
        'all_693_prior_records_unchanged_prefix': True,
        'all_598_canonical_records_preserved': True,
        'all_entire_route_records_unchanged': True, 'route_scores': scores,
        'new_scientific_packets': packet_summaries, 'new_evidence': new_records,
        'scope': 'Author accounting assertions; distinct final preservation review is required. No mathematical theorem or score increase is certified by this program.'}
    write(HERE / ('preparatory_certificate.json' if args.prepare else 'integration_certificate.json'), report)
    print(json.dumps({'status': 'PASS', 'preparatory': args.prepare,
        'counts': report['counts'], 'ledger_blob': report['candidate']['git_blob'],
        'frozen_fields_sha256': report['frozen_fields_sha256'], 'scores': scores}, indent=2))


if __name__ == '__main__':
    main()
