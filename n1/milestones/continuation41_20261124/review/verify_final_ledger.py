"""Distinct final ledger/provenance audit, retaining all author files.

Reviewer: ChatGPT, GPT-6 Astra Pro, /root/milestone_route_audit.
This validates the 749-record ledger and published scientific evidence.
It does not accept the later branch-tree/coordination-file composition.
"""
from copy import deepcopy
from pathlib import Path
import hashlib
import importlib.util
import json
import shutil
import subprocess
import sys
import tempfile

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
INPUTS = ROOT / 'inputs'
STAGE = ROOT / 'stage' / 'n1' / 'milestones'
PREPARATORY = ROOT / 'preparatory' / 'n1' / 'milestones'
DECODER = json.JSONDecoder()


def git_blob(data):
    return hashlib.sha1(b'blob ' + str(len(data)).encode() + b'\0' + data).hexdigest()


def record(path):
    data = path.read_bytes()
    return {'path': str(path.relative_to(ROOT)), 'bytes': len(data),
            'git_blob': git_blob(data), 'sha256': hashlib.sha256(data).hexdigest()}


def canonical_hash(value):
    return hashlib.sha256(json.dumps(value, ensure_ascii=False, sort_keys=True,
                                     separators=(',', ':')).encode()).hexdigest()


def skip_space(text, position):
    while position < len(text) and text[position] in ' \r\n\t':
        position += 1
    return position


def object_fields(text, position):
    """Locate exact raw JSON value spans without changing their serialization."""
    assert text[position] == '{'
    position = skip_space(text, position + 1)
    result = {}
    while text[position] != '}':
        key, position = DECODER.raw_decode(text, position)
        assert isinstance(key, str) and key not in result
        position = skip_space(text, position)
        assert text[position] == ':'
        start = skip_space(text, position + 1)
        _, end = DECODER.raw_decode(text, start)
        result[key] = (start, end)
        position = skip_space(text, end)
        if text[position] == ',':
            position = skip_space(text, position + 1)
        else:
            assert text[position] == '}'
    return result


def array_values(text, position):
    assert text[position] == '['
    position = skip_space(text, position + 1)
    result = []
    while text[position] != ']':
        start = position
        _, end = DECODER.raw_decode(text, start)
        result.append((start, end))
        position = skip_space(text, end)
        if text[position] == ',':
            position = skip_space(text, position + 1)
        else:
            assert text[position] == ']'
    return result


def raw_records(text):
    top = object_fields(text, skip_space(text, 0))
    milestones = {}
    for start, end in array_values(text, top['milestones'][0]):
        fields = object_fields(text, start)
        identifier = json.loads(text[slice(*fields['id'])])
        assert identifier not in milestones
        routes = object_fields(text, fields['routes'][0])
        milestones[identifier] = {
            'fields': {key: text[slice(*span)] for key, span in fields.items()},
            'routes': {key: text[slice(*span)] for key, span in routes.items()}}
    evidence = []
    for start, end in array_values(text, top['evidence'][0]):
        raw = text[start:end]
        evidence.append((json.loads(raw)['id'], raw))
    return milestones, evidence


def append_exact(first, second):
    result = deepcopy(first)
    for value in second:
        if value not in result:
            result.append(deepcopy(value))
    return result


def independently_classified_kind(path):
    name = Path(path).name
    if name == 'README.md':
        return 'status_note'
    if name.endswith('.md'):
        return 'scope_review' if 'review' in name else 'proof_note'
    if name.endswith('.py'):
        return 'verification_script'
    if name.endswith('certificate.json'):
        return 'finite_certificate'
    assert name.endswith('.json')
    return 'verification_record'


expected_inputs = {'base575': 'fb699eba7cd7d666fb4fd6b575b505843ac87d52',
                   'own693': 'cccaf8478f4964dc914879ff6bed8f3a2a506885',
                   'canonical598': '31fbb957081002731fb73ab039fc95714fb9db8d'}
expected_manager = 'cc41678f81f75af08e8f921c6f98e110260cda5e'
expected_assessment = 'e28fe3f28260cc4fa3f0dbc7969bb96ac854e729'
expected_candidate = '0f9ead12df1a9c2914e8057c5200fc7534fa32b2'
documents = {}
texts = {}
input_hashes = {}
for name, blob in expected_inputs.items():
    path = INPUTS / (name + '.json')
    input_hashes[name] = record(path)
    assert input_hashes[name]['git_blob'] == blob
    texts[name] = path.read_text()
    documents[name] = json.loads(texts[name])
base, own, canonical = (documents[name] for name in expected_inputs)
assert record(INPUTS / 'manage.py')['git_blob'] == expected_manager
preparatory = json.loads((PREPARATORY / 'ledger.json').read_text())
assert record(PREPARATORY / 'ledger.json')['git_blob'] == 'd791c7312bdce866c6339176bf6846bd65b5faa4'
candidate_path = STAGE / 'ledger.json'
candidate_bytes = candidate_path.read_bytes()
assert git_blob(candidate_bytes) == expected_candidate
candidate = json.loads(candidate_bytes)
texts['candidate'] = candidate_bytes.decode()

before_author = {str(path.relative_to(ROOT)): record(path) for path in
                 [ROOT / 'build_ledger.py', ROOT / 'builder_input.json',
                  ROOT / 'integration_certificate.json', *sorted((ROOT / 'receipts').glob('*.json')),
                  *sorted(STAGE.iterdir())] if path.is_file()}

base_index = {x['id']: x for x in base['evidence']}
own_index = {x['id']: x for x in own['evidence']}
canonical_index = {x['id']: x for x in canonical['evidence']}
assert len(base_index) == 575 and len(own_index) == 693 and len(canonical_index) == 598
assert set(own_index) & set(canonical_index) == set(base_index)
for identifier in base_index:
    assert base_index[identifier] == own_index[identifier] == canonical_index[identifier]
expected_union = deepcopy(own)
for field in ('evidence', 'assessment_updates', 'evidence_branches'):
    expected_union[field] = append_exact(own[field], canonical[field])
canonical_by_id = {x['id']: x for x in canonical['milestones']}
for item in expected_union['milestones']:
    for field in ('evidence', 'input_notes'):
        item[field] = append_exact(item[field], canonical_by_id[item['id']][field])
assert expected_union == preparatory and len(expected_union['evidence']) == 716
assert candidate['evidence'][:716] == expected_union['evidence']
assert candidate['evidence'][:693] == own['evidence']
candidate_index = {x['id']: x for x in candidate['evidence']}
assert len(candidate_index) == len(candidate['evidence']) == 749
assert all(candidate_index[x['id']] == x for x in canonical['evidence'])

frozen_keys = [key for key in base['milestones'][0] if key not in ('evidence', 'input_notes')]
criteria_keys = [key for key in frozen_keys if key != 'routes']
frozen = [{key: x[key] for key in frozen_keys} for x in base['milestones']]
for ledger in (own, canonical, preparatory, candidate):
    assert [{key: x[key] for key in frozen_keys} for x in ledger['milestones']] == frozen
assert len(frozen) == 75 and sum(len(x['routes']) for x in frozen) == 225

# Raw preservation checks are separate from JSON-object equality.
raw = {name: raw_records(text) for name, text in texts.items()}
raw_route_checks = 0
raw_criterion_checks = 0
for identifier, expected_raw in raw['base575'][0].items():
    for name in ('own693', 'canonical598', 'candidate'):
        actual_raw = raw[name][0][identifier]
        for key in criteria_keys:
            assert actual_raw['fields'][key] == expected_raw['fields'][key]
        assert actual_raw['fields']['routes'] == expected_raw['fields']['routes']
        assert actual_raw['routes'] == expected_raw['routes']
    raw_criterion_checks += len(criteria_keys)
    raw_route_checks += len(expected_raw['routes'])
assert raw_route_checks == 225 and raw_criterion_checks == 750
assert raw['candidate'][1][:693] == raw['own693'][1]
raw_candidate_evidence = dict(raw['candidate'][1])
assert all(raw_candidate_evidence[identifier] == value for identifier, value in raw['canonical598'][1])

remote = json.loads((HERE / 'final_remote_pins.json').read_text())
remote_packets = {x['key']: x for x in remote['scientific_commits']}
config = json.loads((ROOT / 'builder_input.json').read_text())
assert config['canonical_snapshot'] == '510b290145227725715cff8cd36b0842652beb48'
assert config['own_snapshot'] == '142bad0080b4ea32ebae6426d870f1d0d2dc4c07'
assert [p['expected_eligible_count'] for p in config['packets']] == [5, 12, 16]
expected = deepcopy(expected_union)
new_records = []
packet_checks = []
for packet in config['packets']:
    assert packet['ready'] is True
    receipt_path = ROOT / packet['receipt']
    receipt = json.loads(receipt_path.read_text())
    key = receipt_path.stem
    retrieved = remote_packets[key]
    assert receipt['commit'] == retrieved['commit']
    assert receipt['tree'] == retrieved['tree'] == retrieved['remote_commit_tree']
    assert retrieved['parent'] == [receipt['parent']]
    assert retrieved['truncated'] is False and retrieved['changed'] == []
    assert retrieved['all_original_own_blobs_preserved'] is True
    assert retrieved['assessment_sha'] == expected_assessment
    assert receipt['score_change'] == 0 and receipt['pr'] == 80
    remote_entries = {x['path']: x for x in retrieved['packet_entries']}
    assert len(receipt['files']) == len(remote_entries)
    assert {x['path'] for x in receipt['files']} == set(remote_entries)
    entries = []
    archive_count = 0
    for item in receipt['files']:
        path = item['path']
        assert path.startswith(packet['prefix'])
        assert item['sha'] == remote_entries[path]['sha']
        if {'input', 'inputs'} & set(Path(path).parts):
            archive_count += 1
            continue
        entry = {'id': receipt['commit'] + ':' + path, 'path': path,
                 'commit': receipt['commit'], 'blob_sha': item['sha'],
                 'availability': 'open_pull_request', 'pull_request': 80,
                 'kind': independently_classified_kind(path),
                 'url': 'https://github.com/' + candidate['repository'] + '/blob/' + receipt['commit'] + '/' + path}
        assert entry['id'] not in {x['id'] for x in expected['evidence']}
        entries.append(entry)
    assert len(entries) == packet['expected_eligible_count']
    assert any(x['kind'] == 'proof_note' for x in entries)
    assert any(x['kind'] == 'scope_review' for x in entries)
    new_records.extend(entries)
    expected['evidence'].extend(deepcopy(entries))
    expected['evidence_branches'].append({'pull_request': 80, 'commit': receipt['commit'],
                                         'state_at_assessment': 'open', 'branch': receipt['branch']})
    expected['assessment_updates'].append({
        'commit': receipt['commit'], 'previous_assessment': config['canonical_snapshot'],
        'summary': packet['summary'] + ' Every frozen criterion, entire route record and prior evidence object is preserved; scores remain25/26/40.',
        'route_point_deltas': {x['id']: 0 for x in candidate['routes']}})
    by_id = {x['id']: x for x in expected['milestones']}
    for identifier in packet['milestones']:
        by_id[identifier]['evidence'].extend({'source': x['id'], 'sections': packet['sections'],
                                               'scope': packet['scope']} for x in entries)
        by_id[identifier]['input_notes'].append(packet['note'])
    packet_checks.append({'key': packet['key'], 'receipt': record(receipt_path),
                          'commit': receipt['commit'], 'tree': receipt['tree'],
                          'parent': receipt['parent'], 'all_remote_packet_files_checked': len(remote_entries),
                          'excluded_archive_files': archive_count, 'registered_evidence': len(entries),
                          'all_prior_remote_blobs_preserved': retrieved['preserved_old_blobs'],
                          'scope_reviewed': True})
assert len(new_records) == 33 and candidate['evidence'][716:] == new_records
assert candidate == expected

spec = importlib.util.spec_from_file_location('independent_final_ledger_manager', INPUTS / 'manage.py')
manager = importlib.util.module_from_spec(spec)
spec.loader.exec_module(manager)
assert manager.validate(candidate) == []
assessment = manager.assess(candidate)
assert assessment == manager.assess(own) == manager.assess(canonical)
independent_scores = {route['id']: sum(x['weight'] for x in candidate['milestones']
                                     if x['routes'][route['id']]['status'] == 'complete')
                      for route in candidate['routes']}
assert independent_scores == assessment['route_scores'] == {
    'native_original': 25, 'native_corners': 26, 'wilson_majorana': 40}
assert record(STAGE / 'manage.py')['git_blob'] == expected_manager
generated = {}
for name, contents in manager.products(candidate).items():
    assert (STAGE / name).read_bytes() == contents.encode()
    generated[name] = record(STAGE / name)
assert generated['assessment.json']['git_blob'] == expected_assessment
check = subprocess.run([sys.executable, '-I', '-B', str(STAGE / 'manage.py'), 'check'],
                       cwd=ROOT, text=True, capture_output=True, check=True)

# Execute the author's complete builder only in an isolated copy.
with tempfile.TemporaryDirectory(prefix='isolated_final_builder_', dir=HERE) as temporary:
    temporary = Path(temporary)
    for name in ('build_ledger.py', 'builder_input.json'):
        shutil.copy2(ROOT / name, temporary / name)
    for name in ('inputs', 'receipts'):
        shutil.copytree(ROOT / name, temporary / name, ignore=shutil.ignore_patterns('__pycache__'))
    replay = subprocess.run([sys.executable, '-I', '-B', str(temporary / 'build_ledger.py')],
                            cwd=temporary, text=True, capture_output=True, check=True)
    replay_stage = temporary / 'stage' / 'n1' / 'milestones'
    for path in STAGE.iterdir():
        if path.is_file():
            assert (replay_stage / path.name).read_bytes() == path.read_bytes()
    assert (temporary / 'integration_certificate.json').read_bytes() == (ROOT / 'integration_certificate.json').read_bytes()

author_certificate = json.loads((ROOT / 'integration_certificate.json').read_text())
assert author_certificate['candidate']['git_blob'] == expected_candidate
assert author_certificate['new_evidence'] == new_records
assert author_certificate['frozen_fields_sha256'] == canonical_hash(frozen)
assert author_certificate['counts'] == {'base': 575, 'preserved_own': 693, 'canonical': 598,
    'canonical_appended': 23, 'union_before_new_science': 716, 'new_records': 33,
    'total': 749, 'frozen_milestones': 75, 'entire_route_records': 225}
assert author_certificate['route_scores'] == independent_scores
for name in expected_inputs:
    assert record(INPUTS / (name + '.json')) == input_hashes[name]
for relative, previous in before_author.items():
    assert record(ROOT / relative) == previous
assert candidate_path.read_bytes() == candidate_bytes

certificate = {
    'schema_version': 1,
    'reviewer': 'ChatGPT, GPT-6 Astra Pro, delegated agent /root/milestone_route_audit',
    'builder_author': 'ChatGPT, GPT-6 Astra Pro, coordinating agent /root',
    'human_operator': 'Li Botao', 'date': '2026-11-24', 'timezone': 'America/Los_Angeles',
    'scope': 'Final 749-record ledger, generated documents and three immutable scientific packets; later branch composition pending.',
    'candidate': record(candidate_path),
    'input_ledgers': input_hashes,
    'author_builder': before_author['build_ledger.py'],
    'author_builder_input': before_author['builder_input.json'],
    'author_integration_certificate': before_author['integration_certificate.json'],
    'remote_pin_receipt': record(HERE / 'final_remote_pins.json'),
    'evidence_counts': {'base': 575, 'own_prefix': 693, 'canonical': 598,
                        'preserved_union': 716, 'new_scientific_records': 33, 'total': 749},
    'all_693_records_unchanged_prefix': True,
    'all_598_canonical_records_unchanged': True,
    'all_716_union_records_unchanged_prefix': True,
    'all_693_prior_evidence_raw_json_values_unchanged': True,
    'all_598_canonical_evidence_raw_json_values_unchanged': True,
    'frozen_milestones': 75,
    'frozen_criterion_fields': criteria_keys,
    'raw_frozen_criterion_values_checked': raw_criterion_checks,
    'full_raw_route_objects_checked': raw_route_checks,
    'frozen_fields_canonical_sha256': canonical_hash(frozen),
    'raw_frozen_criteria_and_routes_sha256': canonical_hash({identifier: {
        'criteria': {key: item['fields'][key] for key in criteria_keys}, 'routes': item['routes']}
        for identifier, item in raw['candidate'][0].items()}),
    'source_packets': packet_checks,
    'all_remote_packet_files_verified': sum(x['all_remote_packet_files_checked'] for x in packet_checks),
    'all_new_scientific_source_blobs_verified': 33,
    'registered_archived_input_files': 0,
    'generated_documents_byte_exact': generated,
    'assessment_unchanged': expected_assessment,
    'route_scores': independent_scores,
    'manager_check': json.loads(check.stdout),
    'isolated_author_builder_replay': json.loads(replay.stdout),
    'isolated_builder_all_generated_bytes_identical': True,
    'input_and_author_candidate_files_unchanged': True,
    'mathematical_reviews_separately_attributed': True,
    'milestone_status_or_score_change': False,
    'final_ledger_accepted': True,
    'later_branch_composition_accepted': False,
}
(HERE / 'final_integrity_certificate.json').write_text(json.dumps(certificate, indent=2) + '\n')
print(json.dumps({key: certificate[key] for key in
                  ('candidate', 'evidence_counts', 'raw_frozen_criterion_values_checked',
                   'full_raw_route_objects_checked', 'all_remote_packet_files_verified',
                   'all_new_scientific_source_blobs_verified', 'route_scores',
                   'isolated_builder_all_generated_bytes_identical', 'final_ledger_accepted',
                   'later_branch_composition_accepted')}, indent=2))
