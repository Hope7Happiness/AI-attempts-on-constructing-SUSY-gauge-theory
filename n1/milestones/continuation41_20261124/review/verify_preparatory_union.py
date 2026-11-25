"""Independent preparatory ledger-union audit; no author-file writes.

Reviewer: ChatGPT, GPT-6 Astra Pro, /root/milestone_route_audit.
The final ledger with newly published scientific evidence is outside this
preparatory check. The only outputs are reviewer records in this directory.
"""
from copy import deepcopy
from pathlib import Path
import hashlib
import importlib.util
import json
import subprocess
import sys

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
INPUTS = ROOT / 'inputs'
CANDIDATE = ROOT / 'preparatory' / 'n1' / 'milestones'


def git_blob(data):
    return hashlib.sha1(b'blob ' + str(len(data)).encode() + b'\0' + data).hexdigest()


def record(path):
    data = path.read_bytes()
    return {'path': str(path.relative_to(ROOT)), 'bytes': len(data),
            'git_blob': git_blob(data), 'sha256': hashlib.sha256(data).hexdigest()}


def canonical_hash(value):
    return hashlib.sha256(json.dumps(value, ensure_ascii=False, sort_keys=True,
                                     separators=(',', ':')).encode()).hexdigest()


def union_in_original_order(first, second):
    result = deepcopy(first)
    for value in second:
        if value not in result:
            result.append(deepcopy(value))
    return result


pins = json.loads((HERE / 'remote_pins.json').read_text())
expected_blobs = {
    'base575': 'fb699eba7cd7d666fb4fd6b575b505843ac87d52',
    'own693': 'cccaf8478f4964dc914879ff6bed8f3a2a506885',
    'canonical598': '31fbb957081002731fb73ab039fc95714fb9db8d',
}
expected_counts = {'base575': 575, 'own693': 693, 'canonical598': 598}
expected_manager = 'cc41678f81f75af08e8f921c6f98e110260cda5e'
expected_assessment = 'e28fe3f28260cc4fa3f0dbc7969bb96ac854e729'
expected_candidate = 'd791c7312bdce866c6339176bf6846bd65b5faa4'
before = {name: record(INPUTS / (name + '.json')) for name in expected_blobs}
before['manage'] = record(INPUTS / 'manage.py')
for name, blob in expected_blobs.items():
    assert before[name]['git_blob'] == blob
assert before['manage']['git_blob'] == expected_manager
for remote in pins['file_receipts']:
    expected = (expected_blobs[remote['label']] if remote['file'] == 'ledger.json'
                else expected_manager if remote['file'] == 'manage.py'
                else expected_assessment)
    assert remote['sha'] == expected

documents = {name: json.loads((INPUTS / (name + '.json')).read_text())
             for name in expected_blobs}
base, own, canonical = (documents[name] for name in expected_blobs)
indices = {}
for name, ledger in documents.items():
    items = ledger['evidence']
    assert len(items) == expected_counts[name]
    index = {item['id']: item for item in items}
    assert len(index) == len(items)
    indices[name] = index
shared = set(indices['own693']) & set(indices['canonical598'])
assert shared == set(indices['base575']) and len(shared) == 575
for identifier in shared:
    assert indices['own693'][identifier] == indices['canonical598'][identifier]
    assert indices['own693'][identifier] == indices['base575'][identifier]
assert canonical['evidence'][:575] == base['evidence']
# The base is a shared identity set, not a prefix of the interleaved own history.
assert own['evidence'][:575] != base['evidence']

frozen_keys = tuple(key for key in base['milestones'][0]
                    if key not in ('evidence', 'input_notes', 'routes'))
base_criteria = [{key: item[key] for key in frozen_keys} for item in base['milestones']]
base_routes = {item['id']: item['routes'] for item in base['milestones']}
assert len(base_criteria) == len(base_routes) == 75
assert sum(len(value) for value in base_routes.values()) == 225
for name, ledger in documents.items():
    assert [{key: item[key] for key in frozen_keys} for item in ledger['milestones']] == base_criteria
    assert {item['id']: item['routes'] for item in ledger['milestones']} == base_routes

candidate_bytes = (CANDIDATE / 'ledger.json').read_bytes()
assert git_blob(candidate_bytes) == expected_candidate
candidate = json.loads(candidate_bytes)
expected = deepcopy(own)
new_records = [item for item in canonical['evidence'] if item['id'] not in indices['own693']]
assert len(new_records) == 23
expected['evidence'].extend(deepcopy(new_records))
for field in ('assessment_updates', 'evidence_branches'):
    expected[field] = union_in_original_order(own[field], canonical[field])
canonical_milestones = {item['id']: item for item in canonical['milestones']}
for item in expected['milestones']:
    other = canonical_milestones[item['id']]
    for field in ('evidence', 'input_notes'):
        item[field] = union_in_original_order(item[field], other[field])
assert candidate == expected
assert candidate['evidence'][:693] == own['evidence']
assert len(candidate['evidence']) == 716
candidate_index = {item['id']: item for item in candidate['evidence']}
assert len(candidate_index) == 716
for item in canonical['evidence']:
    assert candidate_index[item['id']] == item
assert [{key: item[key] for key in frozen_keys} for item in candidate['milestones']] == base_criteria
assert {item['id']: item['routes'] for item in candidate['milestones']} == base_routes

# Independently retrieved non-truncated remote Git-tree entries cover all
# 23 canonical additions, with each exact original commit/path/blob preserved.
tree = pins['new_canonical_evidence_tree']
assert tree['truncated'] is False
remote_entries = {item['path']: item for item in tree['entries']}
assert len(remote_entries) == 23
for item in new_records:
    assert item['commit'] == tree['requested_commit']
    assert item['blob_sha'] == remote_entries[item['path']]['sha']

spec = importlib.util.spec_from_file_location('independent_preparatory_manager', INPUTS / 'manage.py')
manager = importlib.util.module_from_spec(spec)
spec.loader.exec_module(manager)
assessments = {}
for name, ledger in list(documents.items()) + [('preparatory716', candidate)]:
    assert manager.validate(ledger) == []
    assessment = manager.assess(ledger)
    assessment_bytes = (json.dumps(assessment, ensure_ascii=False, indent=2) + '\n').encode()
    assert git_blob(assessment_bytes) == expected_assessment
    assert assessment['route_scores'] == {'native_original': 25, 'native_corners': 26,
                                          'wilson_majorana': 40}
    independently_counted = {
        route['id']: sum(item['weight'] for item in ledger['milestones']
                         if item['routes'][route['id']]['status'] == 'complete')
        for route in ledger['routes']}
    assert independently_counted == assessment['route_scores']
    assessments[name] = {'route_scores': independently_counted,
                         'assessment_git_blob': git_blob(assessment_bytes)}
assert record(CANDIDATE / 'manage.py')['git_blob'] == expected_manager
products = manager.products(candidate)
generated_records = {}
for name, content in products.items():
    assert (CANDIDATE / name).read_bytes() == content.encode()
    generated_records[name] = record(CANDIDATE / name)
process = subprocess.run([sys.executable, '-I', '-B', str(CANDIDATE / 'manage.py'), 'check'],
                         cwd=ROOT, check=True, text=True, capture_output=True)

after = {name: record(INPUTS / (name + '.json')) for name in expected_blobs}
after['manage'] = record(INPUTS / 'manage.py')
assert before == after
assert (CANDIDATE / 'ledger.json').read_bytes() == candidate_bytes
milestone_changes = {}
for old, new in zip(own['milestones'], candidate['milestones']):
    assert old['id'] == new['id']
    assert new['evidence'][:len(old['evidence'])] == old['evidence']
    assert new['input_notes'][:len(old['input_notes'])] == old['input_notes']
    if old != new:
        milestone_changes[old['id']] = {
            'changed_fields': [key for key in old if old[key] != new[key]],
            'appended_evidence_references': len(new['evidence']) - len(old['evidence']),
            'appended_input_notes': len(new['input_notes']) - len(old['input_notes'])}

certificate = {
    'schema_version': 1,
    'reviewer': 'ChatGPT, GPT-6 Astra Pro, delegated agent /root/milestone_route_audit',
    'human_operator': 'Li Botao',
    'date': '2026-11-24', 'timezone': 'America/Los_Angeles',
    'scope': 'Preparatory 716-record reconciliation only; no final new-science candidate acceptance.',
    'inputs': before,
    'remote_pin_receipt': record(HERE / 'remote_pins.json'),
    'candidate': record(CANDIDATE / 'ledger.json'),
    'candidate_matches_independent_full_object_union': True,
    'evidence_counts': {'base': 575, 'own': 693, 'canonical': 598,
                        'intersection': 575, 'canonical_only': 23, 'union': 716},
    'shared_full_record_conflicts': [],
    'all_693_objects_are_unchanged_prefix': True,
    'all_598_canonical_objects_present_unchanged': True,
    'base_575_is_shared_identity_set_not_own_prefix': True,
    'frozen_criterion_count': 75,
    'frozen_criterion_fields': list(frozen_keys),
    'frozen_criteria_canonical_sha256': canonical_hash(base_criteria),
    'entire_route_object_count': 225,
    'entire_routes_canonical_sha256': canonical_hash(base_routes),
    'own_evidence_prefix_canonical_sha256': canonical_hash(own['evidence']),
    'union_evidence_canonical_sha256': canonical_hash(candidate['evidence']),
    'new_canonical_source_blobs_verified': 23,
    'appended_canonical_evidence': new_records,
    'milestone_append_changes': milestone_changes,
    'assessments': assessments,
    'generated_documents_byte_exact': generated_records,
    'manager_check': json.loads(process.stdout),
    'input_files_unchanged': True,
    'candidate_files_unchanged': True,
    'new_scientific_packet_evidence_registered': False,
    'final_integration_accepted': False,
}
(HERE / 'preparatory_integrity_certificate.json').write_text(json.dumps(certificate, indent=2) + '\n')
print(json.dumps({key: certificate[key] for key in
                  ('evidence_counts', 'frozen_criterion_count', 'entire_route_object_count',
                   'all_693_objects_are_unchanged_prefix', 'all_598_canonical_objects_present_unchanged',
                   'new_canonical_source_blobs_verified', 'manager_check', 'final_integration_accepted')}, indent=2))
