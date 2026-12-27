"""Check the named source snapshot against a checkout or a readable Git tree."""
from pathlib import Path
import argparse
import hashlib
import subprocess

HERE = Path(__file__).resolve().parent
FROZEN = '0d9f05203b3f9541830535dd9acb488aef6368af'
BASE = 'fd51be19139e4eccc88401304d7f292a406dc87c'
REL = 'n1/research/overlap_adjoint_20261205'


def verify(tree=None):
    seen = set()
    for line in (HERE / 'Sources.tsv').read_text().splitlines():
        name, oid, sha = line.split('\t')
        if name in seen or Path(name).name != name:
            raise ValueError(name)
        seen.add(name)
        if tree is None:
            body = (HERE.parent / name).read_bytes()
        else:
            body = subprocess.check_output(['git', '-C', str(HERE), 'show',
                                            tree + ':' + REL + '/' + name])
        blob = b'blob ' + str(len(body)).encode() + b'\0' + body
        if hashlib.sha1(blob).hexdigest() != oid or hashlib.sha256(body).hexdigest() != sha:
            raise ValueError('input mismatch: ' + name)
    print('checked', len(seen), 'source blobs in', tree or 'checkout')


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--history', action='store_true', help='also verify frozen and integration trees')
    args = parser.parse_args()
    verify()
    if args.history:
        verify(FROZEN)
        verify(BASE)
