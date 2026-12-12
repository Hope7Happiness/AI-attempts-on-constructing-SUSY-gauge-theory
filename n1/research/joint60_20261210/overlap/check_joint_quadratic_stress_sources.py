#!/usr/bin/env python3
"""Audit the exact immutable inputs; no source is downloaded or rewritten."""
from pathlib import Path
import argparse
import hashlib
import json

HERE = Path(__file__).resolve().parent


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--source-root", type=Path, required=True)
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    manifest = json.loads((HERE / "joint_quadratic_stress_sources.json").read_text())
    checks = []
    for source in manifest["sources"]:
        path = args.source_root / source["cache_name"]
        raw = path.read_bytes()
        actual_blob = hashlib.sha1(
            b"blob " + str(len(raw)).encode() + b"\0" + raw).hexdigest()
        actual_sha256 = hashlib.sha256(raw).hexdigest()
        assert actual_blob == source["git_blob"], (str(path), actual_blob)
        assert actual_sha256 == source["sha256"], str(path)
        assert len(raw) == source["bytes"], str(path)
        checks.append({
            "cache_name": source["cache_name"],
            "git_blob": actual_blob,
            "sha256": actual_sha256,
            "bytes": len(raw),
            "status": "passed"
        })
    result = {
        "status": "passed",
        "source_count": len(checks),
        "input_main": manifest["input_main"],
        "sources": checks,
        "scope": "Exact immutable byte identity only; not an analytic proof review."
    }
    if args.output:
        args.output.write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps({"status": "passed", "source_count": len(checks)}, indent=2))


if __name__ == "__main__":
    main()

