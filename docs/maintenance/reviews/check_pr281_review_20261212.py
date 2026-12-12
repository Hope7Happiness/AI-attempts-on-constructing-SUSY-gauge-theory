#!/usr/bin/env python3
"""Independent API-backed replay of PR 281's bounded finite checks.

This does not create a Git checkout or emulate Git subprocess results.
The authored Git-dependent source function is replaced by the explicit
byte/hash/citation checks below. Its six other audit functions run unchanged.
No physical analytic supplier or fresh Lean compilation is certified.
"""
from pathlib import Path
from fractions import Fraction
from collections import Counter
from contextlib import ExitStack
import argparse
import hashlib
import importlib.util
import json
import re
import shutil
import sys
import tempfile

def run_audit(packet, cache, fixture_root, output):
    reg = json.loads((packet / 'source_registry.json').read_text())
    counts = Counter()

    def check(value, label):
        assert value, label
        counts[label] += 1

    def git_blob(raw):
        return hashlib.sha1(b'blob ' + str(len(raw)).encode() + b'\0' + raw).hexdigest()

    verified = []
    for entry in reg['sources']:
        raw = (cache / (entry['id'] + '.txt')).read_bytes()
        check(len(raw) == entry['bytes'], 'api_source_byte_count')
        check(git_blob(raw) == entry['git_blob'], 'api_source_git_blob')
        check(hashlib.sha256(raw).hexdigest() == entry['sha256'], 'api_source_sha256')
        verified.append({key: entry[key] for key in ['id', 'repository', 'commit_sha', 'git_blob', 'sha256', 'bytes']})
    check(len(verified) == 64, 'registry_shape')
    check(Counter(e['ref_status'] for e in reg['sources']) ==
          {'main': 47, 'pinned_november_upstream': 11, 'open_pr_not_merged_premise': 6}, 'registry_shape')
    check(reg['score_change_requested'] is False, 'registry_shape')
    check(reg['frozen_route_scores'] == [25, 26, 40], 'registry_shape')
    check(reg['open_pr_premises_promoted_to_main'] is False, 'registry_shape')
    check(reg['d_e_f_or_continuum_claimed'] is False, 'registry_shape')
    ids = {e['id'] for e in reg['sources']}
    check(len(ids) == 64, 'registry_shape')
    pattern = r'\[((?:MAIN|UPSTREAM|OPENPR)-[A-Z0-9-]+)\]'
    main_text = (packet / 'same_witness_closure_and_gate_matrix.md').read_text()
    check(set(re.findall(pattern, main_text)) == ids, 'registry_citation_sync')
    for name in ['README.md', 'scope_review.md']:
        check(set(re.findall(pattern, (packet / name).read_text())).issubset(ids), 'registry_citation_sync')

    # These are byte-verified immutable files, not a fabricated Git repository.
    for entry_id, rel in [('MAIN-TASKS-REGISTRY', 'coordination/tasks.json'),
                          ('MAIN-MILESTONE-CATALOG', 'n1/milestones/catalog.md')]:
        p = fixture_root / rel
        p.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(cache / (entry_id + '.txt'), p)

    sys.dont_write_bytecode = True
    spec = importlib.util.spec_from_file_location('pr281_authored_checker', packet / 'verify_same_witness_closure.py')
    module = importlib.util.module_from_spec(spec)
    sys.modules[spec.name] = module
    spec.loader.exec_module(module)
    module.REPO_ROOT = fixture_root
    tracker = module.AssertionTracker()
    authored = {}
    for function_name in ['audit_ascii_and_zero_float', 'audit_dag_and_tasks_json',
                          'audit_calendar_and_subcontrols', 'audit_witness_reconciliations_and_catalog',
                          'audit_lean_module_alignment', 'audit_four_negative_controls']:
        authored[function_name] = getattr(module, function_name)(tracker)

    # A Ward identity plus split does not imply zero mass without calibration.
    m_bare, mu_hat, s1, b1, c1, A, tau1 = -1, 0, 1, 0, 1, 0, 0
    check(s1 + b1 + m_bare*c1 == 0, 'ward_calibration_negative_controls')
    check(b1 - A*tau1 - mu_hat*c1 == 0, 'ward_calibration_negative_controls')
    check(m_bare + mu_hat != 0 and s1 + A*tau1 != 0, 'ward_calibration_negative_controls')
    # Calibration without a nonzero readout likewise cannot determine the mass.
    c1, s1 = 0, 0
    check(s1 + b1 + m_bare*c1 == 0 and s1 + A*tau1 == 0, 'ward_calibration_negative_controls')
    check(m_bare + mu_hat != 0, 'ward_calibration_negative_controls')

    # Full seam holonomy survives coarse ordered path multiplication, even at L=2.
    for period in [8, 12, 16, 24, 48]:
        fine = [1] * (period-1) + [-1]
        for block in [2, 3, 4, 6, 8]:
            if period % block:
                continue
            coarse = []
            for x in range(0, period, block):
                sign = 1
                for item in fine[x:x+block]:
                    sign *= item
                coarse.append(sign)
            holonomy = 1
            for sign in coarse:
                holonomy *= sign
            check(holonomy == -1, 'actual_seam_holonomy')
            if block % 2 == 0:
                check((-1)**block == 1 != holonomy, 'actual_seam_holonomy')

    # A volume-dependent negative mass needs a rate before inferring decay.
    for volume in [16, 32, 64, 128]:
        factor = (1-Fraction(1, volume**2))**(6*volume)
        check(factor >= 1-Fraction(6, volume), 'variable_mass_negative_control')

    # The exact depth/side relation is distinct from using depth as lattice side.
    for depth in range(1, 17):
        side = 12 * 3**depth
        check(side // 12 == 3**depth, 'depth_side_relation')
        check(side != depth, 'depth_side_relation')

    files = {}
    for p in sorted(packet.iterdir()):
        if p.is_file():
            raw = p.read_bytes()
            files[p.name] = {'git_blob': git_blob(raw), 'sha256': hashlib.sha256(raw).hexdigest(), 'bytes': len(raw)}
    receipt = {
        'status': 'PASS',
        'pr': 281,
        'original_head': '2bc57b5463c73de062896a27f60ef98e4bfe50db',
        'source_access': 'Explicit cache files named <registry-id>.txt, independently checked against every recorded Git blob, SHA256 digest and byte count; this harness performs no network or Git operation',
        'source_cache': str(cache),
        'api_verified_sources': verified,
        'authored_suites_run_unchanged': list(authored),
        'authored_assertions': tracker.count,
        'authored_assertions_by_section': tracker.by_section,
        'api_and_correction_assertions': sum(counts.values()),
        'api_and_correction_assertions_by_section': dict(counts),
        'authored_full_cli_run': False,
        'authored_git_source_function_run': False,
        'fresh_lean_compilation': False,
        'score_change_requested': False,
        'scope': 'Finite descriptor/provenance and algebra checks only. No analytic physical closure, live status theorem or gate credit.',
        'packet_manifest': files,
        'authored_suite_results': authored,
    }
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(json.dumps(receipt, indent=2) + '\n')
    print(json.dumps({key: receipt[key] for key in ['status', 'authored_assertions', 'api_and_correction_assertions', 'fresh_lean_compilation', 'score_change_requested']}, indent=2))
    print(output)


def main():
    parser = argparse.ArgumentParser(
        description=__doc__,
        formatter_class=argparse.RawDescriptionHelpFormatter,
    )
    parser.add_argument(
        '--packet', type=Path, required=True,
        help='Directory containing the six PR 281 packet files.',
    )
    parser.add_argument(
        '--source-cache', type=Path, required=True,
        help='Directory containing all 64 pinned sources as <registry-id>.txt.',
    )
    parser.add_argument(
        '--fixture-root', type=Path,
        help='Optional directory for the two verified historical fixture files; '
             'the default is a new temporary directory removed after execution. '
             'An explicit directory is retained and its two fixture paths are replaced.',
    )
    parser.add_argument(
        '--output', type=Path, default=Path('pr281_api_review_receipt_20261212.json'),
        help='JSON receipt path; defaults to pr281_api_review_receipt_20261212.json '
             'in the current directory.',
    )
    args = parser.parse_args()
    packet = args.packet.expanduser().resolve()
    cache = args.source_cache.expanduser().resolve()
    output = args.output.expanduser().resolve()
    with ExitStack() as stack:
        if args.fixture_root is None:
            fixture_root = Path(stack.enter_context(
                tempfile.TemporaryDirectory(prefix='pr281-reviewed-fixture-')))
        else:
            fixture_root = args.fixture_root.expanduser().resolve()
        run_audit(packet, cache, fixture_root, output)


if __name__ == '__main__':
    main()
