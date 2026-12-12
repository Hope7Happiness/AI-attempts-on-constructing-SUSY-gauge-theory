#!/usr/bin/env python3
"""Verify the immutable inputs after fetching commit/path copies."""
from pathlib import Path
import argparse
import hashlib
import json

parser = argparse.ArgumentParser()
parser.add_argument("--source-root", type=Path, required=True,
                    help="Directory containing COMMIT/REPOSITORY_PATH copies")
args = parser.parse_args()
here = Path(__file__).resolve().parent
manifest = json.loads((here / "sources.json").read_text())
records = []
for entry in manifest["sources"]:
    data = (args.source_root / entry["commit"] / entry["path"]).read_bytes()
    blob = hashlib.sha1(b"blob " + str(len(data)).encode() + b"\0" + data).hexdigest()
    digest = hashlib.sha256(data).hexdigest()
    assert blob == entry["git_blob"], entry["path"] + ": Git blob"
    assert digest == entry["sha256"], entry["path"] + ": SHA256"
    assert len(data) == entry["byte_length"], entry["path"] + ": byte length"
    records.append({"path": entry["path"], "commit": entry["commit"],
                    "git_blob": blob, "sha256": digest, "byte_length": len(data)})
receipt = {
    "status": "passed",
    "files": len(records),
    "exact_checks": 3 * len(records),
    "manifest_sha256": hashlib.sha256((here / "sources.json").read_bytes()).hexdigest(),
    "scope": "Source provenance only; no analytic proof certification.",
    "records": records,
}
(here / "source_checks.json").write_text(json.dumps(receipt, indent=2) + "\n")
print(json.dumps({"status": "passed", "files": len(records),
                  "exact_checks": 3 * len(records)}))
