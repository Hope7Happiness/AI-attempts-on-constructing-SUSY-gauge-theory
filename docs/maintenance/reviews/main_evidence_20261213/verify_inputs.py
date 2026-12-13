#!/usr/bin/env python3
"""Recheck the two active routes against immutable Git objects. No score edits."""
from collections import Counter
from hashlib import sha1, sha256
from pathlib import Path
import argparse
from posixpath import dirname, join, normpath
import json
import re
import subprocess

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]
BASE = 'f606c803ba774e185320e63950c5b250f40aff44'
LEDGER = 'n1/milestones/ledger.json'
ROUTES = ('wilson_majorana', 'adjoint_overlap')


def check(test, detail):
    if not test:
        raise ValueError(detail)


def git(*args, data=None):
    return subprocess.run(['git', *args], input=data, stdout=subprocess.PIPE,
                          cwd=ROOT, check=True).stdout


def objects(ids):
    """Resolve commit:path in a single process, retaining all duplicate requests."""
    labels = list(ids)
    output = git('cat-file', '--batch-check=%(objectname) %(objecttype)',
                 data=''.join(s + '\n' for s in labels).encode()).decode().splitlines()
    check(len(labels) == len(output), 'Missing Git reply')
    blobs = {}
    for key, line in zip(labels, output):
        check(line.endswith(' blob'), key)
        blobs[key] = line.split()[0]
    return blobs


def blob(payload):
    return sha1(b'blob %d\0' % len(payload) + payload).hexdigest()


def leaves(entries):
    for part in entries:
        if 'credit_parts' in part:
            yield from leaves(part['credit_parts'])
        else:
            yield part


def closures(ledger):
    return {(r, a['id']): a['routes'][r]['closure_evidence']
            for a in leaves(ledger['milestones']) for r in ROUTES}


def read_ledger(commit):
    contents = git('show', commit + ':' + LEDGER)
    return json.loads(contents), blob(contents)


def verify_files(manifest):
    raw = (json.dumps(manifest, indent=2) + '\n').encode()
    check(blob(raw) == '322a685bb915ebce431171e2602d4a54ce40dc04', 'Reviewed manifest changed')
    for name, item in manifest['files'].items():
        path = ROOT / name
        check(name.startswith(('n1/research/cliff40_20261126/15/',
                               'n1/research/openai_november_reproduction_20261201/overlap/'))
              and '..' not in Path(name).parts and not path.is_symlink(), name)
        payload = path.read_bytes()
        check(blob(payload) == item['blob'] and sha256(payload).hexdigest() == item['sha256'],
              'Byte mismatch ' + name)
        check(item['mode'] == ('100755' if path.stat().st_mode & 0o111 else '100644'), name)
    print('Exact checked-out files by source PR', dict(Counter(
        r['pr'] for r in manifest['files'].values())))


def verify_history(manifest):
    check(manifest['input_main'] == BASE, 'Input main')
    prior, digest = read_ledger(BASE)
    check(digest == manifest['ledger_blob'] == '247ea74b8bf2b5a803ebe017fe132760790d4cd4',
          'Original ledger')
    history = set(git('rev-list', BASE).decode().splitlines())
    check(set(prior['main_evidence_commits']) <= history, 'Main ancestry')
    sources = {r['id']: r for r in prior['evidence']}
    check(len(sources) == len(prior['evidence']) == 1288, 'Ledger keys')
    trees = {int(k): set(git('rev-list', rev).decode().splitlines())
             for k, rev in manifest['pull_heads'].items()}
    check(set(trees) == {166, 239, 268}, 'Source heads')
    ids = {ref['source'] for group in closures(prior).values() for ref in group}
    revisions = objects(sources)
    outside = set()
    counts = Counter()
    for key, item in sources.items():
        check(key == item['commit'] + ':' + item['path']
              and revisions[key] == item['blob_sha'], key)
        merged = item['commit'] in history
        if not merged:
            check(item['availability'] == 'open_pull_request'
                  and item['commit'] in trees[item['pull_request']], key)
        if key not in ids:
            continue
        counts['unmerged' if not merged else item['availability']] += 1
        if not merged:
            row = manifest['files'][item['path']]
            check(row['pr'] == item['pull_request'] and row['blob'] == item['blob_sha'], key)
            outside.add(item['path'])
    check((len(ids), len(outside)) == (609, 58) and counts == {
        'unmerged': 59, 'open_pull_request': 134, 'assessed_main': 416}, counts)
    original = {}
    for path, row in manifest['files'].items():
        check(row['commit'] in trees[row['pr']], path)
        for rev in (row['commit'], manifest['pull_heads'][str(row['pr'])]):
            original[rev + ':' + path] = row['blob']
    check(original == objects(original), 'Source snapshots and heads')
    print('Verified all', len(sources), 'historical ledger pins')
    print('Active atomic closure records at input main', dict(counts))
    print('Distinct imported closure paths', len(outside), 'supporting files',
          len(manifest['files']) - len(outside))


def source_links(manifest):
    """Resolve inherited relative file links beside byte-identical originals."""
    # Multiple historical siblings exist for these two blobs. Use the accepted
    # map 1.2.0 and the anchor's own proof tree for their respective citations.
    preferred = {
        '47442def32a9b0d5ce287534647073acaca0d75a': '7b23fc1aa85a43824f7657e387c07c9944356122',
        '78763b28c179c38dea01e473f99fcab8df8c4a31': '5e00d7b396f2292603f10d290053175e56e2f2a2',
    }
    revisions = [*preferred.values(), '437bce05fdfb2d49052d14d78b1ffa0555028145',
                 *manifest['pull_heads'].values(), BASE]
    files = manifest['files']
    destinations = {}
    url = 'https://github.com/lbotao399-stack/AI-attempts-on-constructing-SUSY-gauge-theory/blob/'
    for rev in revisions:
        tree = {line.split('\t')[1]: line.split()[2]
                for line in git('ls-tree', '-r', rev).decode().splitlines()}
        for name, digest in tree.items():
            if (rev in preferred.values() or digest in preferred) and rev != preferred.get(digest):
                continue
            destinations.setdefault(digest, []).append((rev, name, tree))
    pattern = (r'(?:\]\(|^\[[^\]]+\]:\s*)([^()\s#]+?\.(?:md|json|py|mjs|cjs))'
               r'(?:#\S*?)?(?:\)|\s|$)')
    citations = set()
    count = 0
    local = set(git('ls-tree', '--name-only', '-r', BASE).decode().splitlines()) | set(files)
    for path, entry in files.items():
        if not path.endswith('.md'):
            continue
        for ref in re.findall(pattern, (ROOT / path).read_text(), re.M):
            if '://' in ref or normpath(join(dirname(path), ref)) in local:
                continue
            count += 1
            digest = entry['blob']
            for rev, original, tree in destinations[digest]:
                target = normpath(join(dirname(original), ref))
                if target in tree:
                    citations.add((digest, ref, rev, original, target))
                    break
            else:
                raise ValueError((path, ref))
    rows = [
        '# Relative citations in the Wilson source copies',
        '',
        'Each row gives a location of the same referring Git blob where the',
        'relative file exists. Match the first column to [sources.json](sources.json).',
        'The links preserve historical context, including two superseded scoring',
        'utilities. No linked utility is run by the provenance check.',
        'The table checks file destinations only. It does not resolve section',
        'fragments, prose references, or external session paths.',
        '',
        '| Referring blob | Relative path | Historical destination |',
        '|---|---|---|',
    ]
    for digest, ref, rev, original, target in sorted(citations):
        rows.append(f'| [{digest[:12]}]({url}{rev}/{original}) | {ref} | '
                    f'[{Path(target).name}]({url}{rev}/{target}) |')
    print('Relative file citations', count, 'distinct by referring blob and path', len(citations))
    return '\n'.join(rows) + '\n'


def republished(item):
    """The three stage-25 files were moved. The original B08 note survives in a cache."""
    name = item['path']
    if name.startswith('n1/research/stage25_20261124/'):
        return 'archive/dormant_routes/native_25_26/' + name.removeprefix('n1/research/')
    if name == 'n1/research/team_20261124/b08/README.md':
        return ('n1/research/team_20261124/c14/canonical_source_metric_20261125/'
                'continuation/refining_original_ward/inputs/original_b08.md')
    return name


def verify_coverage(commit):
    """Check coverage using Git objects on one candidate or merged tree."""
    check(BASE in git('rev-list', commit).decode().splitlines(), 'Missing input main')
    prior, digest = read_ledger(BASE)
    check(digest == '247ea74b8bf2b5a803ebe017fe132760790d4cd4', 'Baseline')
    history = set(git('rev-list', commit).decode().splitlines())
    by_id = {r['id']: r for r in prior['evidence']}
    keys = {ref['source'] for group in closures(prior).values() for ref in group}
    expected = {}
    restored = set()
    for key in keys:
        item = by_id[key]
        dest = key
        if item['availability'] == 'open_pull_request':
            dest = commit + ':' + republished(item)
            restored.add(dest)
        else:
            check(item['commit'] in history, key)
        check(expected.setdefault(dest, item['blob_sha']) == item['blob_sha'], dest)
    check(len(restored) == 191 and len(expected) == 607 and len(keys) == 609,
          'Unexpected source counts')
    check(objects(expected) == expected, 'Re-published closure bytes')
    print(len(keys), 'original closure records matched, including', len(restored),
          'distinct replacements. No change of proof content.')


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--files-only', action='store_true', help='Skip the history audit')
    parser.add_argument('--coverage', help='Also check all closure objects at this full commit')
    args = parser.parse_args()
    manifest = json.loads((HERE / 'sources.json').read_text())
    verify_files(manifest)
    if args.coverage:
        check(re.fullmatch('[0-9a-f]{40}', args.coverage), 'Full commit ID required')
        expected = {args.coverage + ':' + path: item['blob']
                    for path, item in manifest['files'].items()}
        check(objects(expected) == expected, 'Incomplete import at requested revision')
        verify_coverage(args.coverage)
    if not args.files_only:
        verify_history(manifest)
        check((HERE / 'original_links.md').read_text() == source_links(manifest), 'Source links')


if __name__ == '__main__':
    main()
