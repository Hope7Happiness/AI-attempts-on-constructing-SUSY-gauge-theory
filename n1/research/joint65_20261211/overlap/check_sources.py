#!/usr/bin/env python3
"""Verify exact bytes of the five immutable, separately retrieved inputs."""
import argparse
import hashlib
import json
from pathlib import Path

here = Path(__file__).resolve().parent
parser = argparse.ArgumentParser()
parser.add_argument("--source-root", type=Path, required=True)
args = parser.parse_args()
manifest = json.loads((here / "sources.json").read_text())
checks = []
for item in manifest["sources"]:
    raw = (args.source_root / Path(item["path"]).name).read_bytes()
    actual = {
        "bytes": len(raw),
        "sha256": hashlib.sha256(raw).hexdigest(),
        "blob_sha": hashlib.sha1(b"blob " + str(len(raw)).encode() + b"\0" + raw).hexdigest(),
    }
    for name, value in actual.items():
        assert value == item[name], (item["path"], name, value, item[name])
    checks.append({"path": item["path"], "commit": item["commit"], **actual})
report = {
    "schema_version": 1,
    "status": "passed",
    "source_files": len(checks),
    "exact_byte_checks": 3 * len(checks),
    "checks": checks,
    "checker_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
}
(here / "source_checks.json").write_text(json.dumps(report, indent=2) + "\n")
print(json.dumps({"status": "passed", "source_files": len(checks),
                  "exact_byte_checks": 3 * len(checks)}))
