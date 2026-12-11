#!/usr/bin/env python3
"""Verify declared immutable input bytes fetched at their exact commits."""
from pathlib import Path
import argparse
import hashlib
import json

parser = argparse.ArgumentParser()
parser.add_argument("--source-root", type=Path, required=True,
                    help="Directory containing COMMIT/REPOSITORY_PATH copies")
parser.add_argument("--output", type=Path)
args = parser.parse_args()
here = Path(__file__).resolve().parent
manifest_path = here / "second_local_mass_sources.json"
manifest = json.loads(manifest_path.read_text())
records = []
for entry in manifest["sources"]:
    data = (args.source_root / entry["commit"] / entry["path"]).read_bytes()
    blob = hashlib.sha1(b"blob " + str(len(data)).encode() + b"\0" + data).hexdigest()
    digest = hashlib.sha256(data).hexdigest()
    assert blob == entry["git_blob"], entry["path"] + ": Git blob"
    assert digest == entry["sha256"], entry["path"] + ": SHA256"
    assert len(data) == entry["byte_length"], entry["path"] + ": byte length"
    records.append({"repository": entry["repository"], "path": entry["path"],
                    "commit": entry["commit"], "git_blob": blob,
                    "sha256": digest, "byte_length": len(data)})
receipt = {
    "status": "passed", "files": len(records),
    "exact_checks": 3 * len(records),
    "manifest_sha256": hashlib.sha256(manifest_path.read_bytes()).hexdigest(),
    "checker_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
    "scope": "Source provenance only; no analytic proof certification.",
    "records": records,
}
output = args.output or here / "second_local_mass_source_checks.json"
output.write_text(json.dumps(receipt, indent=2) + "\n")
print(json.dumps({"status": "passed", "files": len(records),
                  "exact_checks": 3 * len(records)}))
