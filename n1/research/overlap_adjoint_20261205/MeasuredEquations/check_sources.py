"""Check proof inputs, Markdown references, and optionally the pinned Git tree."""
import argparse
import hashlib
from pathlib import Path
import re
import subprocess

HERE = Path(__file__).resolve().parent
BASE = '7cd726ab447f4ef39901bc5cffaf90ec8b1dca33'
PARENT = 'n1/research/overlap_adjoint_20261205/'
PDF = '693327be07b624cd7c98344da10f6c6bab533fbb'


def blob(data):
    return hashlib.sha1(b'blob ' + str(len(data)).encode() + b'\0' + data).hexdigest()


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--git', action='store_true', help='also check the input tree in local Git')
    ap.add_argument('--november', type=Path, help='path to continuum-yang-mills-theory.pdf')
    args = ap.parse_args()
    links = 0
    citations = set()
    for source in HERE.glob('*.md'):
        doc = source.read_text()
        for url in re.findall(r'\]\(([^)]+)\)', doc):
            if '://' in url or '.' not in url or url.startswith('#'):
                continue
            target = (HERE / url.split('#')[0]).resolve()
            if not target.is_file():
                raise ValueError((source, url))
            links += 1
            if target.parent == HERE.parent:
                citations.add(target.name)
        if doc.count('$$') % 2:
            raise ValueError((source, 'unclosed display'))
        for n, line in enumerate(doc.splitlines(), start=1):
            if line.count('$') % 2:
                raise ValueError((source, n, 'unbalanced math delimiter'))
    pinned = {}
    for line in (HERE / 'input-blobs.txt').read_text().splitlines():
        expected, name = line.split()
        if name in pinned or Path(name).name != name:
            raise ValueError(name)
        pinned[name] = expected
    if citations != pinned.keys():
        raise ValueError(citations ^ pinned.keys())
    for name, expected in pinned.items():
        if blob((HERE.parent / name).read_bytes()) != expected:
            raise ValueError(('working copy', name))
    if args.git:
        raw = subprocess.check_output(['git', 'ls-tree', '-r', '--full-tree', BASE, '--',
                                       *(':(top)' + PARENT + n for n in pinned)],
                                      cwd=HERE, text=True)
        originals = {line.split()[3].split('/')[-1]: line.split()[2] for line in raw.splitlines()}
        if originals != pinned:
            raise ValueError(('input tree', BASE))
    if args.november and blob(args.november.read_bytes()) != PDF:
        raise ValueError('November PDF mismatch')
    print(f'PASS {len(pinned)} input blobs and {links} local links'
          + (f' at {BASE}' if args.git else '')
          + (' with November PDF' if args.november else ''))


if __name__ == '__main__':
    main()
