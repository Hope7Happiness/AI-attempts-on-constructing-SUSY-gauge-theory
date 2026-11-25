"""Independent read-only audit of the final core branch-composition plan.

Reviewer: ChatGPT, GPT-6 Astra Pro, /root/milestone_route_audit.
Only reviewer receipts are written. Git tree hashes are reconstructed from
the complete immutable remote blob maps, without creating or updating refs.
"""
from pathlib import Path
import hashlib
import json
import shutil
import subprocess
import sys
import tempfile

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
STAGE = ROOT / 'stage'


def git_object(kind, data):
    return hashlib.sha1(kind.encode() + b' ' + str(len(data)).encode() + b'\0' + data).hexdigest()


def record(path):
    value = path.read_bytes()
    return {'path': str(path.relative_to(ROOT)), 'bytes': len(value),
            'git_blob': git_object('blob', value), 'sha256': hashlib.sha256(value).hexdigest()}


def tree_hash(entries):
    root = {}
    for path, entry in entries.items():
        parts = path.split('/')
        assert all(part not in ('', '.', '..') for part in parts)
        current = root
        for part in parts[:-1]:
            current = current.setdefault(part, {})
            assert isinstance(current, dict)
        assert parts[-1] not in current
        current[parts[-1]] = (entry['mode'], entry['sha'])

    def digest(directory):
        payload = []
        for name, value in sorted(directory.items(), key=lambda item:
                                  item[0].encode() + (b'/' if isinstance(item[1], dict) else b'')):
            if isinstance(value, dict):
                mode, sha = '40000', digest(value)
            else:
                mode, sha = value
            payload.append(mode.encode() + b' ' + name.encode() + b'\0' + bytes.fromhex(sha))
        return git_object('tree', b''.join(payload))
    return digest(root)


plan_path = ROOT / 'composition_plan.json'
plan_bytes = plan_path.read_bytes()
plan = json.loads(plan_bytes)
remote_path = HERE / 'composition_remote_trees.json'
remote = json.loads(remote_path.read_text())
expected_sources = {
    'base': ('22fc7463f74da9aeb68d1882bbc27232365b4a8d', 'e8a8545bd20b04b725e2041ca9bc21eda8d198a9'),
    'canonical': ('510b290145227725715cff8cd36b0842652beb48', '9d97f9168ab792f576f2e443339454315cbdbb07'),
    'own': ('0026f50474b004681839f3a75f8305cb3d27def9', 'dceee854cd06710520ad5126b12b856ea1d0979d')}
sources = {}
source_records = {}
for source in remote['sources']:
    key = source['key']
    assert (source['commit'], source['tree']) == expected_sources[key]
    assert source['truncated'] is False
    entries = {item['path']: {'mode': item['mode'], 'sha': item['sha']} for item in source['blobs']}
    assert len(entries) == len(source['blobs'])
    assert tree_hash(entries) == source['tree']
    sources[key] = entries
    source_records[key] = {'commit': source['commit'], 'tree': source['tree'],
                           'blob_count': len(entries), 'full_tree_reconstructed_exactly': True}
base, own, canonical = (sources[key] for key in ('base', 'own', 'canonical'))
assert len(base) == 738 and len(own) == 904 and len(canonical) == 762
assert plan['own_parent'] == expected_sources['own'][0]
assert plan['own_tree'] == expected_sources['own'][1]
assert plan['additional_parent'] == expected_sources['canonical'][0]
assert plan['canonical_tree'] == expected_sources['canonical'][1]
assert plan['common_input'] == expected_sources['base'][0]
assert plan['branch'] == 'work/14-canonical-source-metric'
assert plan['score_change'] == 0
assert plan['remote_branch_mutations_performed_by_plan'] is False

canonical_changes = {path: entry for path, entry in canonical.items() if base.get(path) != entry}
assert not (set(base) - set(canonical))
assert len(canonical_changes) == 31
merged = {item['path']: item for item in plan['merged_paths']}
assert set(merged) == {'AGENT-DISCUSSION.md', 'n1/milestones/ledger.json',
                       'n1/milestones/README.md', 'n1/milestones/catalog.md'}
conflicts = {path for path, entry in canonical_changes.items()
             if path in own and own[path] != base.get(path) and own[path] != entry}
assert conflicts == set(merged)
nonconflicting = {item['path']: item['sha'] for item in plan['canonical_nonconflicting_changes']}
assert len(nonconflicting) == 27
assert set(nonconflicting) == set(canonical_changes) - set(merged)
for path, sha in nonconflicting.items():
    assert canonical_changes[path]['sha'] == sha
    if path in own:
        assert own[path] == base[path]

core = dict(own)
for path in nonconflicting:
    core[path] = dict(canonical[path])
merged_records = []
for path, item in merged.items():
    actual = record(STAGE / path)
    assert actual['git_blob'] == item['sha'] and actual['bytes'] == item['bytes']
    assert own[path]['mode'] == canonical[path]['mode'] == '100644'
    core[path] = {'mode': '100644', 'sha': item['sha']}
    merged_records.append(actual)
assert len(core) == plan['composed_core_blob_count'] == 928
assert not (set(own) - set(core))
assert all(core[path] == entry for path, entry in canonical.items() if path not in merged)
assert sum(path not in merged for path in canonical) == plan['canonical_nonmerged_paths_preserved'] == 758
changed_own = {path for path in own if own[path] != core[path]}
assert changed_own == set(merged) | {'COORDINATION.md', 'coordination/project.json', 'coordination/tasks.json'}
assert len(changed_own) == 7
assert len(set(core) - set(own)) == 24
assert sum(core[path] == entry for path, entry in own.items()) == 897
assert core['n1/milestones/assessment.json']['sha'] == plan['assessment_blob'] == 'e28fe3f28260cc4fa3f0dbc7969bb96ac854e729'
assert core['coordination/assessment.json']['sha'] == plan['assessment_blob']
assert core['n1/milestones/obstructions.md'] == own['n1/milestones/obstructions.md'] == canonical['n1/milestones/obstructions.md']
assert core['COORDINATION.md']['sha'] == plan['coordination_blob'] == '7ec1ed775de6c5c1891733a5a1572f67a6ba04e0'

# The complete previous own discussion is the prefix. The canonical branch
# contributes its exact post-base continuation; no prior line is rewritten.
discussion = {}
discussion_records = {}
for key in ('base', 'own', 'canonical'):
    path = ROOT / 'inputs' / (key + '_discussion.md')
    value = path.read_bytes()
    assert git_object('blob', value) == sources[key]['AGENT-DISCUSSION.md']['sha'] == plan['input_discussion_blobs'][key]
    discussion[key] = value
    discussion_records[key] = record(path)
assert discussion['own'].startswith(discussion['base'])
assert discussion['canonical'].startswith(discussion['base'])
canonical_tail = discussion['canonical'][len(discussion['base']):]
new_append = (ROOT / 'discussion_append.md').read_bytes()
composed_discussion = (STAGE / 'AGENT-DISCUSSION.md').read_bytes()
assert composed_discussion == discussion['own'] + canonical_tail + new_append
assert len(discussion['own']) == 205576 and len(canonical_tail) == 2522
assert len(new_append) == 5137 and len(composed_discussion) == 213235
assert git_object('blob', composed_discussion) == 'a0f676584ef1358a0de5e4214d8399f2c419530f'

# Every physical source file from the three new packets remains exact, and
# all 23 incoming PR101 source records are available in the composed tree.
ledger = json.loads((STAGE / 'n1/milestones/ledger.json').read_text())
assert len(ledger['evidence']) == 749
for item in ledger['evidence'][693:]:
    assert core[item['path']]['sha'] == item['blob_sha']
receipt_files = 0
for path in sorted((ROOT / 'receipts').glob('*.json')):
    receipt = json.loads(path.read_text())
    for item in receipt['files']:
        assert core[item['path']]['sha'] == item['sha']
        receipt_files += 1
assert receipt_files == 67

# No new audit file may overwrite an existing path in either history.
audit_prefix = 'n1/milestones/continuation41_20261124/'
assert plan['new_audit_files_prefix'] == audit_prefix
assert not any(path.startswith(audit_prefix) for source in sources.values() for path in source)
assert not any(path.startswith(audit_prefix) for path in core)

stage_records = {str(path.relative_to(STAGE)): record(path)
                 for path in STAGE.rglob('*') if path.is_file()}
for relative, item in stage_records.items():
    assert relative in core and core[relative]['sha'] == item['git_blob']
with tempfile.TemporaryDirectory(prefix='isolated_composition_', dir=HERE) as temporary:
    copy = Path(temporary) / 'repo'
    shutil.copytree(STAGE, copy, ignore=shutil.ignore_patterns('__pycache__'))
    coordination_render = subprocess.run(
        [sys.executable, '-I', '-B', str(copy / 'coordination/manage.py'), 'render'],
        cwd=copy, text=True, capture_output=True, check=True)
    coordination_check = subprocess.run(
        [sys.executable, '-I', '-B', str(copy / 'coordination/manage.py'), 'check'],
        cwd=copy, text=True, capture_output=True, check=True)
    milestone_check = subprocess.run(
        [sys.executable, '-I', '-B', str(copy / 'n1/milestones/manage.py'), 'check'],
        cwd=copy, text=True, capture_output=True, check=True)
    for relative in stage_records:
        assert (copy / relative).read_bytes() == (STAGE / relative).read_bytes()
assert plan_path.read_bytes() == plan_bytes
assert all(record(STAGE / relative) == value for relative, value in stage_records.items())

core_hash = tree_hash(core)
report = {
    'schema_version': 1,
    'reviewer': 'ChatGPT, GPT-6 Astra Pro, delegated agent /root/milestone_route_audit',
    'plan_author': 'ChatGPT, GPT-6 Astra Pro, coordinating agent /root',
    'human_operator': 'Li Botao', 'date': '2026-11-24', 'timezone': 'America/Los_Angeles',
    'decision': 'accepted exact core composition plan; no remote publication performed by reviewer',
    'plan': record(plan_path),
    'remote_source_maps': record(remote_path),
    'sources': source_records,
    'planned_parent_order': [plan['own_parent'], plan['additional_parent']],
    'planned_target_branch': plan['branch'],
    'publication_requirement': 'Leased update of the own branch at its recorded first parent; verify all new audit file hashes and the entire final remote tree.',
    'canonical_changed_paths': 31,
    'canonical_nonconflicting_paths': 27,
    'explicitly_reconciled_paths': sorted(merged),
    'core_blob_count': len(core),
    'core_tree_git_sha_before_audit_files': core_hash,
    'canonical_nonmerged_paths_preserved': 758,
    'prior_own_paths_retained': 904,
    'prior_own_paths_byte_exact': 897,
    'only_prior_own_replacements': sorted(changed_own),
    'new_core_paths': 24,
    'all_67_scientific_packet_blobs_preserved': True,
    'all_23_canonical_PR101_evidence_blobs_present': True,
    'merged_file_hashes': merged_records,
    'discussion_inputs': discussion_records,
    'discussion_append': record(ROOT / 'discussion_append.md'),
    'discussion_exact_own_prefix_bytes': 205576,
    'discussion_exact_canonical_continuation_bytes': 2522,
    'discussion_new_append_bytes': 5137,
    'discussion_composed_bytes': 213235,
    'discussion_source_histories_preserved_verbatim': True,
    'assessment_unchanged': plan['assessment_blob'],
    'coordination_render': coordination_render.stdout.strip(),
    'coordination_check': coordination_check.stdout.strip(),
    'milestone_check': json.loads(milestone_check.stdout),
    'isolated_render_all_staged_bytes_unchanged': True,
    'new_audit_files_prefix': audit_prefix,
    'audit_prefix_has_no_preexisting_files': True,
    'audit_file_final_hash_checks_delegated_to_publication': True,
    'author_plan_and_staged_files_unchanged': True,
    'remote_branch_mutation_performed': False,
    'actual_final_commit_observed': False,
}
(HERE / 'composition_integrity_certificate.json').write_text(json.dumps(report, indent=2) + '\n')
print(json.dumps({key: report[key] for key in
                  ('core_blob_count', 'core_tree_git_sha_before_audit_files',
                   'canonical_nonmerged_paths_preserved', 'prior_own_paths_retained',
                   'prior_own_paths_byte_exact', 'new_core_paths',
                   'discussion_source_histories_preserved_verbatim', 'coordination_check',
                   'milestone_check', 'remote_branch_mutation_performed')}, indent=2))
