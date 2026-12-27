"""Turn precomputed integer matrices into Lean definitions, without trusting their inverses."""

from pathlib import Path
import hashlib, json

MATS = Path(__file__).resolve().parent / "matrices"
LIST = "ba5e0d7bafcafc603e292205de2d2348114fc8fe9578b5a0616606ba0c89a7e4"


def sha(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()


def row(items):
    return "[" + ", ".join("(%d, %d)" % (i, a) for i, a in items) + "]"


def emit(dest, mod, imports, body, desc, info, **kw):
    content = (
        "".join("import " + i + "\n" for i in imports)
        + "\n-- "
        + desc
        + "\n"
        + (
            "set_option maxHeartbeats 20000000\nset_option maxRecDepth 50000\n"
            "open SparseInverse\n" + body
        )
    )
    path = dest / (mod + ".lean")
    path.write_text(content, encoding="utf-8")
    info[mod] = dict(sha256=sha(path), imports=imports, **kw)


def join(ts, op):
    if len(ts) == 1:
        return ts[0]
    m = len(ts) // 2
    return "(" + op + " " + join(ts[:m], op) + " " + join(ts[m:], op) + ")"


def dump(p, d):
    p.write_text(json.dumps(d, indent=1, sort_keys=True) + "\n")
