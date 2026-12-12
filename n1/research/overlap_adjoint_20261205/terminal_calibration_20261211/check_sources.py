#!/usr/bin/env python3
"""Verify exact immutable input files; this command performs no downloads."""
import argparse
import hashlib
import json
from pathlib import Path


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--source-root', type=Path, required=True,
                        help='Directory containing COMMIT/REPOSITORY_PATH input copies')
    args = parser.parse_args()
    directory = Path(__file__).resolve().parent
    manifest_path = directory / 'sources.json'
    manifest = json.loads(manifest_path.read_text())
    rows = []
    for source in manifest['sources']:
        data = (args.source_root / source['commit'] / source['path']).read_bytes()
        git_blob = hashlib.sha1(('blob ' + str(len(data)) + '\0').encode() + data).hexdigest()
        sha256 = hashlib.sha256(data).hexdigest()
        assert git_blob == source['git_blob'], source['path']
        assert sha256 == source['sha256'], source['path']
        assert len(data) == source['bytes'], source['path']
        rows.append({'path': source['path'], 'commit': source['commit'],
                     'git_blob': git_blob, 'sha256': sha256, 'bytes': len(data)})
    receipt = {'scope': 'Immutable-source byte verification only.',
               'source_count': len(rows), 'exact_checks': 3*len(rows),
               'manifest_sha256': hashlib.sha256(manifest_path.read_bytes()).hexdigest(),
               'sources': rows}
    (directory / 'source_checks.json').write_text(json.dumps(receipt, indent=2) + '\n')
    print(json.dumps({'source_count': len(rows), 'exact_checks': 3*len(rows)}, indent=2))


if __name__ == '__main__':
    main()
